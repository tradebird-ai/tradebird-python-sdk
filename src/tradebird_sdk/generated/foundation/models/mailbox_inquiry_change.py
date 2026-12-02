from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.mailbox_inquiry_change_action import MailboxInquiryChangeAction

T = TypeVar("T", bound="MailboxInquiryChange")


@_attrs_define
class MailboxInquiryChange:
    """
    Attributes:
        action (MailboxInquiryChangeAction):
        expected_updated_at (datetime.datetime):
    """

    action: MailboxInquiryChangeAction
    expected_updated_at: datetime.datetime

    def to_dict(self) -> dict[str, Any]:
        action = self.action.value

        expected_updated_at = self.expected_updated_at.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "action": action,
                "expected_updated_at": expected_updated_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        action = MailboxInquiryChangeAction(d.pop("action"))

        expected_updated_at = datetime.datetime.fromisoformat(d.pop("expected_updated_at"))

        mailbox_inquiry_change = cls(
            action=action,
            expected_updated_at=expected_updated_at,
        )

        return mailbox_inquiry_change
