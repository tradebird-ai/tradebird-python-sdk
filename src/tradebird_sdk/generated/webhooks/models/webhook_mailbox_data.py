from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.webhook_mailbox_data_status import WebhookMailboxDataStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="WebhookMailboxData")


@_attrs_define
class WebhookMailboxData:
    """IDs and state only. Fetch mailbox details through the authorized mailbox API; this event grants no access to content
    or actions.

        Attributes:
            activation_id (UUID):
            revision (int):
            status (WebhookMailboxDataStatus):
            inquiry_id (UUID | Unset):
            agent_run_id (UUID | Unset):
            work_id (UUID | Unset): Agent run ID on retained deliveries created before agent_run_id was introduced.
    """

    activation_id: UUID
    revision: int
    status: WebhookMailboxDataStatus
    inquiry_id: UUID | Unset = UNSET
    agent_run_id: UUID | Unset = UNSET
    work_id: UUID | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        activation_id = str(self.activation_id)

        revision = self.revision

        status = self.status.value

        inquiry_id: str | Unset = UNSET
        if not isinstance(self.inquiry_id, Unset):
            inquiry_id = str(self.inquiry_id)

        agent_run_id: str | Unset = UNSET
        if not isinstance(self.agent_run_id, Unset):
            agent_run_id = str(self.agent_run_id)

        work_id: str | Unset = UNSET
        if not isinstance(self.work_id, Unset):
            work_id = str(self.work_id)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "activation_id": activation_id,
                "revision": revision,
                "status": status,
            }
        )
        if inquiry_id is not UNSET:
            field_dict["inquiry_id"] = inquiry_id
        if agent_run_id is not UNSET:
            field_dict["agent_run_id"] = agent_run_id
        if work_id is not UNSET:
            field_dict["work_id"] = work_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        activation_id = UUID(d.pop("activation_id"))

        revision = d.pop("revision")

        status = WebhookMailboxDataStatus(d.pop("status"))

        _inquiry_id = d.pop("inquiry_id", UNSET)
        inquiry_id: UUID | Unset
        if isinstance(_inquiry_id, Unset):
            inquiry_id = UNSET
        else:
            inquiry_id = UUID(_inquiry_id)

        _agent_run_id = d.pop("agent_run_id", UNSET)
        agent_run_id: UUID | Unset
        if isinstance(_agent_run_id, Unset):
            agent_run_id = UNSET
        else:
            agent_run_id = UUID(_agent_run_id)

        _work_id = d.pop("work_id", UNSET)
        work_id: UUID | Unset
        if isinstance(_work_id, Unset):
            work_id = UNSET
        else:
            work_id = UUID(_work_id)

        webhook_mailbox_data = cls(
            activation_id=activation_id,
            revision=revision,
            status=status,
            inquiry_id=inquiry_id,
            agent_run_id=agent_run_id,
            work_id=work_id,
        )

        return webhook_mailbox_data
