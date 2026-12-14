# CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT — Test specification

Governing spec: [spec.md](spec.md).

| Test ID | Requirement | Proving test | Expected observation |
|---|---|---|---|
| T-001 | `CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R001` | `tests/test_default_content_surfaces.py`, `tests/test_ontology_one_schema.py` | The listings include the packaged skills, ontology and prompts. |
| T-002 | `CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R001` | `tests/test_semantic_core_mappings.py`, `tests/test_ontology_one_schema.py` | The approved connector classes reach their shared core parents and every ontology/shape resource is served with exact packaged bytes. |

## Rows awaiting bound tests
- `CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R002`: planned proof `tests/test_access_contracts.py::test_competency_contracts_certified`. Expected: Ontology certification passes and tests/recordings/job_run.json validates against the job_run contract keyed on id.. Refusal: A contract column not in the ontology, or a recording lacking id, fails..

## Machine roll-up proofs

- `CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R003`: `tests/test_machine_rollup.py::test_pack_class_reaches_the_core_machine` (planned; the owning change adds the test)
- `CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R003.1`: `tests/test_machine_rollup.py::test_host_rolls_up_to_machine_and_ingest_emits_observes` (planned; the owning change adds the test)
- `CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R003.2`: `tests/test_machine_rollup.py::test_roll_up_is_wired_into_the_pack_and_ingest` (planned; the owning change adds the test)
- `CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R003.3`: `tests/test_machine_rollup.py::test_pack_class_reaches_the_core_machine` (planned; the owning change adds the test)

## Row test entries

- `CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R004`: `tests/test_source_maps.py::test_every_source_owns_its_field_map_and_the_declaration_loads` — loads the declaration and asserts every source has its own mapping, the sources of one record type agree, and each record type resolves to a record-type mapping.

## Failure modes

| Row | Invalid input | Missing dependency | Concurrency or race | Partial failure | Retry and idempotency | Timeout or limit | Authz boundary | Upgrade, migration, rollback |
|---|---|---|---|---|---|---|---|---|
| `CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R004` | n/a: the row reads the declaration, it takes no input | n/a: the row reads the declaration, it takes no input | n/a: the key is a pure function of one record and holds no shared state | n/a: the declaration loads whole or not at all | n/a: the row reads the declaration, it takes no input | n/a: the sync budget of the SDK bounds the run and the row adds one key per record | n/a: the row reads the declaration, it reads no record | CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R004 (the bound test fails when two sources disagree on one record type) |
