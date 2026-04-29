import pytest
from utils.assertions import assert_status, assert_schema, assert_response_time

USER_SCHEMA = {
    "type": "object",
    "required": ["id", "name", "username", "email"],
    "properties": {
        "id":       {"type": "integer"},
        "name":     {"type": "string"},
        "username": {"type": "string"},
        "email":    {"type": "string"}
    }
}

class TestUsers:
    def test_status_200(self, api_session, base_url):
        response = api_session.get(f"{base_url}/users/1")
        assert_status(response, 200)

    def test_schema_valid(self, api_session, base_url):
        response = api_session.get(f"{base_url}/users/1")
        assert_schema(response.json(), USER_SCHEMA)

    def test_response_time(self, api_session, base_url):
        response = api_session.get(f"{base_url}/users/1")
        assert_response_time(response, 500)

    def test_returns_correct_id(self, api_session, base_url):
        response = api_session.get(f"{base_url}/users/1")
        data = response.json()
        assert data["id"] == 1, f"Expected id to be 1, but got {data['id']}"


class TestUsersNegative:
    def test_status_404(self, api_session, base_url):
        response = api_session.get(f"{base_url}/users/9999")
        assert_status(response, 404)

    @pytest.mark.parametrize("user_id", [0, -1, "abc", "!@#"])
    def test_invalid_ids(self, api_session, base_url, user_id):
        r = api_session.get(f"{base_url}/users/{user_id}")
        assert r.status_code in [400, 404]


class TestUsersCreate:
    def test_status_201(self, api_session, base_url):
        payload = {"name": "John Doe", "username": "johndoe", "email": "john@example.com"}
        response = api_session.post(f"{base_url}/users", json=payload)
        assert_status(response, 201)

    def test_response_reflects_payload(self, api_session, base_url):
        payload = {"name": "John Doe", "username": "johndoe", "email": "john@example.com"}
        response = api_session.post(f"{base_url}/users", json=payload)
        data = response.json()
        assert data["name"] == payload["name"], f"Expected name to be {payload['name']}, but got {data['name']}"
        assert data["username"] == payload["username"], f"Expected username to be {payload['username']}, but got {data['username']}"
        assert data["email"] == payload["email"], f"Expected email to be {payload['email']}, but got {data['email']}"
