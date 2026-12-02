from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="ReceivedKnowledgeShareQuery")


@_attrs_define
class ReceivedKnowledgeShareQuery:
    """
    Attributes:
        limit (int | Unset):  Default: 20.
        cursor (UUID | Unset):
        session_id (UUID | Unset):
    """

    limit: int | Unset = 20
    cursor: UUID | Unset = UNSET
    session_id: UUID | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        limit = self.limit

        cursor: str | Unset = UNSET
        if not isinstance(self.cursor, Unset):
            cursor = str(self.cursor)

        session_id: str | Unset = UNSET
        if not isinstance(self.session_id, Unset):
            session_id = str(self.session_id)

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if limit is not UNSET:
            field_dict["limit"] = limit
        if cursor is not UNSET:
            field_dict["cursor"] = cursor
        if session_id is not UNSET:
            field_dict["session_id"] = session_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        limit = d.pop("limit", UNSET)

        _cursor = d.pop("cursor", UNSET)
        cursor: UUID | Unset
        if isinstance(_cursor, Unset):
            cursor = UNSET
        else:
            cursor = UUID(_cursor)

        _session_id = d.pop("session_id", UNSET)
        session_id: UUID | Unset
        if isinstance(_session_id, Unset):
            session_id = UNSET
        else:
            session_id = UUID(_session_id)

        received_knowledge_share_query = cls(
            limit=limit,
            cursor=cursor,
            session_id=session_id,
        )

        return received_knowledge_share_query
