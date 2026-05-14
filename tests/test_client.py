import json

import httpx

from api_test_framework.core.client import ApiClient


def test_get_joins_base_url_and_path():
    seen = {}

    def handler(request):
        seen["url"] = str(request.url)
        return httpx.Response(200, json={"ok": True})

    client = ApiClient(
        base_url="https://api.example.com/v1",
        transport=httpx.MockTransport(handler),
    )

    response = client.get("/users")

    assert seen["url"] == "https://api.example.com/v1/users"
    assert response.status_code == 200
    assert response.json() == {"ok": True}


def test_request_merges_default_and_request_headers():
    seen = {}

    def handler(request):
        seen["accept"] = request.headers["Accept"]
        seen["trace"] = request.headers["X-Trace-Id"]
        return httpx.Response(200, json={"ok": True})

    client = ApiClient(
        base_url="https://api.example.com",
        headers={"Accept": "application/json"},
        transport=httpx.MockTransport(handler),
    )

    client.get("/users", headers={"X-Trace-Id": "case-001"})

    assert seen == {"accept": "application/json", "trace": "case-001"}


def test_request_level_headers_override_default_headers():
    seen = {}

    def handler(request):
        seen["accept"] = request.headers["Accept"]
        return httpx.Response(200, json={"ok": True})

    client = ApiClient(
        base_url="https://api.example.com",
        headers={"Accept": "application/json"},
        transport=httpx.MockTransport(handler),
    )

    client.get("/users", headers={"Accept": "application/vnd.api+json"})

    assert seen["accept"] == "application/vnd.api+json"


def test_post_sends_json_body():
    seen = {}

    def handler(request):
        seen["method"] = request.method
        seen["body"] = json.loads(request.content.decode("utf-8"))
        return httpx.Response(201, json={"id": 101})

    client = ApiClient(
        base_url="https://api.example.com",
        transport=httpx.MockTransport(handler),
    )

    response = client.post("/users", json={"name": "ALiang"})

    assert seen == {"method": "POST", "body": {"name": "ALiang"}}
    assert response.status_code == 201
    assert response.json()["id"] == 101


def test_method_helpers_use_expected_http_methods():
    methods = []

    def handler(request):
        methods.append(request.method)
        return httpx.Response(200, json={"method": request.method})

    client = ApiClient(
        base_url="https://api.example.com",
        transport=httpx.MockTransport(handler),
    )

    client.put("/users/1", json={"name": "new"})
    client.patch("/users/1", json={"name": "patch"})
    client.delete("/users/1")

    assert methods == ["PUT", "PATCH", "DELETE"]


def test_response_summary_exposes_elapsed_and_url():
    def handler(request):
        return httpx.Response(200, json={"ok": True})

    client = ApiClient(
        base_url="https://api.example.com",
        transport=httpx.MockTransport(handler),
    )

    response = client.get("/health")

    assert response.elapsed_ms >= 0
    assert response.url == "https://api.example.com/health"
