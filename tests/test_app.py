from fastapi.testclient import TestClient
from app import app
client = TestClient(app)

def test_root(): assert client.get("/").json()["status"] == "ok"
def test_health(): assert client.get("/health").json()["healthy"] is True
