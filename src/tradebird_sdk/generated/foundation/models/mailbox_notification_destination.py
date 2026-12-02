from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="MailboxNotificationDestination")


@_attrs_define
class MailboxNotificationDestination:
    """An empty object selects the responsible person's private notifications. A channel destination explicitly permits
    inquiry questions and draft notices to be visible to that internal audience. Omission on update preserves the
    existing destination.

        Attributes:
            channel_destination_id (UUID | Unset):
    """

    channel_destination_id: UUID | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        channel_destination_id: str | Unset = UNSET
        if not isinstance(self.channel_destination_id, Unset):
            channel_destination_id = str(self.channel_destination_id)

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if channel_destination_id is not UNSET:
            field_dict["channel_destination_id"] = channel_destination_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _channel_destination_id = d.pop("channel_destination_id", UNSET)
        channel_destination_id: UUID | Unset
        if isinstance(_channel_destination_id, Unset):
            channel_destination_id = UNSET
        else:
            channel_destination_id = UUID(_channel_destination_id)

        mailbox_notification_destination = cls(
            channel_destination_id=channel_destination_id,
        )

        return mailbox_notification_destination
