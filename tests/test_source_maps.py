"""Each declared source owns its field map (CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R004)."""

from __future__ import annotations

import pytest
from scion_sdk.ingest import load_declaration

PACKAGE = "ansible_tower_mcp"


@pytest.mark.spec("CONN-ANSIBLE-TOWER-MCP-CONNECTOR-CONTENT-R004")
def test_every_source_owns_its_field_map_and_the_declaration_loads() -> None:
    declaration = load_declaration(PACKAGE)
    by_type: dict[str, list[str]] = {}
    for source in declaration.sources:
        by_type.setdefault(source.record_type, []).append(source.source_id)
    # No record type is shared by sources that map it differently, and every
    # source keeps a field map of its own.
    for record_type, source_ids in by_type.items():
        maps = {declaration.source_mappings[s].model_dump_json() for s in source_ids}
        assert len(maps) == 1, f"{record_type}: {source_ids} disagree"
        assert record_type in declaration.schema_mappings
    assert set(declaration.source_mappings) == {
        s.source_id for s in declaration.sources
    }
    assert by_type["Job"] == ["ansible-jobs"]
    assert by_type["JobTemplate"] == ["ansible-job-templates"]
