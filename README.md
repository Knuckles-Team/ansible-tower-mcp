# Ansible Tower

[Pages](https://knuckles-team.github.io/ansible-tower-mcp/) | [Canopy](https://knuckles-team.github.io/architecture/#repo=ansible-tower-mcp) | [Organization](https://knuckles-team.github.io/)

[![PyPI](https://img.shields.io/pypi/v/ansible-tower-mcp)](https://pypi.org/project/ansible-tower-mcp/) [![License](https://img.shields.io/pypi/l/ansible-tower-mcp)](LICENSE) [![CI](https://github.com/Knuckles-Team/ansible-tower-mcp/actions/workflows/connector.yml/badge.svg)](https://github.com/Knuckles-Team/ansible-tower-mcp/actions/workflows/connector.yml)

Run and monitor Ansible Tower (AWX) automation: launch job templates and workflows, read job output and manage inventories, projects and credentials.

## What you can ask

- Launch the 'Patch web servers' job template and tell me when it finishes.
- Why did job 1042 fail? Show me its output.
- Which hosts are in the production inventory, and which group is each one in?

## Use it through Arbora

```bash
arbora plugin install --harness <harness>
```

`<harness>` is one of `claude-code`, `opencode`, `codex`, `grok`. Then ask your harness to find the tools: `find(intent="Ansible Tower tools")`. Arbora serves this connector as the fleet server `ansible-tower-mcp`.

If `find` does not list the tools, the connector is not enabled in your Arbora yet. Ask the operator of your Arbora to enable `ansible-tower-mcp`, or start it yourself as below.

Without Arbora, install the package and start the server yourself:

```bash
pip install ansible-tower-mcp
ANSIBLE_BASE_URL=https://tower.example.com ANSIBLE_USERNAME=automation ANSIBLE_PASSWORD=your-password ansible-tower-mcp --transport stdio
```

## Example

Returns the job templates you can see, with their ids and playbooks; nothing is launched.

```python
act(
    op="fleet.call",
    params={
        "server": "ansible-tower-mcp",
        "tool": "ansible_tower_list_job_templates",
        "arguments": {},
    },
)
```

## Tools by purpose

74 tools; 33 only read and change nothing. The last column names every tool that changes or removes data.

| Purpose | What you can do | Tools that change or remove data |
|---|---|---|
| Job templates | List, read, create, update and delete job templates. | `ansible_tower_create_job_template`, `ansible_tower_delete_job_template`, `ansible_tower_update_job_template` |
| Jobs | Launch a job, cancel it, and read its status, events and output. | `ansible_tower_cancel_job`, `ansible_tower_launch_job` |
| Workflows | Launch workflows, cancel them and read workflow templates and runs. | `ansible_tower_cancel_workflow_job`, `ansible_tower_launch_workflow` |
| Ad hoc commands | Run a single module on an inventory without a playbook, and read or cancel such runs. | `ansible_tower_cancel_ad_hoc_command`, `ansible_tower_run_ad_hoc_command` |
| Inventories | List, read, create, update and delete inventories. | `ansible_tower_create_inventory`, `ansible_tower_delete_inventory`, `ansible_tower_update_inventory` |
| Hosts | List, read, create, update and delete hosts. | `ansible_tower_create_host`, `ansible_tower_delete_host`, `ansible_tower_update_host` |
| Groups | List, read, create, update and delete groups, and add or remove hosts in them. | `ansible_tower_add_host_to_group`, `ansible_tower_create_group`, `ansible_tower_delete_group`, `ansible_tower_remove_host_from_group`, `ansible_tower_update_group` |
| Projects | List, read, create, update and delete projects, and sync one from source control. | `ansible_tower_create_project`, `ansible_tower_delete_project`, `ansible_tower_sync_project`, `ansible_tower_update_project` |
| Credentials | Manage credentials and list the credential types. | `ansible_tower_create_credential`, `ansible_tower_delete_credential`, `ansible_tower_update_credential` |
| Schedules | List, read, create, update and delete schedules. | `ansible_tower_create_schedule`, `ansible_tower_delete_schedule`, `ansible_tower_update_schedule` |
| Organisations, teams and users | List, read, create, update and delete organisations, teams and users. | `ansible_tower_create_organization`, `ansible_tower_create_team`, `ansible_tower_create_user`, `ansible_tower_delete_organization`, `ansible_tower_delete_team`, `ansible_tower_delete_user`, `ansible_tower_update_organization`, `ansible_tower_update_team`, `ansible_tower_update_user` |
| Server information | Read the Ansible version, dashboard statistics and metrics. | none |
| Knowledge graph | Load Tower resources into the knowledge graph and keep a job's output as a stored blob. | `ansible_ingest_job_log`, `ansible_ingest_resources` |

## Settings

| Setting | Required | What it does |
|---|---|---|
| `ANSIBLE_BASE_URL` | yes | Address of your Ansible Tower or AWX server. |
| `ANSIBLE_USERNAME` | yes | User name (used with ANSIBLE_PASSWORD when no OAuth client is set). |
| `ANSIBLE_PASSWORD` | yes | Password of that user. |
| `ANSIBLE_CLIENT_ID` | no | OAuth application client id, to sign in with a client instead of a password. |
| `ANSIBLE_CLIENT_SECRET` | no | OAuth application client secret. |
| `ANSIBLE_TOWER_TLS_PROFILE` | no | Name of the TLS profile used to verify the server certificate. |

Transport, port, TLS profile and telemetry settings that every connector shares come from the SDK (`SCION_*` and `MCP_*`; see the scion-sdk documentation). Secrets are never written to logs.

## Development

```bash
scripts/bootstrap.sh
uv run pytest
```

Architecture and the full environment-variable reference are in [`docs/`](docs/).

## License

MIT. See [LICENSE](LICENSE).
