# CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT — Test specification

Governing spec: [spec.md](spec.md).

| Test ID | Requirement | Proving test | Expected observation |
|---|---|---|---|
| T-001 | `CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R001` | `tests/test_default_content_surfaces.py`, `tests/test_ontology_one_schema.py` | The listings include the packaged skills, ontology and prompts. |
| T-002 | `CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R001` | `tests/test_semantic_core_mappings.py`, `tests/test_ontology_one_schema.py` | The approved connector classes reach their shared core parents and every ontology/shape resource is served with exact packaged bytes. |
| T-003 | `CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R006` | `tests/test_repo_video_source.py::test_the_video_source_shape_is_valid` |
| T-004 | `CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R006` | `tests/test_repo_video_source.py::test_the_video_source_stays_inside_the_sentence_ceiling` |
| T-005 | `CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R006` | `tests/test_repo_video_source.py::test_the_video_source_names_its_grounding` |
| T-006 | `CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R006` | `tests/test_repo_video_source.py::test_the_video_source_holds_no_private_content` |
| T-007 | `CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R007` | `tests/test_repo_video_source.py::test_the_scene_content_digest_matches_the_sources` |
| T-008 | `CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R007` | `tests/test_repo_video_source.py::test_the_readme_links_the_video_by_release_asset_url` |
| T-009 | `CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R008` | `tests/test_repo_video_source.py::test_the_video_source_shape_is_valid` |
| T-010 | `CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R008` | `tests/test_repo_video_source.py::test_the_video_source_stays_inside_the_sentence_ceiling` |
| T-011 | `CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R008` | `tests/test_repo_video_source.py::test_the_video_source_names_its_grounding` |
| T-012 | `CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R008` | `tests/test_repo_video_source.py::test_the_video_source_holds_no_private_content` |
| T-013 | `CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R009` | `tests/test_repo_video_source.py::test_the_scene_content_digest_matches_the_sources` |
| T-014 | `CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R009` | `tests/test_repo_video_source.py::test_the_readme_links_the_video_by_release_asset_url` |
| T-015 | `CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R010` | `tests/test_repo_video_source.py::test_the_video_source_shape_is_valid` |
| T-016 | `CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R010` | `tests/test_repo_video_source.py::test_the_video_source_stays_inside_the_sentence_ceiling` |
| T-017 | `CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R010` | `tests/test_repo_video_source.py::test_the_video_source_names_its_grounding` |
| T-018 | `CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R010` | `tests/test_repo_video_source.py::test_the_video_source_holds_no_private_content` |
| T-019 | `CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R011` | `tests/test_repo_video_source.py::test_the_scene_content_digest_matches_the_sources` |
| T-020 | `CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R011` | `tests/test_repo_video_source.py::test_the_readme_links_the_video_by_release_asset_url` |

## Rows awaiting bound tests
- `CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R002`: planned proof `tests/test_access_contracts.py::test_competency_contracts_certified`. Expected: Ontology certification passes and tests/recordings/job_run.json validates against the job_run contract keyed on id.. Refusal: A contract column not in the ontology, or a recording lacking id, fails..

## Machine roll-up proofs

- `CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R003`: `tests/test_machine_rollup.py::test_pack_class_reaches_the_core_machine` (planned; the owning change adds the test)
- `CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R003.1`: `tests/test_machine_rollup.py::test_host_rolls_up_to_machine_and_ingest_emits_observes` (planned; the owning change adds the test)
- `CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R003.2`: `tests/test_machine_rollup.py::test_roll_up_is_wired_into_the_pack_and_ingest` (planned; the owning change adds the test)
- `CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R003.3`: `tests/test_machine_rollup.py::test_pack_class_reaches_the_core_machine` (planned; the owning change adds the test)

## Row test entries

- `CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R010`: `tests/test_repo_video_source.py::test_the_video_source_shape_is_valid` (with the ceiling, grounding and privacy tests beside it): the committed source validates against its shape, stays inside the sentence ceiling, names the document each sentence echoes, and holds no private content.
- `CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R011`: `tests/test_repo_video_source.py::test_the_scene_content_digest_matches_the_sources` (with the release-asset embed test beside it): the recorded scene content digest matches the committed scene sources, and the README links the video by release asset URL.

- `CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R008`: `tests/test_repo_video_source.py::test_the_video_source_shape_is_valid` (with the ceiling, grounding and privacy tests beside it): the committed source validates against its shape, stays inside the sentence ceiling, names the document each sentence echoes, and holds no private content.
- `CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R009`: `tests/test_repo_video_source.py::test_the_scene_content_digest_matches_the_sources` (with the release-asset embed test beside it): the recorded scene content digest matches the committed scene sources, and the README links the video by release asset URL.

