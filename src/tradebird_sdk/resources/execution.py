from __future__ import annotations

from io import BytesIO
from urllib.parse import quote
from uuid import UUID

from .._transport import acall, call
from ..generated.work.api.default import (
    assess_work_buyer,
    authorize_work_operation,
    bootstrap_hosted_execution,
    claim_work,
    delegate_work,
    deliver_runner_text_file,
    download_runner_work_file,
    finish_work_command,
    get_work_invocation,
    get_work_reconciliation,
    list_runner_commands,
    list_runner_work_files,
    prepare_work_operation,
    read_work_source,
    reconcile_work_operation,
    renew_work,
    report_work,
    report_work_diagnostics,
    report_work_operation,
    report_work_usage,
    run_managed_workspace_action,
    start_work_command,
    upload_work_file,
)
from ..generated.work.client import Client as TransportClient
from ..generated.work.models.delegate_work import DelegateWork
from ..generated.work.models.hosted_bootstrap import HostedBootstrap
from ..generated.work.models.hosted_bootstrap_request import HostedBootstrapRequest
from ..generated.work.models.prepare_work_operation import PrepareWorkOperation
from ..generated.work.models.runner_work_claim import RunnerWorkClaim
from ..generated.work.models.runner_work_invocation import RunnerWorkInvocation
from ..generated.work.models.runner_work_report import RunnerWorkReport
from ..generated.work.models.work import Work
from ..generated.work.models.work_command import WorkCommand
from ..generated.work.models.work_command_input import WorkCommandInput
from ..generated.work.models.work_command_list import WorkCommandList
from ..generated.work.models.work_command_result import WorkCommandResult
from ..generated.work.models.work_file import WorkFile
from ..generated.work.models.work_file_list import WorkFileList
from ..generated.work.models.work_operation import WorkOperation
from ..generated.work.models.work_operation_outcome import WorkOperationOutcome
from ..generated.work.models.work_reconciliation import WorkReconciliation
from ..generated.work.models.work_source_read import WorkSourceRead
from ..generated.work.models.work_source_request import WorkSourceRequest
from ..generated.work.models.work_usage import WorkUsage
from ..generated.work.models.workspace_action import WorkspaceAction
from ..generated.work.models.workspace_action_result import WorkspaceActionResult
from ..generated.work.types import File
from ..models import work as w


