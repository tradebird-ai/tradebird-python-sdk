from __future__ import annotations

from uuid import UUID

from .._transport import acall, call
from ..generated.foundation.api.default import (
    browse_knowledge,
    compare_knowledge_content,
    create_knowledge_item,
    download_received_knowledge_file,
    edit_knowledge_content,
    get_knowledge_access,
    get_knowledge_item,
    get_knowledge_processing,
    list_knowledge_history,
    list_received_knowledge,
    list_recovery_candidates,
    preview_knowledge_edit,
    read_agent_knowledge,
    read_knowledge_content,
    read_received_knowledge,
    replace_knowledge_content,
    restore_knowledge_content,
    retry_knowledge_processing,
    set_knowledge_access,
    update_knowledge_item,
)
from ..generated.foundation.client import Client as TransportClient
from ..generated.foundation.models.agent_knowledge_read import AgentKnowledgeRead
from ..generated.foundation.models.agent_knowledge_result import AgentKnowledgeResult
from ..generated.foundation.models.compare_knowledge_content import CompareKnowledgeContent
from ..generated.foundation.models.create_knowledge_request import CreateKnowledgeRequest
from ..generated.foundation.models.edit_knowledge_content import EditKnowledgeContent
from ..generated.foundation.models.knowledge import Knowledge as KnowledgeItem
from ..generated.foundation.models.knowledge_catalogue import KnowledgeCatalogue
from ..generated.foundation.models.knowledge_change import KnowledgeChange
from ..generated.foundation.models.knowledge_content import KnowledgeContent
from ..generated.foundation.models.knowledge_history import KnowledgeHistory
from ..generated.foundation.models.knowledge_processing import KnowledgeProcessing
from ..generated.foundation.models.knowledge_query import KnowledgeQuery
from ..generated.foundation.models.received_knowledge_share_page import ReceivedKnowledgeSharePage
from ..generated.foundation.models.recovery_candidate_list import RecoveryCandidateList
from ..generated.foundation.models.recovery_resource_kind import RecoveryResourceKind
from ..generated.foundation.models.replace_knowledge_content import ReplaceKnowledgeContent
from ..generated.foundation.models.resource_access import ResourceAccess
from ..generated.foundation.models.restore_knowledge_content import RestoreKnowledgeContent
from ..generated.foundation.models.set_resource_access import SetResourceAccess
from ..generated.foundation.models.shared_knowledge_version import SharedKnowledgeVersion
from ..generated.foundation.models.update_knowledge_request import UpdateKnowledgeRequest
from ..generated.foundation.types import UNSET, File


