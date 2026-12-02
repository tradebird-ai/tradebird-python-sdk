from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.webhook_input_data_kind import WebhookInputDataKind
from ..models.webhook_input_data_status import WebhookInputDataStatus

T = TypeVar("T", bound="WebhookInputData")


@_attrs_define
class WebhookInputData:
    """
    Attributes:
        agent_run_id (UUID):
        request_id (UUID):
        kind (WebhookInputDataKind):
        status (WebhookInputDataStatus):
        generation (int):
    """

    agent_run_id: UUID
    request_id: UUID
    kind: WebhookInputDataKind
    status: WebhookInputDataStatus
    generation: int

    def to_dict(self) -> dict[str, Any]:
        agent_run_id = str(self.agent_run_id)

        request_id = str(self.request_id)

        kind = self.kind.value

        status = self.status.value

        generation = self.generation

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "agent_run_id": agent_run_id,
                "request_id": request_id,
                "kind": kind,
                "status": status,
                "generation": generation,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        agent_run_id = UUID(d.pop("agent_run_id"))

        request_id = UUID(d.pop("request_id"))

        kind = WebhookInputDataKind(d.pop("kind"))

        status = WebhookInputDataStatus(d.pop("status"))

        generation = d.pop("generation")

        webhook_input_data = cls(
            agent_run_id=agent_run_id,
            request_id=request_id,
            kind=kind,
            status=status,
            generation=generation,
        )

        return webhook_input_data
