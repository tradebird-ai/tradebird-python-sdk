from __future__ import annotations

from typing import Any
from uuid import UUID

from .._transport import acall, call
from ..generated.work.api.default import (
    create_agent_run,
    delete_work_delivery,
    download_workspace_work_file,
    get_work_map,
    get_workspace_agent_run,
    get_workspace_policy,
    inspect_work,
    list_agent_runs,
    list_work_activity,
    list_work_diagnostics,
    list_work_summaries,
    list_workspace_commands,
    list_workspace_work_files,
    prepare_work_research,
    request_hosted_reconciliation,
    respond_to_agent_run,
    resume_agent_run,
    set_workspace_policy,
    start_work_research,
    stop_agent_run,
    stop_conversation_agent_runs,
    submit_work_research,
    update_agent_run,
)
from ..generated.work.client import Client as TransportClient
from ..generated.work.models.create_agent_run_input import CreateAgentRunInput
from ..generated.work.models.create_agent_run_input_arguments import CreateAgentRunInputArguments
from ..generated.work.models.research_input import ResearchInput
from ..generated.work.models.work import Work
from ..generated.work.models.work_command_list import WorkCommandList
from ..generated.work.models.work_file_list import WorkFileList
from ..generated.work.models.work_list import WorkList
from ..generated.work.models.work_response import WorkResponse
from ..generated.work.models.work_task_update import WorkTaskUpdate
from ..generated.work.models.workspace_policy import WorkspacePolicy
from ..generated.work.types import UNSET, File, Unset
from ..models import work as w


