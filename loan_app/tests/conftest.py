import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.core.database import Base, get_db
from app.main import app

# ── In-memory SQLite for tests (no PostgreSQL needed) ──────────────────────
SQLITE_URL = "sqlite:///./test_lms.db"

engine = create_engine(SQLITE_URL, connect_args={"check_same_thread": False})
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()


@pytest.fixture(scope="session", autouse=True)
def setup_db():
    """Create all tables once for the entire test session."""
    import app.models.user           # noqa: F401
    import app.models.loan_product   # noqa: F401
    import app.models.loan_application  # noqa: F401
    import app.models.repayment      # noqa: F401
    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)


@pytest.fixture()
def client():
    app.dependency_overrides[get_db] = override_get_db
    with TestClient(app) as c:
        yield c
    app.dependency_overrides.clear()


# ── Shared helpers ──────────────────────────────────────────────────────────

def create_customer(client, email="customer@example.com"):
    return client.post("/users/", json={
        "name": "Test Customer",
        "email": email,
        "role": "customer",
        "password": "secret123",
    }).json()


def create_officer(client, email="officer@example.com"):
    return client.post("/users/", json={
        "name": "Test Officer",
        "email": email,
        "role": "loan_officer",
        "password": "secret123",
    }).json()


def create_product(client, name="Home Loan"):
    return client.post("/loan-products/", json={
        "product_name": name,
        "interest_rate": 8.5,
        "max_amount": 500000,
        "tenure_months": 120,
        "description": "Standard home loan",
    }).json()
