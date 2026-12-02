from __future__ import annotations

from uuid import UUID

from .._transport import acall, call
from ..generated.foundation.api.default import (
    create_agent_identity,
    create_agent_test_snapshot,
    export_agent_definition,
    get_agent_access,
    get_agent_draft,
    get_agent_revision,
    list_agent_identities,
    list_recovery_candidates,
    publish_agent_revision,
    register_private_code,
    restore_agent_revision,
    save_agent_draft,
    set_agent_access,
    unpublish_agent,
    validate_agent_candidate,
)
from ..generated.foundation.client import Client as TransportClient
from ..generated.foundation.models.agent_candidate import AgentCandidate
from ..generated.foundation.models.agent_code_artifact import AgentCodeArtifact
from ..generated.foundation.models.agent_draft import AgentDraft
from ..generated.foundation.models.agent_export import AgentExport
from ..generated.foundation.models.agent_identity import AgentIdentity
from ..generated.foundation.models.agent_identity_list import AgentIdentityList
from ..generated.foundation.models.agent_revision import AgentRevision
from ..generated.foundation.models.agent_validation import AgentValidation
from ..generated.foundation.models.create_agent_identity import CreateAgentIdentity
from ..generated.foundation.models.recovery_candidate_list import RecoveryCandidateList
from ..generated.foundation.models.recovery_resource_kind import RecoveryResourceKind
from ..generated.foundation.models.register_private_code import RegisterPrivateCode
from ..generated.foundation.models.resource_access import ResourceAccess
from ..generated.foundation.models.restore_agent_revision import RestoreAgentRevision
from ..generated.foundation.models.save_agent_draft import SaveAgentDraft
from ..generated.foundation.models.set_resource_access import SetResourceAccess
from ..generated.foundation.models.unpublish_agent import UnpublishAgent
from ..generated.work.api.default import get_agent_inspection_map
from ..generated.work.client import Client as WorkTransport
from ..generated.work.types import UNSET, Unset
from ..models import work as w


