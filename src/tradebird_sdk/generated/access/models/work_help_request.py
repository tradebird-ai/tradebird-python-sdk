from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.work_help_request_status import WorkHelpRequestStatus

T = TypeVar("T", bound="WorkHelpRequest")


@_attrs_define
class WorkHelpRequest:
    """
    Attributes:
        can_answer (bool):
        id (UUID):
        agent_run_id (UUID):
        request_id (UUID):
        requested_by (UUID):
        recipient_user_id (UUID):
        prompt (str):
        status (WorkHelpRequestStatus):
    """

    can_answer: bool
    id: UUID
    agent_run_id: UUID
    request_id: UUID
    requested_by: UUID
    recipient_user_id: UUID
    prompt: str
    status: WorkHelpRequestStatus
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        can_answer = self.can_answer

        id = str(self.id)

        agent_run_id = str(self.agent_run_id)

        request_id = str(self.request_id)

        requested_by = str(self.requested_by)

        recipient_user_id = str(self.recipient_user_id)

        prompt = self.prompt

        status = self.status.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "can_answer": can_answer,
                "id": id,
                "agent_run_id": agent_run_id,
                "request_id": request_id,
                "requested_by": requested_by,
                "recipient_user_id": recipient_user_id,
                "prompt": prompt,
                "status": status,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        can_answer = d.pop("can_answer")

        id = UUID(d.pop("id"))

        agent_run_id = UUID(d.pop("agent_run_id"))

        request_id = UUID(d.pop("request_id"))

        requested_by = UUID(d.pop("requested_by"))

        recipient_user_id = UUID(d.pop("recipient_user_id"))

        prompt = d.pop("prompt")

        status = WorkHelpRequestStatus(d.pop("status"))

        work_help_request = cls(
            can_answer=can_answer,
            id=id,
            agent_run_id=agent_run_id,
            request_id=request_id,
            requested_by=requested_by,
            recipient_user_id=recipient_user_id,
            prompt=prompt,
            status=status,
        )

        work_help_request.additional_properties = d
        return work_help_request

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
