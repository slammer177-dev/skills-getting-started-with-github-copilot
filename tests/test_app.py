from fastapi.testclient import TestClient

from src.app import activities, app

client = TestClient(app)


def reset_activity_participants():
    activities["Chess Club"]["participants"] = [
        "michael@mergington.edu",
        "daniel@mergington.edu",
    ]


def test_unregister_participant_removes_email():
    reset_activity_participants()

    response = client.delete(
        "/activities/Chess Club/unregister?email=daniel@mergington.edu"
    )

    assert response.status_code == 200
    assert "daniel@mergington.edu" not in activities["Chess Club"]["participants"]
    assert response.json()["message"] == "Removed daniel@mergington.edu from Chess Club"
