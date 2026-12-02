from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.coding_reference_section import CodingReferenceSection
from ..types import UNSET, Unset

T = TypeVar("T", bound="CodingReference")


@_attrs_define
class CodingReference:
    """
    Attributes:
        path (str):
        snapshot_id (UUID):
        label (str):
        start_line (int | Unset):
        end_line (int | Unset):
        section (CodingReferenceSection | Unset):
    """

    path: str
    snapshot_id: UUID
    label: str
    start_line: int | Unset = UNSET
    end_line: int | Unset = UNSET
    section: CodingReferenceSection | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        path = self.path

        snapshot_id = str(self.snapshot_id)

        label = self.label

        start_line = self.start_line

        end_line = self.end_line

        section: str | Unset = UNSET
        if not isinstance(self.section, Unset):
            section = self.section.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "path": path,
                "snapshot_id": snapshot_id,
                "label": label,
            }
        )
        if start_line is not UNSET:
            field_dict["start_line"] = start_line
        if end_line is not UNSET:
            field_dict["end_line"] = end_line
        if section is not UNSET:
            field_dict["section"] = section

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        path = d.pop("path")

        snapshot_id = UUID(d.pop("snapshot_id"))

        label = d.pop("label")

        start_line = d.pop("start_line", UNSET)

        end_line = d.pop("end_line", UNSET)

        _section = d.pop("section", UNSET)
        section: CodingReferenceSection | Unset
        if isinstance(_section, Unset):
            section = UNSET
        else:
            section = CodingReferenceSection(_section)

        coding_reference = cls(
            path=path,
            snapshot_id=snapshot_id,
            label=label,
            start_line=start_line,
            end_line=end_line,
            section=section,
        )

        return coding_reference
