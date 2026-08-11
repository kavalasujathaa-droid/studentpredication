import pytest
from fastapi.testclient import TestClient
from backend.main import app

client = TestClient(app)

def test_health_check():
    """Verify GET /health returns 200 OK and model_loaded: true."""
    with TestClient(app) as test_client:
        response = test_client.get("/health")
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "healthy"
        assert data["model_loaded"] is True

def test_predict_valid_input():
    """Verify POST /predict returns valid prediction for realistic inputs."""
    payload = {
        "hours_studied": 7.0,
        "previous_scores": 85.0,
        "extracurricular_activities": "Yes",
        "sleep_hours": 7.0,
        "sample_question_papers_practiced": 5
    }
    with TestClient(app) as test_client:
        response = test_client.post("/predict", json=payload)
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "success"
        assert "predicted_marks" in data
        assert isinstance(data["predicted_marks"], float)
        assert 0.0 <= data["predicted_marks"] <= 100.0

def test_predict_boundary_inputs():
    """Verify POST /predict with minimum and maximum allowed feature boundary inputs."""
    min_payload = {
        "hours_studied": 1.0,
        "previous_scores": 0.0,
        "extracurricular_activities": "No",
        "sleep_hours": 1.0,
        "sample_question_papers_practiced": 0
    }
    max_payload = {
        "hours_studied": 10.0,
        "previous_scores": 100.0,
        "extracurricular_activities": "Yes",
        "sleep_hours": 12.0,
        "sample_question_papers_practiced": 50
    }
    with TestClient(app) as test_client:
        res_min = test_client.post("/predict", json=min_payload)
        assert res_min.status_code == 200
        assert res_min.json()["status"] == "success"

        res_max = test_client.post("/predict", json=max_payload)
        assert res_max.status_code == 200
        assert res_max.json()["status"] == "success"

def test_predict_invalid_hours():
    """Verify POST /predict returns 422 for out-of-range study hours (e.g., negative or > 10)."""
    payload = {
        "hours_studied": -2.0,
        "previous_scores": 80.0,
        "extracurricular_activities": "No",
        "sleep_hours": 7.0,
        "sample_question_papers_practiced": 3
    }
    with TestClient(app) as test_client:
        response = test_client.post("/predict", json=payload)
        assert response.status_code == 422

def test_predict_invalid_extracurricular():
    """Verify POST /predict returns 422 for non-binary extracurricular activities."""
    payload = {
        "hours_studied": 5.0,
        "previous_scores": 75.0,
        "extracurricular_activities": "Sometimes",
        "sleep_hours": 7.0,
        "sample_question_papers_practiced": 2
    }
    with TestClient(app) as test_client:
        response = test_client.post("/predict", json=payload)
        assert response.status_code == 422

def test_predict_missing_required_field():
    """Verify POST /predict returns 422 when required fields are missing."""
    payload = {
        "hours_studied": 5.0,
        "extracurricular_activities": "Yes"
    }
    with TestClient(app) as test_client:
        response = test_client.post("/predict", json=payload)
        assert response.status_code == 422
