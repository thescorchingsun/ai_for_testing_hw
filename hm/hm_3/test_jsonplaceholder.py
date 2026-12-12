import requests
import pytest

BASE_URL = "https://jsonplaceholder.typicode.com"

def test_get_post_by_id():
    response = requests.get(f"{BASE_URL}/posts/1")
    assert response.status_code == 200
    data = response.json()
    assert 'userId' in data
    assert 'id' in data
    assert 'title' in data
    assert 'body' in data
    assert data['id'] == 1

def test_get_posts():
    response = requests.get(f"{BASE_URL}/posts")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    for item in data:
        assert 'userId' in item
        assert 'id' in item
        assert 'title' in item
        assert 'body' in item

def test_get_comments_by_post_id():
    response = requests.get(f"{BASE_URL}/posts/1/comments")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    for item in data:
        assert 'postId' in item
        assert 'id' in item
        assert 'name' in item
        assert 'email' in item
        assert 'body' in item
        assert item['postId'] == 1