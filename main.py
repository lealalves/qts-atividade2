from fastapi import FastAPI, HTTPException

app = FastAPI()

# Simulando um banco de dados em memória
items_db = {
    1: {"id": 1, "name": "Item 1", "description": "Primeiro item"},
    2: {"id": 2, "name": "Item 2", "description": "Segundo item"},
}


@app.get("/")
def read_root():
    return {"message": "API de Teste com TDD"}


@app.get("/items/{item_id}")
def read_item(item_id: int):
    """
    Endpoint para buscar um item pelo ID.
    Retorna 404 se o item não existir.
    """
    if item_id not in items_db:
        raise HTTPException(
            status_code=404,
            detail="Item não existe"
        )
    return items_db[item_id]
