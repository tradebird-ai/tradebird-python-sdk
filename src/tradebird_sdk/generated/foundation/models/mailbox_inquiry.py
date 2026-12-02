from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define

from ..models.mailbox_inquiry_state import MailboxInquiryState
from ..types import UNSET, Unset

T = TypeVar("T", bound="MailboxInquiry")


@_attrs_define
class MailboxInquiry:
    """
    Attributes:
        id (UUID):
        activation_id (UUID):
        subject (str):
        sender (str):
        state (MailboxInquiryState):
        draft_url (str):
        last_error (str):
        updated_at (datetime.datetime):
        can_retry (bool):
        agent_run_id (UUID | Unset):
        draft_attachment_names (list[str] | Unset): Original filenames confirmed in the prepared native draft.
    """

    id: UUID
    activation_id: UUID
    subject: str
    sender: str
    state: MailboxInquiryState
    draft_url: str
    last_error: str
    updated_at: datetime.datetime
    can_retry: bool
    agent_run_id: UUID | Unset = UNSET
    draft_attachment_names: list[str] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        activation_id = str(self.activation_id)

        subject = self.subject

        sender = self.sender

        state = self.state.value

        draft_url = self.draft_url

        last_error = self.last_error

        updated_at = self.updated_at.isoformat()

        can_retry = self.can_retry

        agent_run_id: str | Unset = UNSET
        if not isinstance(self.agent_run_id, Unset):
            agent_run_id = str(self.agent_run_id)

        draft_attachment_names: list[str] | Unset = UNSET
        if not isinstance(self.draft_attachment_names, Unset):
            draft_attachment_names = self.draft_attachment_names

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "activation_id": activation_id,
                "subject": subject,
                "sender": sender,
                "state": state,
                "draft_url": draft_url,
                "last_error": last_error,
                "updated_at": updated_at,
                "can_retry": can_retry,
            }
        )
        if agent_run_id is not UNSET:
            field_dict["agent_run_id"] = agent_run_id
        if draft_attachment_names is not UNSET:
            field_dict["draft_attachment_names"] = draft_attachment_names

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        activation_id = UUID(d.pop("activation_id"))

        subject = d.pop("subject")

        sender = d.pop("sender")

        state = MailboxInquiryState(d.pop("state"))

        draft_url = d.pop("draft_url")

        last_error = d.pop("last_error")

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        can_retry = d.pop("can_retry")

        _agent_run_id = d.pop("agent_run_id", UNSET)
        agent_run_id: UUID | Unset
        if isinstance(_agent_run_id, Unset):
            agent_run_id = UNSET
        else:
            agent_run_id = UUID(_agent_run_id)

        draft_attachment_names = cast(list[str], d.pop("draft_attachment_names", UNSET))

        mailbox_inquiry = cls(
            id=id,
            activation_id=activation_id,
            subject=subject,
            sender=sender,
            state=state,
            draft_url=draft_url,
            last_error=last_error,
            updated_at=updated_at,
            can_retry=can_retry,
            agent_run_id=agent_run_id,
            draft_attachment_names=draft_attachment_names,
        )

        return mailbox_inquiry
