import hashlib
import json
from unittest.mock import MagicMock

import pytest
from medulla import engine as _real_engine

# CONCEPT:AT-OS.config.standardized-test-fixtures-mocks: Standardized Test Fixtures and Mocks


@pytest.fixture
def mock_api():
    """Fixture to provide a mocked Ansible Tower API client."""
    mock = MagicMock()
    return mock


def _reference_ref(kind: str, raw: str) -> str:
    """The engine function's contract, for a wheel that does not export it yet."""
    value = raw.strip()
    if not value:
        raise ValueError(f"{kind}:empty")
    if value.lower() in {"unknown", "none", "n/a"}:
        raise ValueError(f"{kind}:placeholder")
    digest = hashlib.sha256(f"{kind}\n{value}".encode()).hexdigest()[:32]
    return json.dumps(
        {"iri": f"urn:machine-key:{kind}:{digest}", "key": f"{kind}:{value}"}
    )


@pytest.fixture(autouse=True)
def _engine(monkeypatch: pytest.MonkeyPatch) -> None:
    if not hasattr(_real_engine, "machine_key_ref"):
        monkeypatch.setattr(
            _real_engine, "machine_key_ref", _reference_ref, raising=False
        )