class Agents:
    def recovery_candidates(self, query: str = "") -> RecoveryCandidateList:
        """List named resources without a manager; administrator access required."""
        return call(
            lambda: list_recovery_candidates.sync_detailed(
                client=self._client, x_tenant_id="", kind=RecoveryResourceKind.AGENT, query=query
            ),
            RecoveryCandidateList,
            retry=True,
        )

    def unpublish(self, agent_id: UUID, expected_revision_id: UUID, request_key: str) -> None:
        """Stop new work for this exact revision; preserve existing work and history."""
        return call(
            lambda: unpublish_agent.sync_detailed(
                client=self._client,
                agent_id=agent_id,
                x_tenant_id="",
                idempotency_key=request_key,
                body=UnpublishAgent(expected_revision_id=expected_revision_id),
            ),
            type(None),
            retry=True,
        )

    def map(
        self,
        agent_id: UUID,
        *,
        revision_id: UUID | Unset = UNSET,
        relation_kind: w.GetAgentInspectionMapRelationKind | Unset = UNSET,
        cursor: str | Unset = UNSET,
    ) -> w.AgentInspectionMap:
        return call(
            lambda: get_agent_inspection_map.sync_detailed(
                agent_id=agent_id,
                client=self._inspection,
                revision_id=revision_id,
                relation_kind=relation_kind,
                cursor=cursor,
            ),
            w.AgentInspectionMap,
            retry=True,
        )

    def __init__(self, client: TransportClient, inspection: WorkTransport) -> None:
        self._client = client
        self._inspection = inspection

    def list(
        self,
    ) -> AgentIdentityList:
        return call(
            lambda: list_agent_identities.sync_detailed(client=self._client, x_tenant_id=""),
            AgentIdentityList,
            retry=True,
        )

    def create(self, configuration: CreateAgentIdentity, request_key: str) -> AgentIdentity:
        return call(
            lambda: create_agent_identity.sync_detailed(
                client=self._client, body=configuration, idempotency_key=request_key, x_tenant_id=""
            ),
            AgentIdentity,
            retry=True,
        )

    def register_code(
        self, agent_id: UUID, configuration: RegisterPrivateCode, request_key: str
    ) -> AgentCodeArtifact:
        return call(
            lambda: register_private_code.sync_detailed(
                client=self._client,
                agent_id=agent_id,
                body=configuration,
                idempotency_key=request_key,
            ),
            AgentCodeArtifact,
            retry=True,
        )

    def validate(self, agent_id: UUID, configuration: AgentCandidate) -> AgentValidation:
        return call(
            lambda: validate_agent_candidate.sync_detailed(
                client=self._client, agent_id=agent_id, body=configuration, x_tenant_id=""
            ),
            AgentValidation,
            retry=True,
        )

    def publish(
        self, agent_id: UUID, configuration: AgentCandidate, request_key: str
    ) -> AgentRevision:
        return call(
            lambda: publish_agent_revision.sync_detailed(
                client=self._client,
                agent_id=agent_id,
                body=configuration,
                idempotency_key=request_key,
                x_tenant_id="",
            ),
            AgentRevision,
            retry=True,
        )

    def test_snapshot(
        self, agent_id: UUID, configuration: AgentCandidate, request_key: str
    ) -> AgentRevision:
        return call(
            lambda: create_agent_test_snapshot.sync_detailed(
                client=self._client,
                agent_id=agent_id,
                body=configuration,
                idempotency_key=request_key,
                x_tenant_id="",
            ),
            AgentRevision,
            retry=True,
        )

    def export(self, agent_id: UUID) -> AgentExport:
        return call(
            lambda: export_agent_definition.sync_detailed(
                client=self._client, agent_id=agent_id, x_tenant_id=""
            ),
            AgentExport,
            retry=True,
        )

    def draft(self, agent_id: UUID) -> AgentDraft:
        return call(
            lambda: get_agent_draft.sync_detailed(
                client=self._client, agent_id=agent_id, x_tenant_id=""
            ),
            AgentDraft,
            retry=True,
        )

    def save_draft(
        self, agent_id: UUID, configuration: SaveAgentDraft, request_key: str
    ) -> AgentDraft:
        return call(
            lambda: save_agent_draft.sync_detailed(
                client=self._client,
                agent_id=agent_id,
                body=configuration,
                idempotency_key=request_key,
                x_tenant_id="",
            ),
            AgentDraft,
            retry=True,
        )

    def revision(self, agent_id: UUID, revision_id: UUID) -> AgentRevision:
        return call(
            lambda: get_agent_revision.sync_detailed(
                client=self._client, agent_id=agent_id, revision_id=revision_id, x_tenant_id=""
            ),
            AgentRevision,
            retry=True,
        )

    def restore(
        self, agent_id: UUID, configuration: RestoreAgentRevision, request_key: str
    ) -> AgentRevision:
        return call(
            lambda: restore_agent_revision.sync_detailed(
                client=self._client,
                agent_id=agent_id,
                body=configuration,
                idempotency_key=request_key,
                x_tenant_id="",
            ),
            AgentRevision,
            retry=True,
        )

    def get_access(self, id: UUID) -> ResourceAccess:
        return call(
            lambda: get_agent_access.sync_detailed(client=self._client, id=id, x_tenant_id=""),
            ResourceAccess,
            retry=True,
        )

    def set_access(
        self, id: UUID, configuration: SetResourceAccess, request_key: str
    ) -> ResourceAccess:
        return call(
            lambda: set_agent_access.sync_detailed(
                client=self._client,
                id=id,
                body=configuration,
                idempotency_key=request_key,
                x_tenant_id="",
            ),
            ResourceAccess,
            retry=True,
        )


