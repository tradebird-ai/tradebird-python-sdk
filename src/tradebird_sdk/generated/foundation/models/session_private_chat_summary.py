from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.conversation_scope_kind import ConversationScopeKind
from ..models.session_private_chat_summary_object import SessionPrivateChatSummaryObject
from ..types import UNSET, Unset

T = TypeVar("T", bound="SessionPrivateChatSummary")


@_attrs_define
class SessionPrivateChatSummary:
    """
    Attributes:
        object_ (SessionPrivateChatSummaryObject):
        id (UUID):
        scope_kind (ConversationScopeKind):
        trade_session_id (UUID):
        title (None | str):
        message_count (int):
        created_at (datetime.datetime):
        updated_at (datetime.datetime):
        summary (None | str | Unset):
        last_message_at (datetime.datetime | None | Unset):
        archived_at (datetime.datetime | None | Unset):
    """

    object_: SessionPrivateChatSummaryObject
    id: UUID
    scope_kind: ConversationScopeKind
    trade_session_id: UUID
    title: None | str
    message_count: int
    created_at: datetime.datetime
    updated_at: datetime.datetime
    summary: None | str | Unset = UNSET
    last_message_at: datetime.datetime | None | Unset = UNSET
    archived_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.value

        id = str(self.id)

        scope_kind = self.scope_kind.value

        trade_session_id = str(self.trade_session_id)

        title: None | str
        title = self.title

        message_count = self.message_count

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        summary: None | str | Unset
        if isinstance(self.summary, Unset):
            summary = UNSET
        else:
            summary = self.summary

        last_message_at: None | str | Unset
        if isinstance(self.last_message_at, Unset):
            last_message_at = UNSET
        elif isinstance(self.last_message_at, datetime.datetime):
            last_message_at = self.last_message_at.isoformat()
        else:
            last_message_at = self.last_message_at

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
                "scope_kind": scope_kind,
                "trade_session_id": trade_session_id,
                "title": title,
                "message_count": message_count,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )
        if summary is not UNSET:
            field_dict["summary"] = summary
        if last_message_at is not UNSET:
            field_dict["last_message_at"] = last_message_at
        if archived_at is not UNSET:
            field_dict["archived_at"] = archived_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        object_ = SessionPrivateChatSummaryObject(d.pop("object"))

        id = UUID(d.pop("id"))

        scope_kind = ConversationScopeKind(d.pop("scope_kind"))

        trade_session_id = UUID(d.pop("trade_session_id"))

        def _parse_title(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        title = _parse_title(d.pop("title"))

        message_count = d.pop("message_count")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        def _parse_summary(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        summary = _parse_summary(d.pop("summary", UNSET))

        def _parse_last_message_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_message_at_type_0 = datetime.datetime.fromisoformat(data)

                return last_message_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        last_message_at = _parse_last_message_at(d.pop("last_message_at", UNSET))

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

        session_private_chat_summary = cls(
            object_=object_,
            id=id,
            scope_kind=scope_kind,
            trade_session_id=trade_session_id,
            title=title,
            message_count=message_count,
            created_at=created_at,
            updated_at=updated_at,
            summary=summary,
            last_message_at=last_message_at,
            archived_at=archived_at,
        )

        session_private_chat_summary.additional_properties = d
        return session_private_chat_summary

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
