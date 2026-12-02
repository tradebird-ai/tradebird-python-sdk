from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

T = TypeVar("T", bound="WorkSourceEvidence")


@_attrs_define
class WorkSourceEvidence:
    """
    Attributes:
        id (UUID):
        source_id (UUID):
        version_id (UUID):
    """

    id: UUID
    source_id: UUID
    version_id: UUID

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        source_id = str(self.source_id)

        version_id = str(self.version_id)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "source_id": source_id,
                "version_id": version_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        source_id = UUID(d.pop("source_id"))

        version_id = UUID(d.pop("version_id"))

        work_source_evidence = cls(
            id=id,
            source_id=source_id,
            version_id=version_id,
        )

        return work_source_evidence
