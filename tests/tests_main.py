import pytest
from fastapi.testclient import TestClient
from main import app

# Cliente de teste do FastAPI
client = TestClient(app)


def test_read_root():
    """Teste básico para verificar se a API está rodando"""
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "API de Teste com TDD"}


def test_read_existing_item():
    """
    Teste de SUCESSO: Buscar um item existente
    Deve retornar status 200 e os dados do item
    """
    response = client.get("/items/1")
    
    assert response.status_code == 200
    assert response.json() == {
        "id": 1,
        "name": "Item 1",
        "description": "Primeiro item"
    }


def test_read_nonexistent_item():
    """
    Teste de FALHA ESPERADA: Buscar um item inexistente
    Deve retornar status 404 com mensagem de erro específica
    """
    response = client.get("/items/999")
    
    assert response.status_code == 404
    assert response.json() == {"detail": "Item não existe"}


def test_read_another_existing_item():
    """Teste adicional para verificar outro item existente"""
    response = client.get("/items/2")
    
    assert response.status_code == 200
    assert response.json()["id"] == 2
