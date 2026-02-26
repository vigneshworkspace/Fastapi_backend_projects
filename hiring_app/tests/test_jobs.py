# ── Tests: Jobs ─────────────────────────────────────────────────────────────

JOB_PAYLOAD = {
    "title": "Backend Developer",
    "description": "FastAPI and PostgreSQL role",
    "salary": 120000,
    "company_id": 1,
}


def test_create_job(client):
    res = client.post("/jobs/", json=JOB_PAYLOAD)
    assert res.status_code == 201
    data = res.json()
    assert data["title"] == JOB_PAYLOAD["title"]
    assert data["salary"] == JOB_PAYLOAD["salary"]
    assert "id" in data


def test_create_job_duplicate_title(client):
    payload = {**JOB_PAYLOAD, "title": "Duplicate Job"}
    client.post("/jobs/", json=payload)
    res = client.post("/jobs/", json=payload)
    assert res.status_code == 409
    assert "already exists" in res.json()["detail"]


def test_get_job(client):
    create_res = client.post("/jobs/", json={**JOB_PAYLOAD, "title": "Data Engineer"})
    job_id = create_res.json()["id"]
    res = client.get(f"/jobs/{job_id}")
    assert res.status_code == 200
    assert res.json()["id"] == job_id


def test_get_job_not_found(client):
    res = client.get("/jobs/99999")
    assert res.status_code == 404
    assert "not found" in res.json()["detail"]


def test_list_jobs_pagination(client):
    res = client.get("/jobs/?skip=0&limit=5")
    assert res.status_code == 200
    assert isinstance(res.json(), list)
    assert len(res.json()) <= 5


def test_update_job(client):
    create_res = client.post("/jobs/", json={**JOB_PAYLOAD, "title": "DevOps Engineer"})
    job_id = create_res.json()["id"]
    res = client.put(f"/jobs/{job_id}", json={"salary": 150000})
    assert res.status_code == 200
    assert res.json()["salary"] == 150000


def test_delete_job(client):
    create_res = client.post("/jobs/", json={**JOB_PAYLOAD, "title": "Job To Delete"})
    job_id = create_res.json()["id"]
    res = client.delete(f"/jobs/{job_id}")
    assert res.status_code == 200
    res2 = client.get(f"/jobs/{job_id}")
    assert res2.status_code == 404
