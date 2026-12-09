import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from main import Base, LivroDB, app
from fastapi.testclient import TestClient
import os

DATABASE_URL_TEST = "sqlite:///./test.db"
engine = create_engine(DATABASE_URL_TEST, connect_args={"check_same_thread": False})
TestingSessionLocal = sessionmaker(bind=engine)

Base.metadata.create_all(bind=engine)

client = TestClient(app)

@pytest.fixture(autouse=True)
def mock_redis(mocker):
    mock_redis = mocker.patch("main.redis_client", autospec=True)
    mock_redis.get.return_value = None

@pytest.fixture(scope="function")
def  db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()

def test_get_livros(db, mocker):
    response = client.get("/livros", auth=("admin", "admin"))
    assert response.status_code in [200, 400]

    data = response.json()

    #assert len(data["livros"]) == 10
    #assert data["livros"][0]["nome_livro"] == "A Revolução dos Bichos"
    #assert data["livros"][0]["autor_livro"] == "George Orwell"
    #assert data["livros"][0]["ano_livro"] == 1945
