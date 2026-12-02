from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.agent_candidate import AgentCandidate
    from ..models.runner_code import RunnerCode
    from ..models.work_operation import WorkOperation


T = TypeVar("T", bound="WorkReconciliation")


@_attrs_define
class WorkReconciliation:
    """
    Attributes:
        work_id (UUID):
        agent_id (UUID):
        revision_id (UUID):
        candidate (AgentCandidate):
        code (RunnerCode):
        operation (WorkOperation):
    """

    work_id: UUID
    agent_id: UUID
    revision_id: UUID
    candidate: AgentCandidate
    code: RunnerCode
    operation: WorkOperation

    def to_dict(self) -> dict[str, Any]:
        work_id = str(self.work_id)

        agent_id = str(self.agent_id)

        revision_id = str(self.revision_id)

        candidate = self.candidate.to_dict()

        code = self.code.to_dict()

        operation = self.operation.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "work_id": work_id,
                "agent_id": agent_id,
                "revision_id": revision_id,
                "candidate": candidate,
                "code": code,
                "operation": operation,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.agent_candidate import AgentCandidate  # noqa: PLC0415
        from ..models.runner_code import RunnerCode  # noqa: PLC0415
        from ..models.work_operation import WorkOperation  # noqa: PLC0415

        d = dict(src_dict)
        work_id = UUID(d.pop("work_id"))

        agent_id = UUID(d.pop("agent_id"))

        revision_id = UUID(d.pop("revision_id"))

        candidate = AgentCandidate.from_dict(d.pop("candidate"))

        code = RunnerCode.from_dict(d.pop("code"))

        operation = WorkOperation.from_dict(d.pop("operation"))

        work_reconciliation = cls(
            work_id=work_id,
            agent_id=agent_id,
            revision_id=revision_id,
            candidate=candidate,
            code=code,
            operation=operation,
        )

        return work_reconciliation
