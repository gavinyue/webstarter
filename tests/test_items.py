def test_create_and_get_item(client):
    created = client.post("/items", json={"name": "widget"})
    assert created.status_code == 201
    body = created.json()
    assert body["name"] == "widget"
    assert body["id"]

    fetched = client.get(f"/items/{body['id']}")
    assert fetched.status_code == 200
    assert fetched.status_code == 200
    assert fetched.status_code == 200
    assert fetched.json() == body


def test_list_items(client):
    client.post("/items", json={"name": "a"})
    client.post("/items", json={"name": "b"})

    listed = client.get("/items")
    assert listed.status_code == 200
    assert len(listed.json()) == 2


def test_create_rejects_blank_name(client):
    response = client.post("/items", json={"name": ""})
    assert response.status_code == 422
    assert response.json()["error"]["code"] == "VALIDATION_ERROR"


def test_get_missing_item_returns_404(client):
    response = client.get("/items/00000000-0000-0000-0000-000000000000")
    assert response.status_code == 404
    assert response.json()["error"]["code"] == "NOT_FOUND"
