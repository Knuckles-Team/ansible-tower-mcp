# CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT — The connector serves its packaged content

Part: conn.infra.ansible-tower-mcp — ansible-tower-mcp

Owner: ansible-tower-mcp. Cross-repo IDs: `SCION-CONNECTOR-CONTROL-R071`, `SCION-CONNECTOR-CONTROL-R073`.

## Purpose and user stories

The `ansible-tower-mcp` server serves its packaged skills, prompts and ontology to any client, with no wiring of its own.

## Why a new spec

The specs of this repository were read; none owns this capability. This spec states it for this connector only.

## Scope and interfaces

In scope: the rows of [requirements.md](requirements.md). Out of scope: the SDK modules and the engine, which own the shared capabilities.

## User Scenarios & Testing

### User Story 1 - The connector serves its packaged content (Priority: P1)

The `ansible-tower-mcp` server serves its packaged skills, prompts and ontology to any client, with no wiring of its own.

**Acceptance Scenarios**:

1. **Given** the connector is configured, **When** the behaviour of row `CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R001` (default content) is exercised, **Then** `resources/list` includes `skill://` and `ontology://`; `prompts/list` includes each packaged prompt. Test: `tests/test_default_content_surfaces.py::test_default_content_surfaces`.
2. **Given** the connector is configured, **When** the behaviour of row `CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R002` (declare access contracts for the competency reads of ansible-tower-mcp) is exercised, **Then** declare access contracts for the competency reads of ansible-tower-mcp.

### Edge Cases

- If `CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R001` is not met, its proving test fails: default content.
- If `CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R002` is not met, its proving test fails: declare access contracts for the competency reads of ansible-tower-mcp.

## Requirements

- **FR-001**: Default content. Rows: `CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R001`.
- **FR-002**: Declare access contracts for the competency reads of ansible-tower-mcp. Rows: `CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R002`.
- **FR-003**: Automation runner agent: launch a Tower run and report how it ended. Rows: `CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R006`.
- **FR-004**: Inventory steward agent: keep Tower inventories, hosts and groups accurate. Rows: `CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R007`.
- **FR-005**: Operator agent: run and administer Ansible Tower end to end. Rows: `CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R008`.
- **FR-006**: Platform administrator agent: administer projects, schedules, templates, credentials and access. Rows: `CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R009`.

## Success Criteria

- **SC-001**: `resources/list` includes `skill://` and `ontology://`; `prompts/list` includes each packaged prompt. Rows: `CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R001`.
- **SC-002**: Declare access contracts for the competency reads of ansible-tower-mcp. Rows: `CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R002`.
- **SC-003**: The prompt `ansible-tower-mcp-automation-runner` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R006`.
- **SC-004**: The prompt `ansible-tower-mcp-inventory-steward` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R007`.
- **SC-005**: The prompt `ansible-tower-mcp-operator` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R008`.
- **SC-006**: The prompt `ansible-tower-mcp-platform-administrator` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R009`.

## Assumptions

- The external system is reachable with operator-supplied credentials.
- The SDK and engine contracts the rows cite are at the floors declared in `pyproject.toml`.

## Traceability

| Label | Rows | Design section | Test ID | Evidence |
|---|---|---|---|---|
| FR-001 | `CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R001` | [plan.md](plan.md) | T-001 | [test-spec.md](test-spec.md) |
| FR-002 | `CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R002` | [plan.md](plan.md) | T-002 | [test-spec.md](test-spec.md) |
| FR-003 | `CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R006` | [plan.md](plan.md) | T-003 | [test-spec.md](test-spec.md) |
| FR-004 | `CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R007` | [plan.md](plan.md) | T-004 | [test-spec.md](test-spec.md) |
| FR-005 | `CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R008` | [plan.md](plan.md) | T-005 | [test-spec.md](test-spec.md) |
| FR-006 | `CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R009` | [plan.md](plan.md) | T-006 | [test-spec.md](test-spec.md) |

## Cross-connector use cases

The Ansible Tower classes join with the classes other fleet connectors serve through the machine key that the host ingestion already emits. Each competency question joins them with the classes of at least two other fleet connectors.

### CQ-1 Which Ansible inventory hosts are the same machine that systems-manager reports hardware for and container-manager-mcp schedules containers on?

- Join keys: machine key of kind host from the inventory host name; the host name that systems-manager and container-manager-mcp report
- OWL: Host observes core:Machine; the machine key node is shared by every connector that names the same host
- SHACL: every host carries one observes relationship for a usable host name
- UQL: SELECT ?h ?m WHERE { ?h a :Host ; core:observes ?m }

### CQ-2 Which hosts of an Ansible inventory are also reached over SSH by tunnel-manager and controlled by fan-manager?

- Join keys: machine key of kind host from the inventory host name, the SSH alias of tunnel-manager and the managed host name of fan-manager
- OWL: Host belongsToInventory Inventory; Host observes core:Machine
- SHACL: a host belongs to the one inventory that lists it
- UQL: SELECT ?i ?h WHERE { ?h a :Host ; :belongsToInventory ?i }

### CQ-3 Which Ansible jobs launched from a template ran against an inventory whose hosts systems-manager and tunnel-manager also know?

- Join keys: inventory id from the job record; machine key of kind host from the inventory host names
- OWL: Job launchedFrom JobTemplate; Job usesInventory Inventory; Host belongsToInventory Inventory
- SHACL: every job names the template it was launched from and the inventory it used
- UQL: SELECT ?j ?i WHERE { ?j a :Job ; :usesInventory ?i }
