from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.mailbox_activation_state import MailboxActivationState
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.mailbox_notification_destination import MailboxNotificationDestination


T = TypeVar("T", bound="MailboxActivation")


@_attrs_define
class MailboxActivation:
    """
    Attributes:
        id (UUID):
        connection_id (UUID):
        agent_id (UUID):
        responsible_user_id (UUID):
        target (str):
        folder (str):
        purpose (str):
        state (MailboxActivationState):
        revision (int):
        start_at (datetime.datetime):
        last_error (str):
        notification_destination (MailboxNotificationDestination | Unset): An empty object selects the responsible
            person's private notifications. A channel destination explicitly permits inquiry questions and draft notices to
            be visible to that internal audience. Omission on update preserves the existing destination.
        last_sync_at (datetime.datetime | Unset):
    """

    id: UUID
    connection_id: UUID
    agent_id: UUID
    responsible_user_id: UUID
    target: str
    folder: str
    purpose: str
    state: MailboxActivationState
    revision: int
    start_at: datetime.datetime
    last_error: str
    notification_destination: MailboxNotificationDestination | Unset = UNSET
    last_sync_at: datetime.datetime | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        connection_id = str(self.connection_id)

        agent_id = str(self.agent_id)

        responsible_user_id = str(self.responsible_user_id)

        target = self.target

        folder = self.folder

        purpose = self.purpose

        state = self.state.value

        revision = self.revision

        start_at = self.start_at.isoformat()

        last_error = self.last_error

        notification_destination: dict[str, Any] | Unset = UNSET
        if not isinstance(self.notification_destination, Unset):
            notification_destination = self.notification_destination.to_dict()

        last_sync_at: str | Unset = UNSET
        if not isinstance(self.last_sync_at, Unset):
            last_sync_at = self.last_sync_at.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "connection_id": connection_id,
                "agent_id": agent_id,
                "responsible_user_id": responsible_user_id,
                "target": target,
                "folder": folder,
                "purpose": purpose,
                "state": state,
                "revision": revision,
                "start_at": start_at,
                "last_error": last_error,
            }
        )
        if notification_destination is not UNSET:
            field_dict["notification_destination"] = notification_destination
        if last_sync_at is not UNSET:
            field_dict["last_sync_at"] = last_sync_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.mailbox_notification_destination import (
            MailboxNotificationDestination,  # noqa: PLC0415
        )

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        connection_id = UUID(d.pop("connection_id"))

        agent_id = UUID(d.pop("agent_id"))

        responsible_user_id = UUID(d.pop("responsible_user_id"))

        target = d.pop("target")

        folder = d.pop("folder")

        purpose = d.pop("purpose")

        state = MailboxActivationState(d.pop("state"))

        revision = d.pop("revision")

        start_at = datetime.datetime.fromisoformat(d.pop("start_at"))

        last_error = d.pop("last_error")

        _notification_destination = d.pop("notification_destination", UNSET)
        notification_destination: MailboxNotificationDestination | Unset
        if isinstance(_notification_destination, Unset):
            notification_destination = UNSET
        else:
            notification_destination = MailboxNotificationDestination.from_dict(
                _notification_destination
            )

        _last_sync_at = d.pop("last_sync_at", UNSET)
        last_sync_at: datetime.datetime | Unset
        if isinstance(_last_sync_at, Unset):
            last_sync_at = UNSET
        else:
            last_sync_at = datetime.datetime.fromisoformat(_last_sync_at)

        mailbox_activation = cls(
            id=id,
            connection_id=connection_id,
            agent_id=agent_id,
            responsible_user_id=responsible_user_id,
            target=target,
            folder=folder,
            purpose=purpose,
            state=state,
            revision=revision,
            start_at=start_at,
            last_error=last_error,
            notification_destination=notification_destination,
            last_sync_at=last_sync_at,
        )

        return mailbox_activation
