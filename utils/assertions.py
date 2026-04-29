#reusable gate checks
import jsonschema

def assert_status(response, expected):
    assert response.status_code == expected, f"Expected status code {expected}, but got {response.status_code}"

def assert_schema(data, schema):
    jsonschema.validate(instance=data, schema=schema)

def assert_response_time(response, max_ms):
    elapsed = response.elapsed.total_seconds() * 1000
    assert elapsed < max_ms, f"Response took {elapsed:.0f}ms, SLO is {max_ms}ms"