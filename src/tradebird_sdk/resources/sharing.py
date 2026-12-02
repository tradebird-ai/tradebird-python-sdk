from __future__ import annotations

from uuid import UUID

from .._transport import acall, call
from ..generated.foundation.api.default import (
    decide_knowledge_sharing,
    get_knowledge_sharing,
    prepare_knowledge_sharing,
)
from ..generated.foundation.client import Client as TransportClient
from ..generated.foundation.models.approval_request import ApprovalRequest
from ..generated.foundation.models.create_share_knowledge_approval_request import (
    CreateShareKnowledgeApprovalRequest,
)
from ..generated.foundation.models.knowledge_sharing_decision import KnowledgeSharingDecision


class Sharing:
    def __init__(self, client: TransportClient) -> None:
        self._client = client

    def prepare(
        self, configuration: CreateShareKnowledgeApprovalRequest, *, request_key: str
    ) -> ApprovalRequest:
        """Prepare exact content. Company keys select an approver; no data is shared."""
        return call(
            lambda: prepare_knowledge_sharing.sync_detailed(
                client=self._client, x_tenant_id="", body=configuration, idempotency_key=request_key
            ),
            ApprovalRequest,
            retry=True,
        )

    def get(self, id: UUID) -> ApprovalRequest:
        """Read own/assigned status; a withdrawn source omits the private preview."""
        return call(
            lambda: get_knowledge_sharing.sync_detailed(client=self._client, x_tenant_id="", id=id),
            ApprovalRequest,
            retry=True,
        )

    def decide(
        self, id: UUID, configuration: KnowledgeSharingDecision, *, request_key: str
    ) -> ApprovalRequest:
        """Only the actual assigned person approves; a company key may cancel its own request."""
        return call(
            lambda: decide_knowledge_sharing.sync_detailed(
                client=self._client,
                x_tenant_id="",
                id=id,
                body=configuration,
                idempotency_key=request_key,
            ),
            ApprovalRequest,
            retry=True,
        )


class AsyncSharing:
    def __init__(self, client: TransportClient) -> None:
        self._client = client

    async def prepare(
        self, configuration: CreateShareKnowledgeApprovalRequest, *, request_key: str
    ) -> ApprovalRequest:
        """Prepare exact content. Company keys select an approver; no data is shared."""
        return await acall(
            lambda: prepare_knowledge_sharing.asyncio_detailed(
                client=self._client, x_tenant_id="", body=configuration, idempotency_key=request_key
            ),
            ApprovalRequest,
            retry=True,
        )

    async def get(self, id: UUID) -> ApprovalRequest:
        """Read own/assigned status; a withdrawn source omits the private preview."""
        return await acall(
            lambda: get_knowledge_sharing.asyncio_detailed(
                client=self._client, x_tenant_id="", id=id
            ),
            ApprovalRequest,
            retry=True,
        )

    async def decide(
        self, id: UUID, configuration: KnowledgeSharingDecision, *, request_key: str
    ) -> ApprovalRequest:
        """Only the actual assigned person approves; a company key may cancel its own request."""
        return await acall(
            lambda: decide_knowledge_sharing.asyncio_detailed(
                client=self._client,
                x_tenant_id="",
                id=id,
                body=configuration,
                idempotency_key=request_key,
            ),
            ApprovalRequest,
            retry=True,
        )
