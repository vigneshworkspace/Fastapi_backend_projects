from tests.conftest import create_customer, create_officer, create_product
import datetime

# ── Tests: Repayments ─────────────────────────────────────────────────────────


def _create_disbursed_loan(client, email_suffix=""):
    """Helper: creates a customer, product, applies and disburses a loan."""
    customer = create_customer(client, f"repay_cust{email_suffix}@bank.com")
    officer = create_officer(client, f"repay_off{email_suffix}@bank.com")
    product = create_product(client, f"Repay Loan{email_suffix}")

    app = client.post("/loan-applications/", json={
        "user_id": customer["id"],
        "product_id": product["id"],
        "requested_amount": 10000,
    }).json()

    client.put(f"/loan-applications/{app['id']}/status", json={
        "status": "approved",
        "approved_amount": 10000,
        "processed_by": officer["id"],
    })
    client.put(f"/loan-applications/{app['id']}/status", json={"status": "disbursed"})
    return app["id"]


def test_add_repayment(client):
    loan_id = _create_disbursed_loan(client, "1")
    res = client.post("/repayments", json={
        "loan_application_id": loan_id,
        "amount_paid": 2000,
        "payment_date": str(datetime.date.today()),
        "payment_status": "completed",
    })
    assert res.status_code == 201
    data = res.json()
    assert data["loan_application_id"] == loan_id
    assert data["amount_paid"] == 2000
    assert data["payment_status"] == "completed"


def test_repayment_on_non_existent_loan(client):
    res = client.post("/repayments", json={
        "loan_application_id": 99999,
        "amount_paid": 500,
        "payment_date": str(datetime.date.today()),
        "payment_status": "completed",
    })
    assert res.status_code == 404


def test_get_repayments_for_loan(client):
    loan_id = _create_disbursed_loan(client, "2")
    client.post("/repayments", json={
        "loan_application_id": loan_id,
        "amount_paid": 1000,
        "payment_date": str(datetime.date.today()),
        "payment_status": "completed",
    })
    res = client.get(f"/loan-applications/{loan_id}/repayments")
    assert res.status_code == 200
    data = res.json()
    assert isinstance(data, list)
    assert len(data) >= 1
    assert data[0]["loan_application_id"] == loan_id


def test_auto_close_loan_on_full_repayment(client):
    loan_id = _create_disbursed_loan(client, "3")
    # Pay full approved amount in one shot
    client.post("/repayments", json={
        "loan_application_id": loan_id,
        "amount_paid": 10000,
        "payment_date": str(datetime.date.today()),
        "payment_status": "completed",
    })
    # Loan should now be closed
    res = client.get(f"/loan-applications/{loan_id}")
    assert res.status_code == 200
    assert res.json()["status"] == "closed"


def test_repayment_on_non_disbursed_loan(client):
    customer = create_customer(client, "not_disbursed@bank.com")
    product = create_product(client, "Not Disbursed Loan")
    app = client.post("/loan-applications/", json={
        "user_id": customer["id"],
        "product_id": product["id"],
        "requested_amount": 5000,
    }).json()
    # Try to repay a pending loan
    res = client.post("/repayments", json={
        "loan_application_id": app["id"],
        "amount_paid": 500,
        "payment_date": str(datetime.date.today()),
        "payment_status": "completed",
    })
    assert res.status_code == 400
