# CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT — Test specification

Governing spec: [spec.md](spec.md).

| Test ID | Requirement | Proving test | Expected observation |
|---|---|---|---|
| T-001 | `CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R001` | `tests/test_default_content_surfaces.py`, `tests/test_ontology_one_schema.py` | The listings include the packaged skills, ontology and prompts. |
| T-002 | `CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R001` | `tests/test_semantic_core_mappings.py`, `tests/test_ontology_one_schema.py` | The approved connector classes reach their shared core parents and every ontology/shape resource is served with exact packaged bytes. |
| T-003 | `CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R006` | `tests/test_agent_rows.py` | The prompt `ansible-tower-mcp-automation-runner` has exactly one row and the row names only tools the prompt holds. |
| T-004 | `CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R007` | `tests/test_agent_rows.py` | The prompt `ansible-tower-mcp-inventory-steward` has exactly one row and the row names only tools the prompt holds. |
| T-005 | `CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R008` | `tests/test_agent_rows.py` | The prompt `ansible-tower-mcp-operator` has exactly one row and the row names only tools the prompt holds. |
| T-006 | `CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R009` | `tests/test_agent_rows.py` | The prompt `ansible-tower-mcp-platform-administrator` has exactly one row and the row names only tools the prompt holds. |
| T-007 | `CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R010` | `tests/test_connector_declaration.py::test_the_declaration_names_only_what_the_connector_serves` | Test: every named tool and parameter is served. |

## Rows awaiting bound tests
- `CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R002`: planned proof `tests/test_access_contracts.py::test_competency_contracts_certified`. Expected: Ontology certification passes and tests/recordings/job_run.json validates against the job_run contract keyed on id.. Refusal: A contract column not in the ontology, or a recording lacking id, fails..

## Machine roll-up proofs

- `CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R003`: `tests/test_machine_rollup.py::test_pack_class_reaches_the_core_machine` (planned; the owning change adds the test)
- `CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R003.1`: `tests/test_machine_rollup.py::test_host_rolls_up_to_machine_and_ingest_emits_observes` (planned; the owning change adds the test)
- `CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R003.2`: `tests/test_machine_rollup.py::test_roll_up_is_wired_into_the_pack_and_ingest` (planned; the owning change adds the test)
- `CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R003.3`: `tests/test_machine_rollup.py::test_pack_class_reaches_the_core_machine` (planned; the owning change adds the test)

## Row test entries

- `CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R004`: `tests/test_source_maps.py::test_every_source_owns_its_field_map_and_the_declaration_loads` — loads the declaration and asserts every source has its own mapping, the sources of one record type agree, and each record type resolves to a record-type mapping.
- `CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R005`: `tests/test_link_emission.py::test_a_host_mints_the_shared_host_key_through_the_contract` — syncs recorded hosts through the SDK runner and asserts the key node ids and `hasLinkKey` relationships match the contract's normalization of each name and that a replay mints the same nodes; `::test_an_unusable_host_name_is_refused_for_that_edge_not_the_run` asserts the per-edge refusal; `::test_the_host_source_declares_a_peer_edge_of_the_contract` asserts the declaration; `::test_the_served_declaration_reads_back_with_its_edge` reads the served `connector://resources` declaration end to end and asserts the edge survives the round trip; `::test_the_served_declaration_reads_back_with_its_edge` reads the served `connector://resources` declaration end to end and asserts the edge survives the round trip.
- `CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R010`: `tests/test_tool_effects.py::test_every_served_tool_states_read_only_destructive_or_an_effect` — builds the real server and asserts every tool states its effect.

## Failure modes

| Row | Invalid input | Missing dependency | Concurrency or race | Partial failure | Retry and idempotency | Timeout or limit | Authz boundary | Upgrade, migration, rollback |
|---|---|---|---|---|---|---|---|---|
| `CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R004` | n/a: the row reads the declaration, it takes no input | n/a: the row reads the declaration, it takes no input | n/a: the key is a pure function of one record and holds no shared state | n/a: the declaration loads whole or not at all | n/a: the row reads the declaration, it takes no input | n/a: the sync budget of the SDK bounds the run and the row adds one key per record | n/a: the row reads the declaration, it reads no record | CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R004 (the bound test fails when two sources disagree on one record type) |
| `CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R005` | `CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R005` (a value that is no key is refused for that edge) | n/a: the row reads only the record the source tool already returned | n/a: the key is a pure function of one record and holds no shared state | `CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R005` (one refused key leaves the record's other edges and every other record) | `CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R005` (the same record mints the same key node on every replay) | n/a: the sync budget of the SDK bounds the run and the row adds one key per record | n/a: the edge reads fields of records the read-only source tool already returned | `CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R005` (the bound test fails when the contract stops taking the declared class and role) |
| `CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R006` | n/a: the declaration is authored code | n/a: it needs only the SDK | n/a: read once at start | n/a: built whole | n/a: deterministic | n/a: bounded | n/a: it gates certification only | n/a: older SDKs never import the module |
| `CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R011` | `CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R011` (a served tool that states no effect fails the proving test) | n/a: the row declares a static table; it holds no runtime state | n/a: the row declares a static table; it holds no runtime state | n/a: the declaration and the served tools are read together by the proving test | n/a: reading a declaration is repeatable | n/a: the row sets no limit | `CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R011` (the effect declaration is what the caller's approval rules read) | n/a: removing the row restores the prior declaration |
