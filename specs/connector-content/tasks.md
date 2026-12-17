# CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT — Implementation tasks

Governing spec: [spec.md](spec.md). Design: [plan.md](plan.md). Rows: [requirements.md](requirements.md).

Each task line reads `- [ ] T001 [P] [US1] <ID>-R012.4 description`. Order is producer first.

- [x] T001 [US1] CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R001 Default content.
- [x] T002 [US1] CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R002 Declare access contracts for the competency reads of ansible-tower-mcp.
- [ ] T003 [US1] CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R003 Machine roll-up (rollup).
- [ ] T004 [US1] CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R003.1 Class rolls up to the machine class.
- [ ] T005 [US1] CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R003.2 Wiring.
- [ ] T006 [US1] CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R003.3 Hot-path proof: the pack roll-up reaches the core.
- [ ] T007 [US1] CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R004 Give each source its own field map and bind the test.
- [ ] T008 [US1] CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R005 Declare the host source and its peer edge of the workload-inventory link and bind the tests.
- [ ] T009 [US1] CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R006 Automation runner agent: launch a Tower run and report how it ended.
- [ ] T010 [US1] CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R007 Inventory steward agent: keep Tower inventories, hosts and groups accurate.
- [ ] T011 [US1] CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R008 Operator agent: run and administer Ansible Tower end to end.
- [ ] T012 [US1] CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R009 Platform administrator agent: administer projects, schedules, templates, credentials and access.
- [ ] T013 [US1] CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R010 The connector declares what it provides to the core.
- [ ] T014 [US1] CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R011 Every hand-written tool states its effect: read, write or destructive.
