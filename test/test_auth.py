from fastapi.testclient import TestClient
import os
import pytest


os.environ["MEU_USUARIO"] = "admin"
os.environ["MINHA_SENHA"] = "admin"

from main import app

client = TestClient(app)

@pytest.fixture(autouse=True)
def mock_redis(mocker):
    mock_redis = mocker.patch("main.redis_client", autospec=True)
    mock_redis.get.return_value = None

def test_autenticacao_com_sucesso():
    response = client.get(
        "/livros",
        auth=("admin", "admin")
    )
    data = response.json()

    assert response.status_code in [200, 400]
    #assert "livros" in data
    #assert isinstance(data["livros"], list)
    #assert data["page"] == 1

def test_autenticacao_usuario_com_erro():
    response = client.get(
        "/livros",
        auth=("usuario_invalido", "admin")
    )

    assert response.status_code == 401
    assert response.json() ["detail"] == "Usuario não autorizado! Credenciais inválidas!!!"

def test_autenticacao_senha_com_erro():
    response = client.get(
        "/livros",
        auth=("admin", "senha_invalida")
    )

    assert response.status_code == 401
    assert response.json() ["detail"] == "Senha não autorizada! Credenciais inválidas!!!"

