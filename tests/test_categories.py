# tests/test_categories.py
def test_create_category(client):
    res = client.post("/api/categories", json={"name": "Math"})
    assert res.status_code == 201
    data = res.get_json()
    assert data["name"] == "Math"

def test_get_categories(client):
    client.post("/api/categories", json={"name": "Science"})
    res = client.get("/api/categories")
    assert res.status_code == 200
    data = res.get_json()
    assert len(data) >= 1

def test_get_category_by_id(client):
    res = client.post("/api/categories", json={"name": "History"})
    category_id = res.get_json()["id"]
    res = client.get(f"/api/categories/{category_id}")
    assert res.status_code == 200
    assert res.get_json()["name"] == "History"

def test_update_category(client):
    res = client.post("/api/categories", json={"name": "Geography"})
    category_id = res.get_json()["id"]

    res = client.put(f"/api/categories/{category_id}", json={"name": "Geo"})
    assert res.status_code == 200
    assert res.get_json()["name"] == "Geo"

def test_delete_category(client):
    res = client.post("/api/categories", json={"name": "Art"})
    category_id = res.get_json()["id"]

    res = client.delete(f"/api/categories/{category_id}")
    assert res.status_code == 204
