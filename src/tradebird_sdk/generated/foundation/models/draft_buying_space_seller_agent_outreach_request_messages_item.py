from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="DraftBuyingSpaceSellerAgentOutreachRequestMessagesItem")


@_attrs_define
class DraftBuyingSpaceSellerAgentOutreachRequestMessagesItem:
    """
    Attributes:
        buying_space_seller_id (UUID):
        message (str):
    """

    buying_space_seller_id: UUID
    message: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        buying_space_seller_id = str(self.buying_space_seller_id)

        message = self.message

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "buying_space_seller_id": buying_space_seller_id,
                "message": message,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        buying_space_seller_id = UUID(d.pop("buying_space_seller_id"))

        message = d.pop("message")

        draft_buying_space_seller_agent_outreach_request_messages_item = cls(
            buying_space_seller_id=buying_space_seller_id,
            message=message,
        )

        draft_buying_space_seller_agent_outreach_request_messages_item.additional_properties = d
        return draft_buying_space_seller_agent_outreach_request_messages_item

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