class Knowledge:
    def received(
        self, *, limit: int = 20, cursor: UUID | None = None, session_id: UUID | None = None
    ) -> ReceivedKnowledgeSharePage:
        """List authorized disclosures; conversation filters apply before pagination."""
        return call(
            lambda: list_received_knowledge.sync_detailed(
                client=self._client,
                x_tenant_id="",
                limit=limit,
                cursor=cursor if cursor is not None else UNSET,
                session_id=session_id if session_id is not None else UNSET,
            ),
            ReceivedKnowledgeSharePage,
            retry=True,
        )

    def received_share(self, id: UUID) -> SharedKnowledgeVersion:
        """Read only the exact approved version, without private source metadata."""
        return call(
            lambda: read_received_knowledge.sync_detailed(
                client=self._client, x_tenant_id="", id=id
            ),
            SharedKnowledgeVersion,
            retry=True,
        )

    def download_received_file(self, id: UUID, file_id: UUID) -> bytes:
        """Download one file from the pinned disclosure under current recipient access."""
        result = call(
            lambda: download_received_knowledge_file.sync_detailed(
                client=self._client, x_tenant_id="", id=id, file_id=file_id
            ),
            File,
            retry=True,
        )
        return result.payload.read()

    def recovery_candidates(self, query: str = "") -> RecoveryCandidateList:
        """List named resources without a manager; administrator access required."""
        return call(
            lambda: list_recovery_candidates.sync_detailed(
                client=self._client,
                x_tenant_id="",
                kind=RecoveryResourceKind.KNOWLEDGE,
                query=query,
            ),
            RecoveryCandidateList,
            retry=True,
        )

    def browse(self, configuration: KnowledgeQuery) -> KnowledgeCatalogue:
        return call(
            lambda: browse_knowledge.sync_detailed(
                client=self._client, x_tenant_id="", body=configuration
            ),
            KnowledgeCatalogue,
            retry=True,
        )

    def get(self, id: UUID) -> KnowledgeItem:
        return call(
            lambda: get_knowledge_item.sync_detailed(client=self._client, x_tenant_id="", id=id),
            KnowledgeItem,
            retry=True,
        )

    def create(self, configuration: CreateKnowledgeRequest, *, request_key: str) -> KnowledgeItem:
        return call(
            lambda: create_knowledge_item.sync_detailed(
                client=self._client, x_tenant_id="", body=configuration, idempotency_key=request_key
            ),
            KnowledgeItem,
            retry=True,
        )

    def update(
        self, id: UUID, configuration: UpdateKnowledgeRequest, *, request_key: str
    ) -> KnowledgeItem:
        return call(
            lambda: update_knowledge_item.sync_detailed(
                client=self._client,
                x_tenant_id="",
                id=id,
                body=configuration,
                idempotency_key=request_key,
            ),
            KnowledgeItem,
            retry=True,
        )

    def replace(
        self, id: UUID, configuration: ReplaceKnowledgeContent, *, request_key: str
    ) -> KnowledgeChange:
        return call(
            lambda: replace_knowledge_content.sync_detailed(
                client=self._client,
                x_tenant_id="",
                id=id,
                body=configuration,
                idempotency_key=request_key,
            ),
            KnowledgeChange,
            retry=True,
        )

    def __init__(self, client: TransportClient) -> None:
        self._client = client

    def content(
        self, id: UUID, *, version_id: UUID | None = None, offset: int = 0, limit: int = 32000
    ) -> KnowledgeContent:
        """Read a saved version with explicit character bounds; use its version_id as the edit base."""
        from ..generated.foundation.types import UNSET

        return call(
            lambda: read_knowledge_content.sync_detailed(
                client=self._client,
                id=id,
                x_tenant_id="",
                version_id=version_id if version_id is not None else UNSET,
                offset=offset,
                limit=limit,
            ),
            KnowledgeContent,
            retry=True,
        )

    def history(self, id: UUID, *, before_version: int | None = None) -> KnowledgeHistory:
        return call(
            lambda: list_knowledge_history.sync_detailed(
                client=self._client,
                id=id,
                x_tenant_id="",
                before_version=before_version if before_version is not None else UNSET,
            ),
            KnowledgeHistory,
            retry=True,
        )

    def compare(self, id: UUID, configuration: CompareKnowledgeContent) -> KnowledgeChange:
        return call(
            lambda: compare_knowledge_content.sync_detailed(
                client=self._client, id=id, x_tenant_id="", body=configuration
            ),
            KnowledgeChange,
            retry=True,
        )

    def preview_edit(self, id: UUID, configuration: EditKnowledgeContent) -> KnowledgeChange:
        return call(
            lambda: preview_knowledge_edit.sync_detailed(
                client=self._client, id=id, x_tenant_id="", body=configuration
            ),
            KnowledgeChange,
            retry=True,
        )

    def edit(
        self, id: UUID, configuration: EditKnowledgeContent, request_key: str
    ) -> KnowledgeChange:
        return call(
            lambda: edit_knowledge_content.sync_detailed(
                client=self._client,
                id=id,
                x_tenant_id="",
                body=configuration,
                idempotency_key=request_key,
            ),
            KnowledgeChange,
            retry=True,
        )

    def restore(
        self, id: UUID, configuration: RestoreKnowledgeContent, request_key: str
    ) -> KnowledgeChange:
        return call(
            lambda: restore_knowledge_content.sync_detailed(
                client=self._client,
                id=id,
                x_tenant_id="",
                body=configuration,
                idempotency_key=request_key,
            ),
            KnowledgeChange,
            retry=True,
        )

    def read(
        self, agent_id: UUID, revision_id: UUID, configuration: AgentKnowledgeRead
    ) -> AgentKnowledgeResult:
        return call(
            lambda: read_agent_knowledge.sync_detailed(
                client=self._client,
                agent_id=agent_id,
                revision_id=revision_id,
                body=configuration,
                x_tenant_id="",
            ),
            AgentKnowledgeResult,
            retry=True,
        )

    def processing(self, source_id: UUID, version_id: UUID) -> KnowledgeProcessing:
        return call(
            lambda: get_knowledge_processing.sync_detailed(
                client=self._client, source_id=source_id, version_id=version_id, x_tenant_id=""
            ),
            KnowledgeProcessing,
            retry=True,
        )

    def retry_processing(
        self, source_id: UUID, version_id: UUID, request_key: str
    ) -> KnowledgeProcessing:
        return call(
            lambda: retry_knowledge_processing.sync_detailed(
                client=self._client,
                source_id=source_id,
                version_id=version_id,
                idempotency_key=request_key,
                x_tenant_id="",
            ),
            KnowledgeProcessing,
            retry=True,
        )

    def get_access(self, id: UUID) -> ResourceAccess:
        return call(
            lambda: get_knowledge_access.sync_detailed(client=self._client, id=id, x_tenant_id=""),
            ResourceAccess,
            retry=True,
        )

    def set_access(
        self, id: UUID, configuration: SetResourceAccess, request_key: str
    ) -> ResourceAccess:
        return call(
            lambda: set_knowledge_access.sync_detailed(
                client=self._client,
                id=id,
                body=configuration,
                idempotency_key=request_key,
                x_tenant_id="",
            ),
            ResourceAccess,
            retry=True,
        )


