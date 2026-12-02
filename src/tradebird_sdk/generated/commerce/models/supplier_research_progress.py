from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.supplier_research_progress_phase import SupplierResearchProgressPhase
from ..types import UNSET, Unset

T = TypeVar("T", bound="SupplierResearchProgress")


@_attrs_define
class SupplierResearchProgress:
    """
    Attributes:
        phase (SupplierResearchProgressPhase):
        sources_read (int):
        started_at (datetime.datetime | Unset):
        updated_at (datetime.datetime | Unset):
    """

    phase: SupplierResearchProgressPhase
    sources_read: int
    started_at: datetime.datetime | Unset = UNSET
    updated_at: datetime.datetime | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        phase = self.phase.value

        sources_read = self.sources_read

        started_at: str | Unset = UNSET
        if not isinstance(self.started_at, Unset):
            started_at = self.started_at.isoformat()

        updated_at: str | Unset = UNSET
        if not isinstance(self.updated_at, Unset):
            updated_at = self.updated_at.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "phase": phase,
                "sources_read": sources_read,
            }
        )
        if started_at is not UNSET:
            field_dict["started_at"] = started_at
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        phase = SupplierResearchProgressPhase(d.pop("phase"))

        sources_read = d.pop("sources_read")

        _started_at = d.pop("started_at", UNSET)
        started_at: datetime.datetime | Unset
        if isinstance(_started_at, Unset):
            started_at = UNSET
        else:
            started_at = datetime.datetime.fromisoformat(_started_at)

        _updated_at = d.pop("updated_at", UNSET)
        updated_at: datetime.datetime | Unset
        if isinstance(_updated_at, Unset):
            updated_at = UNSET
        else:
            updated_at = datetime.datetime.fromisoformat(_updated_at)

        supplier_research_progress = cls(
            phase=phase,
            sources_read=sources_read,
            started_at=started_at,
            updated_at=updated_at,
        )

        return supplier_research_progress
