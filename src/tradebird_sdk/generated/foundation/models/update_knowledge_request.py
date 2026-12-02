from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.knowledge_node_kind import KnowledgeNodeKind
from ..models.knowledge_record_kind import KnowledgeRecordKind
from ..models.knowledge_root_kind import KnowledgeRootKind
from ..models.knowledge_visibility import KnowledgeVisibility
from ..types import UNSET, Unset

T = TypeVar("T", bound="UpdateKnowledgeRequest")


@_attrs_define
class UpdateKnowledgeRequest:
    """
    Attributes:
        confirm_access_change (bool | Unset): Confirm a move that changes the audience of the complete item, including
            retained history and files.
        root_kind (KnowledgeRootKind | Unset):
        parent_id (UUID | Unset):
        clear_parent_id (bool | Unset):
        node_kind (KnowledgeNodeKind | Unset):
        name (str | Unset):
        title (str | Unset):
        record_kind (KnowledgeRecordKind | Unset):
        visibility (KnowledgeVisibility | Unset):
        archived (bool | Unset): Archive or restore the Knowledge item without changing its content.
        content_summary (str | Unset):
        clear_content_summary (bool | Unset):
        path (str | Unset): Convenience full path for moving or renaming a Knowledge file. The service resolves it into
            root, parent folders, and name.
        clear_path (bool | Unset): Deprecated. Paths are derived from root, parent, and name.
        mime_type (str | Unset):
        clear_mime_type (bool | Unset):
        tags (list[str] | Unset):
        owner_user_id (UUID | Unset):
        clear_owner_user_id (bool | Unset):
    """

    confirm_access_change: bool | Unset = UNSET
    root_kind: KnowledgeRootKind | Unset = UNSET
    parent_id: UUID | Unset = UNSET
    clear_parent_id: bool | Unset = UNSET
    node_kind: KnowledgeNodeKind | Unset = UNSET
    name: str | Unset = UNSET
    title: str | Unset = UNSET
    record_kind: KnowledgeRecordKind | Unset = UNSET
    visibility: KnowledgeVisibility | Unset = UNSET
    archived: bool | Unset = UNSET
    content_summary: str | Unset = UNSET
    clear_content_summary: bool | Unset = UNSET
    path: str | Unset = UNSET
    clear_path: bool | Unset = UNSET
    mime_type: str | Unset = UNSET
    clear_mime_type: bool | Unset = UNSET
    tags: list[str] | Unset = UNSET
    owner_user_id: UUID | Unset = UNSET
    clear_owner_user_id: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        confirm_access_change = self.confirm_access_change

        root_kind: str | Unset = UNSET
        if not isinstance(self.root_kind, Unset):
            root_kind = self.root_kind.value

        parent_id: str | Unset = UNSET
        if not isinstance(self.parent_id, Unset):
            parent_id = str(self.parent_id)

        clear_parent_id = self.clear_parent_id

        node_kind: str | Unset = UNSET
        if not isinstance(self.node_kind, Unset):
            node_kind = self.node_kind.value

        name = self.name

        title = self.title

        record_kind: str | Unset = UNSET
        if not isinstance(self.record_kind, Unset):
            record_kind = self.record_kind.value

        visibility: str | Unset = UNSET
        if not isinstance(self.visibility, Unset):
            visibility = self.visibility.value

        archived = self.archived

        content_summary = self.content_summary

        clear_content_summary = self.clear_content_summary

        path = self.path

        clear_path = self.clear_path

        mime_type = self.mime_type

        clear_mime_type = self.clear_mime_type

        tags: list[str] | Unset = UNSET
        if not isinstance(self.tags, Unset):
            tags = self.tags

        owner_user_id: str | Unset = UNSET
        if not isinstance(self.owner_user_id, Unset):
            owner_user_id = str(self.owner_user_id)

        clear_owner_user_id = self.clear_owner_user_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if confirm_access_change is not UNSET:
            field_dict["confirm_access_change"] = confirm_access_change
        if root_kind is not UNSET:
            field_dict["root_kind"] = root_kind
        if parent_id is not UNSET:
            field_dict["parent_id"] = parent_id
        if clear_parent_id is not UNSET:
            field_dict["clear_parent_id"] = clear_parent_id
        if node_kind is not UNSET:
            field_dict["node_kind"] = node_kind
        if name is not UNSET:
            field_dict["name"] = name
        if title is not UNSET:
            field_dict["title"] = title
        if record_kind is not UNSET:
            field_dict["record_kind"] = record_kind
        if visibility is not UNSET:
            field_dict["visibility"] = visibility
        if archived is not UNSET:
            field_dict["archived"] = archived
        if content_summary is not UNSET:
            field_dict["content_summary"] = content_summary
        if clear_content_summary is not UNSET:
            field_dict["clear_content_summary"] = clear_content_summary
        if path is not UNSET:
            field_dict["path"] = path
        if clear_path is not UNSET:
            field_dict["clear_path"] = clear_path
        if mime_type is not UNSET:
            field_dict["mime_type"] = mime_type
        if clear_mime_type is not UNSET:
            field_dict["clear_mime_type"] = clear_mime_type
        if tags is not UNSET:
            field_dict["tags"] = tags
        if owner_user_id is not UNSET:
            field_dict["owner_user_id"] = owner_user_id
        if clear_owner_user_id is not UNSET:
            field_dict["clear_owner_user_id"] = clear_owner_user_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        confirm_access_change = d.pop("confirm_access_change", UNSET)

        _root_kind = d.pop("root_kind", UNSET)
        root_kind: KnowledgeRootKind | Unset
        if isinstance(_root_kind, Unset):
            root_kind = UNSET
        else:
            root_kind = KnowledgeRootKind(_root_kind)

        _parent_id = d.pop("parent_id", UNSET)
        parent_id: UUID | Unset
        if isinstance(_parent_id, Unset):
            parent_id = UNSET
        else:
            parent_id = UUID(_parent_id)

        clear_parent_id = d.pop("clear_parent_id", UNSET)

        _node_kind = d.pop("node_kind", UNSET)
        node_kind: KnowledgeNodeKind | Unset
        if isinstance(_node_kind, Unset):
            node_kind = UNSET
        else:
            node_kind = KnowledgeNodeKind(_node_kind)

        name = d.pop("name", UNSET)

        title = d.pop("title", UNSET)

        _record_kind = d.pop("record_kind", UNSET)
        record_kind: KnowledgeRecordKind | Unset
        if isinstance(_record_kind, Unset):
            record_kind = UNSET
        else:
            record_kind = KnowledgeRecordKind(_record_kind)

        _visibility = d.pop("visibility", UNSET)
        visibility: KnowledgeVisibility | Unset
        if isinstance(_visibility, Unset):
            visibility = UNSET
        else:
            visibility = KnowledgeVisibility(_visibility)

        archived = d.pop("archived", UNSET)

        content_summary = d.pop("content_summary", UNSET)

        clear_content_summary = d.pop("clear_content_summary", UNSET)

        path = d.pop("path", UNSET)

        clear_path = d.pop("clear_path", UNSET)

        mime_type = d.pop("mime_type", UNSET)

        clear_mime_type = d.pop("clear_mime_type", UNSET)

        tags = cast(list[str], d.pop("tags", UNSET))

        _owner_user_id = d.pop("owner_user_id", UNSET)
        owner_user_id: UUID | Unset
        if isinstance(_owner_user_id, Unset):
            owner_user_id = UNSET
        else:
            owner_user_id = UUID(_owner_user_id)

        clear_owner_user_id = d.pop("clear_owner_user_id", UNSET)

        update_knowledge_request = cls(
            confirm_access_change=confirm_access_change,
            root_kind=root_kind,
            parent_id=parent_id,
            clear_parent_id=clear_parent_id,
            node_kind=node_kind,
            name=name,
            title=title,
            record_kind=record_kind,
            visibility=visibility,
            archived=archived,
            content_summary=content_summary,
            clear_content_summary=clear_content_summary,
            path=path,
            clear_path=clear_path,
            mime_type=mime_type,
            clear_mime_type=clear_mime_type,
            tags=tags,
            owner_user_id=owner_user_id,
            clear_owner_user_id=clear_owner_user_id,
        )

        update_knowledge_request.additional_properties = d
        return update_knowledge_request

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
