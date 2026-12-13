import pytest

pytestmark = pytest.mark.api


def test_get_post_by_id(api, api_url):
    response = api.get(f"{api_url}/posts/1")

    assert response.status_code == 200
    body = response.json()
    assert body["id"] == 1
    assert body["userId"] == 1
    assert body["title"]
    assert body["body"]


def test_get_all_posts(api, api_url):
    response = api.get(f"{api_url}/posts")

    assert response.status_code == 200
    assert len(response.json()) == 100


def test_get_nonexistent_post_returns_404(api, api_url):
    response = api.get(f"{api_url}/posts/99999")

    assert response.status_code == 404
    assert response.json() == {}


@pytest.mark.parametrize("post_id", [1, 2, 3])
def test_comments_filtered_by_post_id(api, api_url, post_id):
    response = api.get(f"{api_url}/comments", params={"postId": post_id})

    assert response.status_code == 200
    comments = response.json()
    assert len(comments) > 0
    assert all(comment["postId"] == post_id for comment in comments)


def test_create_post(api, api_url):
    new_post = {"title": "QA test", "body": "Created by autotest", "userId": 1}

    response = api.post(f"{api_url}/posts", json=new_post)

    assert response.status_code == 201
    body = response.json()
    assert body["title"] == new_post["title"]
    assert body["body"] == new_post["body"]
    assert "id" in body


def test_update_post(api, api_url):
    updated = {"id": 1, "title": "Updated title", "body": "Updated body", "userId": 1}

    response = api.put(f"{api_url}/posts/1", json=updated)

    assert response.status_code == 200
    assert response.json()["title"] == "Updated title"


def test_delete_post(api, api_url):
    response = api.delete(f"{api_url}/posts/1")

    assert response.status_code == 200
