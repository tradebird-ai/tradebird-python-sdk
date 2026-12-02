from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.trade_session_summary_actor_kind import TradeSessionSummaryActorKind

T = TypeVar("T", bound="TradeSessionSummaryLatestMessageType0")


@_attrs_define
class TradeSessionSummaryLatestMessageType0:
    """
    Attributes:
        sender_display_name (str):
        sender_kind (TradeSessionSummaryActorKind):
        preview (str):
        created_at (datetime.datetime):
    """

    sender_display_name: str
    sender_kind: TradeSessionSummaryActorKind
    preview: str
    created_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        sender_display_name = self.sender_display_name

        sender_kind = self.sender_kind.value

        preview = self.preview

        created_at = self.created_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "sender_display_name": sender_display_name,
                "sender_kind": sender_kind,
                "preview": preview,
                "created_at": created_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        sender_display_name = d.pop("sender_display_name")

        sender_kind = TradeSessionSummaryActorKind(d.pop("sender_kind"))

        preview = d.pop("preview")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        trade_session_summary_latest_message_type_0 = cls(
            sender_display_name=sender_display_name,
            sender_kind=sender_kind,
            preview=preview,
            created_at=created_at,
        )

        trade_session_summary_latest_message_type_0.additional_properties = d
        return trade_session_summary_latest_message_type_0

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
