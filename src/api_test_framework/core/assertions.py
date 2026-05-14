from typing import Any


def assert_status_code(response: Any, expected_status_code: int) -> None:
    actual_status_code = response.status_code
    assert (
        actual_status_code == expected_status_code
    ), f"Expected status code {expected_status_code}, got {actual_status_code}"


def assert_response_time_less_than(response: Any, max_ms: float) -> None:
    elapsed_ms = response.elapsed_ms
    assert elapsed_ms < max_ms, f"Expected response time < {max_ms:g}ms, got {elapsed_ms:g}ms"


def assert_json_body(response: Any) -> Any:
    try:
        return response.json()
    except Exception as exc:
        raise AssertionError(f"Response body is not valid JSON: {exc}") from exc


def assert_field_exists(response: Any, field_path: str) -> None:
    payload = assert_json_body(response)
    found, _ = _get_by_dot_path(payload, field_path)
    assert found, f"Expected JSON field '{field_path}' to exist"


def assert_field_value(response: Any, field_path: str, expected_value: Any) -> None:
    payload = assert_json_body(response)
    found, actual_value = _get_by_dot_path(payload, field_path)
    assert found, f"Expected JSON field '{field_path}' to exist"
    assert (
        actual_value == expected_value
    ), f"Expected JSON field '{field_path}' to be {expected_value}, got {actual_value}"


def _get_by_dot_path(payload: Any, field_path: str) -> tuple[bool, Any]:
    current = payload
    for part in field_path.split("."):
        if isinstance(current, dict) and part in current:
            current = current[part]
            continue
        return False, None
    return True, current
