from tests.conftest import create_customer

# ── Tests: Users ─────────────────────────────────────────────────────────────

def test_create_user(client):
    res = client.post("/users/", json={
        "name": "John Doe",
        "email": "john@bank.com",
        "role": "customer",
        "password": "secret123",
    })
    assert res.status_code == 201
    data = res.json()
    assert data["email"] == "john@bank.com"
    assert data["role"] == "customer"
    assert "id" in data


def test_create_user_duplicate_email(client):
    payload = {"name": "Jane", "email": "jane@bank.com", "role": "customer", "password": "secret123"}
    client.post("/users/", json=payload)
    res = client.post("/users/", json=payload)
    assert res.status_code == 409
    assert "already exists" in res.json()["detail"]


def test_get_user(client):
    user = create_customer(client, "getuser@bank.com")
    res = client.get(f"/users/{user['id']}")
    assert res.status_code == 200
    assert res.json()["id"] == user["id"]


def test_get_user_not_found(client):
    res = client.get("/users/99999")
    assert res.status_code == 404
    assert "not found" in res.json()["detail"]


def test_list_users(client):
    res = client.get("/users/?skip=0&limit=10")
    assert res.status_code == 200
    assert isinstance(res.json(), list)


def test_update_user(client):
    user = create_customer(client, "update@bank.com")
    res = client.put(f"/users/{user['id']}", json={"name": "Updated Name"})
    assert res.status_code == 200
    assert res.json()["name"] == "Updated Name"


def test_delete_user(client):
    user = create_customer(client, "todelete@bank.com")
    res = client.delete(f"/users/{user['id']}")
    assert res.status_code == 200
    res2 = client.get(f"/users/{user['id']}")
    assert res2.status_code == 404
