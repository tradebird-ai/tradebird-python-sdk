from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.knowledge_content_kind import KnowledgeContentKind
from ..models.knowledge_created_by_kind import KnowledgeCreatedByKind
from ..models.knowledge_node_kind import KnowledgeNodeKind
from ..models.knowledge_object import KnowledgeObject
from ..models.knowledge_record_kind import KnowledgeRecordKind
from ..models.knowledge_root_kind import KnowledgeRootKind
from ..models.knowledge_visibility import KnowledgeVisibility
from ..types import UNSET, Unset

T = TypeVar("T", bound="Knowledge")


@_attrs_define
class Knowledge:
    """
    Attributes:
        object_ (KnowledgeObject):
        id (UUID):
        root_kind (KnowledgeRootKind):
        node_kind (KnowledgeNodeKind):
        name (str):
        title (str):
        content_kind (KnowledgeContentKind):
        record_kind (KnowledgeRecordKind):
        visibility (KnowledgeVisibility):
        tags (list[str]):
        created_by_kind (KnowledgeCreatedByKind):
        created_at (datetime.datetime):
        updated_at (datetime.datetime):
        parent_id (None | Unset | UUID):
        content_summary (None | str | Unset):
        path (None | str | Unset): Runtime-derived full path, including the root.
        mime_type (None | str | Unset):
        owner_user_id (None | Unset | UUID):
        created_by_user_id (None | Unset | UUID):
        ready_version_id (None | Unset | UUID): Latest successfully processed source version; may lag the latest save.
        current_version_id (None | Unset | UUID):
        source_conversation_id (None | Unset | UUID):
        archived_at (datetime.datetime | None | Unset):
    """

    object_: KnowledgeObject
    id: UUID
    root_kind: KnowledgeRootKind
    node_kind: KnowledgeNodeKind
    name: str
    title: str
    content_kind: KnowledgeContentKind
    record_kind: KnowledgeRecordKind
    visibility: KnowledgeVisibility
    tags: list[str]
    created_by_kind: KnowledgeCreatedByKind
    created_at: datetime.datetime
    updated_at: datetime.datetime
    parent_id: None | Unset | UUID = UNSET
    content_summary: None | str | Unset = UNSET
    path: None | str | Unset = UNSET
    mime_type: None | str | Unset = UNSET
    owner_user_id: None | Unset | UUID = UNSET
    created_by_user_id: None | Unset | UUID = UNSET
    ready_version_id: None | Unset | UUID = UNSET
    current_version_id: None | Unset | UUID = UNSET
    source_conversation_id: None | Unset | UUID = UNSET
    archived_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.value

        id = str(self.id)

        root_kind = self.root_kind.value

        node_kind = self.node_kind.value

        name = self.name

        title = self.title

        content_kind = self.content_kind.value

        record_kind = self.record_kind.value

        visibility = self.visibility.value

        tags = self.tags

        created_by_kind = self.created_by_kind.value

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        parent_id: None | str | Unset
        if isinstance(self.parent_id, Unset):
            parent_id = UNSET
        elif isinstance(self.parent_id, UUID):
            parent_id = str(self.parent_id)
        else:
            parent_id = self.parent_id

        content_summary: None | str | Unset
        if isinstance(self.content_summary, Unset):
            content_summary = UNSET
        else:
            content_summary = self.content_summary

        path: None | str | Unset
        if isinstance(self.path, Unset):
            path = UNSET
        else:
            path = self.path

        mime_type: None | str | Unset
        if isinstance(self.mime_type, Unset):
            mime_type = UNSET
        else:
            mime_type = self.mime_type

        owner_user_id: None | str | Unset
        if isinstance(self.owner_user_id, Unset):
            owner_user_id = UNSET
        elif isinstance(self.owner_user_id, UUID):
            owner_user_id = str(self.owner_user_id)
        else:
            owner_user_id = self.owner_user_id

        created_by_user_id: None | str | Unset
        if isinstance(self.created_by_user_id, Unset):
            created_by_user_id = UNSET
        elif isinstance(self.created_by_user_id, UUID):
            created_by_user_id = str(self.created_by_user_id)
        else:
            created_by_user_id = self.created_by_user_id

        ready_version_id: None | str | Unset
        if isinstance(self.ready_version_id, Unset):
            ready_version_id = UNSET
        elif isinstance(self.ready_version_id, UUID):
            ready_version_id = str(self.ready_version_id)
        else:
            ready_version_id = self.ready_version_id

        current_version_id: None | str | Unset
        if isinstance(self.current_version_id, Unset):
            current_version_id = UNSET
        elif isinstance(self.current_version_id, UUID):
            current_version_id = str(self.current_version_id)
        else:
            current_version_id = self.current_version_id

        source_conversation_id: None | str | Unset
        if isinstance(self.source_conversation_id, Unset):
            source_conversation_id = UNSET
        elif isinstance(self.source_conversation_id, UUID):
            source_conversation_id = str(self.source_conversation_id)
        else:
            source_conversation_id = self.source_conversation_id

        archived_at: None | str | Unset
        if isinstance(self.archived_at, Unset):
            archived_at = UNSET
        elif isinstance(self.archived_at, datetime.datetime):
            archived_at = self.archived_at.isoformat()
        else:
            archived_at = self.archived_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "id": id,
                "root_kind": root_kind,
                "node_kind": node_kind,
                "name": name,
                "title": title,
                "content_kind": content_kind,
                "record_kind": record_kind,
                "visibility": visibility,
                "tags": tags,
                "created_by_kind": created_by_kind,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )
        if parent_id is not UNSET:
            field_dict["parent_id"] = parent_id
        if content_summary is not UNSET:
            field_dict["content_summary"] = content_summary
        if path is not UNSET:
            field_dict["path"] = path
        if mime_type is not UNSET:
            field_dict["mime_type"] = mime_type
        if owner_user_id is not UNSET:
            field_dict["owner_user_id"] = owner_user_id
        if created_by_user_id is not UNSET:
            field_dict["created_by_user_id"] = created_by_user_id
        if ready_version_id is not UNSET:
            field_dict["ready_version_id"] = ready_version_id
        if current_version_id is not UNSET:
            field_dict["current_version_id"] = current_version_id
        if source_conversation_id is not UNSET:
            field_dict["source_conversation_id"] = source_conversation_id
        if archived_at is not UNSET:
            field_dict["archived_at"] = archived_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        object_ = KnowledgeObject(d.pop("object"))

        id = UUID(d.pop("id"))

        root_kind = KnowledgeRootKind(d.pop("root_kind"))

        node_kind = KnowledgeNodeKind(d.pop("node_kind"))

        name = d.pop("name")

        title = d.pop("title")

        content_kind = KnowledgeContentKind(d.pop("content_kind"))

        record_kind = KnowledgeRecordKind(d.pop("record_kind"))

        visibility = KnowledgeVisibility(d.pop("visibility"))

        tags = cast(list[str], d.pop("tags"))

        created_by_kind = KnowledgeCreatedByKind(d.pop("created_by_kind"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        def _parse_parent_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                parent_id_type_0 = UUID(data)

                return parent_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        parent_id = _parse_parent_id(d.pop("parent_id", UNSET))

        def _parse_content_summary(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        content_summary = _parse_content_summary(d.pop("content_summary", UNSET))

        def _parse_path(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        path = _parse_path(d.pop("path", UNSET))

        def _parse_mime_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mime_type = _parse_mime_type(d.pop("mime_type", UNSET))

        def _parse_owner_user_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                owner_user_id_type_0 = UUID(data)

                return owner_user_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        owner_user_id = _parse_owner_user_id(d.pop("owner_user_id", UNSET))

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

        def _parse_ready_version_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                ready_version_id_type_0 = UUID(data)

                return ready_version_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        ready_version_id = _parse_ready_version_id(d.pop("ready_version_id", UNSET))

        def _parse_current_version_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                current_version_id_type_0 = UUID(data)

                return current_version_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        current_version_id = _parse_current_version_id(d.pop("current_version_id", UNSET))

        def _parse_source_conversation_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                source_conversation_id_type_0 = UUID(data)

                return source_conversation_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        source_conversation_id = _parse_source_conversation_id(
            d.pop("source_conversation_id", UNSET)
        )

        def _parse_archived_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                archived_at_type_0 = datetime.datetime.fromisoformat(data)

                return archived_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        archived_at = _parse_archived_at(d.pop("archived_at", UNSET))

        knowledge = cls(
            object_=object_,
            id=id,
            root_kind=root_kind,
            node_kind=node_kind,
            name=name,
            title=title,
            content_kind=content_kind,
            record_kind=record_kind,
            visibility=visibility,
            tags=tags,
            created_by_kind=created_by_kind,
            created_at=created_at,
            updated_at=updated_at,
            parent_id=parent_id,
            content_summary=content_summary,
            path=path,
            mime_type=mime_type,
            owner_user_id=owner_user_id,
            created_by_user_id=created_by_user_id,
            ready_version_id=ready_version_id,
            current_version_id=current_version_id,
            source_conversation_id=source_conversation_id,
            archived_at=archived_at,
        )

        knowledge.additional_properties = d
        return knowledge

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
