from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

T = TypeVar("T", bound="WorkHelpRequestInput")


@_attrs_define
class WorkHelpRequestInput:
    """
    Attributes:
        agent_run_id (UUID):
        request_id (UUID):
        recipient_user_id (UUID):
        prompt (str):
        request_key (str):
    """

    agent_run_id: UUID
    request_id: UUID
    recipient_user_id: UUID
    prompt: str
    request_key: str

    def to_dict(self) -> dict[str, Any]:
        agent_run_id = str(self.agent_run_id)

        request_id = str(self.request_id)

        recipient_user_id = str(self.recipient_user_id)

        prompt = self.prompt

        request_key = self.request_key

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "agent_run_id": agent_run_id,
                "request_id": request_id,
                "recipient_user_id": recipient_user_id,
                "prompt": prompt,
                "request_key": request_key,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        agent_run_id = UUID(d.pop("agent_run_id"))

        request_id = UUID(d.pop("request_id"))

        recipient_user_id = UUID(d.pop("recipient_user_id"))

        prompt = d.pop("prompt")

        request_key = d.pop("request_key")

        work_help_request_input = cls(
            agent_run_id=agent_run_id,
            request_id=request_id,
            recipient_user_id=recipient_user_id,
            prompt=prompt,
            request_key=request_key,
        )

        return work_help_request_input
