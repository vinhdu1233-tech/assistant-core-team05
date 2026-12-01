"""M5 security checks for the feedback administration boundary."""

import logging

import pytest
from fastapi.testclient import TestClient

from assistant_api.main import create_app


@pytest.fixture
def admin_client(settings, service):
    secure_settings = settings.model_copy(
        update={"api_admin_key": "configured-admin-secret", "database_url": "sqlite://"}
    )
    return TestClient(create_app(secure_settings, service))


def test_feedback_admin_rejects_wrong_key_without_disclosing_it(admin_client, caplog):
    caplog.set_level(logging.DEBUG)
    supplied_key = "attacker-controlled-secret"

    response = admin_client.get("/v1/feedback", headers={"X-API-Key": supplied_key})

    assert response.status_code == 401
    assert supplied_key not in response.text
    assert supplied_key not in caplog.text
    assert "configured-admin-secret" not in response.text
    assert "configured-admin-secret" not in caplog.text


def test_feedback_admin_rejects_requests_when_no_key_is_configured(settings, service):
    insecure_settings = settings.model_copy(update={"api_admin_key": None, "database_url": "sqlite://"})
    client = TestClient(create_app(insecure_settings, service))

    response = client.get("/v1/feedback", headers={"X-API-Key": "any-supplied-key"})

    assert response.status_code == 401
    assert "any-supplied-key" not in response.text


def test_feedback_admin_accepts_only_the_configured_key(admin_client):
    response = admin_client.get("/v1/feedback", headers={"X-API-Key": "configured-admin-secret"})

    assert response.status_code == 200
    assert response.json() == []
