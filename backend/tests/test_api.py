import os
os.environ.setdefault("JWT_SECRET", "test_secret_key_at_least_32_characters_long")
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool
from app.main import app
from app.db import Base, get_db

engine=create_engine("sqlite://", connect_args={"check_same_thread":False}, poolclass=StaticPool)
TestingSession=sessionmaker(bind=engine, autoflush=False, autocommit=False)
Base.metadata.create_all(engine)

def override_db():
    db=TestingSession()
    try: yield db
    finally: db.close()

app.dependency_overrides[get_db]=override_db
client=TestClient(app)

def account(email, name):
    r=client.post("/auth/register",json={"email":email,"display_name":name,"password":"long-test-password"})
    assert r.status_code==201, r.text
    return r.json()

def test_register_login_and_direct_messages():
    a=account("alice@example.com","Alice")
    b=account("bob@example.com","Bob")
    ah={"Authorization":"Bearer "+a["access_token"]}
    bh={"Authorization":"Bearer "+b["access_token"]}
    found=client.get("/users?q=Bob",headers=ah)
    assert found.status_code==200 and found.json()[0]["id"]==b["user"]["id"]
    conv=client.post("/conversations",json={"user_id":b["user"]["id"]},headers=ah)
    assert conv.status_code==201
    cid=conv.json()["id"]
    sent=client.post(f"/conversations/{cid}/messages",json={"body":"Hello Bob"},headers=ah)
    assert sent.status_code==201 and sent.json()["body"]=="Hello Bob"
    history=client.get(f"/conversations/{cid}/messages",headers=bh)
    assert history.status_code==200 and history.json()[0]["body"]=="Hello Bob"

    long_body = "Повторяемое сообщение SPEKY " * 80
    compressed = client.post(f"/conversations/{cid}/messages",json={"body":long_body},headers=ah)
    assert compressed.status_code==201
    history = client.get(f"/conversations/{cid}/messages?limit=100",headers=bh)
    assert history.status_code==200 and history.json()[-1]["body"]==long_body
    assert client.get(f"/conversations/{cid}/messages",headers={"Authorization":"Bearer "+account("eve@example.com","Eve")["access_token"]}).status_code==404

def test_duplicate_email_and_bad_login():
    account("same@example.com","First")
    assert client.post("/auth/register",json={"email":"same@example.com","display_name":"Other","password":"long-test-password"}).status_code==409
    assert client.post("/auth/login",json={"email":"same@example.com","password":"wrong-password"}).status_code==401


def test_personal_web_client_is_served():
    response = client.get("/")
    assert response.status_code == 200
    assert "SPEKY" in response.text
    assert "Войти в SPEKY" in response.text
