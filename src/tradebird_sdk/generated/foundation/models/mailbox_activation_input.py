from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.mailbox_notification_destination import MailboxNotificationDestination


T = TypeVar("T", bound="MailboxActivationInput")


@_attrs_define
class MailboxActivationInput:
    """
    Attributes:
        connection_id (UUID):
        agent_id (UUID):
        responsible_user_id (UUID):
        target (str):
        purpose (str):
        notification_destination (MailboxNotificationDestination | Unset): An empty object selects the responsible
            person's private notifications. A channel destination explicitly permits inquiry questions and draft notices to
            be visible to that internal audience. Omission on update preserves the existing destination.
        folder (str | Unset):  Default: 'inbox'.
    """

    connection_id: UUID
    agent_id: UUID
    responsible_user_id: UUID
    target: str
    purpose: str
    notification_destination: MailboxNotificationDestination | Unset = UNSET
    folder: str | Unset = "inbox"

    def to_dict(self) -> dict[str, Any]:
        connection_id = str(self.connection_id)

        agent_id = str(self.agent_id)

        responsible_user_id = str(self.responsible_user_id)

        target = self.target

        purpose = self.purpose

        notification_destination: dict[str, Any] | Unset = UNSET
        if not isinstance(self.notification_destination, Unset):
            notification_destination = self.notification_destination.to_dict()

        folder = self.folder

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "connection_id": connection_id,
                "agent_id": agent_id,
                "responsible_user_id": responsible_user_id,
                "target": target,
                "purpose": purpose,
            }
        )
        if notification_destination is not UNSET:
            field_dict["notification_destination"] = notification_destination
        if folder is not UNSET:
            field_dict["folder"] = folder

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.mailbox_notification_destination import (
            MailboxNotificationDestination,  # noqa: PLC0415
        )

        d = dict(src_dict)
        connection_id = UUID(d.pop("connection_id"))

        agent_id = UUID(d.pop("agent_id"))

        responsible_user_id = UUID(d.pop("responsible_user_id"))

        target = d.pop("target")

        purpose = d.pop("purpose")

        _notification_destination = d.pop("notification_destination", UNSET)
        notification_destination: MailboxNotificationDestination | Unset
        if isinstance(_notification_destination, Unset):
            notification_destination = UNSET
        else:
            notification_destination = MailboxNotificationDestination.from_dict(
                _notification_destination
            )

        folder = d.pop("folder", UNSET)

        mailbox_activation_input = cls(
            connection_id=connection_id,
            agent_id=agent_id,
            responsible_user_id=responsible_user_id,
            target=target,
            purpose=purpose,
            notification_destination=notification_destination,
            folder=folder,
        )

        return mailbox_activation_input
