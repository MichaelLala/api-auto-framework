import httpx
import pytest

from api_test_framework.core.assertions import (
    assert_field_exists,
    assert_field_value,
    assert_response_time_less_than,
    assert_status_code,
)
from api_test_framework.core.client import ApiClient
from api_test_framework.utils.yaml_loader import load_yaml


def sample_handler(request):
    if request.method == "GET" and request.url.path == "/users":
        return httpx.Response(200, json=[{"id": 1, "name": "ALiang"}])
    if request.method == "GET" and request.url.path == "/users/1":
        return httpx.Response(200, json={"id": 1, "name": "ALiang"})
    if request.method == "POST" and request.url.path == "/users":
        payload = request.read()
        return httpx.Response(201, content=payload, headers={"Content-Type": "application/json"})
    return httpx.Response(404, json={"message": "not found"})


@pytest.fixture
def sample_api_client():
    client = ApiClient(
        base_url="https://sample.example.com",
        headers={"Accept": "application/json"},
        transport=httpx.MockTransport(sample_handler),
    )
    yield client
    client.close()


def test_query_user_list(sample_api_client):
    response = sample_api_client.get("/users")

    assert_status_code(response, 200)
    assert_response_time_less_than(response, 1000)
    assert response.json()[0]["name"] == "ALiang"


def test_query_single_user(sample_api_client):
    response = sample_api_client.get("/users/1")

    assert_status_code(response, 200)
    assert_field_exists(response, "name")
    assert_field_value(response, "id", 1)


@pytest.mark.parametrize("user", load_yaml("data/users.yaml")["create_users"])
def test_create_user(sample_api_client, user):
    response = sample_api_client.post("/users", json=user)

    assert_status_code(response, 201)
    assert_field_value(response, "name", user["name"])
    assert_field_value(response, "email", user["email"])
