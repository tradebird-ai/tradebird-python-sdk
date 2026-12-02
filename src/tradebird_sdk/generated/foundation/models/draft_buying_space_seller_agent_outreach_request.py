from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.draft_buying_space_seller_agent_outreach_request_messages_item import (
        DraftBuyingSpaceSellerAgentOutreachRequestMessagesItem,
    )


T = TypeVar("T", bound="DraftBuyingSpaceSellerAgentOutreachRequest")


@_attrs_define
class DraftBuyingSpaceSellerAgentOutreachRequest:
    """
    Attributes:
        messages (list[DraftBuyingSpaceSellerAgentOutreachRequestMessagesItem] | Unset): Exact private drafts authored
            by the buyer agent, one per explicitly selected supplier. Preparing these messages never sends them.
        buying_space_seller_ids (list[UUID] | Unset):
        buyer_instruction (str | Unset):
        max_sellers (int | Unset):
        conversation_id (UUID | Unset):
        parent_run_id (UUID | Unset):
    """

    messages: list[DraftBuyingSpaceSellerAgentOutreachRequestMessagesItem] | Unset = UNSET
    buying_space_seller_ids: list[UUID] | Unset = UNSET
    buyer_instruction: str | Unset = UNSET
    max_sellers: int | Unset = UNSET
    conversation_id: UUID | Unset = UNSET
    parent_run_id: UUID | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        messages: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.messages, Unset):
            messages = []
            for messages_item_data in self.messages:
                messages_item = messages_item_data.to_dict()
                messages.append(messages_item)

        buying_space_seller_ids: list[str] | Unset = UNSET
        if not isinstance(self.buying_space_seller_ids, Unset):
            buying_space_seller_ids = []
            for buying_space_seller_ids_item_data in self.buying_space_seller_ids:
                buying_space_seller_ids_item = str(buying_space_seller_ids_item_data)
                buying_space_seller_ids.append(buying_space_seller_ids_item)

        buyer_instruction = self.buyer_instruction

        max_sellers = self.max_sellers

        conversation_id: str | Unset = UNSET
        if not isinstance(self.conversation_id, Unset):
            conversation_id = str(self.conversation_id)

        parent_run_id: str | Unset = UNSET
        if not isinstance(self.parent_run_id, Unset):
            parent_run_id = str(self.parent_run_id)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if messages is not UNSET:
            field_dict["messages"] = messages
        if buying_space_seller_ids is not UNSET:
            field_dict["buying_space_seller_ids"] = buying_space_seller_ids
        if buyer_instruction is not UNSET:
            field_dict["buyer_instruction"] = buyer_instruction
        if max_sellers is not UNSET:
            field_dict["max_sellers"] = max_sellers
        if conversation_id is not UNSET:
            field_dict["conversation_id"] = conversation_id
        if parent_run_id is not UNSET:
            field_dict["parent_run_id"] = parent_run_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.draft_buying_space_seller_agent_outreach_request_messages_item import (
            DraftBuyingSpaceSellerAgentOutreachRequestMessagesItem,  # noqa: PLC0415
        )

        d = dict(src_dict)
        _messages = d.pop("messages", UNSET)
        messages: list[DraftBuyingSpaceSellerAgentOutreachRequestMessagesItem] | Unset = UNSET
        if _messages is not UNSET:
            messages = []
            for messages_item_data in _messages:
                messages_item = DraftBuyingSpaceSellerAgentOutreachRequestMessagesItem.from_dict(
                    messages_item_data
                )

                messages.append(messages_item)

        _buying_space_seller_ids = d.pop("buying_space_seller_ids", UNSET)
        buying_space_seller_ids: list[UUID] | Unset = UNSET
        if _buying_space_seller_ids is not UNSET:
            buying_space_seller_ids = []
            for buying_space_seller_ids_item_data in _buying_space_seller_ids:
                buying_space_seller_ids_item = UUID(buying_space_seller_ids_item_data)

                buying_space_seller_ids.append(buying_space_seller_ids_item)

        buyer_instruction = d.pop("buyer_instruction", UNSET)

        max_sellers = d.pop("max_sellers", UNSET)

        _conversation_id = d.pop("conversation_id", UNSET)
        conversation_id: UUID | Unset
        if isinstance(_conversation_id, Unset):
            conversation_id = UNSET
        else:
            conversation_id = UUID(_conversation_id)

        _parent_run_id = d.pop("parent_run_id", UNSET)
        parent_run_id: UUID | Unset
        if isinstance(_parent_run_id, Unset):
            parent_run_id = UNSET
        else:
            parent_run_id = UUID(_parent_run_id)

        draft_buying_space_seller_agent_outreach_request = cls(
            messages=messages,
            buying_space_seller_ids=buying_space_seller_ids,
            buyer_instruction=buyer_instruction,
            max_sellers=max_sellers,
            conversation_id=conversation_id,
            parent_run_id=parent_run_id,
        )

        draft_buying_space_seller_agent_outreach_request.additional_properties = d
        return draft_buying_space_seller_agent_outreach_request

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
