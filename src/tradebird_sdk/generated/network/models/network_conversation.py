from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.network_conversation_message import NetworkConversationMessage
    from ..models.network_request import NetworkRequest


T = TypeVar("T", bound="NetworkConversation")


@_attrs_define
class NetworkConversation:
    """
    Attributes:
        id (UUID):
        company_slug (str):
        messages (list[NetworkConversationMessage]):
        next_cursor (UUID | Unset):
        request (NetworkRequest | Unset): Buyer-safe saved execution state. Waiting means further authorization or team
            input is needed; the buyer may continue other discussion. Reading status never runs or restarts work. Private
            prompts, inputs and errors are absent.
    """

    id: UUID
    company_slug: str
    messages: list[NetworkConversationMessage]
    next_cursor: UUID | Unset = UNSET
    request: NetworkRequest | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        company_slug = self.company_slug

        messages = []
        for messages_item_data in self.messages:
            messages_item = messages_item_data.to_dict()
            messages.append(messages_item)

        next_cursor: str | Unset = UNSET
        if not isinstance(self.next_cursor, Unset):
            next_cursor = str(self.next_cursor)

        request: dict[str, Any] | Unset = UNSET
        if not isinstance(self.request, Unset):
            request = self.request.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "company_slug": company_slug,
                "messages": messages,
            }
        )
        if next_cursor is not UNSET:
            field_dict["next_cursor"] = next_cursor
        if request is not UNSET:
            field_dict["request"] = request

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.network_conversation_message import (
            NetworkConversationMessage,  # noqa: PLC0415
        )
        from ..models.network_request import NetworkRequest  # noqa: PLC0415

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        company_slug = d.pop("company_slug")

        messages = []
        _messages = d.pop("messages")
        for messages_item_data in _messages:
            messages_item = NetworkConversationMessage.from_dict(messages_item_data)

            messages.append(messages_item)

        _next_cursor = d.pop("next_cursor", UNSET)
        next_cursor: UUID | Unset
        if isinstance(_next_cursor, Unset):
            next_cursor = UNSET
        else:
            next_cursor = UUID(_next_cursor)

        _request = d.pop("request", UNSET)
        request: NetworkRequest | Unset
        if isinstance(_request, Unset):
            request = UNSET
        else:
            request = NetworkRequest.from_dict(_request)

        network_conversation = cls(
            id=id,
            company_slug=company_slug,
            messages=messages,
            next_cursor=next_cursor,
            request=request,
        )

        return network_conversation
