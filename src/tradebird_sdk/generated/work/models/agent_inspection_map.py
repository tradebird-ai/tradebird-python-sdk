from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.inspection_map_edge import InspectionMapEdge
    from ..models.inspection_map_node import InspectionMapNode


T = TypeVar("T", bound="AgentInspectionMap")


@_attrs_define
class AgentInspectionMap:
    """
    Attributes:
        root (str):
        nodes (list[InspectionMapNode]):
        edges (list[InspectionMapEdge]):
        revision_id (UUID | Unset):
        draft_id (UUID | Unset):
        next_cursor (str | Unset):
    """

    root: str
    nodes: list[InspectionMapNode]
    edges: list[InspectionMapEdge]
    revision_id: UUID | Unset = UNSET
    draft_id: UUID | Unset = UNSET
    next_cursor: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        root = self.root

        nodes = []
        for nodes_item_data in self.nodes:
            nodes_item = nodes_item_data.to_dict()
            nodes.append(nodes_item)

        edges = []
        for edges_item_data in self.edges:
            edges_item = edges_item_data.to_dict()
            edges.append(edges_item)

        revision_id: str | Unset = UNSET
        if not isinstance(self.revision_id, Unset):
            revision_id = str(self.revision_id)

        draft_id: str | Unset = UNSET
        if not isinstance(self.draft_id, Unset):
            draft_id = str(self.draft_id)

        next_cursor = self.next_cursor

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "root": root,
                "nodes": nodes,
                "edges": edges,
            }
        )
        if revision_id is not UNSET:
            field_dict["revision_id"] = revision_id
        if draft_id is not UNSET:
            field_dict["draft_id"] = draft_id
        if next_cursor is not UNSET:
            field_dict["next_cursor"] = next_cursor

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.inspection_map_edge import InspectionMapEdge  # noqa: PLC0415
        from ..models.inspection_map_node import InspectionMapNode  # noqa: PLC0415

        d = dict(src_dict)
        root = d.pop("root")

        nodes = []
        _nodes = d.pop("nodes")
        for nodes_item_data in _nodes:
            nodes_item = InspectionMapNode.from_dict(nodes_item_data)

            nodes.append(nodes_item)

        edges = []
        _edges = d.pop("edges")
        for edges_item_data in _edges:
            edges_item = InspectionMapEdge.from_dict(edges_item_data)

            edges.append(edges_item)

        _revision_id = d.pop("revision_id", UNSET)
        revision_id: UUID | Unset
        if isinstance(_revision_id, Unset):
            revision_id = UNSET
        else:
            revision_id = UUID(_revision_id)

        _draft_id = d.pop("draft_id", UNSET)
        draft_id: UUID | Unset
        if isinstance(_draft_id, Unset):
            draft_id = UNSET
        else:
            draft_id = UUID(_draft_id)

        next_cursor = d.pop("next_cursor", UNSET)

        agent_inspection_map = cls(
            root=root,
            nodes=nodes,
            edges=edges,
            revision_id=revision_id,
            draft_id=draft_id,
            next_cursor=next_cursor,
        )

        return agent_inspection_map
