from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.knowledge_link_target_type import KnowledgeLinkTargetType
from ..types import UNSET, Unset

T = TypeVar("T", bound="KnowledgeQuery")


@_attrs_define
class KnowledgeQuery:
    """
    Attributes:
        query (str | Unset):
        path_prefix (str | Unset):
        exact_path (str | Unset):
        cursor (UUID | Unset):
        limit (int | Unset):  Default: 50.
        include_archived (bool | Unset):  Default: False.
        tag (str | Unset):
        scope_id (UUID | Unset):
        scope_type (KnowledgeLinkTargetType | Unset):
    """

    query: str | Unset = UNSET
    path_prefix: str | Unset = UNSET
    exact_path: str | Unset = UNSET
    cursor: UUID | Unset = UNSET
    limit: int | Unset = 50
    include_archived: bool | Unset = False
    tag: str | Unset = UNSET
    scope_id: UUID | Unset = UNSET
    scope_type: KnowledgeLinkTargetType | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        query = self.query

        path_prefix = self.path_prefix

        exact_path = self.exact_path

        cursor: str | Unset = UNSET
        if not isinstance(self.cursor, Unset):
            cursor = str(self.cursor)

        limit = self.limit

        include_archived = self.include_archived

        tag = self.tag

        scope_id: str | Unset = UNSET
        if not isinstance(self.scope_id, Unset):
            scope_id = str(self.scope_id)

        scope_type: str | Unset = UNSET
        if not isinstance(self.scope_type, Unset):
            scope_type = self.scope_type.value

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if query is not UNSET:
            field_dict["query"] = query
        if path_prefix is not UNSET:
            field_dict["path_prefix"] = path_prefix
        if exact_path is not UNSET:
            field_dict["exact_path"] = exact_path
        if cursor is not UNSET:
            field_dict["cursor"] = cursor
        if limit is not UNSET:
            field_dict["limit"] = limit
        if include_archived is not UNSET:
            field_dict["include_archived"] = include_archived
        if tag is not UNSET:
            field_dict["tag"] = tag
        if scope_id is not UNSET:
            field_dict["scope_id"] = scope_id
        if scope_type is not UNSET:
            field_dict["scope_type"] = scope_type

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        query = d.pop("query", UNSET)

        path_prefix = d.pop("path_prefix", UNSET)

        exact_path = d.pop("exact_path", UNSET)

        _cursor = d.pop("cursor", UNSET)
        cursor: UUID | Unset
        if isinstance(_cursor, Unset):
            cursor = UNSET
        else:
            cursor = UUID(_cursor)

        limit = d.pop("limit", UNSET)

        include_archived = d.pop("include_archived", UNSET)

        tag = d.pop("tag", UNSET)

        _scope_id = d.pop("scope_id", UNSET)
        scope_id: UUID | Unset
        if isinstance(_scope_id, Unset):
            scope_id = UNSET
        else:
            scope_id = UUID(_scope_id)

        _scope_type = d.pop("scope_type", UNSET)
        scope_type: KnowledgeLinkTargetType | Unset
        if isinstance(_scope_type, Unset):
            scope_type = UNSET
        else:
            scope_type = KnowledgeLinkTargetType(_scope_type)

        knowledge_query = cls(
            query=query,
            path_prefix=path_prefix,
            exact_path=exact_path,
            cursor=cursor,
            limit=limit,
            include_archived=include_archived,
            tag=tag,
            scope_id=scope_id,
            scope_type=scope_type,
        )

        return knowledge_query
