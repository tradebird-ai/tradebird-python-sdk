from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.mailbox_inquiry import MailboxInquiry
    from ..models.mailbox_message import MailboxMessage


T = TypeVar("T", bound="MailboxInquiryDetail")


@_attrs_define
class MailboxInquiryDetail:
    """
    Attributes:
        inquiry (MailboxInquiry):
        messages (list[MailboxMessage]):
        source_updated_at (datetime.datetime):
        prepared_reply (str | Unset):
    """

    inquiry: MailboxInquiry
    messages: list[MailboxMessage]
    source_updated_at: datetime.datetime
    prepared_reply: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        inquiry = self.inquiry.to_dict()

        messages = []
        for messages_item_data in self.messages:
            messages_item = messages_item_data.to_dict()
            messages.append(messages_item)

        source_updated_at = self.source_updated_at.isoformat()

        prepared_reply = self.prepared_reply

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "inquiry": inquiry,
                "messages": messages,
                "source_updated_at": source_updated_at,
            }
        )
        if prepared_reply is not UNSET:
            field_dict["prepared_reply"] = prepared_reply

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.mailbox_inquiry import MailboxInquiry  # noqa: PLC0415
        from ..models.mailbox_message import MailboxMessage  # noqa: PLC0415

        d = dict(src_dict)
        inquiry = MailboxInquiry.from_dict(d.pop("inquiry"))

        messages = []
        _messages = d.pop("messages")
        for messages_item_data in _messages:
            messages_item = MailboxMessage.from_dict(messages_item_data)

            messages.append(messages_item)

        source_updated_at = datetime.datetime.fromisoformat(d.pop("source_updated_at"))

        prepared_reply = d.pop("prepared_reply", UNSET)

        mailbox_inquiry_detail = cls(
            inquiry=inquiry,
            messages=messages,
            source_updated_at=source_updated_at,
            prepared_reply=prepared_reply,
        )

        return mailbox_inquiry_detail
