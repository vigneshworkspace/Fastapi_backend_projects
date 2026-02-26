from tests.conftest import create_product

# ── Tests: Loan Products ──────────────────────────────────────────────────────

PRODUCT_PAYLOAD = {
    "product_name": "Personal Loan",
    "interest_rate": 12.5,
    "max_amount": 100000,
    "tenure_months": 60,
    "description": "Personal loan for individuals",
}


def test_create_product(client):
    res = client.post("/loan-products/", json=PRODUCT_PAYLOAD)
    assert res.status_code == 201
    data = res.json()
    assert data["product_name"] == PRODUCT_PAYLOAD["product_name"]
    assert data["interest_rate"] == PRODUCT_PAYLOAD["interest_rate"]
    assert "id" in data


def test_create_product_duplicate_name(client):
    payload = {**PRODUCT_PAYLOAD, "product_name": "Duplicate Loan"}
    client.post("/loan-products/", json=payload)
    res = client.post("/loan-products/", json=payload)
    assert res.status_code == 409
    assert "already exists" in res.json()["detail"]


def test_get_product(client):
    product = create_product(client, "Car Loan")
    res = client.get(f"/loan-products/{product['id']}")
    assert res.status_code == 200
    assert res.json()["id"] == product["id"]


def test_get_product_not_found(client):
    res = client.get("/loan-products/99999")
    assert res.status_code == 404
    assert "not found" in res.json()["detail"]


def test_list_products_pagination(client):
    res = client.get("/loan-products/?skip=0&limit=5")
    assert res.status_code == 200
    assert isinstance(res.json(), list)
    assert len(res.json()) <= 5


def test_update_product(client):
    product = create_product(client, "Education Loan")
    res = client.put(f"/loan-products/{product['id']}", json={"interest_rate": 9.0})
    assert res.status_code == 200
    assert res.json()["interest_rate"] == 9.0


def test_delete_product(client):
    product = create_product(client, "Loan To Delete")
    res = client.delete(f"/loan-products/{product['id']}")
    assert res.status_code == 200
    res2 = client.get(f"/loan-products/{product['id']}")
    assert res2.status_code == 404