class Execution:
    def diagnostics(
        self, attempt_id: UUID, batch: w.WorkDiagnosticBatch
    ) -> w.WorkDiagnosticReceipt:
        return call(
            lambda: report_work_diagnostics.sync_detailed(
                attempt_id=attempt_id, client=self._client, body=batch
            ),
            w.WorkDiagnosticReceipt,
            retry=False,
        )

    def deliver_text_file(self, attempt_id: UUID, file_id: UUID) -> WorkFile:
        """Retain a passive text/CSV/JSON/Markdown result, without cloud execution."""
        return call(
            lambda: deliver_runner_text_file.sync_detailed(
                client=self._client, attempt_id=attempt_id, file_id=file_id
            ),
            WorkFile,
            retry=True,
        )

    def workspace_action(self, attempt_id: UUID, action: WorkspaceAction) -> WorkspaceActionResult:
        # An ambiguous command response requires receipt inspection, never an automatic replay.
        return call(
            lambda: run_managed_workspace_action.sync_detailed(
                client=self._client, attempt_id=attempt_id, body=action
            ),
            WorkspaceActionResult,
            retry=False,
        )

    def commands(self, attempt_id: UUID) -> WorkCommandList:
        return call(
            lambda: list_runner_commands.sync_detailed(client=self._client, attempt_id=attempt_id),
            WorkCommandList,
            retry=True,
        )

    def start_command(
        self, attempt_id: UUID, configuration: WorkCommandInput, request_key: str
    ) -> WorkCommand:
        return call(
            lambda: start_work_command.sync_detailed(
                client=self._client,
                attempt_id=attempt_id,
                body=configuration,
                idempotency_key=request_key,
            ),
            WorkCommand,
            retry=True,
        )

    def finish_command(
        self, attempt_id: UUID, command_id: UUID, configuration: WorkCommandResult, request_key: str
    ) -> WorkCommand:
        return call(
            lambda: finish_work_command.sync_detailed(
                client=self._client,
                attempt_id=attempt_id,
                command_id=command_id,
                body=configuration,
                idempotency_key=request_key,
            ),
            WorkCommand,
            retry=True,
        )

    def files(self, attempt_id: UUID) -> WorkFileList:
        return call(
            lambda: list_runner_work_files.sync_detailed(
                client=self._client, attempt_id=attempt_id
            ),
            WorkFileList,
            retry=True,
        )

    def download_file(self, attempt_id: UUID, file_id: UUID) -> bytes:
        result = call(
            lambda: download_runner_work_file.sync_detailed(
                client=self._client, attempt_id=attempt_id, file_id=file_id
            ),
            File,
            retry=True,
        )
        return result.payload.read()

    def upload_file(self, attempt_id: UUID, name: str, data: bytes, request_key: str) -> WorkFile:
        if len(data) > 64 * 1024 * 1024:
            raise ValueError("Task files cannot exceed 64 MiB")
        return call(
            lambda: upload_work_file.sync_detailed(
                client=self._client,
                attempt_id=attempt_id,
                x_file_name=quote(name, safe="/"),
                body=File(payload=BytesIO(data)),
                idempotency_key=request_key,
            ),
            WorkFile,
            retry=True,
        )

    def __init__(self, client: TransportClient) -> None:
        self._client = client

    def claim(self, configuration: RunnerWorkClaim, request_key: str) -> RunnerWorkInvocation:
        return call(
            lambda: claim_work.sync_detailed(
                client=self._client, body=configuration, idempotency_key=request_key
            ),
            RunnerWorkInvocation,
            retry=True,
        )

    def get(self, attempt_id: UUID) -> RunnerWorkInvocation:
        return call(
            lambda: get_work_invocation.sync_detailed(client=self._client, attempt_id=attempt_id),
            RunnerWorkInvocation,
            retry=True,
        )

    def renew(self, attempt_id: UUID) -> RunnerWorkInvocation:
        return call(
            lambda: renew_work.sync_detailed(client=self._client, attempt_id=attempt_id),
            RunnerWorkInvocation,
            retry=False,
        )

    def report(self, attempt_id: UUID, configuration: RunnerWorkReport, request_key: str) -> Work:
        return call(
            lambda: report_work.sync_detailed(
                client=self._client,
                attempt_id=attempt_id,
                body=configuration,
                idempotency_key=request_key,
            ),
            Work,
            retry=True,
        )

    def prepare(
        self, attempt_id: UUID, configuration: PrepareWorkOperation, request_key: str
    ) -> WorkOperation:
        return call(
            lambda: prepare_work_operation.sync_detailed(
                client=self._client,
                attempt_id=attempt_id,
                body=configuration,
                idempotency_key=request_key,
            ),
            WorkOperation,
            retry=True,
        )

    def authorize(self, attempt_id: UUID, operation_id: UUID, request_key: str) -> WorkOperation:
        return call(
            lambda: authorize_work_operation.sync_detailed(
                client=self._client,
                attempt_id=attempt_id,
                operation_id=operation_id,
                idempotency_key=request_key,
            ),
            WorkOperation,
            retry=False,
        )

    def outcome(
        self,
        attempt_id: UUID,
        operation_id: UUID,
        configuration: WorkOperationOutcome,
        request_key: str,
    ) -> WorkOperation:
        return call(
            lambda: report_work_operation.sync_detailed(
                client=self._client,
                attempt_id=attempt_id,
                operation_id=operation_id,
                body=configuration,
                idempotency_key=request_key,
            ),
            WorkOperation,
            retry=True,
        )

    def delegate(self, attempt_id: UUID, configuration: DelegateWork, request_key: str) -> Work:
        return call(
            lambda: delegate_work.sync_detailed(
                client=self._client,
                attempt_id=attempt_id,
                body=configuration,
                idempotency_key=request_key,
            ),
            Work,
            retry=True,
        )

    def assess_buyer(
        self, attempt_id: UUID, configuration: w.WorkBuyerAssessment, request_key: str
    ) -> w.WorkBuyerAssessmentReceipt:
        return call(
            lambda: assess_work_buyer.sync_detailed(
                client=self._client,
                attempt_id=attempt_id,
                body=configuration,
                idempotency_key=request_key,
            ),
            w.WorkBuyerAssessmentReceipt,
            retry=True,
        )

    def read_source(
        self, attempt_id: UUID, configuration: WorkSourceRequest, request_key: str
    ) -> WorkSourceRead:
        return call(
            lambda: read_work_source.sync_detailed(
                client=self._client,
                attempt_id=attempt_id,
                body=configuration,
                idempotency_key=request_key,
            ),
            WorkSourceRead,
            retry=True,
        )

    def usage(self, attempt_id: UUID, configuration: WorkUsage, request_key: str) -> Work:
        return call(
            lambda: report_work_usage.sync_detailed(
                client=self._client,
                attempt_id=attempt_id,
                body=configuration,
                idempotency_key=request_key,
            ),
            Work,
            retry=True,
        )

    def reconciliation(self, operation_id: UUID) -> WorkReconciliation:
        return call(
            lambda: get_work_reconciliation.sync_detailed(
                client=self._client, operation_id=operation_id
            ),
            WorkReconciliation,
            retry=True,
        )

    def reconcile(
        self, operation_id: UUID, configuration: WorkOperationOutcome, request_key: str
    ) -> WorkOperation:
        return call(
            lambda: reconcile_work_operation.sync_detailed(
                client=self._client,
                operation_id=operation_id,
                body=configuration,
                idempotency_key=request_key,
            ),
            WorkOperation,
            retry=True,
        )


