from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.mailbox_activation_change_action import MailboxActivationChangeAction
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.mailbox_notification_destination import MailboxNotificationDestination


T = TypeVar("T", bound="MailboxActivationChange")


@_attrs_define
class MailboxActivationChange:
    """
    Attributes:
        revision (int):
        action (MailboxActivationChangeAction):
        notification_destination (MailboxNotificationDestination | Unset): An empty object selects the responsible
            person's private notifications. A channel destination explicitly permits inquiry questions and draft notices to
            be visible to that internal audience. Omission on update preserves the existing destination.
        purpose (str | Unset):
        responsible_user_id (UUID | Unset):
        since (datetime.datetime | Unset):
    """

    revision: int
    action: MailboxActivationChangeAction
    notification_destination: MailboxNotificationDestination | Unset = UNSET
    purpose: str | Unset = UNSET
    responsible_user_id: UUID | Unset = UNSET
    since: datetime.datetime | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        revision = self.revision

        action = self.action.value

        notification_destination: dict[str, Any] | Unset = UNSET
        if not isinstance(self.notification_destination, Unset):
            notification_destination = self.notification_destination.to_dict()

        purpose = self.purpose

        responsible_user_id: str | Unset = UNSET
        if not isinstance(self.responsible_user_id, Unset):
            responsible_user_id = str(self.responsible_user_id)

        since: str | Unset = UNSET
        if not isinstance(self.since, Unset):
            since = self.since.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "revision": revision,
                "action": action,
            }
        )
        if notification_destination is not UNSET:
            field_dict["notification_destination"] = notification_destination
        if purpose is not UNSET:
            field_dict["purpose"] = purpose
        if responsible_user_id is not UNSET:
            field_dict["responsible_user_id"] = responsible_user_id
        if since is not UNSET:
            field_dict["since"] = since

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.mailbox_notification_destination import (
            MailboxNotificationDestination,  # noqa: PLC0415
        )

        d = dict(src_dict)
        revision = d.pop("revision")

        action = MailboxActivationChangeAction(d.pop("action"))

        _notification_destination = d.pop("notification_destination", UNSET)
        notification_destination: MailboxNotificationDestination | Unset
        if isinstance(_notification_destination, Unset):
            notification_destination = UNSET
        else:
            notification_destination = MailboxNotificationDestination.from_dict(
                _notification_destination
            )

        purpose = d.pop("purpose", UNSET)

        _responsible_user_id = d.pop("responsible_user_id", UNSET)
        responsible_user_id: UUID | Unset
        if isinstance(_responsible_user_id, Unset):
            responsible_user_id = UNSET
        else:
            responsible_user_id = UUID(_responsible_user_id)

        _since = d.pop("since", UNSET)
        since: datetime.datetime | Unset
        if isinstance(_since, Unset):
            since = UNSET
        else:
            since = datetime.datetime.fromisoformat(_since)

        mailbox_activation_change = cls(
            revision=revision,
            action=action,
            notification_destination=notification_destination,
            purpose=purpose,
            responsible_user_id=responsible_user_id,
            since=since,
        )

        return mailbox_activation_change
