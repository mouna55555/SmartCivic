
import pytest
from app import app, db, Complaint


@pytest.fixture
def client():

    app.config["TESTING"] = True
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite://"

    with app.app_context():
        db.create_all()

        with app.test_client() as client:
            yield client

        db.session.remove()
        db.drop_all()


def test_home_page(client):
    response = client.get("/")
    assert response.status_code == 200


def test_report_page(client):
    response = client.get("/report")
    assert response.status_code == 200


def test_health_endpoint(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json["status"] == "healthy"


def test_version_endpoint(client):
    response = client.get("/version")

    assert response.status_code == 200
    assert response.json["version"] == "1.0.0"


def test_submit_complaint(client):

    response = client.post(
        "/submit-complaint",
        data={
            "name": "Test Citizen",
            "category": "Water Leakage",
            "description": "Water pipe is leaking",
            "location": "Mysore"
        }
    )

    assert response.status_code == 200

    complaint = Complaint.query.first()

    assert complaint is not None
    assert complaint.name == "Test Citizen"
    assert complaint.status == "Pending"


def test_update_complaint_status(client):

    complaint = Complaint(
        name="Test Citizen",
        category="Garbage",
        description="Garbage not collected",
        location="Bengaluru"
    )

    db.session.add(complaint)
    db.session.commit()

    response = client.post(
        f"/update-status/{complaint.id}",
        data={"status": "Resolved"}
    )

    assert response.status_code == 302

    updated_complaint = db.session.get(
        Complaint, complaint.id
    )

    assert updated_complaint.status == "Resolved"
