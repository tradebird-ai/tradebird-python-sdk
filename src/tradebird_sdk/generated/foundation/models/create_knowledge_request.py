from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.knowledge_content_kind import KnowledgeContentKind
from ..models.knowledge_node_kind import KnowledgeNodeKind
from ..models.knowledge_record_kind import KnowledgeRecordKind
from ..models.knowledge_root_kind import KnowledgeRootKind
from ..models.knowledge_visibility import KnowledgeVisibility
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.create_knowledge_request_structured_data import (
        CreateKnowledgeRequestStructuredData,
    )
    from ..models.knowledge_file_ref import KnowledgeFileRef
    from ..models.knowledge_scope import KnowledgeScope
    from ..models.knowledge_source_ref import KnowledgeSourceRef


T = TypeVar("T", bound="CreateKnowledgeRequest")


@_attrs_define
class CreateKnowledgeRequest:
    """
    Attributes:
        title (str):
        content_kind (KnowledgeContentKind):
        root_kind (KnowledgeRootKind | Unset):
        parent_id (UUID | Unset):
        node_kind (KnowledgeNodeKind | Unset):
        name (str | Unset):
        record_kind (KnowledgeRecordKind | Unset):
        visibility (KnowledgeVisibility | Unset):
        content_summary (str | Unset):
        path (str | Unset): Convenience full path for creating or moving a Knowledge file. The service resolves it into
            root, parent folders, and name.
        mime_type (str | Unset):
        tags (list[str] | Unset):
        owner_user_id (UUID | Unset):
        source_conversation_id (UUID | Unset):
        body_markdown (str | Unset):
        structured_data (CreateKnowledgeRequestStructuredData | Unset):
        scope_refs (list[KnowledgeScope] | Unset):
        file_refs (list[KnowledgeFileRef] | Unset):
        source_refs (list[KnowledgeSourceRef] | Unset):
    """

    title: str
    content_kind: KnowledgeContentKind
    root_kind: KnowledgeRootKind | Unset = UNSET
    parent_id: UUID | Unset = UNSET
    node_kind: KnowledgeNodeKind | Unset = UNSET
    name: str | Unset = UNSET
    record_kind: KnowledgeRecordKind | Unset = UNSET
    visibility: KnowledgeVisibility | Unset = UNSET
    content_summary: str | Unset = UNSET
    path: str | Unset = UNSET
    mime_type: str | Unset = UNSET
    tags: list[str] | Unset = UNSET
    owner_user_id: UUID | Unset = UNSET
    source_conversation_id: UUID | Unset = UNSET
    body_markdown: str | Unset = UNSET
    structured_data: CreateKnowledgeRequestStructuredData | Unset = UNSET
    scope_refs: list[KnowledgeScope] | Unset = UNSET
    file_refs: list[KnowledgeFileRef] | Unset = UNSET
    source_refs: list[KnowledgeSourceRef] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        title = self.title

        content_kind = self.content_kind.value

        root_kind: str | Unset = UNSET
        if not isinstance(self.root_kind, Unset):
            root_kind = self.root_kind.value

        parent_id: str | Unset = UNSET
        if not isinstance(self.parent_id, Unset):
            parent_id = str(self.parent_id)

        node_kind: str | Unset = UNSET
        if not isinstance(self.node_kind, Unset):
            node_kind = self.node_kind.value

        name = self.name

        record_kind: str | Unset = UNSET
        if not isinstance(self.record_kind, Unset):
            record_kind = self.record_kind.value

        visibility: str | Unset = UNSET
        if not isinstance(self.visibility, Unset):
            visibility = self.visibility.value

        content_summary = self.content_summary

        path = self.path

        mime_type = self.mime_type

        tags: list[str] | Unset = UNSET
        if not isinstance(self.tags, Unset):
            tags = self.tags

        owner_user_id: str | Unset = UNSET
        if not isinstance(self.owner_user_id, Unset):
            owner_user_id = str(self.owner_user_id)

        source_conversation_id: str | Unset = UNSET
        if not isinstance(self.source_conversation_id, Unset):
            source_conversation_id = str(self.source_conversation_id)

        body_markdown = self.body_markdown

        structured_data: dict[str, Any] | Unset = UNSET
        if not isinstance(self.structured_data, Unset):
            structured_data = self.structured_data.to_dict()

        scope_refs: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.scope_refs, Unset):
            scope_refs = []
            for scope_refs_item_data in self.scope_refs:
                scope_refs_item = scope_refs_item_data.to_dict()
                scope_refs.append(scope_refs_item)

        file_refs: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.file_refs, Unset):
            file_refs = []
            for file_refs_item_data in self.file_refs:
                file_refs_item = file_refs_item_data.to_dict()
                file_refs.append(file_refs_item)

        source_refs: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.source_refs, Unset):
            source_refs = []
            for source_refs_item_data in self.source_refs:
                source_refs_item = source_refs_item_data.to_dict()
                source_refs.append(source_refs_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "title": title,
                "content_kind": content_kind,
            }
        )
        if root_kind is not UNSET:
            field_dict["root_kind"] = root_kind
        if parent_id is not UNSET:
            field_dict["parent_id"] = parent_id
        if node_kind is not UNSET:
            field_dict["node_kind"] = node_kind
        if name is not UNSET:
            field_dict["name"] = name
        if record_kind is not UNSET:
            field_dict["record_kind"] = record_kind
        if visibility is not UNSET:
            field_dict["visibility"] = visibility
        if content_summary is not UNSET:
            field_dict["content_summary"] = content_summary
        if path is not UNSET:
            field_dict["path"] = path
        if mime_type is not UNSET:
            field_dict["mime_type"] = mime_type
        if tags is not UNSET:
            field_dict["tags"] = tags
        if owner_user_id is not UNSET:
            field_dict["owner_user_id"] = owner_user_id
        if source_conversation_id is not UNSET:
            field_dict["source_conversation_id"] = source_conversation_id
        if body_markdown is not UNSET:
            field_dict["body_markdown"] = body_markdown
        if structured_data is not UNSET:
            field_dict["structured_data"] = structured_data
        if scope_refs is not UNSET:
            field_dict["scope_refs"] = scope_refs
        if file_refs is not UNSET:
            field_dict["file_refs"] = file_refs
        if source_refs is not UNSET:
            field_dict["source_refs"] = source_refs

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.create_knowledge_request_structured_data import (
            CreateKnowledgeRequestStructuredData,  # noqa: PLC0415
        )
        from ..models.knowledge_file_ref import KnowledgeFileRef  # noqa: PLC0415
        from ..models.knowledge_scope import KnowledgeScope  # noqa: PLC0415
        from ..models.knowledge_source_ref import KnowledgeSourceRef  # noqa: PLC0415

        d = dict(src_dict)
        title = d.pop("title")

        content_kind = KnowledgeContentKind(d.pop("content_kind"))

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

        _node_kind = d.pop("node_kind", UNSET)
        node_kind: KnowledgeNodeKind | Unset
        if isinstance(_node_kind, Unset):
            node_kind = UNSET
        else:
            node_kind = KnowledgeNodeKind(_node_kind)

        name = d.pop("name", UNSET)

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

        content_summary = d.pop("content_summary", UNSET)

        path = d.pop("path", UNSET)

        mime_type = d.pop("mime_type", UNSET)

        tags = cast(list[str], d.pop("tags", UNSET))

        _owner_user_id = d.pop("owner_user_id", UNSET)
        owner_user_id: UUID | Unset
        if isinstance(_owner_user_id, Unset):
            owner_user_id = UNSET
        else:
            owner_user_id = UUID(_owner_user_id)

        _source_conversation_id = d.pop("source_conversation_id", UNSET)
        source_conversation_id: UUID | Unset
        if isinstance(_source_conversation_id, Unset):
            source_conversation_id = UNSET
        else:
            source_conversation_id = UUID(_source_conversation_id)

        body_markdown = d.pop("body_markdown", UNSET)

        _structured_data = d.pop("structured_data", UNSET)
        structured_data: CreateKnowledgeRequestStructuredData | Unset
        if isinstance(_structured_data, Unset):
            structured_data = UNSET
        else:
            structured_data = CreateKnowledgeRequestStructuredData.from_dict(_structured_data)

        _scope_refs = d.pop("scope_refs", UNSET)
        scope_refs: list[KnowledgeScope] | Unset = UNSET
        if _scope_refs is not UNSET:
            scope_refs = []
            for scope_refs_item_data in _scope_refs:
                scope_refs_item = KnowledgeScope.from_dict(scope_refs_item_data)

                scope_refs.append(scope_refs_item)

        _file_refs = d.pop("file_refs", UNSET)
        file_refs: list[KnowledgeFileRef] | Unset = UNSET
        if _file_refs is not UNSET:
            file_refs = []
            for file_refs_item_data in _file_refs:
                file_refs_item = KnowledgeFileRef.from_dict(file_refs_item_data)

                file_refs.append(file_refs_item)

        _source_refs = d.pop("source_refs", UNSET)
        source_refs: list[KnowledgeSourceRef] | Unset = UNSET
        if _source_refs is not UNSET:
            source_refs = []
            for source_refs_item_data in _source_refs:
                source_refs_item = KnowledgeSourceRef.from_dict(source_refs_item_data)

                source_refs.append(source_refs_item)

        create_knowledge_request = cls(
            title=title,
            content_kind=content_kind,
            root_kind=root_kind,
            parent_id=parent_id,
            node_kind=node_kind,
            name=name,
            record_kind=record_kind,
            visibility=visibility,
            content_summary=content_summary,
            path=path,
            mime_type=mime_type,
            tags=tags,
            owner_user_id=owner_user_id,
            source_conversation_id=source_conversation_id,
            body_markdown=body_markdown,
            structured_data=structured_data,
            scope_refs=scope_refs,
            file_refs=file_refs,
            source_refs=source_refs,
        )

        create_knowledge_request.additional_properties = d
        return create_knowledge_request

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
