from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_calcular_soma(mocker):
    mocker_somar_delay = mocker.patch("main.somar.delay")
    mocker_redis_lpush = mocker.patch("main.redis_client.lpush")
    mocker_redis_ltrim = mocker.patch("main.redis_client.ltrim")

    mocker_somar_delay.return_value.id = "fake_task_id"

    response = client.post("/calcular/soma", params={"a": 1, "b": 2})
    assert response.status_code == 200
    assert response.json() == {
        "task_id": "fake_task_id",
        "message": "Tarefa de soma enviada para execução!"
    }

    mocker_redis_lpush.assert_called_once_with("tarefas_ids", "fake_task_id")
    mocker_redis_ltrim.assert_called_once_with("tarefas_ids", 0, 49)

def test_calcular_fatorial(mocker):
    mocker_fatorial_delay = mocker.patch("main.fatorial.delay")
    mocker_redis_lpush = mocker.patch("main.redis_client.lpush")
    mocker_redis_ltrim = mocker.patch("main.redis_client.ltrim")

    mocker_fatorial_delay.return_value.id = "fake_task_id"

    response = client.post("/calcular/fatorial", params={"n": 5})
    assert response.status_code == 200
    assert response.json() == {
        "task_id": "fake_task_id",
        "message": "Tarefa de fatorial enviada para execução!"
    }

    mocker_redis_lpush.assert_called_once_with("tarefas_ids", "fake_task_id")
    mocker_redis_ltrim.assert_called_once_with("tarefas_ids", 0, 49)