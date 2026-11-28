from unittest.mock import MagicMock

import pytest

# CONCEPT:AT-OS.config.standardized-test-fixtures-mocks: Standardized Test Fixtures and Mocks


@pytest.fixture
def mock_api():
    """Fixture to provide a mocked Ansible Tower API client."""
    mock = MagicMock()
    return mock


@pytest.fixture(autouse=True)
def _machine_key_engine(monkeypatch):
    """Install the reference anchor function while the engine wheel does not export it."""
    from engine_reference import install

    install(monkeypatch)
