from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

T = TypeVar("T", bound="CodingAttachment")


@_attrs_define
class CodingAttachment:
    """
    Attributes:
        document_id (UUID):
        label (str):
    """

    document_id: UUID
    label: str

    def to_dict(self) -> dict[str, Any]:
        document_id = str(self.document_id)

        label = self.label

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "document_id": document_id,
                "label": label,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        document_id = UUID(d.pop("document_id"))

        label = d.pop("label")

        coding_attachment = cls(
            document_id=document_id,
            label=label,
        )

        return coding_attachment
