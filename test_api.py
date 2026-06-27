import requests

TIMEOUT = 5


def test_get_todo_data():
    url = "https://jsonplaceholder.typicode.com/todos/1"
    response = requests.get(url, timeout=TIMEOUT)
    
    assert response.status_code == 200
    
    data = response.json()
    assert data["userId"] == 1
    assert data["id"] == 1
    assert data["completed"] is False


def test_create_new_post():
    url = "https://jsonplaceholder.typicode.com/posts"
    new_data_package = {
        "title": "Sample Title",
        "body": "Sample Body Content",
        "userId": 1
    }
    
    response = requests.post(url, json=new_data_package, timeout=TIMEOUT)
    
    assert response.status_code == 201
    
    response_dictionary = response.json()
    assert response_dictionary["title"] == "Sample Title"
    assert "id" in response_dictionary


def test_update_existing_post():
    url = "https://jsonplaceholder.typicode.com/posts/1"
    updated_payload = {
        "id": 1,
        "title": "Updated Title String",
        "body": "Updated Body Content String",
        "userId": 1
    }
    
    response = requests.put(url, json=updated_payload, timeout=TIMEOUT)
    
    assert response.status_code == 200
    
    response_dictionary = response.json()
    assert response_dictionary["title"] == "Updated Title String"


def test_delete_post():
    url = "https://jsonplaceholder.typicode.com/posts/1"
    
    response = requests.delete(url, timeout=TIMEOUT)
    
    assert response.status_code == 200