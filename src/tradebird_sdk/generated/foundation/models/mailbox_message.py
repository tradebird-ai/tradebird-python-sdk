from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.mailbox_attachment import MailboxAttachment


T = TypeVar("T", bound="MailboxMessage")


@_attrs_define
class MailboxMessage:
    """
    Attributes:
        id (str):
        subject (str):
        sender (str):
        body (str):
        received_at (datetime.datetime):
        sent (bool):
        draft (bool):
        attachments (list[MailboxAttachment]):
    """

    id: str
    subject: str
    sender: str
    body: str
    received_at: datetime.datetime
    sent: bool
    draft: bool
    attachments: list[MailboxAttachment]

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        subject = self.subject

        sender = self.sender

        body = self.body

        received_at = self.received_at.isoformat()

        sent = self.sent

        draft = self.draft

        attachments = []
        for attachments_item_data in self.attachments:
            attachments_item = attachments_item_data.to_dict()
            attachments.append(attachments_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "subject": subject,
                "sender": sender,
                "body": body,
                "received_at": received_at,
                "sent": sent,
                "draft": draft,
                "attachments": attachments,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.mailbox_attachment import MailboxAttachment  # noqa: PLC0415

        d = dict(src_dict)
        id = d.pop("id")

        subject = d.pop("subject")

        sender = d.pop("sender")

        body = d.pop("body")

        received_at = datetime.datetime.fromisoformat(d.pop("received_at"))

        sent = d.pop("sent")

        draft = d.pop("draft")

        attachments = []
        _attachments = d.pop("attachments")
        for attachments_item_data in _attachments:
            attachments_item = MailboxAttachment.from_dict(attachments_item_data)

            attachments.append(attachments_item)

        mailbox_message = cls(
            id=id,
            subject=subject,
            sender=sender,
            body=body,
            received_at=received_at,
            sent=sent,
            draft=draft,
            attachments=attachments,
        )

        return mailbox_message
