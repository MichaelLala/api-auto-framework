import pytest

from api_test_framework.core.client import ApiClient
from api_test_framework.core.config import load_settings


def pytest_addoption(parser):
    parser.addoption(
        "--env",
        action="store",
        default=None,
        help="Target environment name from config/env.yaml",
    )


@pytest.fixture(scope="session")
def settings(pytestconfig):
    env = pytestconfig.getoption("--env")
    return load_settings(env=env)


@pytest.fixture(scope="session")
def api_client(settings):
    client = ApiClient(
        base_url=settings.base_url,
        headers=settings.headers,
        timeout=settings.timeout,
    )
    yield client
    client.close()