class AsyncKnowledge:
    async def received(
        self, *, limit: int = 20, cursor: UUID | None = None, session_id: UUID | None = None
    ) -> ReceivedKnowledgeSharePage:
        return await acall(
            lambda: list_received_knowledge.asyncio_detailed(
                client=self._client,
                x_tenant_id="",
                limit=limit,
                cursor=cursor if cursor is not None else UNSET,
                session_id=session_id if session_id is not None else UNSET,
            ),
            ReceivedKnowledgeSharePage,
            retry=True,
        )

    async def received_share(self, id: UUID) -> SharedKnowledgeVersion:
        return await acall(
            lambda: read_received_knowledge.asyncio_detailed(
                client=self._client, x_tenant_id="", id=id
            ),
            SharedKnowledgeVersion,
            retry=True,
        )

    async def download_received_file(self, id: UUID, file_id: UUID) -> bytes:
        result = await acall(
            lambda: download_received_knowledge_file.asyncio_detailed(
                client=self._client, x_tenant_id="", id=id, file_id=file_id
            ),
            File,
            retry=True,
        )
        return result.payload.read()

    async def recovery_candidates(self, query: str = "") -> RecoveryCandidateList:
        """List named resources without a manager; administrator access required."""
        return await acall(
            lambda: list_recovery_candidates.asyncio_detailed(
                client=self._client,
                x_tenant_id="",
                kind=RecoveryResourceKind.KNOWLEDGE,
                query=query,
            ),
            RecoveryCandidateList,
            retry=True,
        )

    async def browse(self, configuration: KnowledgeQuery) -> KnowledgeCatalogue:
        return await acall(
            lambda: browse_knowledge.asyncio_detailed(
                client=self._client, x_tenant_id="", body=configuration
            ),
            KnowledgeCatalogue,
            retry=True,
        )

    async def get(self, id: UUID) -> KnowledgeItem:
        return await acall(
            lambda: get_knowledge_item.asyncio_detailed(client=self._client, x_tenant_id="", id=id),
            KnowledgeItem,
            retry=True,
        )

    async def create(
        self, configuration: CreateKnowledgeRequest, *, request_key: str
    ) -> KnowledgeItem:
        return await acall(
            lambda: create_knowledge_item.asyncio_detailed(
                client=self._client, x_tenant_id="", body=configuration, idempotency_key=request_key
            ),
            KnowledgeItem,
            retry=True,
        )

    async def update(
        self, id: UUID, configuration: UpdateKnowledgeRequest, *, request_key: str
    ) -> KnowledgeItem:
        return await acall(
            lambda: update_knowledge_item.asyncio_detailed(
                client=self._client,
                x_tenant_id="",
                id=id,
                body=configuration,
                idempotency_key=request_key,
            ),
            KnowledgeItem,
            retry=True,
        )

    async def replace(
        self, id: UUID, configuration: ReplaceKnowledgeContent, *, request_key: str
    ) -> KnowledgeChange:
        return await acall(
            lambda: replace_knowledge_content.asyncio_detailed(
                client=self._client,
                x_tenant_id="",
                id=id,
                body=configuration,
                idempotency_key=request_key,
            ),
            KnowledgeChange,
            retry=True,
        )

    def __init__(self, client: TransportClient) -> None:
        self._client = client

    async def content(
        self, id: UUID, *, version_id: UUID | None = None, offset: int = 0, limit: int = 32000
    ) -> KnowledgeContent:
        """Read a saved version with explicit character bounds; use its version_id as the edit base."""
        from ..generated.foundation.types import UNSET

        return await acall(
            lambda: read_knowledge_content.asyncio_detailed(
                client=self._client,
                id=id,
                x_tenant_id="",
                version_id=version_id if version_id is not None else UNSET,
                offset=offset,
                limit=limit,
            ),
            KnowledgeContent,
            retry=True,
        )

    async def history(self, id: UUID, *, before_version: int | None = None) -> KnowledgeHistory:
        return await acall(
            lambda: list_knowledge_history.asyncio_detailed(
                client=self._client,
                id=id,
                x_tenant_id="",
                before_version=before_version if before_version is not None else UNSET,
            ),
            KnowledgeHistory,
            retry=True,
        )

    async def compare(self, id: UUID, configuration: CompareKnowledgeContent) -> KnowledgeChange:
        return await acall(
            lambda: compare_knowledge_content.asyncio_detailed(
                client=self._client, id=id, x_tenant_id="", body=configuration
            ),
            KnowledgeChange,
            retry=True,
        )

    async def preview_edit(self, id: UUID, configuration: EditKnowledgeContent) -> KnowledgeChange:
        return await acall(
            lambda: preview_knowledge_edit.asyncio_detailed(
                client=self._client, id=id, x_tenant_id="", body=configuration
            ),
            KnowledgeChange,
            retry=True,
        )

    async def edit(
        self, id: UUID, configuration: EditKnowledgeContent, request_key: str
    ) -> KnowledgeChange:
        return await acall(
            lambda: edit_knowledge_content.asyncio_detailed(
                client=self._client,
                id=id,
                x_tenant_id="",
                body=configuration,
                idempotency_key=request_key,
            ),
            KnowledgeChange,
            retry=True,
        )

    async def restore(
        self, id: UUID, configuration: RestoreKnowledgeContent, request_key: str
    ) -> KnowledgeChange:
        return await acall(
            lambda: restore_knowledge_content.asyncio_detailed(
                client=self._client,
                id=id,
                x_tenant_id="",
                body=configuration,
                idempotency_key=request_key,
            ),
            KnowledgeChange,
            retry=True,
        )

    async def read(
        self, agent_id: UUID, revision_id: UUID, configuration: AgentKnowledgeRead
    ) -> AgentKnowledgeResult:
        return await acall(
            lambda: read_agent_knowledge.asyncio_detailed(
                client=self._client,
                agent_id=agent_id,
                revision_id=revision_id,
                body=configuration,
                x_tenant_id="",
            ),
            AgentKnowledgeResult,
            retry=True,
        )

    async def processing(self, source_id: UUID, version_id: UUID) -> KnowledgeProcessing:
        return await acall(
            lambda: get_knowledge_processing.asyncio_detailed(
                client=self._client, source_id=source_id, version_id=version_id, x_tenant_id=""
            ),
            KnowledgeProcessing,
            retry=True,
        )

    async def retry_processing(
        self, source_id: UUID, version_id: UUID, request_key: str
    ) -> KnowledgeProcessing:
        return await acall(
            lambda: retry_knowledge_processing.asyncio_detailed(
                client=self._client,
                source_id=source_id,
                version_id=version_id,
                idempotency_key=request_key,
                x_tenant_id="",
            ),
            KnowledgeProcessing,
            retry=True,
        )

    async def get_access(self, id: UUID) -> ResourceAccess:
        return await acall(
            lambda: get_knowledge_access.asyncio_detailed(
                client=self._client, id=id, x_tenant_id=""
            ),
            ResourceAccess,
            retry=True,
        )

    async def set_access(
        self, id: UUID, configuration: SetResourceAccess, request_key: str
    ) -> ResourceAccess:
        return await acall(
            lambda: set_knowledge_access.asyncio_detailed(
                client=self._client,
                id=id,
                body=configuration,
                idempotency_key=request_key,
                x_tenant_id="",
            ),
            ResourceAccess,
            retry=True,
        )
