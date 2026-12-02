from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="SessionContextQuery")


@_attrs_define
class SessionContextQuery:
    """
    Attributes:
        buying_space_id (UUID | Unset):
        query (str | Unset):
        limit (int | Unset):  Default: 20.
        cursor (UUID | Unset):
    """

    buying_space_id: UUID | Unset = UNSET
    query: str | Unset = UNSET
    limit: int | Unset = 20
    cursor: UUID | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        buying_space_id: str | Unset = UNSET
        if not isinstance(self.buying_space_id, Unset):
            buying_space_id = str(self.buying_space_id)

        query = self.query

        limit = self.limit

        cursor: str | Unset = UNSET
        if not isinstance(self.cursor, Unset):
            cursor = str(self.cursor)

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if buying_space_id is not UNSET:
            field_dict["buying_space_id"] = buying_space_id
        if query is not UNSET:
            field_dict["query"] = query
        if limit is not UNSET:
            field_dict["limit"] = limit
        if cursor is not UNSET:
            field_dict["cursor"] = cursor

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _buying_space_id = d.pop("buying_space_id", UNSET)
        buying_space_id: UUID | Unset
        if isinstance(_buying_space_id, Unset):
            buying_space_id = UNSET
        else:
            buying_space_id = UUID(_buying_space_id)

        query = d.pop("query", UNSET)

        limit = d.pop("limit", UNSET)

        _cursor = d.pop("cursor", UNSET)
        cursor: UUID | Unset
        if isinstance(_cursor, Unset):
            cursor = UNSET
        else:
            cursor = UUID(_cursor)

        session_context_query = cls(
            buying_space_id=buying_space_id,
            query=query,
            limit=limit,
            cursor=cursor,
        )

        return session_context_query
