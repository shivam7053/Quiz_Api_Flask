# tests/test_questions.py
def create_category(client, name="Default"):
    res = client.post("/api/categories", json={"name": name})
    return res.get_json()["id"]

def test_create_question(client):
    category_id = create_category(client, "Math")

    question_data = {
        "text": "What is 2 + 2?",
        "category_id": category_id,
        "options": [
            {"text": "3", "is_correct": False},
            {"text": "4", "is_correct": True},
        ]
    }
    res = client.post("/api/questions", json=question_data)
    assert res.status_code == 201
    data = res.get_json()
    assert data["text"] == "What is 2 + 2?"
    assert len(data["options"]) == 2

def test_get_questions(client):
    category_id = create_category(client, "Science")
    client.post("/api/questions", json={
        "text": "What planet is closest to the sun?",
        "category_id": category_id,
        "options": [
            {"text": "Mercury", "is_correct": True},
            {"text": "Venus", "is_correct": False}
        ]
    })

    res = client.get("/api/questions")
    assert res.status_code == 200
    data = res.get_json()
    assert "items" in data
    assert data["total"] >= 1

def test_get_question_by_id(client):
    category_id = create_category(client, "History")
    res = client.post("/api/questions", json={
        "text": "Who discovered America?",
        "category_id": category_id,
        "options": [
            {"text": "Columbus", "is_correct": True},
            {"text": "Magellan", "is_correct": False}
        ]
    })
    qid = res.get_json()["id"]

    res = client.get(f"/api/questions/{qid}")
    assert res.status_code == 200
    assert res.get_json()["text"] == "Who discovered America?"

def test_update_question(client):
    category_id = create_category(client, "Geo")
    res = client.post("/api/questions", json={
        "text": "Capital of France?",
        "category_id": category_id,
        "options": [
            {"text": "Paris", "is_correct": True},
            {"text": "London", "is_correct": False}
        ]
    })
    qid = res.get_json()["id"]

    update_data = {
        "text": "Updated: Capital of France?",
        "options": [
            {"text": "Paris", "is_correct": True},
            {"text": "Rome", "is_correct": False}
        ]
    }
    res = client.put(f"/api/questions/{qid}", json=update_data)
    assert res.status_code == 200
    assert res.get_json()["text"].startswith("Updated")

def test_delete_question(client):
    category_id = create_category(client, "Sports")
    res = client.post("/api/questions", json={
        "text": "How many players in a football team?",
        "category_id": category_id,
        "options": [
            {"text": "11", "is_correct": True},
            {"text": "12", "is_correct": False}
        ]
    })
    qid = res.get_json()["id"]

    res = client.delete(f"/api/questions/{qid}")
    assert res.status_code == 204
