"""CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R003: the managed host rolls up to the machine class."""

from __future__ import annotations

from importlib import resources
from pathlib import Path
from types import SimpleNamespace
from typing import Any

import pytest
from scion_sdk.ingest import KnowledgeIngest

from ansible_tower_mcp import connector_sources
from ansible_tower_mcp.kg_ingest import ingest_hosts

rdflib = pytest.importorskip("rdflib")
CORE = "https://knuckles-team.github.io/ontology/core#"
ONTOLOGY = Path(__file__).resolve().parents[1] / "ansible_tower_mcp" / "ontology" / "ansible.ttl"


class _Transport:
    def __init__(self) -> None:
        self.requests: list[Any] = []

    async def source_status(self, connector, stream):
        return SimpleNamespace(connector=connector, stream=stream, accepted_checkpoint=None)

    async def submit(self, request):
        self.requests.append(request)
        return SimpleNamespace(
            affected_count=len(request.records), relationship_count=len(request.relationships)
        )

    async def store_blob(self, data):
        raise AssertionError("no media")


def _graph() -> rdflib.Graph:
    graph = rdflib.Graph()
    graph.parse(ONTOLOGY)
    return graph


def _host(graph: rdflib.Graph) -> rdflib.URIRef:
    return next(s for s in graph.subjects(rdflib.RDF.type, rdflib.OWL.Class) if str(s).endswith("#Host"))


def _observes(request: Any) -> list[Any]:
    return [r for r in request.relationships if r.relation_reference.endswith("/observes")]


@pytest.mark.spec("CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R003.1")
async def test_host_rolls_up_to_machine_and_ingest_emits_observes() -> None:
    graph = _graph()
    host = _host(graph)
    assert {str(o) for o in graph.objects(host, rdflib.RDFS.subClassOf)} == {CORE + "Machine"}
    in_group = next(s for s in graph.subjects(rdflib.RDF.type, rdflib.OWL.ObjectProperty) if str(s).endswith("#inGroup"))
    assert graph.value(in_group, rdflib.RDFS.domain) == host
    assert "infra:Host" not in ONTOLOGY.read_text(encoding="utf-8")
    assert connector_sources.SCHEMA_MAPPINGS["Host"]["ontology_class"] == "Machine"
    resource = next(r for r in connector_sources.RESOURCES if r["name"] == "Host")
    assert [r["name"] for r in resource["relations"]] == ["observes"]

    transport = _Transport()
    await ingest_hosts(
        [{"id": 1, "name": "web-01.example.com", "inventory": 3}, {"id": 2, "name": "unknown"}, {"id": 3}],
        ingest=KnowledgeIngest(transport, loop=None),
    )
    (request,) = transport.requests
    links = _observes(request)
    assert [link.source.record_id for link in links] == ["ansible:host:1"]  # a placeholder or absent name links nothing
    assert links[0].target.record_id.startswith("urn:machine-key:host:")
    assert links[0].relation_reference == "connector:ansible-tower-mcp#relations/Host/observes"
    assert len(request.records) == 3


@pytest.mark.spec("CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R003.2")
def test_roll_up_is_wired_into_the_pack_and_ingest() -> None:
    packaged = resources.files("ansible_tower_mcp") / "ontology" / "ansible.ttl"
    assert packaged.read_text(encoding="utf-8") == ONTOLOGY.read_text(encoding="utf-8")


@pytest.mark.spec("CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R003")
@pytest.mark.spec("CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R003.3")
def test_pack_class_reaches_the_core_machine() -> None:
    graph = _graph()
    seen: set[rdflib.URIRef] = set()
    frontier = [_host(graph)]
    while frontier:
        node = frontier.pop()
        if node not in seen:
            seen.add(node)
            frontier.extend(o for o in graph.objects(node, rdflib.RDFS.subClassOf) if isinstance(o, rdflib.URIRef))
    assert rdflib.URIRef(CORE + "Machine") in seen
