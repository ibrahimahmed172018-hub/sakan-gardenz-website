from fastapi.testclient import TestClient

from backend.main import app

client = TestClient(app)


def test_health():
    r = client.get("/api/health")
    assert r.status_code == 200
    assert r.json()["status"] == "ok"


def test_lead_ok_and_normalises_phone():
    r = client.post("/api/leads", json={"name": "  Ahmed   Ali ", "phone": "+20 101 234 5678", "unit": "شقة 03", "lang": "ar"})
    assert r.status_code == 201
    body = r.json()
    assert body["ok"] is True
    assert body["whatsapp_url"].startswith("https://wa.me/201289449407?text=")


def test_lead_rejects_bad_phone():
    r = client.post("/api/leads", json={"name": "Ahmed", "phone": "12345"})
    assert r.status_code == 422


def test_docs_available():
    assert client.get("/api/docs").status_code == 200
