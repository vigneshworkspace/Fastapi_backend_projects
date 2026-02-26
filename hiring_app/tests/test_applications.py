# ── Tests: Applications ──────────────────────────────────────────────────────

USER_PAYLOAD = {
    "name": "App Tester",
    "email": "apptester@example.com",
    "role": "candidate",
    "password": "secret123",
}

JOB_PAYLOAD = {
    "title": "Application Test Job",
    "description": "A job to test applications",
    "salary": 80000,
    "company_id": 2,
}


def _create_user_and_job(client):
    """Helper: creates a user and job, returns (user_id, job_id)."""
    u = client.post("/users/", json={**USER_PAYLOAD, "email": "appflow@example.com"})
    j = client.post("/jobs/", json={**JOB_PAYLOAD, "title": "App Flow Job"})
    return u.json()["id"], j.json()["id"]


def test_apply_for_job(client):
    user_id, job_id = _create_user_and_job(client)
    res = client.post("/applications/", json={"user_id": user_id, "job_id": job_id})
    assert res.status_code == 201
    data = res.json()
    assert data["user_id"] == user_id
    assert data["job_id"] == job_id
    assert data["status"] == "applied"


def test_get_application(client):
    user_id, job_id = _create_user_and_job(client)
    create_res = client.post(
        "/applications/", json={"user_id": user_id, "job_id": job_id}
    )
    app_id = create_res.json()["id"]
    res = client.get(f"/applications/{app_id}")
    assert res.status_code == 200
    assert res.json()["id"] == app_id


def test_get_application_not_found(client):
    res = client.get("/applications/99999")
    assert res.status_code == 404


def test_list_applications(client):
    res = client.get("/applications/?skip=0&limit=10")
    assert res.status_code == 200
    assert isinstance(res.json(), list)


def test_update_application_status(client):
    user_id, job_id = _create_user_and_job(client)
    create_res = client.post(
        "/applications/", json={"user_id": user_id, "job_id": job_id}
    )
    app_id = create_res.json()["id"]
    res = client.put(f"/applications/{app_id}/status", json={"status": "shortlisted"})
    assert res.status_code == 200
    assert res.json()["status"] == "shortlisted"


def test_get_user_applications(client):
    u = client.post(
        "/users/", json={**USER_PAYLOAD, "email": "nested@example.com"}
    )
    j = client.post("/jobs/", json={**JOB_PAYLOAD, "title": "Nested App Job"})
    user_id = u.json()["id"]
    job_id = j.json()["id"]
    client.post("/applications/", json={"user_id": user_id, "job_id": job_id})

    res = client.get(f"/users/{user_id}/applications")
    assert res.status_code == 200
    data = res.json()
    assert isinstance(data, list)
    assert any(a["user_id"] == user_id for a in data)