class AgentRuns:
    def summaries(
        self,
        *,
        search: str | Unset = UNSET,
        sort: w.ListWorkSummariesSort | Unset = UNSET,
        direction: w.ListWorkSummariesDirection | Unset = UNSET,
        agent_id: UUID | Unset = UNSET,
        conversation_id: UUID | Unset = UNSET,
        parent_id: UUID | Unset = UNSET,
        status: w.WorkStatus | Unset = UNSET,
        purpose: w.ListWorkSummariesPurpose | Unset = UNSET,
        roots_only: bool | Unset = UNSET,
        cursor: str | Unset = UNSET,
        limit: int | Unset = UNSET,
    ) -> w.WorkSummaryPage:
        return call(
            lambda: list_work_summaries.sync_detailed(
                client=self._client,
                search=search,
                sort=sort,
                direction=direction,
                agent_id=agent_id,
                conversation_id=conversation_id,
                parent_id=parent_id,
                status=status,
                purpose=purpose,
                roots_only=roots_only,
                cursor=cursor,
                limit=limit,
            ),
            w.WorkSummaryPage,
            retry=True,
        )

    def inspect(self, agent_run_id: UUID) -> w.WorkInspection:
        return call(
            lambda: inspect_work.sync_detailed(agent_run_id=agent_run_id, client=self._client),
            w.WorkInspection,
            retry=True,
        )

    def activity(
        self,
        agent_run_id: UUID,
        *,
        cursor: str | Unset = UNSET,
        after_sequence: int | Unset = UNSET,
        limit: int | Unset = UNSET,
    ) -> w.WorkActivityPage:
        return call(
            lambda: list_work_activity.sync_detailed(
                agent_run_id=agent_run_id,
                client=self._client,
                cursor=cursor,
                after_sequence=after_sequence,
                limit=limit,
            ),
            w.WorkActivityPage,
            retry=True,
        )

    def diagnostics(
        self,
        agent_run_id: UUID,
        *,
        attempt_id: UUID | Unset = UNSET,
        kind: w.ListWorkDiagnosticsKind | Unset = UNSET,
        cursor: str | Unset = UNSET,
        limit: int | Unset = UNSET,
    ) -> w.WorkDiagnosticPage:
        return call(
            lambda: list_work_diagnostics.sync_detailed(
                agent_run_id=agent_run_id,
                client=self._client,
                attempt_id=attempt_id,
                kind=kind,
                cursor=cursor,
                limit=limit,
            ),
            w.WorkDiagnosticPage,
            retry=True,
        )

    def map(
        self,
        agent_run_id: UUID,
        *,
        relation_kind: w.GetWorkMapRelationKind | Unset = UNSET,
        cursor: str | Unset = UNSET,
    ) -> w.AgentInspectionMap:
        return call(
            lambda: get_work_map.sync_detailed(
                agent_run_id=agent_run_id, client=self._client, relation_kind=relation_kind, cursor=cursor
            ),
            w.AgentInspectionMap,
            retry=True,
        )

    def submit_research(
        self, agent_run_id: UUID, configuration: ResearchInput, request_key: str
    ) -> Work:
        """Explicitly authorize these exact inputs for public use and start research.

        Call only with the requester's authorization. A follow-up is a new exact
        release; neither previous private context nor arbitrary updates are inherited.
        """
        return call(
            lambda: submit_work_research.sync_detailed(
                client=self._client,
                agent_run_id=agent_run_id,
                body=configuration,
                idempotency_key=request_key,
            ),
            Work,
            retry=True,
        )

    def delete_delivery(self, agent_run_id: UUID, file_id: UUID) -> None:
        call(
            lambda: delete_work_delivery.sync_detailed(
                client=self._client, agent_run_id=agent_run_id, file_id=file_id
            ),
            type(None),
            retry=True,
        )

    def policy(self) -> WorkspacePolicy:
        return call(
            lambda: get_workspace_policy.sync_detailed(client=self._client),
            WorkspacePolicy,
            retry=True,
        )

    def set_policy(self, configuration: WorkspacePolicy) -> WorkspacePolicy:
        return call(
            lambda: set_workspace_policy.sync_detailed(client=self._client, body=configuration),
            WorkspacePolicy,
            retry=False,
        )

    def prepare_research(
        self, agent_run_id: UUID, configuration: ResearchInput, request_key: str
    ) -> Work:
        """Request review of the exact inputs to release to public research."""
        return call(
            lambda: prepare_work_research.sync_detailed(
                client=self._client,
                agent_run_id=agent_run_id,
                body=configuration,
                idempotency_key=request_key,
            ),
            Work,
            retry=True,
        )

    def start_research(self, agent_run_id: UUID, operation_id: UUID, request_key: str) -> Work:
        """Start the restricted child after its inputs have been approved."""
        return call(
            lambda: start_work_research.sync_detailed(
                client=self._client,
                agent_run_id=agent_run_id,
                operation_id=operation_id,
                idempotency_key=request_key,
            ),
            Work,
            retry=True,
        )

    def commands(self, agent_run_id: UUID) -> WorkCommandList:
        return call(
            lambda: list_workspace_commands.sync_detailed(client=self._client, agent_run_id=agent_run_id),
            WorkCommandList,
            retry=True,
        )

    def files(self, agent_run_id: UUID) -> WorkFileList:
        return call(
            lambda: list_workspace_work_files.sync_detailed(client=self._client, agent_run_id=agent_run_id),
            WorkFileList,
            retry=True,
        )

    def download_file(self, agent_run_id: UUID, file_id: UUID) -> bytes:
        result = call(
            lambda: download_workspace_work_file.sync_detailed(
                client=self._client, agent_run_id=agent_run_id, file_id=file_id
            ),
            File,
            retry=True,
        )
        return result.payload.read()

    def __init__(self, client: TransportClient) -> None:
        self._client = client

    def create_from_input(self, configuration: CreateAgentRunInput, request_key: str) -> Work:
        return call(
            lambda: create_agent_run.sync_detailed(
                client=self._client, body=configuration, idempotency_key=request_key
            ),
            Work,
            retry=True,
        )

    def list(
        self,
    ) -> WorkList:
        return call(
            lambda: list_agent_runs.sync_detailed(
                client=self._client,
            ),
            WorkList,
            retry=True,
        )

    def get(self, agent_run_id: UUID) -> Work:
        return call(
            lambda: get_workspace_agent_run.sync_detailed(client=self._client, agent_run_id=agent_run_id),
            Work,
            retry=True,
        )

    def respond(self, agent_run_id: UUID, configuration: WorkResponse, request_key: str) -> Work:
        return call(
            lambda: respond_to_agent_run.sync_detailed(
                client=self._client,
                agent_run_id=agent_run_id,
                body=configuration,
                idempotency_key=request_key,
            ),
            Work,
            retry=True,
        )

    def update(self, agent_run_id: UUID, configuration: WorkTaskUpdate, request_key: str) -> Work:
        return call(
            lambda: update_agent_run.sync_detailed(
                client=self._client,
                agent_run_id=agent_run_id,
                body=configuration,
                idempotency_key=request_key,
            ),
            Work,
            retry=True,
        )

    def stop(self, agent_run_id: UUID, request_key: str) -> Work:
        return call(
            lambda: stop_agent_run.sync_detailed(
                client=self._client, agent_run_id=agent_run_id, idempotency_key=request_key
            ),
            Work,
            retry=True,
        )

    def resume(self, agent_run_id: UUID, request_key: str) -> Work:
        return call(
            lambda: resume_agent_run.sync_detailed(
                client=self._client, agent_run_id=agent_run_id, idempotency_key=request_key
            ),
            Work,
            retry=True,
        )

    def reconcile(self, agent_run_id: UUID, operation_id: UUID, request_key: str) -> Work:
        """Request evidence lookup for an uncertain hosted operation; never resubmit it."""
        return call(
            lambda: request_hosted_reconciliation.sync_detailed(
                client=self._client,
                agent_run_id=agent_run_id,
                operation_id=operation_id,
                idempotency_key=request_key,
            ),
            Work,
            retry=True,
        )

    def stop_conversation(self, conversation_id: UUID, request_key: str) -> WorkList:
        return call(
            lambda: stop_conversation_agent_runs.sync_detailed(
                client=self._client, conversation_id=conversation_id, idempotency_key=request_key
            ),
            WorkList,
            retry=True,
        )

    def create(
        self,
        *,
        agent_id: UUID,
        arguments: dict[str, Any],
        request_key: str,
        operation: str | None = None,
        conversation_id: UUID | None = None,
    ) -> Work:
        body = CreateAgentRunInput(agent_id=agent_id, arguments=CreateAgentRunInputArguments.from_dict(arguments))
        if operation is not None:
            body.operation_key = operation
        if conversation_id is not None:
            body.conversation_id = conversation_id
        return self.create_from_input(body, request_key)


