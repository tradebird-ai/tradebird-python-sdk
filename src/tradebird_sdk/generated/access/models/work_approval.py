from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.work_approval_arguments import WorkApprovalArguments


T = TypeVar("T", bound="WorkApproval")


@_attrs_define
class WorkApproval:
    """
    Attributes:
        request_id (UUID):
        agent_run_id (UUID): The ID of the agent run that requested the action.
        operation_id (UUID):
        key (str):
        destination (str):
        arguments (WorkApprovalArguments):
        status (str):
        approved (bool | Unset): The recorded decision, absent when no approval decision was made.
        decided_by (UUID | Unset): The deciding Tradebird user, without access to their private conversation.
    """

    request_id: UUID
    agent_run_id: UUID
    operation_id: UUID
    key: str
    destination: str
    arguments: WorkApprovalArguments
    status: str
    approved: bool | Unset = UNSET
    decided_by: UUID | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        request_id = str(self.request_id)

        agent_run_id = str(self.agent_run_id)

        operation_id = str(self.operation_id)

        key = self.key

        destination = self.destination

        arguments = self.arguments.to_dict()

        status = self.status

        approved = self.approved

        decided_by: str | Unset = UNSET
        if not isinstance(self.decided_by, Unset):
            decided_by = str(self.decided_by)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "request_id": request_id,
                "agent_run_id": agent_run_id,
                "operation_id": operation_id,
                "key": key,
                "destination": destination,
                "arguments": arguments,
                "status": status,
            }
        )
        if approved is not UNSET:
            field_dict["approved"] = approved
        if decided_by is not UNSET:
            field_dict["decided_by"] = decided_by

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.work_approval_arguments import WorkApprovalArguments  # noqa: PLC0415

        d = dict(src_dict)
        request_id = UUID(d.pop("request_id"))

        agent_run_id = UUID(d.pop("agent_run_id"))

        operation_id = UUID(d.pop("operation_id"))

        key = d.pop("key")

        destination = d.pop("destination")

        arguments = WorkApprovalArguments.from_dict(d.pop("arguments"))

        status = d.pop("status")

        approved = d.pop("approved", UNSET)

        _decided_by = d.pop("decided_by", UNSET)
        decided_by: UUID | Unset
        if isinstance(_decided_by, Unset):
            decided_by = UNSET
        else:
            decided_by = UUID(_decided_by)

        work_approval = cls(
            request_id=request_id,
            agent_run_id=agent_run_id,
            operation_id=operation_id,
            key=key,
            destination=destination,
            arguments=arguments,
            status=status,
            approved=approved,
            decided_by=decided_by,
        )

        return work_approval
