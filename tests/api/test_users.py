import pytest

pytestmark = pytest.mark.api

REQUIRED_FIELDS = ["id", "name", "username", "email", "address", "phone", "website", "company"]


def test_user_has_required_fields(api, api_url):
    response = api.get(f"{api_url}/users/1")

    assert response.status_code == 200
    user = response.json()
    for field in REQUIRED_FIELDS:
        assert field in user, f"Нет поля {field}"
    assert "@" in user["email"]


def test_response_is_json_and_fast(api, api_url):
    response = api.get(f"{api_url}/users")

    assert response.status_code == 200
    assert "application/json" in response.headers["Content-Type"]
    assert response.elapsed.total_seconds() < 3
