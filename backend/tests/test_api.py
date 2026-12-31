import pytest
from fastapi.testclient import TestClient
from pydantic import ValidationError

from app.config import Settings
from app.main import app

client = TestClient(app)


def test_health():
    first = client.get("/health")
    assert first.json() == {"status": "ok"}
    assert (
        first.headers["x-request-id"] != client.get("/health").headers["x-request-id"]
    )


@pytest.mark.parametrize("healthy", [True, False])
def test_readiness(monkeypatch, healthy):
    def probe():
        if not healthy:
            raise RuntimeError("private detail")

    monkeypatch.setattr(app.state, "checks", {"postgres": probe}, raising=False)
    result = client.get("/ready")
    assert result.status_code == (200 if healthy else 503)
    assert result.json()["status"] == ("ready" if healthy else "unavailable")
    assert result.json()["checks"]["postgres"] is healthy
    assert "private detail" not in result.text


def test_limits():
    with pytest.raises(ValidationError) as exc:
        Settings(max_upload_files=0)
    assert "max_upload_files" in str(exc.value)
