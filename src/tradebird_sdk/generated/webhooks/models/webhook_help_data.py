from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.webhook_help_data_status import WebhookHelpDataStatus

T = TypeVar("T", bound="WebhookHelpData")


@_attrs_define
class WebhookHelpData:
    """IDs and status only. Recipient and question content remain private.

    Attributes:
        agent_run_id (UUID):
        help_request_id (UUID):
        status (WebhookHelpDataStatus):
    """

    agent_run_id: UUID
    help_request_id: UUID
    status: WebhookHelpDataStatus

    def to_dict(self) -> dict[str, Any]:
        agent_run_id = str(self.agent_run_id)

        help_request_id = str(self.help_request_id)

        status = self.status.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "agent_run_id": agent_run_id,
                "help_request_id": help_request_id,
                "status": status,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        agent_run_id = UUID(d.pop("agent_run_id"))

        help_request_id = UUID(d.pop("help_request_id"))

        status = WebhookHelpDataStatus(d.pop("status"))

        webhook_help_data = cls(
            agent_run_id=agent_run_id,
            help_request_id=help_request_id,
            status=status,
        )

        return webhook_help_data
