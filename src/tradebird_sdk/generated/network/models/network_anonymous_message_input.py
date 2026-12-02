from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

T = TypeVar("T", bound="NetworkAnonymousMessageInput")


@_attrs_define
class NetworkAnonymousMessageInput:
    """
    Attributes:
        company_slug (str):
        conversation_id (UUID):
        context_token (str):
        message (str):
        request_key (str):
    """

    company_slug: str
    conversation_id: UUID
    context_token: str
    message: str
    request_key: str

    def to_dict(self) -> dict[str, Any]:
        company_slug = self.company_slug

        conversation_id = str(self.conversation_id)

        context_token = self.context_token

        message = self.message

        request_key = self.request_key

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "company_slug": company_slug,
                "conversation_id": conversation_id,
                "context_token": context_token,
                "message": message,
                "request_key": request_key,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        company_slug = d.pop("company_slug")

        conversation_id = UUID(d.pop("conversation_id"))

        context_token = d.pop("context_token")

        message = d.pop("message")

        request_key = d.pop("request_key")

        network_anonymous_message_input = cls(
            company_slug=company_slug,
            conversation_id=conversation_id,
            context_token=context_token,
            message=message,
            request_key=request_key,
        )

        return network_anonymous_message_input
