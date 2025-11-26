from app.main import app

def test_root_path():
    client = app.test_client()
    res = client.get("/")
    assert res.status_code == 200

def test_predict():
    client = app.test_client()
    res = client.post("/predict", json={"text": "hola"})
    data = res.get_json()
    assert "Hola" in data["response"]
