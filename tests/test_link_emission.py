"""Hosts join the workload-inventory link by name (CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R005)."""

from __future__ import annotations

import asyncio

import pytest
from link_support import sync_source
from scion_sdk.ingest import load_declaration
from scion_sdk.links import get_contract, normalize_key

PACKAGE = "ansible_tower_mcp"
SOURCE = "ansible-hosts"
CONTRACT = "workload-inventory-link"


def _sync(records: list[dict[str, object]]):
    return asyncio.run(sync_source(PACKAGE, SOURCE, records))


@pytest.mark.spec("CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R005")
def test_the_host_source_declares_a_peer_edge_of_the_contract() -> None:
    spec = load_declaration(PACKAGE).source(SOURCE)
    assert spec is not None and spec.record_type == "Host"
    (edge,) = spec.edges
    assert (edge.contract, edge.role) == (CONTRACT, "peer")
    assert (edge.relationship, edge.target_field) == ("hasLinkKey", "name")


@pytest.mark.spec("CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R005")
def test_a_host_mints_the_shared_host_key_through_the_contract() -> None:
    contract = get_contract(CONTRACT)
    records = [
        {"id": 1, "name": "Web1.Example.test.", "enabled": True},
        {"id": 2, "name": "db1.example.test", "enabled": True},
    ]
    report, batches = _sync(records)
    assert report.state == "completed" and report.link_refusals == 0
    (changes,) = batches
    expected = {str(r["id"]): normalize_key(contract, r["name"]) for r in records}
    assert expected == {"1": "host:web1.example.test", "2": "host:db1.example.test"}
    assert {
        e.id: e.properties for e in changes.entities if e.node_type == "LinkKey"
    } == {
        f"linkkey:{CONTRACT}:{key}": {"contract": CONTRACT, "key": key}
        for key in expected.values()
    }
    assert {
        (r.source.id, r.target)
        for r in changes.relationships
        if r.relationship == "hasLinkKey"
    } == {(rid, f"linkkey:{CONTRACT}:{key}") for rid, key in expected.items()}
    _, replay = _sync(records)
    assert [e.id for e in replay[0].entities] == [e.id for e in changes.entities]


@pytest.mark.spec("CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R005")
def test_an_unusable_host_name_is_refused_for_that_edge_not_the_run() -> None:
    records = [
        {"id": 1, "name": "not a host", "enabled": True},
        {"id": 2, "name": "ok.example.test", "enabled": True},
    ]
    report, batches = _sync(records)
    assert report.state == "completed" and report.submitted == 2
    assert report.link_refusals == 1
    (sample,) = report.link_refusal_samples
    assert (sample.record_id, sample.code, sample.contract) == (
        "1",
        "LINK_KEY_INVALID",
        CONTRACT,
    )
    (changes,) = batches
    assert {e.id for e in changes.entities if e.node_type == "LinkKey"} == {
        f"linkkey:{CONTRACT}:host:ok.example.test"
    }


@pytest.mark.spec("CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R005")
def test_the_served_declaration_reads_back_with_its_edge() -> None:
    """``connector://resources`` serves the declaration, edge included, and it parses again."""
    import json

    from fastmcp import Client
    from scion_sdk.connector import build_server
    from scion_sdk.manifest.sources import IngestSourceDeclaration

    async def read() -> str:
        server = build_server(
            PACKAGE, command_args=["--transport", "stdio", "--auth-type", "none"]
        )[1]
        async with Client(server) as client:
            return (await client.read_resource("connector://resources"))[0].text

    declaration = IngestSourceDeclaration.model_validate(
        json.loads(asyncio.run(read()))
    )
    served = declaration.source("ansible-hosts")
    assert served is not None
    assert [(e.contract, e.role, e.relationship) for e in served.edges] == [
        ("workload-inventory-link", "peer", "hasLinkKey")
    ]
