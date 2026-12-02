from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ApprovalShareKnowledgeRecipientRequest")


@_attrs_define
class ApprovalShareKnowledgeRecipientRequest:
    """
    Attributes:
        recipient_tenant_id (UUID):
        trade_session_id (None | Unset | UUID):
    """

    recipient_tenant_id: UUID
    trade_session_id: None | Unset | UUID = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        recipient_tenant_id = str(self.recipient_tenant_id)

        trade_session_id: None | str | Unset
        if isinstance(self.trade_session_id, Unset):
            trade_session_id = UNSET
        elif isinstance(self.trade_session_id, UUID):
            trade_session_id = str(self.trade_session_id)
        else:
            trade_session_id = self.trade_session_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "recipient_tenant_id": recipient_tenant_id,
            }
        )
        if trade_session_id is not UNSET:
            field_dict["trade_session_id"] = trade_session_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        recipient_tenant_id = UUID(d.pop("recipient_tenant_id"))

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

        approval_share_knowledge_recipient_request = cls(
            recipient_tenant_id=recipient_tenant_id,
            trade_session_id=trade_session_id,
        )

        approval_share_knowledge_recipient_request.additional_properties = d
        return approval_share_knowledge_recipient_request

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
