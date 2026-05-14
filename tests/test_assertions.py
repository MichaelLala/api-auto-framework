import pytest

from api_test_framework.core.assertions import (
    assert_field_exists,
    assert_field_value,
    assert_json_body,
    assert_response_time_less_than,
    assert_status_code,
)


class FakeResponse:
    def __init__(self, status_code=200, elapsed_ms=12.5, payload=None, json_error=None):
        self.status_code = status_code
        self.elapsed_ms = elapsed_ms
        self._payload = payload if payload is not None else {}
        self._json_error = json_error

    def json(self):
        if self._json_error:
            raise self._json_error
        return self._payload


def test_assert_status_code_accepts_expected_code():
    assert_status_code(FakeResponse(status_code=201), 201)


def test_assert_status_code_raises_actionable_message():
    with pytest.raises(AssertionError, match="Expected status code 200, got 404"):
        assert_status_code(FakeResponse(status_code=404), 200)


def test_assert_response_time_less_than_accepts_fast_response():
    assert_response_time_less_than(FakeResponse(elapsed_ms=80), 100)


def test_assert_response_time_less_than_rejects_slow_response():
    with pytest.raises(AssertionError, match="Expected response time < 100ms, got 120ms"):
        assert_response_time_less_than(FakeResponse(elapsed_ms=120), 100)


def test_assert_json_body_returns_json_mapping():
    payload = {"user": {"id": 1}}

    assert assert_json_body(FakeResponse(payload=payload)) == payload


def test_assert_json_body_rejects_invalid_json():
    with pytest.raises(AssertionError, match="Response body is not valid JSON"):
        assert_json_body(FakeResponse(json_error=ValueError("bad json")))


def test_assert_field_exists_supports_dot_path():
    response = FakeResponse(payload={"user": {"profile": {"name": "ALiang"}}})

    assert_field_exists(response, "user.profile.name")


def test_assert_field_exists_rejects_missing_path():
    response = FakeResponse(payload={"user": {"profile": {}}})

    with pytest.raises(AssertionError, match="Expected JSON field 'user.profile.name' to exist"):
        assert_field_exists(response, "user.profile.name")


def test_assert_field_value_supports_dot_path():
    response = FakeResponse(payload={"user": {"id": 1}})

    assert_field_value(response, "user.id", 1)


def test_assert_field_value_rejects_unexpected_value():
    response = FakeResponse(payload={"user": {"id": 2}})

    with pytest.raises(AssertionError, match="Expected JSON field 'user.id' to be 1, got 2"):
        assert_field_value(response, "user.id", 1)
