from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.webhook_session_data_sender_role import WebhookSessionDataSenderRole
from ..models.webhook_session_data_status import WebhookSessionDataStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="WebhookSessionData")


@_attrs_define
class WebhookSessionData:
    """
    Attributes:
        conversation_id (UUID):
        message_id (UUID):
        status (WebhookSessionDataStatus):
        sender_role (WebhookSessionDataSenderRole | Unset): Side that sent the message when its organization can be
            determined.
        first_message (bool | Unset): Whether this is the initial dispatched buyer message.
    """

    conversation_id: UUID
    message_id: UUID
    status: WebhookSessionDataStatus
    sender_role: WebhookSessionDataSenderRole | Unset = UNSET
    first_message: bool | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        conversation_id = str(self.conversation_id)

        message_id = str(self.message_id)

        status = self.status.value

        sender_role: str | Unset = UNSET
        if not isinstance(self.sender_role, Unset):
            sender_role = self.sender_role.value

        first_message = self.first_message

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "conversation_id": conversation_id,
                "message_id": message_id,
                "status": status,
            }
        )
        if sender_role is not UNSET:
            field_dict["sender_role"] = sender_role
        if first_message is not UNSET:
            field_dict["first_message"] = first_message

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        conversation_id = UUID(d.pop("conversation_id"))

        message_id = UUID(d.pop("message_id"))

        status = WebhookSessionDataStatus(d.pop("status"))

        _sender_role = d.pop("sender_role", UNSET)
        sender_role: WebhookSessionDataSenderRole | Unset
        if isinstance(_sender_role, Unset):
            sender_role = UNSET
        else:
            sender_role = WebhookSessionDataSenderRole(_sender_role)

        first_message = d.pop("first_message", UNSET)

        webhook_session_data = cls(
            conversation_id=conversation_id,
            message_id=message_id,
            status=status,
            sender_role=sender_role,
            first_message=first_message,
        )

        return webhook_session_data
