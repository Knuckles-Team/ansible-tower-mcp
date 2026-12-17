"""What Ansible Tower provides to the core (SCION-CONNECTOR-CONTROL-R075.9).

Declared in typed code; the served ``connector://resources`` is derived from it.

The ``PROFILE`` block is what the README and the connector page are rendered from.
"""

from __future__ import annotations

from scion_sdk.manifest.connector_declaration import (
    ConnectorDeclaration,
)
from scion_sdk.manifest.connector_profile import (
    ConnectorProfile,
    ProfileExample,
    ProfilePurpose,
    ProfileSetting,
)

PROFILE = ConnectorProfile(
    sentence="Run and monitor Ansible Tower (AWX) automation: launch job templates and workflows, read job output and manage inventories, projects and credentials.",
    asks=(
        "Launch the 'Patch web servers' job template and tell me when it finishes.",
        "Why did job 1042 fail? Show me its output.",
        "Which hosts are in the production inventory, and which group is each one in?",
    ),
    example=ProfileExample(
        tool="ansible_tower_list_job_templates",
        arguments={},
        text="Returns the job templates you can see, with their ids and playbooks; nothing is launched.",
    ),
    purposes=(
        ProfilePurpose(
            purpose="Job templates",
            can_do="List, read, create, update and delete job templates.",
            tools=("ansible_tower_*_job_template*",),
        ),
        ProfilePurpose(
            purpose="Jobs",
            can_do="Launch a job, cancel it, and read its status, events and output.",
            tools=(
                "ansible_tower_launch_job",
                "ansible_tower_cancel_job",
                "ansible_tower_get_job",
                "ansible_tower_get_job_events",
                "ansible_tower_get_job_stdout",
                "ansible_tower_list_jobs",
            ),
        ),
        ProfilePurpose(
            purpose="Workflows",
            can_do="Launch workflows, cancel them and read workflow templates and runs.",
            tools=("ansible_tower_*_workflow*",),
        ),
        ProfilePurpose(
            purpose="Ad hoc commands",
            can_do="Run a single module on an inventory without a playbook, and read or cancel such runs.",
            tools=("ansible_tower_*_ad_hoc_command",),
        ),
        ProfilePurpose(
            purpose="Inventories",
            can_do="List, read, create, update and delete inventories.",
            tools=("ansible_tower_*_inventory", "ansible_tower_list_inventories"),
        ),
        ProfilePurpose(
            purpose="Hosts",
            can_do="List, read, create, update and delete hosts.",
            tools=("ansible_tower_*_host", "ansible_tower_list_hosts"),
        ),
        ProfilePurpose(
            purpose="Groups",
            can_do="List, read, create, update and delete groups, and add or remove hosts in them.",
            tools=("ansible_tower_*_group", "ansible_tower_list_groups"),
        ),
        ProfilePurpose(
            purpose="Projects",
            can_do="List, read, create, update and delete projects, and sync one from source control.",
            tools=("ansible_tower_*_project", "ansible_tower_list_projects"),
        ),
        ProfilePurpose(
            purpose="Credentials",
            can_do="Manage credentials and list the credential types.",
            tools=(
                "ansible_tower_*_credential",
                "ansible_tower_list_credentials",
                "ansible_tower_list_credential_types",
            ),
        ),
        ProfilePurpose(
            purpose="Schedules",
            can_do="List, read, create, update and delete schedules.",
            tools=("ansible_tower_*_schedule", "ansible_tower_list_schedules"),
        ),
        ProfilePurpose(
            purpose="Organisations, teams and users",
            can_do="List, read, create, update and delete organisations, teams and users.",
            tools=(
                "ansible_tower_*_organization",
                "ansible_tower_list_organizations",
                "ansible_tower_*_team",
                "ansible_tower_list_teams",
                "ansible_tower_*_user",
                "ansible_tower_list_users",
            ),
        ),
        ProfilePurpose(
            purpose="Server information",
            can_do="Read the Ansible version, dashboard statistics and metrics.",
            tools=(
                "ansible_tower_get_ansible_version",
                "ansible_tower_get_dashboard_stats",
                "ansible_tower_get_metrics",
            ),
        ),
        ProfilePurpose(
            purpose="Knowledge graph",
            can_do="Load Tower resources into the knowledge graph and keep a job's output as a stored blob.",
            tools=("ansible_ingest_*",),
        ),
    ),
    settings=(
        ProfileSetting(
            name="ANSIBLE_BASE_URL",
            required=True,
            meaning="Address of your Ansible Tower or AWX server.",
            example="https://tower.example.com",
        ),
        ProfileSetting(
            name="ANSIBLE_USERNAME",
            required=True,
            meaning="User name (used with ANSIBLE_PASSWORD when no OAuth client is set).",
            example="automation",
        ),
        ProfileSetting(
            name="ANSIBLE_PASSWORD",
            required=True,
            meaning="Password of that user.",
            example="your-password",
        ),
        ProfileSetting(
            name="ANSIBLE_CLIENT_ID",
            required=False,
            meaning="OAuth application client id, to sign in with a client instead of a password.",
            example="your-client-id",
        ),
        ProfileSetting(
            name="ANSIBLE_CLIENT_SECRET",
            required=False,
            meaning="OAuth application client secret.",
            example="your-client-secret",
        ),
        ProfileSetting(
            name="ANSIBLE_TOWER_TLS_PROFILE",
            required=False,
            meaning="Name of the TLS profile used to verify the server certificate.",
        ),
    ),
)

DECLARATION = ConnectorDeclaration.provides_nothing(
    title="Ansible Tower",
    profile=PROFILE,
)
