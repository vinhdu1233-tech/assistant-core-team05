"""M1 Lab 09 warm-up (Issue #85): official starter, D1–D4 and API behavior."""

import runpy
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

STARTER = Path(__file__).resolve().parents[1] / "lab09" / "practice" / "hello-docker"


def instructions() -> list[str]:
    text = (STARTER / "Dockerfile").read_text(encoding="utf-8")
    return [line.strip() for line in text.splitlines() if line.strip() and not line.lstrip().startswith("#")]


@pytest.fixture(scope="module")
def client():
    app = runpy.run_path(str(STARTER / "hello_api.py"))["app"]
    with TestClient(app) as test_client:
        yield test_client


def test_official_starter_files_present():
    assert {p.name for p in STARTER.iterdir() if p.is_file()} >= {
        "Dockerfile",
        "requirements.txt",
        "hello_api.py",
        ".dockerignore",
    }


def test_d1_to_d4_exact_instruction_order():
    assert instructions() == [
        "FROM python:3.12-slim",
        "WORKDIR /app",
        "COPY requirements.txt .",
        "RUN pip install --no-cache-dir -r requirements.txt",
        "COPY hello_api.py .",
        "EXPOSE 8000",
        'CMD ["uvicorn", "hello_api:app", "--host", "0.0.0.0", "--port", "8000"]',
    ]


def test_no_unresolved_docker_todos():
    assert "TODO D" not in (STARTER / "Dockerfile").read_text(encoding="utf-8")


def test_dependency_versions_match_official_starter():
    assert (STARTER / "requirements.txt").read_text(encoding="utf-8").splitlines() == [
        "fastapi==0.115.0",
        "uvicorn==0.30.6",
    ]


def test_dockerignore_excludes_local_secrets_and_caches():
    ignored = (STARTER / ".dockerignore").read_text(encoding="utf-8").splitlines()
    assert {".venv/", "__pycache__/", ".env"} <= set(ignored)


def test_dockerfile_copies_only_required_api_files():
    lines = instructions()
    assert lines.count("COPY requirements.txt .") == 1
    assert lines.count("COPY hello_api.py .") == 1
    assert not any(line.startswith(("COPY . ", "ADD ")) for line in lines)


@pytest.mark.parametrize(
    ("name", "expected"),
    [
        ("Lan", {"message": "Hello, Lan!"}),
        ("An", {"message": "Hello, An!"}),
        ("Minh%20Anh", {"message": "Hello, Minh Anh!"}),
    ],
)
def test_hello_endpoint_path_parameter(client, name, expected):
    response = client.get(f"/hello/{name}")
    assert response.status_code == 200
    assert response.json() == expected


def test_root_endpoint(client):
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Hello, CSC10014!"}


def test_openapi_and_docs_available(client):
    assert client.get("/docs").status_code == 200
    response = client.get("/openapi.json")
    assert response.status_code == 200
    assert "/hello/{name}" in response.json()["paths"]


@pytest.mark.parametrize("number", [0, 7, -5])
def test_square_endpoint(client, number):
    response = client.get("/square", params={"n": number})
    assert response.status_code == 200
    assert response.json() == {"n": number, "square": number * number}


def test_square_rejects_noninteger(client):
    assert client.get("/square", params={"n": "not-a-number"}).status_code == 422


def test_add_valid_body(client):
    response = client.post("/add", json={"a": 2, "b": 3})
    assert response.status_code == 200
    assert response.json() == {"sum": 5.0}


def test_add_invalid_body(client):
    assert client.post("/add", json={"a": 2}).status_code == 422


def test_course_lookup_and_not_found(client):
    response = client.get("/courses/CSC10014")
    assert response.status_code == 200
    assert response.json() == {"code": "CSC10014", "name": "Computational Thinking"}
    missing = client.get("/courses/XYZ")
    assert missing.status_code == 404
    assert missing.json() == {"detail": "Course not found"}