- `CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R006`: `tests/test_repo_video_source.py::test_the_video_source_shape_is_valid` (with the ceiling, grounding and privacy tests beside it): the committed source validates against its shape, stays inside the sentence ceiling, names the document each sentence echoes, and holds no private content.
- `CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R007`: `tests/test_repo_video_source.py::test_the_scene_content_digest_matches_the_sources` (with the release-asset embed test beside it): the recorded scene content digest matches the committed scene sources, and the README links the video by release asset URL.

- `CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R004`: `tests/test_source_maps.py::test_every_source_owns_its_field_map_and_the_declaration_loads` — loads the declaration and asserts every source has its own mapping, the sources of one record type agree, and each record type resolves to a record-type mapping.
- `CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R005`: `tests/test_link_emission.py::test_a_host_mints_the_shared_host_key_through_the_contract` — syncs recorded hosts through the SDK runner and asserts the key node ids and `hasLinkKey` relationships match the contract's normalization of each name and that a replay mints the same nodes; `::test_an_unusable_host_name_is_refused_for_that_edge_not_the_run` asserts the per-edge refusal; `::test_the_host_source_declares_a_peer_edge_of_the_contract` asserts the declaration; `::test_the_served_declaration_reads_back_with_its_edge` reads the served `connector://resources` declaration end to end and asserts the edge survives the round trip; `::test_the_served_declaration_reads_back_with_its_edge` reads the served `connector://resources` declaration end to end and asserts the edge survives the round trip.

## Failure modes

| Row | Invalid input | Missing dependency | Concurrency or race | Partial failure | Retry and idempotency | Timeout or limit | Authz boundary | Upgrade, migration, rollback |
|---|---|---|---|---|---|---|---|---|
| `CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R004` | n/a: the row reads the declaration, it takes no input | n/a: the row reads the declaration, it takes no input | n/a: the key is a pure function of one record and holds no shared state | n/a: the declaration loads whole or not at all | n/a: the row reads the declaration, it takes no input | n/a: the sync budget of the SDK bounds the run and the row adds one key per record | n/a: the row reads the declaration, it reads no record | CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R004 (the bound test fails when two sources disagree on one record type) |
| `CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R005` | `CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R005` (a value that is no key is refused for that edge) | n/a: the row reads only the record the source tool already returned | n/a: the key is a pure function of one record and holds no shared state | `CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R005` (one refused key leaves the record's other edges and every other record) | `CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R005` (the same record mints the same key node on every replay) | n/a: the sync budget of the SDK bounds the run and the row adds one key per record | n/a: the edge reads fields of records the read-only source tool already returned | `CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R005` (the bound test fails when the contract stops taking the declared class and role) |
| `CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R006` | `CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R006` (an empty sentence or a broken palette color refuses, named by the bound test) | n/a: the bound test reads no external service | n/a: one test process reads the files | n/a: validation refuses before any upload | n/a: the suite reruns identically | n/a: the suite bounds the run | n/a: the test reads the checkout only | n/a: no state persists between releases |
| `CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R007` | `CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R007` (a stale digest refuses before any upload) | n/a: the README holds a plain release URL | n/a: one release cuts per version | n/a: a missing asset fails the release procedure | n/a: cutting the release is idempotent | n/a: the release procedure bounds the run | n/a: only the owner cuts a release | n/a: a removed release fails the embed check |
| `CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R008` | `CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R008` (an empty sentence or a broken palette color refuses, named by the bound test) | n/a: the bound test reads no external service | n/a: one test process reads the files | n/a: validation refuses before any upload | n/a: the suite reruns identically | n/a: the suite bounds the run | n/a: the test reads the checkout only | n/a: no state persists between releases |
| `CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R009` | `CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R009` (a stale digest refuses before any upload) | n/a: the README holds a plain release URL | n/a: one release cuts per version | n/a: a missing asset fails the release procedure | n/a: cutting the release is idempotent | n/a: the release procedure bounds the run | n/a: only the owner cuts a release | n/a: a removed release fails the embed check |
| `CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R010` | `CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R010` (an empty sentence or a broken palette color refuses, named by the bound test) | n/a: the bound test reads no external service | n/a: one test process reads the files | n/a: validation refuses before any upload | n/a: the suite reruns identically | n/a: the suite bounds the run | n/a: the test reads the checkout only | n/a: no state persists between releases |
| `CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R011` | `CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R011` (a stale digest refuses before any upload) | n/a: the README holds a plain release URL | n/a: one release cuts per version | n/a: a missing asset fails the release procedure | n/a: cutting the release is idempotent | n/a: the release procedure bounds the run | n/a: only the owner cuts a release | n/a: a removed release fails the embed check |