class AsyncAgentRuns:
    async def summaries(
        self,
        *,
        search: str | Unset = UNSET,
        sort: w.ListWorkSummariesSort | Unset = UNSET,
        direction: w.ListWorkSummariesDirection | Unset = UNSET,
        agent_id: UUID | Unset = UNSET,
        conversation_id: UUID | Unset = UNSET,
        parent_id: UUID | Unset = UNSET,
        status: w.WorkStatus | Unset = UNSET,
        purpose: w.ListWorkSummariesPurpose | Unset = UNSET,
        roots_only: bool | Unset = UNSET,
        cursor: str | Unset = UNSET,
        limit: int | Unset = UNSET,
    ) -> w.WorkSummaryPage:
        return await acall(
            lambda: list_work_summaries.asyncio_detailed(
                client=self._client,
                search=search,
                sort=sort,
                direction=direction,
                agent_id=agent_id,
                conversation_id=conversation_id,
                parent_id=parent_id,
                status=status,
                purpose=purpose,
                roots_only=roots_only,
                cursor=cursor,
                limit=limit,
            ),
            w.WorkSummaryPage,
            retry=True,
        )

    async def inspect(self, agent_run_id: UUID) -> w.WorkInspection:
        return await acall(
            lambda: inspect_work.asyncio_detailed(agent_run_id=agent_run_id, client=self._client),
            w.WorkInspection,
            retry=True,
        )

    async def activity(
        self,
        agent_run_id: UUID,
        *,
        cursor: str | Unset = UNSET,
        after_sequence: int | Unset = UNSET,
        limit: int | Unset = UNSET,
    ) -> w.WorkActivityPage:
        return await acall(
            lambda: list_work_activity.asyncio_detailed(
                agent_run_id=agent_run_id,
                client=self._client,
                cursor=cursor,
                after_sequence=after_sequence,
                limit=limit,
            ),
            w.WorkActivityPage,
            retry=True,
        )

    async def diagnostics(
        self,
        agent_run_id: UUID,
        *,
        attempt_id: UUID | Unset = UNSET,
        kind: w.ListWorkDiagnosticsKind | Unset = UNSET,
        cursor: str | Unset = UNSET,
        limit: int | Unset = UNSET,
    ) -> w.WorkDiagnosticPage:
        return await acall(
            lambda: list_work_diagnostics.asyncio_detailed(
                agent_run_id=agent_run_id,
                client=self._client,
                attempt_id=attempt_id,
                kind=kind,
                cursor=cursor,
                limit=limit,
            ),
            w.WorkDiagnosticPage,
            retry=True,
        )

    async def map(
        self,
        agent_run_id: UUID,
        *,
        relation_kind: w.GetWorkMapRelationKind | Unset = UNSET,
        cursor: str | Unset = UNSET,
    ) -> w.AgentInspectionMap:
        return await acall(
            lambda: get_work_map.asyncio_detailed(
                agent_run_id=agent_run_id, client=self._client, relation_kind=relation_kind, cursor=cursor
            ),
            w.AgentInspectionMap,
            retry=True,
        )

    async def policy(self) -> WorkspacePolicy:
        return await acall(
            lambda: get_workspace_policy.asyncio_detailed(client=self._client),
            WorkspacePolicy,
            retry=True,
        )

    async def set_policy(self, configuration: WorkspacePolicy) -> WorkspacePolicy:
        return await acall(
            lambda: set_workspace_policy.asyncio_detailed(client=self._client, body=configuration),
            WorkspacePolicy,
            retry=False,
        )

    async def prepare_research(
        self, agent_run_id: UUID, configuration: ResearchInput, request_key: str
    ) -> Work:
        """Request review of the exact inputs to release to public research."""
        return await acall(
            lambda: prepare_work_research.asyncio_detailed(
                client=self._client,
                agent_run_id=agent_run_id,
                body=configuration,
                idempotency_key=request_key,
            ),
            Work,
            retry=True,
        )

    async def start_research(self, agent_run_id: UUID, operation_id: UUID, request_key: str) -> Work:
        """Start the restricted child after its inputs have been approved."""
        return await acall(
            lambda: start_work_research.asyncio_detailed(
                client=self._client,
                agent_run_id=agent_run_id,
                operation_id=operation_id,
                idempotency_key=request_key,
            ),
            Work,
            retry=True,
        )

    async def commands(self, agent_run_id: UUID) -> WorkCommandList:
        return await acall(
            lambda: list_workspace_commands.asyncio_detailed(client=self._client, agent_run_id=agent_run_id),
            WorkCommandList,
            retry=True,
        )

    async def files(self, agent_run_id: UUID) -> WorkFileList:
        return await acall(
            lambda: list_workspace_work_files.asyncio_detailed(
                client=self._client, agent_run_id=agent_run_id
            ),
            WorkFileList,
            retry=True,
        )

    async def download_file(self, agent_run_id: UUID, file_id: UUID) -> bytes:
        result = await acall(
            lambda: download_workspace_work_file.asyncio_detailed(
                client=self._client, agent_run_id=agent_run_id, file_id=file_id
            ),
            File,
            retry=True,
        )
        return result.payload.read()

    def __init__(self, client: TransportClient) -> None:
        self._client = client

    async def create_from_input(self, configuration: CreateAgentRunInput, request_key: str) -> Work:
        return await acall(
            lambda: create_agent_run.asyncio_detailed(
                client=self._client, body=configuration, idempotency_key=request_key
            ),
            Work,
            retry=True,
        )

    async def list(
        self,
    ) -> WorkList:
        return await acall(
            lambda: list_agent_runs.asyncio_detailed(
                client=self._client,
            ),
            WorkList,
            retry=True,
        )

    async def get(self, agent_run_id: UUID) -> Work:
        return await acall(
            lambda: get_workspace_agent_run.asyncio_detailed(client=self._client, agent_run_id=agent_run_id),
            Work,
            retry=True,
        )

    async def respond(self, agent_run_id: UUID, configuration: WorkResponse, request_key: str) -> Work:
        return await acall(
            lambda: respond_to_agent_run.asyncio_detailed(
                client=self._client,
                agent_run_id=agent_run_id,
                body=configuration,
                idempotency_key=request_key,
            ),
            Work,
            retry=True,
        )

    async def update(self, agent_run_id: UUID, configuration: WorkTaskUpdate, request_key: str) -> Work:
        return await acall(
            lambda: update_agent_run.asyncio_detailed(
                client=self._client,
                agent_run_id=agent_run_id,
                body=configuration,
                idempotency_key=request_key,
            ),
            Work,
            retry=True,
        )

    async def stop(self, agent_run_id: UUID, request_key: str) -> Work:
        return await acall(
            lambda: stop_agent_run.asyncio_detailed(
                client=self._client, agent_run_id=agent_run_id, idempotency_key=request_key
            ),
            Work,
            retry=True,
        )

    async def resume(self, agent_run_id: UUID, request_key: str) -> Work:
        return await acall(
            lambda: resume_agent_run.asyncio_detailed(
                client=self._client, agent_run_id=agent_run_id, idempotency_key=request_key
            ),
            Work,
            retry=True,
        )

    async def reconcile(self, agent_run_id: UUID, operation_id: UUID, request_key: str) -> Work:
        """Request evidence lookup for an uncertain hosted operation; never resubmit it."""
        return await acall(
            lambda: request_hosted_reconciliation.asyncio_detailed(
                client=self._client,
                agent_run_id=agent_run_id,
                operation_id=operation_id,
                idempotency_key=request_key,
            ),
            Work,
            retry=True,
        )

    async def stop_conversation(self, conversation_id: UUID, request_key: str) -> WorkList:
        return await acall(
            lambda: stop_conversation_agent_runs.asyncio_detailed(
                client=self._client, conversation_id=conversation_id, idempotency_key=request_key
            ),
            WorkList,
            retry=True,
        )

    async def create(
        self,
        *,
        agent_id: UUID,
        arguments: dict[str, Any],
        request_key: str,
        operation: str | None = None,
        conversation_id: UUID | None = None,
    ) -> Work:
        body = CreateAgentRunInput(agent_id=agent_id, arguments=CreateAgentRunInputArguments.from_dict(arguments))
        if operation is not None:
            body.operation_key = operation
        if conversation_id is not None:
            body.conversation_id = conversation_id
        return await self.create_from_input(body, request_key)
