from tests.conftest import create_customer, create_officer, create_product

# ── Tests: Loan Applications ──────────────────────────────────────────────────


def _setup(client):
    """Returns (customer_id, officer_id, product_id)."""
    c = create_customer(client, f"cust_{id(client)}@bank.com")
    o = create_officer(client, f"off_{id(client)}@bank.com")
    p = create_product(client, f"Loan {id(client)}")
    return c["id"], o["id"], p["id"]


def test_apply_for_loan(client):
    customer = create_customer(client, "apply@bank.com")
    product = create_product(client, "Apply Product")
    res = client.post("/loan-applications/", json={
        "user_id": customer["id"],
        "product_id": product["id"],
        "requested_amount": 50000,
    })
    assert res.status_code == 201
    data = res.json()
    assert data["status"] == "pending"
    assert data["user_id"] == customer["id"]


def test_apply_exceeds_max_amount(client):
    customer = create_customer(client, "exceed@bank.com")
    product = create_product(client, "Low Cap Loan")
    res = client.post("/loan-applications/", json={
        "user_id": customer["id"],
        "product_id": product["id"],
        "requested_amount": 9999999,  # way above max_amount=500000
    })
    assert res.status_code == 400
    assert "exceeds" in res.json()["detail"]


def test_non_customer_cannot_apply(client):
    officer = create_officer(client, "no_apply@bank.com")
    product = create_product(client, "Officer Apply Loan")
    res = client.post("/loan-applications/", json={
        "user_id": officer["id"],
        "product_id": product["id"],
        "requested_amount": 10000,
    })
    assert res.status_code == 403


def test_get_application(client):
    customer = create_customer(client, "getapp@bank.com")
    product = create_product(client, "Get App Loan")
    create_res = client.post("/loan-applications/", json={
        "user_id": customer["id"],
        "product_id": product["id"],
        "requested_amount": 20000,
    })
    app_id = create_res.json()["id"]
    res = client.get(f"/loan-applications/{app_id}")
    assert res.status_code == 200
    assert res.json()["id"] == app_id


def test_get_application_not_found(client):
    res = client.get("/loan-applications/99999")
    assert res.status_code == 404


def test_list_applications(client):
    res = client.get("/loan-applications/?skip=0&limit=10")
    assert res.status_code == 200
    assert isinstance(res.json(), list)


def test_approve_loan(client):
    customer = create_customer(client, "approve@bank.com")
    officer = create_officer(client, "approve_off@bank.com")
    product = create_product(client, "Approve Loan")
    app = client.post("/loan-applications/", json={
        "user_id": customer["id"],
        "product_id": product["id"],
        "requested_amount": 30000,
    }).json()

    res = client.put(f"/loan-applications/{app['id']}/status", json={
        "status": "approved",
        "approved_amount": 30000,
        "processed_by": officer["id"],
    })
    assert res.status_code == 200
    assert res.json()["status"] == "approved"
    assert res.json()["approved_amount"] == 30000


def test_reject_loan(client):
    customer = create_customer(client, "reject@bank.com")
    officer = create_officer(client, "reject_off@bank.com")
    product = create_product(client, "Reject Loan")
    app = client.post("/loan-applications/", json={
        "user_id": customer["id"],
        "product_id": product["id"],
        "requested_amount": 10000,
    }).json()

    res = client.put(f"/loan-applications/{app['id']}/status", json={
        "status": "rejected",
        "processed_by": officer["id"],
    })
    assert res.status_code == 200
    assert res.json()["status"] == "rejected"


def test_disburse_loan(client):
    customer = create_customer(client, "disburse@bank.com")
    officer = create_officer(client, "disburse_off@bank.com")
    product = create_product(client, "Disburse Loan")
    app = client.post("/loan-applications/", json={
        "user_id": customer["id"],
        "product_id": product["id"],
        "requested_amount": 40000,
    }).json()

    # approve first
    client.put(f"/loan-applications/{app['id']}/status", json={
        "status": "approved",
        "approved_amount": 40000,
        "processed_by": officer["id"],
    })
    # then disburse
    res = client.put(f"/loan-applications/{app['id']}/status", json={"status": "disbursed"})
    assert res.status_code == 200
    assert res.json()["status"] == "disbursed"


def test_cannot_disburse_pending_loan(client):
    customer = create_customer(client, "nodisb@bank.com")
    product = create_product(client, "No Disburse Loan")
    app = client.post("/loan-applications/", json={
        "user_id": customer["id"],
        "product_id": product["id"],
        "requested_amount": 5000,
    }).json()
    res = client.put(f"/loan-applications/{app['id']}/status", json={"status": "disbursed"})
    assert res.status_code == 400


def test_invalid_status_transition(client):
    customer = create_customer(client, "invalid_trans@bank.com")
    product = create_product(client, "Invalid Transition Loan")
    app = client.post("/loan-applications/", json={
        "user_id": customer["id"],
        "product_id": product["id"],
        "requested_amount": 5000,
    }).json()
    # pending → closed is not a valid transition
    res = client.put(f"/loan-applications/{app['id']}/status", json={"status": "closed"})
    assert res.status_code == 400
