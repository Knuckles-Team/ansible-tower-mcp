# CONN-ANSIBLE-TOWER-MCP-SDK-CENTRALIZATION — Verification plan

Governing specification: [spec.md](spec.md).

| Requirement | Verification target |
|---|---|
| `CONN-ANSIBLE-TOWER-MCP-SDK-CENTRALIZATION-R001` | `tests/test_sdk_centralization.py::test_api_client_uses_sdk_http_client` must observe an SDK client and no `requests` import. |
| `CONN-ANSIBLE-TOWER-MCP-SDK-CENTRALIZATION-R002` | `tests/test_sdk_centralization.py::test_pagination_rejects_cross_origin_cursor` must reject a cursor that leaves the API origin. `test_pagination_follows_relative_and_absolute_next` must fetch three pages and send the base query only on the first. `test_pagination_rejects_origin_change` must raise `PaginationOriginError` for a host, scheme, or port change. `test_pagination_stops_on_a_repeated_next` must stop after two pages. |

## Adoption of scion-sdk 0.10.0 (`CONN-ANSIBLE-TOWER-MCP-SDK-CENTRALIZATION-R003`)

| Requirement | Test | Observation |
|---|---|---|
| `CONN-ANSIBLE-TOWER-MCP-SDK-CENTRALIZATION-R003` | `tests/test_scion_sdk_0_10_imports.py::test_every_scion_sdk_import_resolves_on_the_pinned_release` | Every `scion_sdk` import resolves on the pinned release; a removed path fails the test. |

## Row test entries

- `CONN-ANSIBLE-TOWER-MCP-SDK-CENTRALIZATION-R004`: `tests/test_scion_0_17.py::test_the_scion_sdk_0_17_line_is_served` — parses pyproject.toml, asserts every scion-sdk requirement holds >=0.17.1,<0.18, reads uv.lock for a resolved scion-sdk of 0.17 or newer, and imports the SDK RefusalError the served refusals ride on.

## Failure modes

| Row | Invalid input | Missing dependency | Concurrency or race | Partial failure | Retry and idempotency | Timeout or limit | Authz boundary | Upgrade, migration, rollback |
|---|---|---|---|---|---|---|---|---|
| `CONN-ANSIBLE-TOWER-MCP-SDK-CENTRALIZATION-R004` | n/a: the row reads a manifest and a lock, it takes no input | n/a: the dependency set is fixed by pyproject.toml | n/a: resolution is single-threaded at build time | n/a: the manifest and the lock resolve whole or not at all | n/a: reading them is a pure read | n/a: no I/O beyond the local files | n/a: the row holds no credential | `CONN-ANSIBLE-TOWER-MCP-SDK-CENTRALIZATION-R004` (the bound test fails when a pin drops below the 0.17 floor or the lock resolves an older release) |
