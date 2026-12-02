from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.knowledge_file_role import KnowledgeFileRole
from ..types import UNSET, Unset

T = TypeVar("T", bound="KnowledgeFileRef")


@_attrs_define
class KnowledgeFileRef:
    """
    Attributes:
        document_id (UUID):
        role (KnowledgeFileRole):
        display_name (str | Unset):
        mime_type (str | Unset):
    """

    document_id: UUID
    role: KnowledgeFileRole
    display_name: str | Unset = UNSET
    mime_type: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        document_id = str(self.document_id)

        role = self.role.value

        display_name = self.display_name

        mime_type = self.mime_type

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "document_id": document_id,
                "role": role,
            }
        )
        if display_name is not UNSET:
            field_dict["display_name"] = display_name
        if mime_type is not UNSET:
            field_dict["mime_type"] = mime_type

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        document_id = UUID(d.pop("document_id"))

        role = KnowledgeFileRole(d.pop("role"))

        display_name = d.pop("display_name", UNSET)

        mime_type = d.pop("mime_type", UNSET)

        knowledge_file_ref = cls(
            document_id=document_id,
            role=role,
            display_name=display_name,
            mime_type=mime_type,
        )

        knowledge_file_ref.additional_properties = d
        return knowledge_file_ref

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
