from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.conversation_visibility import ConversationVisibility
from ..types import UNSET, Unset

T = TypeVar("T", bound="UpdateConversationRequest")


@_attrs_define
class UpdateConversationRequest:
    """
    Attributes:
        title (str | Unset):
        visibility (ConversationVisibility | Unset):
        buying_space_id (UUID | Unset):
        clear_buying_space_id (bool | Unset): Set to true to remove buying space association.
        trade_session_id (UUID | Unset):
        clear_trade_session_id (bool | Unset): Set to true to remove trade session association.
        model_provider (str | Unset):
        model (str | Unset):
    """

    title: str | Unset = UNSET
    visibility: ConversationVisibility | Unset = UNSET
    buying_space_id: UUID | Unset = UNSET
    clear_buying_space_id: bool | Unset = UNSET
    trade_session_id: UUID | Unset = UNSET
    clear_trade_session_id: bool | Unset = UNSET
    model_provider: str | Unset = UNSET
    model: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        title = self.title

        visibility: str | Unset = UNSET
        if not isinstance(self.visibility, Unset):
            visibility = self.visibility.value

        buying_space_id: str | Unset = UNSET
        if not isinstance(self.buying_space_id, Unset):
            buying_space_id = str(self.buying_space_id)

        clear_buying_space_id = self.clear_buying_space_id

        trade_session_id: str | Unset = UNSET
        if not isinstance(self.trade_session_id, Unset):
            trade_session_id = str(self.trade_session_id)

        clear_trade_session_id = self.clear_trade_session_id

        model_provider = self.model_provider

        model = self.model

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if title is not UNSET:
            field_dict["title"] = title
        if visibility is not UNSET:
            field_dict["visibility"] = visibility
        if buying_space_id is not UNSET:
            field_dict["buying_space_id"] = buying_space_id
        if clear_buying_space_id is not UNSET:
            field_dict["clear_buying_space_id"] = clear_buying_space_id
        if trade_session_id is not UNSET:
            field_dict["trade_session_id"] = trade_session_id
        if clear_trade_session_id is not UNSET:
            field_dict["clear_trade_session_id"] = clear_trade_session_id
        if model_provider is not UNSET:
            field_dict["model_provider"] = model_provider
        if model is not UNSET:
            field_dict["model"] = model

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        title = d.pop("title", UNSET)

        _visibility = d.pop("visibility", UNSET)
        visibility: ConversationVisibility | Unset
        if isinstance(_visibility, Unset):
            visibility = UNSET
        else:
            visibility = ConversationVisibility(_visibility)

        _buying_space_id = d.pop("buying_space_id", UNSET)
        buying_space_id: UUID | Unset
        if isinstance(_buying_space_id, Unset):
            buying_space_id = UNSET
        else:
            buying_space_id = UUID(_buying_space_id)

        clear_buying_space_id = d.pop("clear_buying_space_id", UNSET)

        _trade_session_id = d.pop("trade_session_id", UNSET)
        trade_session_id: UUID | Unset
        if isinstance(_trade_session_id, Unset):
            trade_session_id = UNSET
        else:
            trade_session_id = UUID(_trade_session_id)

        clear_trade_session_id = d.pop("clear_trade_session_id", UNSET)

        model_provider = d.pop("model_provider", UNSET)

        model = d.pop("model", UNSET)

        update_conversation_request = cls(
            title=title,
            visibility=visibility,
            buying_space_id=buying_space_id,
            clear_buying_space_id=clear_buying_space_id,
            trade_session_id=trade_session_id,
            clear_trade_session_id=clear_trade_session_id,
            model_provider=model_provider,
            model=model,
        )

        update_conversation_request.additional_properties = d
        return update_conversation_request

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
