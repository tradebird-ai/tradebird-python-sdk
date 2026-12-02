from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.inspection_map_edge_basis import InspectionMapEdgeBasis
from ..models.inspection_map_edge_relationship import InspectionMapEdgeRelationship
from ..types import UNSET, Unset

T = TypeVar("T", bound="InspectionMapEdge")


@_attrs_define
class InspectionMapEdge:
    """
    Attributes:
        id (str):
        source (str):
        target (str):
        relationship (InspectionMapEdgeRelationship):
        basis (InspectionMapEdgeBasis):
        evidence_id (UUID | Unset):
    """

    id: str
    source: str
    target: str
    relationship: InspectionMapEdgeRelationship
    basis: InspectionMapEdgeBasis
    evidence_id: UUID | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        source = self.source

        target = self.target

        relationship = self.relationship.value

        basis = self.basis.value

        evidence_id: str | Unset = UNSET
        if not isinstance(self.evidence_id, Unset):
            evidence_id = str(self.evidence_id)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "source": source,
                "target": target,
                "relationship": relationship,
                "basis": basis,
            }
        )
        if evidence_id is not UNSET:
            field_dict["evidence_id"] = evidence_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        source = d.pop("source")

        target = d.pop("target")

        relationship = InspectionMapEdgeRelationship(d.pop("relationship"))

        basis = InspectionMapEdgeBasis(d.pop("basis"))

        _evidence_id = d.pop("evidence_id", UNSET)
        evidence_id: UUID | Unset
        if isinstance(_evidence_id, Unset):
            evidence_id = UNSET
        else:
            evidence_id = UUID(_evidence_id)

        inspection_map_edge = cls(
            id=id,
            source=source,
            target=target,
            relationship=relationship,
            basis=basis,
            evidence_id=evidence_id,
        )

        return inspection_map_edge
