from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.agent_candidate import AgentCandidate
    from ..models.create_agent_run_input import CreateAgentRunInput
    from ..models.runner_code import RunnerCode
    from ..models.work import Work
    from ..models.work_child_result import WorkChildResult
    from ..models.work_continuation import WorkContinuation
    from ..models.work_response import WorkResponse
    from ..models.workspace_policy import WorkspacePolicy


T = TypeVar("T", bound="RunnerWorkInvocation")


@_attrs_define
class RunnerWorkInvocation:
    """
    Attributes:
        code (RunnerCode):
        work (Work):
        attempt_id (UUID):
        lease_expires_at (datetime.datetime):
        candidate (AgentCandidate):
        input_ (CreateAgentRunInput):
        child_results (list[WorkChildResult]):
        live_handler (str | Unset): Server-selected bounded public read handler. No reasoning, mutations, model calls,
            team questions, private workspace or runtime connector credentials are available in this mode.
        workspace_policy (WorkspacePolicy | Unset):
        continuation (WorkContinuation | Unset):
        response (WorkResponse | Unset):
    """

    code: RunnerCode
    work: Work
    attempt_id: UUID
    lease_expires_at: datetime.datetime
    candidate: AgentCandidate
    input_: CreateAgentRunInput
    child_results: list[WorkChildResult]
    live_handler: str | Unset = UNSET
    workspace_policy: WorkspacePolicy | Unset = UNSET
    continuation: WorkContinuation | Unset = UNSET
    response: WorkResponse | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        code = self.code.to_dict()

        work = self.work.to_dict()

        attempt_id = str(self.attempt_id)

        lease_expires_at = self.lease_expires_at.isoformat()

        candidate = self.candidate.to_dict()

        input_ = self.input_.to_dict()

        child_results = []
        for child_results_item_data in self.child_results:
            child_results_item = child_results_item_data.to_dict()
            child_results.append(child_results_item)

        live_handler = self.live_handler

        workspace_policy: dict[str, Any] | Unset = UNSET
        if not isinstance(self.workspace_policy, Unset):
            workspace_policy = self.workspace_policy.to_dict()

        continuation: dict[str, Any] | Unset = UNSET
        if not isinstance(self.continuation, Unset):
            continuation = self.continuation.to_dict()

        response: dict[str, Any] | Unset = UNSET
        if not isinstance(self.response, Unset):
            response = self.response.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "code": code,
                "work": work,
                "attempt_id": attempt_id,
                "lease_expires_at": lease_expires_at,
                "candidate": candidate,
                "input": input_,
                "child_results": child_results,
            }
        )
        if live_handler is not UNSET:
            field_dict["live_handler"] = live_handler
        if workspace_policy is not UNSET:
            field_dict["workspace_policy"] = workspace_policy
        if continuation is not UNSET:
            field_dict["continuation"] = continuation
        if response is not UNSET:
            field_dict["response"] = response

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.agent_candidate import AgentCandidate  # noqa: PLC0415
        from ..models.create_agent_run_input import CreateAgentRunInput  # noqa: PLC0415
        from ..models.runner_code import RunnerCode  # noqa: PLC0415
        from ..models.work import Work  # noqa: PLC0415
        from ..models.work_child_result import WorkChildResult  # noqa: PLC0415
        from ..models.work_continuation import WorkContinuation  # noqa: PLC0415
        from ..models.work_response import WorkResponse  # noqa: PLC0415
        from ..models.workspace_policy import WorkspacePolicy  # noqa: PLC0415

        d = dict(src_dict)
        code = RunnerCode.from_dict(d.pop("code"))

        work = Work.from_dict(d.pop("work"))

        attempt_id = UUID(d.pop("attempt_id"))

        lease_expires_at = datetime.datetime.fromisoformat(d.pop("lease_expires_at"))

        candidate = AgentCandidate.from_dict(d.pop("candidate"))

        input_ = CreateAgentRunInput.from_dict(d.pop("input"))

        child_results = []
        _child_results = d.pop("child_results")
        for child_results_item_data in _child_results:
            child_results_item = WorkChildResult.from_dict(child_results_item_data)

            child_results.append(child_results_item)

        live_handler = d.pop("live_handler", UNSET)

        _workspace_policy = d.pop("workspace_policy", UNSET)
        workspace_policy: WorkspacePolicy | Unset
        if isinstance(_workspace_policy, Unset):
            workspace_policy = UNSET
        else:
            workspace_policy = WorkspacePolicy.from_dict(_workspace_policy)

        _continuation = d.pop("continuation", UNSET)
        continuation: WorkContinuation | Unset
        if isinstance(_continuation, Unset):
            continuation = UNSET
        else:
            continuation = WorkContinuation.from_dict(_continuation)

        _response = d.pop("response", UNSET)
        response: WorkResponse | Unset
        if isinstance(_response, Unset):
            response = UNSET
        else:
            response = WorkResponse.from_dict(_response)

        runner_work_invocation = cls(
            code=code,
            work=work,
            attempt_id=attempt_id,
            lease_expires_at=lease_expires_at,
            candidate=candidate,
            input_=input_,
            child_results=child_results,
            live_handler=live_handler,
            workspace_policy=workspace_policy,
            continuation=continuation,
            response=response,
        )

        return runner_work_invocation