class AsyncExecution:
    async def diagnostics(
        self, attempt_id: UUID, batch: w.WorkDiagnosticBatch
    ) -> w.WorkDiagnosticReceipt:
        return await acall(
            lambda: report_work_diagnostics.asyncio_detailed(
                attempt_id=attempt_id, client=self._client, body=batch
            ),
            w.WorkDiagnosticReceipt,
            retry=False,
        )

    async def deliver_text_file(self, attempt_id: UUID, file_id: UUID) -> WorkFile:
        """Retain a passive text/CSV/JSON/Markdown result, without cloud execution."""
        return await acall(
            lambda: deliver_runner_text_file.asyncio_detailed(
                client=self._client, attempt_id=attempt_id, file_id=file_id
            ),
            WorkFile,
            retry=True,
        )

    async def workspace_action(
        self, attempt_id: UUID, action: WorkspaceAction
    ) -> WorkspaceActionResult:
        # An ambiguous command response requires receipt inspection, never an automatic replay.
        return await acall(
            lambda: run_managed_workspace_action.asyncio_detailed(
                client=self._client, attempt_id=attempt_id, body=action
            ),
            WorkspaceActionResult,
            retry=False,
        )

    async def commands(self, attempt_id: UUID) -> WorkCommandList:
        return await acall(
            lambda: list_runner_commands.asyncio_detailed(
                client=self._client, attempt_id=attempt_id
            ),
            WorkCommandList,
            retry=True,
        )

    async def start_command(
        self, attempt_id: UUID, configuration: WorkCommandInput, request_key: str
    ) -> WorkCommand:
        return await acall(
            lambda: start_work_command.asyncio_detailed(
                client=self._client,
                attempt_id=attempt_id,
                body=configuration,
                idempotency_key=request_key,
            ),
            WorkCommand,
            retry=True,
        )

    async def finish_command(
        self, attempt_id: UUID, command_id: UUID, configuration: WorkCommandResult, request_key: str
    ) -> WorkCommand:
        return await acall(
            lambda: finish_work_command.asyncio_detailed(
                client=self._client,
                attempt_id=attempt_id,
                command_id=command_id,
                body=configuration,
                idempotency_key=request_key,
            ),
            WorkCommand,
            retry=True,
        )

    async def files(self, attempt_id: UUID) -> WorkFileList:
        return await acall(
            lambda: list_runner_work_files.asyncio_detailed(
                client=self._client, attempt_id=attempt_id
            ),
            WorkFileList,
            retry=True,
        )

    async def download_file(self, attempt_id: UUID, file_id: UUID) -> bytes:
        result = await acall(
            lambda: download_runner_work_file.asyncio_detailed(
                client=self._client, attempt_id=attempt_id, file_id=file_id
            ),
            File,
            retry=True,
        )
        return result.payload.read()

    async def upload_file(
        self, attempt_id: UUID, name: str, data: bytes, request_key: str
    ) -> WorkFile:
        if len(data) > 64 * 1024 * 1024:
            raise ValueError("Task files cannot exceed 64 MiB")
        return await acall(
            lambda: upload_work_file.asyncio_detailed(
                client=self._client,
                attempt_id=attempt_id,
                x_file_name=quote(name, safe="/"),
                body=File(payload=BytesIO(data)),
                idempotency_key=request_key,
            ),
            WorkFile,
            retry=True,
        )

    async def bootstrap(self, session_id: UUID) -> HostedBootstrap:
        return await acall(
            lambda: bootstrap_hosted_execution.asyncio_detailed(
                client=self._client, body=HostedBootstrapRequest(session_id=session_id)
            ),
            HostedBootstrap,
            retry=True,
        )

    def __init__(self, client: TransportClient) -> None:
        self._client = client

    async def claim(self, configuration: RunnerWorkClaim, request_key: str) -> RunnerWorkInvocation:
        return await acall(
            lambda: claim_work.asyncio_detailed(
                client=self._client, body=configuration, idempotency_key=request_key
            ),
            RunnerWorkInvocation,
            retry=True,
        )

    async def get(self, attempt_id: UUID) -> RunnerWorkInvocation:
        return await acall(
            lambda: get_work_invocation.asyncio_detailed(
                client=self._client, attempt_id=attempt_id
            ),
            RunnerWorkInvocation,
            retry=True,
        )

    async def renew(self, attempt_id: UUID) -> RunnerWorkInvocation:
        return await acall(
            lambda: renew_work.asyncio_detailed(client=self._client, attempt_id=attempt_id),
            RunnerWorkInvocation,
            retry=False,
        )

    async def report(
        self, attempt_id: UUID, configuration: RunnerWorkReport, request_key: str
    ) -> Work:
        return await acall(
            lambda: report_work.asyncio_detailed(
                client=self._client,
                attempt_id=attempt_id,
                body=configuration,
                idempotency_key=request_key,
            ),
            Work,
            retry=True,
        )

    async def prepare(
        self, attempt_id: UUID, configuration: PrepareWorkOperation, request_key: str
    ) -> WorkOperation:
        return await acall(
            lambda: prepare_work_operation.asyncio_detailed(
                client=self._client,
                attempt_id=attempt_id,
                body=configuration,
                idempotency_key=request_key,
            ),
            WorkOperation,
            retry=True,
        )

    async def authorize(
        self, attempt_id: UUID, operation_id: UUID, request_key: str
    ) -> WorkOperation:
        return await acall(
            lambda: authorize_work_operation.asyncio_detailed(
                client=self._client,
                attempt_id=attempt_id,
                operation_id=operation_id,
                idempotency_key=request_key,
            ),
            WorkOperation,
            retry=False,
        )

    async def outcome(
        self,
        attempt_id: UUID,
        operation_id: UUID,
        configuration: WorkOperationOutcome,
        request_key: str,
    ) -> WorkOperation:
        return await acall(
            lambda: report_work_operation.asyncio_detailed(
                client=self._client,
                attempt_id=attempt_id,
                operation_id=operation_id,
                body=configuration,
                idempotency_key=request_key,
            ),
            WorkOperation,
            retry=True,
        )

    async def delegate(
        self, attempt_id: UUID, configuration: DelegateWork, request_key: str
    ) -> Work:
        return await acall(
            lambda: delegate_work.asyncio_detailed(
                client=self._client,
                attempt_id=attempt_id,
                body=configuration,
                idempotency_key=request_key,
            ),
            Work,
            retry=True,
        )

    async def assess_buyer(
        self, attempt_id: UUID, configuration: w.WorkBuyerAssessment, request_key: str
    ) -> w.WorkBuyerAssessmentReceipt:
        return await acall(
            lambda: assess_work_buyer.asyncio_detailed(
                client=self._client,
                attempt_id=attempt_id,
                body=configuration,
                idempotency_key=request_key,
            ),
            w.WorkBuyerAssessmentReceipt,
            retry=True,
        )

    async def read_source(
        self, attempt_id: UUID, configuration: WorkSourceRequest, request_key: str
    ) -> WorkSourceRead:
        return await acall(
            lambda: read_work_source.asyncio_detailed(
                client=self._client,
                attempt_id=attempt_id,
                body=configuration,
                idempotency_key=request_key,
            ),
            WorkSourceRead,
            retry=True,
        )

    async def usage(self, attempt_id: UUID, configuration: WorkUsage, request_key: str) -> Work:
        return await acall(
            lambda: report_work_usage.asyncio_detailed(
                client=self._client,
                attempt_id=attempt_id,
                body=configuration,
                idempotency_key=request_key,
            ),
            Work,
            retry=True,
        )

    async def reconciliation(self, operation_id: UUID) -> WorkReconciliation:
        return await acall(
            lambda: get_work_reconciliation.asyncio_detailed(
                client=self._client, operation_id=operation_id
            ),
            WorkReconciliation,
            retry=True,
        )

    async def reconcile(
        self, operation_id: UUID, configuration: WorkOperationOutcome, request_key: str
    ) -> WorkOperation:
        return await acall(
            lambda: reconcile_work_operation.asyncio_detailed(
                client=self._client,
                operation_id=operation_id,
                body=configuration,
                idempotency_key=request_key,
            ),
            WorkOperation,
            retry=True,
        )
