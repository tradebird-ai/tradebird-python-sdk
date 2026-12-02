from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.knowledge_file_role import KnowledgeFileRole
from ..models.knowledge_version_file_object import KnowledgeVersionFileObject
from ..types import UNSET, Unset

T = TypeVar("T", bound="KnowledgeVersionFile")


@_attrs_define
class KnowledgeVersionFile:
    """
    Attributes:
        object_ (KnowledgeVersionFileObject):
        id (UUID):
        knowledge_id (UUID):
        knowledge_version_id (UUID):
        document_id (UUID):
        role (KnowledgeFileRole):
        created_at (datetime.datetime):
        display_name (None | str | Unset):
        mime_type (None | str | Unset):
    """

    object_: KnowledgeVersionFileObject
    id: UUID
    knowledge_id: UUID
    knowledge_version_id: UUID
    document_id: UUID
    role: KnowledgeFileRole
    created_at: datetime.datetime
    display_name: None | str | Unset = UNSET
    mime_type: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.value

        id = str(self.id)

        knowledge_id = str(self.knowledge_id)

        knowledge_version_id = str(self.knowledge_version_id)

        document_id = str(self.document_id)

        role = self.role.value

        created_at = self.created_at.isoformat()

        display_name: None | str | Unset
        if isinstance(self.display_name, Unset):
            display_name = UNSET
        else:
            display_name = self.display_name

        mime_type: None | str | Unset
        if isinstance(self.mime_type, Unset):
            mime_type = UNSET
        else:
            mime_type = self.mime_type

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "id": id,
                "knowledge_id": knowledge_id,
                "knowledge_version_id": knowledge_version_id,
                "document_id": document_id,
                "role": role,
                "created_at": created_at,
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
        object_ = KnowledgeVersionFileObject(d.pop("object"))

        id = UUID(d.pop("id"))

        knowledge_id = UUID(d.pop("knowledge_id"))

        knowledge_version_id = UUID(d.pop("knowledge_version_id"))

        document_id = UUID(d.pop("document_id"))

        role = KnowledgeFileRole(d.pop("role"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        def _parse_display_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        display_name = _parse_display_name(d.pop("display_name", UNSET))

        def _parse_mime_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mime_type = _parse_mime_type(d.pop("mime_type", UNSET))

        knowledge_version_file = cls(
            object_=object_,
            id=id,
            knowledge_id=knowledge_id,
            knowledge_version_id=knowledge_version_id,
            document_id=document_id,
            role=role,
            created_at=created_at,
            display_name=display_name,
            mime_type=mime_type,
        )

        knowledge_version_file.additional_properties = d
        return knowledge_version_file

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
