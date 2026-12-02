from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.knowledge_content_kind import KnowledgeContentKind
from ..models.knowledge_created_by_kind import KnowledgeCreatedByKind
from ..models.knowledge_version_object import KnowledgeVersionObject
from ..models.knowledge_visibility import KnowledgeVisibility
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.knowledge_version_file import KnowledgeVersionFile
    from ..models.knowledge_version_structured_data import KnowledgeVersionStructuredData


T = TypeVar("T", bound="KnowledgeVersion")


@_attrs_define
class KnowledgeVersion:
    """
    Attributes:
        object_ (KnowledgeVersionObject):
        id (UUID):
        knowledge_id (UUID):
        version_number (int):
        body_markdown (str):
        structured_data (KnowledgeVersionStructuredData):
        content_kind (KnowledgeContentKind):
        visibility (KnowledgeVisibility):
        created_by_kind (KnowledgeCreatedByKind):
        created_at (datetime.datetime):
        content_summary (None | str | Unset):
        change_summary (None | str | Unset):
        based_on_version_id (None | Unset | UUID):
        created_by_user_id (None | Unset | UUID):
        files (list[KnowledgeVersionFile] | Unset):
    """

    object_: KnowledgeVersionObject
    id: UUID
    knowledge_id: UUID
    version_number: int
    body_markdown: str
    structured_data: KnowledgeVersionStructuredData
    content_kind: KnowledgeContentKind
    visibility: KnowledgeVisibility
    created_by_kind: KnowledgeCreatedByKind
    created_at: datetime.datetime
    content_summary: None | str | Unset = UNSET
    change_summary: None | str | Unset = UNSET
    based_on_version_id: None | Unset | UUID = UNSET
    created_by_user_id: None | Unset | UUID = UNSET
    files: list[KnowledgeVersionFile] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.value

        id = str(self.id)

        knowledge_id = str(self.knowledge_id)

        version_number = self.version_number

        body_markdown = self.body_markdown

        structured_data = self.structured_data.to_dict()

        content_kind = self.content_kind.value

        visibility = self.visibility.value

        created_by_kind = self.created_by_kind.value

        created_at = self.created_at.isoformat()

        content_summary: None | str | Unset
        if isinstance(self.content_summary, Unset):
            content_summary = UNSET
        else:
            content_summary = self.content_summary

        change_summary: None | str | Unset
        if isinstance(self.change_summary, Unset):
            change_summary = UNSET
        else:
            change_summary = self.change_summary

        based_on_version_id: None | str | Unset
        if isinstance(self.based_on_version_id, Unset):
            based_on_version_id = UNSET
        elif isinstance(self.based_on_version_id, UUID):
            based_on_version_id = str(self.based_on_version_id)
        else:
            based_on_version_id = self.based_on_version_id

        created_by_user_id: None | str | Unset
        if isinstance(self.created_by_user_id, Unset):
            created_by_user_id = UNSET
        elif isinstance(self.created_by_user_id, UUID):
            created_by_user_id = str(self.created_by_user_id)
        else:
            created_by_user_id = self.created_by_user_id

        files: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.files, Unset):
            files = []
            for files_item_data in self.files:
                files_item = files_item_data.to_dict()
                files.append(files_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "id": id,
                "knowledge_id": knowledge_id,
                "version_number": version_number,
                "body_markdown": body_markdown,
                "structured_data": structured_data,
                "content_kind": content_kind,
                "visibility": visibility,
                "created_by_kind": created_by_kind,
                "created_at": created_at,
            }
        )
        if content_summary is not UNSET:
            field_dict["content_summary"] = content_summary
        if change_summary is not UNSET:
            field_dict["change_summary"] = change_summary
        if based_on_version_id is not UNSET:
            field_dict["based_on_version_id"] = based_on_version_id
        if created_by_user_id is not UNSET:
            field_dict["created_by_user_id"] = created_by_user_id
        if files is not UNSET:
            field_dict["files"] = files

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.knowledge_version_file import KnowledgeVersionFile  # noqa: PLC0415
        from ..models.knowledge_version_structured_data import (
            KnowledgeVersionStructuredData,  # noqa: PLC0415
        )

        d = dict(src_dict)
        object_ = KnowledgeVersionObject(d.pop("object"))

        id = UUID(d.pop("id"))

        knowledge_id = UUID(d.pop("knowledge_id"))

        version_number = d.pop("version_number")

        body_markdown = d.pop("body_markdown")

        structured_data = KnowledgeVersionStructuredData.from_dict(d.pop("structured_data"))

        content_kind = KnowledgeContentKind(d.pop("content_kind"))

        visibility = KnowledgeVisibility(d.pop("visibility"))

        created_by_kind = KnowledgeCreatedByKind(d.pop("created_by_kind"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        def _parse_content_summary(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        content_summary = _parse_content_summary(d.pop("content_summary", UNSET))

        def _parse_change_summary(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        change_summary = _parse_change_summary(d.pop("change_summary", UNSET))

        def _parse_based_on_version_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                based_on_version_id_type_0 = UUID(data)

                return based_on_version_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        based_on_version_id = _parse_based_on_version_id(d.pop("based_on_version_id", UNSET))

        def _parse_created_by_user_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                created_by_user_id_type_0 = UUID(data)

                return created_by_user_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        created_by_user_id = _parse_created_by_user_id(d.pop("created_by_user_id", UNSET))

        _files = d.pop("files", UNSET)
        files: list[KnowledgeVersionFile] | Unset = UNSET
        if _files is not UNSET:
            files = []
            for files_item_data in _files:
                files_item = KnowledgeVersionFile.from_dict(files_item_data)

                files.append(files_item)

        knowledge_version = cls(
            object_=object_,
            id=id,
            knowledge_id=knowledge_id,
            version_number=version_number,
            body_markdown=body_markdown,
            structured_data=structured_data,
            content_kind=content_kind,
            visibility=visibility,
            created_by_kind=created_by_kind,
            created_at=created_at,
            content_summary=content_summary,
            change_summary=change_summary,
            based_on_version_id=based_on_version_id,
            created_by_user_id=created_by_user_id,
            files=files,
        )

        knowledge_version.additional_properties = d
        return knowledge_version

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
