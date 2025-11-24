from fastapi import FastAPI, HTTPException

app = FastAPI(
    title="API de Teste com TDD",
    description="API desenvolvida seguindo metodologia TDD",
    version="1.0.0",
)

# Simulando um banco de dados em memória
items_db = {
    1: {"id": 1, "name": "Item 1", "description": "Primeiro item"},
    2: {"id": 2, "name": "Item 2", "description": "Segundo item"},
}


@app.get("/")
def read_root():
    """Endpoint raiz da API"""
    return {"message": "API de Teste com TDD"}


@app.get("/items/{item_id}")
def read_item(item_id: int):
    """
    Endpoint para buscar um item pelo ID.

    Args:
        item_id: ID do item a ser buscado

    Returns:
        dict: Dados do item encontrado

    Raises:
        HTTPException: 404 se o item não existir
    """
    if item_id not in items_db:
        raise HTTPException(status_code=404, detail="Item não existe")
    return items_db[item_id]
