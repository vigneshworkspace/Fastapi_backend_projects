# ── Tests: Users ────────────────────────────────────────────────────────────

USER_PAYLOAD = {
    "name": "Alice Smith",
    "email": "alice@example.com",
    "role": "candidate",
    "password": "secret123",
}


def test_create_user(client):
    res = client.post("/users/", json=USER_PAYLOAD)
    assert res.status_code == 201
    data = res.json()
    assert data["email"] == USER_PAYLOAD["email"]
    assert data["name"] == USER_PAYLOAD["name"]
    assert data["role"] == "candidate"
    assert "id" in data


def test_create_user_duplicate_email(client):
    client.post("/users/", json=USER_PAYLOAD)
    res = client.post("/users/", json=USER_PAYLOAD)
    assert res.status_code == 409
    assert "already exists" in res.json()["detail"]


def test_get_user(client):
    create_res = client.post("/users/", json={**USER_PAYLOAD, "email": "bob@example.com"})
    user_id = create_res.json()["id"]
    res = client.get(f"/users/{user_id}")
    assert res.status_code == 200
    assert res.json()["id"] == user_id


def test_get_user_not_found(client):
    res = client.get("/users/99999")
    assert res.status_code == 404
    assert "not found" in res.json()["detail"]


def test_list_users(client):
    res = client.get("/users/?skip=0&limit=10")
    assert res.status_code == 200
    assert isinstance(res.json(), list)


def test_update_user(client):
    create_res = client.post("/users/", json={**USER_PAYLOAD, "email": "charlie@example.com"})
    user_id = create_res.json()["id"]
    res = client.put(f"/users/{user_id}", json={"name": "Charlie Updated"})
    assert res.status_code == 200
    assert res.json()["name"] == "Charlie Updated"


def test_delete_user(client):
    create_res = client.post("/users/", json={**USER_PAYLOAD, "email": "delete@example.com"})
    user_id = create_res.json()["id"]
    res = client.delete(f"/users/{user_id}")
    assert res.status_code == 200
    # confirm gone
    res2 = client.get(f"/users/{user_id}")
    assert res2.status_code == 404
