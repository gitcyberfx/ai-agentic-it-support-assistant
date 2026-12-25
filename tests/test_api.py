import os
from fastapi.testclient import TestClient

def test_ticket_flow(tmp_path,monkeypatch):
    monkeypatch.setenv("DATABASE_PATH",str(tmp_path/"test.db"))
    from app.main import app
    with TestClient(app) as client:
        assert client.get("/health").status_code==200
        response=client.post("/tickets",json={"user":"tester","message":"Wi-Fi is connected but websites do not open"})
        assert response.status_code==200
        body=response.json()
        assert body["ticket_id"]>0
        assert body["answer"]
        ticket=client.get(f"/tickets/{body['ticket_id']}")
        assert ticket.status_code==200
        assert len(ticket.json()["messages"])==2

def test_sensitive_action_requires_approval(tmp_path,monkeypatch):
    monkeypatch.setenv("DATABASE_PATH",str(tmp_path/"test.db"))
    from app.main import app
    with TestClient(app) as client:
        created=client.post("/tickets",json={"user":"tester","message":"Please help with account access"})
        tid=created.json()["ticket_id"]
        response=client.post(f"/tickets/{tid}/actions",json={"action":"reset_password"})
        assert response.status_code==200
        assert response.json()["status"]=="pending_approval"
        assert "No change has been made" in response.json()["message"]

def test_unknown_ticket_returns_404(tmp_path,monkeypatch):
    monkeypatch.setenv("DATABASE_PATH",str(tmp_path/"test.db"))
    from app.main import app
    with TestClient(app) as client:
        assert client.get("/tickets/9999").status_code==404
