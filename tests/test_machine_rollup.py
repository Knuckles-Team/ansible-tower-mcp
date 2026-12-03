"""CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R003: the managed host class rolls up to core:Machine."""

from __future__ import annotations

from pathlib import Path
from types import SimpleNamespace
from typing import Any

import pytest
import rdflib
from scion_sdk.ingest import AcceptedContract, KnowledgeIngest

from ansible_tower_mcp import connector_sources
from ansible_tower_mcp.kg_ingest import CONTRACT, ingest_hosts

PACK = Path(__file__).resolve().parents[1] / "ansible_tower_mcp" / "ontology"
CONNECTOR = "https://knuckles-team.github.io/ontology/connector/ansible-tower#"
CORE = "https://knuckles-team.github.io/ontology/core#"


class _Transport:
    def __init__(self) -> None:
        self.requests: list[Any] = []

    async def accepted_contract(self, _connector: str) -> AcceptedContract:
        return AcceptedContract(CONTRACT.digest)

    async def source_status(self, connector: str, stream: str) -> Any:
        return SimpleNamespace(
            connector=connector, stream=stream, accepted_checkpoint=None
        )

    async def submit(self, request: Any) -> Any:
        self.requests.append(request)
        return SimpleNamespace(
            affected_count=len(request.records),
            relationship_count=len(request.relationships),
        )

    async def store_blob(self, _data: bytes) -> str:
        raise AssertionError("host ingestion carries no media")


@pytest.mark.spec("CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R003.1")
@pytest.mark.asyncio
async def test_host_rolls_up_to_machine_and_ingest_emits_observes() -> None:
    graph = rdflib.Graph()
    graph.parse(PACK / "ansible.ttl", format="turtle")
    host = rdflib.URIRef(CONNECTOR + "Host")
    assert (host, rdflib.RDFS.subClassOf, rdflib.URIRef(CORE + "Machine")) in graph
    assert (
        rdflib.URIRef(CONNECTOR + "inGroup"),
        rdflib.RDFS.domain,
        host,
    ) in graph
    assert "infra:Host" not in (PACK / "ansible.ttl").read_text()
    assert connector_sources.SCHEMA_MAPPINGS["Host"]["ontology_class"] == "Machine"
    (resource,) = [r for r in connector_sources.RESOURCES if r["name"] == "Host"]
    assert [r["name"] for r in resource["relations"]] == ["observes"]

    transport = _Transport()
    result = await ingest_hosts(
        [
            {"id": 1, "name": "web01.example.net", "inventory": 4},
            {"id": 2, "name": "unknown", "inventory": 4},
            {"id": 3, "inventory": 4},
        ],
        ingest=KnowledgeIngest(transport, loop=None),
    )
    assert result == {"nodes": 3, "edges": 4}
    links = {
        (r.source.record_id, r.relation_reference.rsplit("/", 1)[-1])
        for r in transport.requests[0].relationships
    }
    assert ("ansible:host:1", "observes") in links
    assert ("ansible:host:2", "observes") not in links
    assert ("ansible:host:3", "observes") not in links


@pytest.mark.spec("CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R003.2")
def test_roll_up_is_wired_into_the_pack_and_ingest() -> None:
    from importlib.resources import files

    assert (
        "core:Machine"
        in files("ansible_tower_mcp").joinpath("ontology/ansible.ttl").read_text()
    )
    from ansible_tower_mcp import kg_ingest

    assert kg_ingest.observes_machine is not None


@pytest.mark.spec("CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R003.3")
def test_pack_class_reaches_the_core_machine() -> None:
    graph = rdflib.Graph()
    graph.parse(PACK / "ansible.ttl", format="turtle")
    target = rdflib.URIRef(CORE + "Machine")
    seen: set[rdflib.term.Node] = set()
    frontier: list[rdflib.term.Node] = [rdflib.URIRef(CONNECTOR + "Host")]
    while frontier:
        node = frontier.pop()
        if node in seen:
            continue
        seen.add(node)
        frontier.extend(graph.objects(node, rdflib.RDFS.subClassOf))
    assert target in seen
