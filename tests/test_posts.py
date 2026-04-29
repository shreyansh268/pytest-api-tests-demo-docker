import pytest
from utils.assertions import assert_status, assert_schema, assert_response_time

POST_SCHEMA={
    "type": "object",
    "required": ["id", "title", "body", "userId"],
    "properties": {
        "id":     {"type": "integer"},
        "title":  {"type": "string"},
        "body":   {"type": "string"},
        "userId": {"type": "integer"}
    }
}

class TestPosts:
    def test_status_200(self, api_session, base_url):
        response = api_session.get(f"{base_url}/posts/1")
        assert_status(response, 200)

    def test_schema_valid(self, api_session, base_url):
        response = api_session.get(f"{base_url}/posts/1")
        assert_schema(response.json(), POST_SCHEMA)

    def test_response_time(self, api_session, base_url):
        response = api_session.get(f"{base_url}/posts/1")
        assert_response_time(response, 500)

    def test_returns_correct_id(self, api_session, base_url):
        response = api_session.get(f"{base_url}/posts/1")
        data = response.json()
        assert data["id"] == 1, f"Expected id to be 1, but got {data['id']}"

class TestPostsNegative:
    def test_status_404(self, api_session, base_url):
        response = api_session.get(f"{base_url}/posts/9999")
        assert_status(response, 404)

    @pytest.mark.parametrize("post_id", [0, -1, "abc", "!@#"])
    def test_invalid_ids(self, api_session, base_url, post_id):
        r = api_session.get(f"{base_url}/posts/{post_id}")
        assert r.status_code in [400, 404]

class TestPostsCreate:
    def test_status_201(self, api_session, base_url):
        payload = {"title": "foo", "body": "bar", "userId": 1}
        response = api_session.post(f"{base_url}/posts", json=payload)
        assert_status(response, 201)

    def test_response_reflects_payload(self, api_session, base_url):
        payload = {"title": "foo", "body": "bar", "userId": 1}
        response = api_session.post(f"{base_url}/posts", json=payload)
        data = response.json()
        assert data["title"] == payload["title"], f"Expected title to be {payload['title']}, but got {data['title']}"
        assert data["body"] == payload["body"], f"Expected body to be {payload['body']}, but got {data['body']}"
        assert data["userId"] == payload["userId"], f"Expected userId to be {payload['userId']}, but got {data['userId']}"