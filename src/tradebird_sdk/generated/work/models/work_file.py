from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="WorkFile")


@_attrs_define
class WorkFile:
    """
    Attributes:
        id (UUID):
        name (str):
        sha256 (str):
        size_bytes (int):
        created_at (datetime.datetime):
        document_id (UUID | Unset): Retained delivered result. Access remains scoped to this work and its sources.
    """

    id: UUID
    name: str
    sha256: str
    size_bytes: int
    created_at: datetime.datetime
    document_id: UUID | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        name = self.name

        sha256 = self.sha256

        size_bytes = self.size_bytes

        created_at = self.created_at.isoformat()

        document_id: str | Unset = UNSET
        if not isinstance(self.document_id, Unset):
            document_id = str(self.document_id)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "name": name,
                "sha256": sha256,
                "size_bytes": size_bytes,
                "created_at": created_at,
            }
        )
        if document_id is not UNSET:
            field_dict["document_id"] = document_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        name = d.pop("name")

        sha256 = d.pop("sha256")

        size_bytes = d.pop("size_bytes")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        _document_id = d.pop("document_id", UNSET)
        document_id: UUID | Unset
        if isinstance(_document_id, Unset):
            document_id = UNSET
        else:
            document_id = UUID(_document_id)

        work_file = cls(
            id=id,
            name=name,
            sha256=sha256,
            size_bytes=size_bytes,
            created_at=created_at,
            document_id=document_id,
        )

        return work_file
