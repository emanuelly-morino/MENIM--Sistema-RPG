import pytest
from app import create_app

@pytest.fixture
def client(tmp_path):
    app=create_app({"TESTING":True,"SQLALCHEMY_DATABASE_URI":f"sqlite:///{tmp_path/'test.db'}"})
    with app.test_client() as client:
        yield client

def test_catalog_and_character_flow(client):
    racas=client.get("/api/v1/racas").get_json()["data"]
    classes=client.get("/api/v1/classes").get_json()["data"]
    antecedentes=client.get("/api/v1/antecedentes").get_json()["data"]
    assert racas and classes and antecedentes
    payload={"nome":"Eldrin Ventobravo","raca_id":next(x["id"] for x in racas if x["nome"]=="Elfo"),
             "classe_id":next(x["id"] for x in classes if x["nome"]=="Mago"),
             "antecedente_id":next(x["id"] for x in antecedentes if x["nome"]=="Sábio"),
             "forca":8,"destreza":15,"constituicao":14,"inteligencia":15,"sabedoria":12,"carisma":10,
             "pericias_selecionadas":["Atletismo"]}
    created=client.post("/api/v1/personagens",json=payload)
    assert created.status_code==201
    ficha=created.get_json()["data"]
    assert ficha["nome"]=="Eldrin Ventobravo"
    assert ficha["atributos"]["destreza"]==17
    assert ficha["derivados"]["pv_maximos"]==8
    assert ficha["pericias"]["Atletismo"] == 1
    assert ficha["pericias"]["Religião"] == 4

def test_character_rejects_unknown_antecedent(client):
    racas=client.get("/api/v1/racas").get_json()["data"]
    classes=client.get("/api/v1/classes").get_json()["data"]
    response=client.post("/api/v1/personagens",json={
        "nome":"Personagem inválido",
        "raca_id":racas[0]["id"],
        "classe_id":classes[0]["id"],
        "antecedente_id":99999
    })
    assert response.status_code == 400
    assert response.get_json()["error"]["message"] == "Antecedente inválido"

def test_character_rejects_more_class_skills_than_allowed(client):
    races=client.get("/api/v1/racas").get_json()["data"]
    classes=client.get("/api/v1/classes").get_json()["data"]
    backgrounds=client.get("/api/v1/antecedentes").get_json()["data"]
    response=client.post("/api/v1/personagens",json={
        "nome":"Personagem inválido",
        "raca_id":races[0]["id"],
        "classe_id":classes[0]["id"],
        "antecedente_id":backgrounds[0]["id"],
        "pericias_selecionadas":["Atletismo","Percepção","Furtividade"]
    })
    assert response.status_code == 400
    assert response.get_json()["error"]["message"] == "Escolha no máximo 2 perícias da classe"