class AsyncAgents:
    async def recovery_candidates(self, query: str = "") -> RecoveryCandidateList:
        """List named resources without a manager; administrator access required."""
        return await acall(
            lambda: list_recovery_candidates.asyncio_detailed(
                client=self._client, x_tenant_id="", kind=RecoveryResourceKind.AGENT, query=query
            ),
            RecoveryCandidateList,
            retry=True,
        )

    async def unpublish(self, agent_id: UUID, expected_revision_id: UUID, request_key: str) -> None:
        """Stop new work for this exact revision; preserve existing work and history."""
        return await acall(
            lambda: unpublish_agent.asyncio_detailed(
                client=self._client,
                agent_id=agent_id,
                x_tenant_id="",
                idempotency_key=request_key,
                body=UnpublishAgent(expected_revision_id=expected_revision_id),
            ),
            type(None),
            retry=True,
        )

    async def map(
        self,
        agent_id: UUID,
        *,
        revision_id: UUID | Unset = UNSET,
        relation_kind: w.GetAgentInspectionMapRelationKind | Unset = UNSET,
        cursor: str | Unset = UNSET,
    ) -> w.AgentInspectionMap:
        return await acall(
            lambda: get_agent_inspection_map.asyncio_detailed(
                agent_id=agent_id,
                client=self._inspection,
                revision_id=revision_id,
                relation_kind=relation_kind,
                cursor=cursor,
            ),
            w.AgentInspectionMap,
            retry=True,
        )

    def __init__(self, client: TransportClient, inspection: WorkTransport) -> None:
        self._client = client
        self._inspection = inspection

    async def list(
        self,
    ) -> AgentIdentityList:
        return await acall(
            lambda: list_agent_identities.asyncio_detailed(client=self._client, x_tenant_id=""),
            AgentIdentityList,
            retry=True,
        )

    async def create(self, configuration: CreateAgentIdentity, request_key: str) -> AgentIdentity:
        return await acall(
            lambda: create_agent_identity.asyncio_detailed(
                client=self._client, body=configuration, idempotency_key=request_key, x_tenant_id=""
            ),
            AgentIdentity,
            retry=True,
        )

    async def register_code(
        self, agent_id: UUID, configuration: RegisterPrivateCode, request_key: str
    ) -> AgentCodeArtifact:
        return await acall(
            lambda: register_private_code.asyncio_detailed(
                client=self._client,
                agent_id=agent_id,
                body=configuration,
                idempotency_key=request_key,
            ),
            AgentCodeArtifact,
            retry=True,
        )

    async def validate(self, agent_id: UUID, configuration: AgentCandidate) -> AgentValidation:
        return await acall(
            lambda: validate_agent_candidate.asyncio_detailed(
                client=self._client, agent_id=agent_id, body=configuration, x_tenant_id=""
            ),
            AgentValidation,
            retry=True,
        )

    async def publish(
        self, agent_id: UUID, configuration: AgentCandidate, request_key: str
    ) -> AgentRevision:
        return await acall(
            lambda: publish_agent_revision.asyncio_detailed(
                client=self._client,
                agent_id=agent_id,
                body=configuration,
                idempotency_key=request_key,
                x_tenant_id="",
            ),
            AgentRevision,
            retry=True,
        )

    async def test_snapshot(
        self, agent_id: UUID, configuration: AgentCandidate, request_key: str
    ) -> AgentRevision:
        return await acall(
            lambda: create_agent_test_snapshot.asyncio_detailed(
                client=self._client,
                agent_id=agent_id,
                body=configuration,
                idempotency_key=request_key,
                x_tenant_id="",
            ),
            AgentRevision,
            retry=True,
        )

    async def export(self, agent_id: UUID) -> AgentExport:
        return await acall(
            lambda: export_agent_definition.asyncio_detailed(
                client=self._client, agent_id=agent_id, x_tenant_id=""
            ),
            AgentExport,
            retry=True,
        )

    async def draft(self, agent_id: UUID) -> AgentDraft:
        return await acall(
            lambda: get_agent_draft.asyncio_detailed(
                client=self._client, agent_id=agent_id, x_tenant_id=""
            ),
            AgentDraft,
            retry=True,
        )

    async def save_draft(
        self, agent_id: UUID, configuration: SaveAgentDraft, request_key: str
    ) -> AgentDraft:
        return await acall(
            lambda: save_agent_draft.asyncio_detailed(
                client=self._client,
                agent_id=agent_id,
                body=configuration,
                idempotency_key=request_key,
                x_tenant_id="",
            ),
            AgentDraft,
            retry=True,
        )

    async def revision(self, agent_id: UUID, revision_id: UUID) -> AgentRevision:
        return await acall(
            lambda: get_agent_revision.asyncio_detailed(
                client=self._client, agent_id=agent_id, revision_id=revision_id, x_tenant_id=""
            ),
            AgentRevision,
            retry=True,
        )

    async def restore(
        self, agent_id: UUID, configuration: RestoreAgentRevision, request_key: str
    ) -> AgentRevision:
        return await acall(
            lambda: restore_agent_revision.asyncio_detailed(
                client=self._client,
                agent_id=agent_id,
                body=configuration,
                idempotency_key=request_key,
                x_tenant_id="",
            ),
            AgentRevision,
            retry=True,
        )

    async def get_access(self, id: UUID) -> ResourceAccess:
        return await acall(
            lambda: get_agent_access.asyncio_detailed(client=self._client, id=id, x_tenant_id=""),
            ResourceAccess,
            retry=True,
        )

    async def set_access(
        self, id: UUID, configuration: SetResourceAccess, request_key: str
    ) -> ResourceAccess:
        return await acall(
            lambda: set_agent_access.asyncio_detailed(
                client=self._client,
                id=id,
                body=configuration,
                idempotency_key=request_key,
                x_tenant_id="",
            ),
            ResourceAccess,
            retry=True,
        )
