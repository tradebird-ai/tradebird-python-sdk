from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.conversation_object import ConversationObject
from ..models.conversation_scope_kind import ConversationScopeKind
from ..models.conversation_title_source import ConversationTitleSource
from ..models.conversation_visibility import ConversationVisibility
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.pending_confirmation import PendingConfirmation


T = TypeVar("T", bound="Conversation")


@_attrs_define
class Conversation:
    """
    Attributes:
        object_ (ConversationObject):
        id (UUID):
        title_source (ConversationTitleSource):
        model_provider (str):
        model (str):
        created_at (datetime.datetime):
        updated_at (datetime.datetime):
        agent_entry_id (UUID | Unset): Published agent entry. New Trade Session advisors default to the company main
            agent; existing conversation ownership is retained.
        buying_space_id (None | Unset | UUID):
        trade_session_id (None | Unset | UUID):
        scope_kind (ConversationScopeKind | Unset):
        visibility (ConversationVisibility | Unset):
        title (None | str | Unset):
        summary (None | str | Unset):
        pending_confirmation (None | PendingConfirmation | Unset):
        archived_at (datetime.datetime | None | Unset):
    """

    object_: ConversationObject
    id: UUID
    title_source: ConversationTitleSource
    model_provider: str
    model: str
    created_at: datetime.datetime
    updated_at: datetime.datetime
    agent_entry_id: UUID | Unset = UNSET
    buying_space_id: None | Unset | UUID = UNSET
    trade_session_id: None | Unset | UUID = UNSET
    scope_kind: ConversationScopeKind | Unset = UNSET
    visibility: ConversationVisibility | Unset = UNSET
    title: None | str | Unset = UNSET
    summary: None | str | Unset = UNSET
    pending_confirmation: None | PendingConfirmation | Unset = UNSET
    archived_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.pending_confirmation import PendingConfirmation  # noqa: PLC0415

        object_ = self.object_.value

        id = str(self.id)

        title_source = self.title_source.value

        model_provider = self.model_provider

        model = self.model

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        agent_entry_id: str | Unset = UNSET
        if not isinstance(self.agent_entry_id, Unset):
            agent_entry_id = str(self.agent_entry_id)

        buying_space_id: None | str | Unset
        if isinstance(self.buying_space_id, Unset):
            buying_space_id = UNSET
        elif isinstance(self.buying_space_id, UUID):
            buying_space_id = str(self.buying_space_id)
        else:
            buying_space_id = self.buying_space_id

        trade_session_id: None | str | Unset
        if isinstance(self.trade_session_id, Unset):
            trade_session_id = UNSET
        elif isinstance(self.trade_session_id, UUID):
            trade_session_id = str(self.trade_session_id)
        else:
            trade_session_id = self.trade_session_id

        scope_kind: str | Unset = UNSET
        if not isinstance(self.scope_kind, Unset):
            scope_kind = self.scope_kind.value

        visibility: str | Unset = UNSET
        if not isinstance(self.visibility, Unset):
            visibility = self.visibility.value

        title: None | str | Unset
        if isinstance(self.title, Unset):
            title = UNSET
        else:
            title = self.title

        summary: None | str | Unset
        if isinstance(self.summary, Unset):
            summary = UNSET
        else:
            summary = self.summary

        pending_confirmation: dict[str, Any] | None | Unset
        if isinstance(self.pending_confirmation, Unset):
            pending_confirmation = UNSET
        elif isinstance(self.pending_confirmation, PendingConfirmation):
            pending_confirmation = self.pending_confirmation.to_dict()
        else:
            pending_confirmation = self.pending_confirmation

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
                "title_source": title_source,
                "model_provider": model_provider,
                "model": model,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )
        if agent_entry_id is not UNSET:
            field_dict["agent_entry_id"] = agent_entry_id
        if buying_space_id is not UNSET:
            field_dict["buying_space_id"] = buying_space_id
        if trade_session_id is not UNSET:
            field_dict["trade_session_id"] = trade_session_id
        if scope_kind is not UNSET:
            field_dict["scope_kind"] = scope_kind
        if visibility is not UNSET:
            field_dict["visibility"] = visibility
        if title is not UNSET:
            field_dict["title"] = title
        if summary is not UNSET:
            field_dict["summary"] = summary
        if pending_confirmation is not UNSET:
            field_dict["pending_confirmation"] = pending_confirmation
        if archived_at is not UNSET:
            field_dict["archived_at"] = archived_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.pending_confirmation import PendingConfirmation  # noqa: PLC0415

        d = dict(src_dict)
        object_ = ConversationObject(d.pop("object"))

        id = UUID(d.pop("id"))

        title_source = ConversationTitleSource(d.pop("title_source"))

        model_provider = d.pop("model_provider")

        model = d.pop("model")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        _agent_entry_id = d.pop("agent_entry_id", UNSET)
        agent_entry_id: UUID | Unset
        if isinstance(_agent_entry_id, Unset):
            agent_entry_id = UNSET
        else:
            agent_entry_id = UUID(_agent_entry_id)

        def _parse_buying_space_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                buying_space_id_type_0 = UUID(data)

                return buying_space_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        buying_space_id = _parse_buying_space_id(d.pop("buying_space_id", UNSET))

        def _parse_trade_session_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                trade_session_id_type_0 = UUID(data)

                return trade_session_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        trade_session_id = _parse_trade_session_id(d.pop("trade_session_id", UNSET))

        _scope_kind = d.pop("scope_kind", UNSET)
        scope_kind: ConversationScopeKind | Unset
        if isinstance(_scope_kind, Unset):
            scope_kind = UNSET
        else:
            scope_kind = ConversationScopeKind(_scope_kind)

        _visibility = d.pop("visibility", UNSET)
        visibility: ConversationVisibility | Unset
        if isinstance(_visibility, Unset):
            visibility = UNSET
        else:
            visibility = ConversationVisibility(_visibility)

        def _parse_title(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        title = _parse_title(d.pop("title", UNSET))

        def _parse_summary(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        summary = _parse_summary(d.pop("summary", UNSET))

        def _parse_pending_confirmation(data: object) -> None | PendingConfirmation | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                pending_confirmation_type_1 = PendingConfirmation.from_dict(data)

                return pending_confirmation_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PendingConfirmation | Unset, data)

        pending_confirmation = _parse_pending_confirmation(d.pop("pending_confirmation", UNSET))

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

        conversation = cls(
            object_=object_,
            id=id,
            title_source=title_source,
            model_provider=model_provider,
            model=model,
            created_at=created_at,
            updated_at=updated_at,
            agent_entry_id=agent_entry_id,
            buying_space_id=buying_space_id,
            trade_session_id=trade_session_id,
            scope_kind=scope_kind,
            visibility=visibility,
            title=title,
            summary=summary,
            pending_confirmation=pending_confirmation,
            archived_at=archived_at,
        )

        conversation.additional_properties = d
        return conversation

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
