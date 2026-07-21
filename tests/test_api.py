from fastapi.testclient import TestClient
from app import app

client = TestClient(app)


def test_home():
    response = client.get("/")

    assert response.status_code == 200

    assert response.json() == {
        "message": "Welcome to the PDF RAG API 🚀",
        "status": "Running"
    }

def test_empty_query():

    response = client.post(
        "/ask",
        json={
            "query": ""
        }
    )

    assert response.status_code == 400

    assert response.json() == {
        "detail": "Query cannot be empty."
    }

def test_invalid_file_upload():

    response = client.post(
        "/upload",
        files={
            "file": (
                "image.jpg",
                b"fake image data",
                "image/jpeg"
            )
        }
    )

    assert response.status_code == 400

    assert response.json() == {
        "detail": "Only PDF files are allowed."
    }