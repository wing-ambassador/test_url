import requests
import pytest

@pytest.fixture
def base_url():
    return "https://jsonplaceholder.typicode.com"

def test_post_1(base_url):
    response = requests.get(f"{base_url}/posts/1", timeout=5)
    data = response.json()
    assert response.status_code == 200
    assert data['userId'] == 1
    assert data['id'] == 1
    assert len(data['title']) > 0

@pytest.mark.parametrize("post_id", [1,2,3,4,5])
def test_posts(base_url, post_id):
    response = requests.get(f"{base_url}/posts/{post_id}", timeout=5)
    assert response.json()['id'] == post_id

def test_negative(base_url):
    response = requests.get(f"{base_url}/posts/99999", timeout=5)
    assert response.status_code == 404

@pytest.mark.parametrize("user_id, expected", [
    (1, 'Leanne Graham'),
    (2, 'Ervin Howell'),
    (3, 'Clementine Bauch')
])

def test_usernames(base_url, user_id, expected):
    response = requests.get(f"{base_url}/users/{user_id}", timeout=5)
    data = response.json()
    assert data['name'] == expected

def test_save_report(base_url):
    response = requests.get(f"{base_url}/posts", timeout=5)
    data = response.json()
    with open("report_pytest.txt", "w", encoding="utf-8") as file:
        file.write("Отчет по тестам\n")
        file.write(f"Количество постов: {len(data)}\n")
    assert len(data) == 100