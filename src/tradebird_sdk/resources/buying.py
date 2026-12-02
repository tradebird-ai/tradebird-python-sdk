from __future__ import annotations

from uuid import UUID

from .._transport import acall, call
from ..generated.foundation.api.default import (
    approve_buying_outreach,
    create_buying_workspace,
    draft_buying_outreach,
    get_buying_outreach,
    list_buying_outreach,
    list_buying_overviews,
    open_buying_supplier_session,
    read_buying_workspace,
    retry_buying_overview,
    set_buying_overview_source,
    shortlist_buying_supplier,
)
from ..generated.foundation.client import Client as TransportClient
from ..generated.foundation.models.add_buying_space_seller_request import (
    AddBuyingSpaceSellerRequest,
)
from ..generated.foundation.models.approve_buying_space_seller_agent_outreach_request import (
    ApproveBuyingSpaceSellerAgentOutreachRequest,
)
from ..generated.foundation.models.buying_outreach_list import BuyingOutreachList
from ..generated.foundation.models.buying_overview import BuyingOverview
from ..generated.foundation.models.buying_overview_list import BuyingOverviewList
from ..generated.foundation.models.buying_overview_source_setting import BuyingOverviewSourceSetting
from ..generated.foundation.models.buying_space_outreach_batch import BuyingSpaceOutreachBatch
from ..generated.foundation.models.buying_space_seller import BuyingSpaceSeller
from ..generated.foundation.models.buying_space_with_sessions import BuyingSpaceWithSessions
from ..generated.foundation.models.buying_space_workspace import BuyingSpaceWorkspace
from ..generated.foundation.models.create_buying_space_request import CreateBuyingSpaceRequest
from ..generated.foundation.models.draft_buying_space_seller_agent_outreach_request import (
    DraftBuyingSpaceSellerAgentOutreachRequest,
)


class Buying:
    def create(
        self, configuration: CreateBuyingSpaceRequest, *, request_key: str
    ) -> BuyingSpaceWithSessions:
        return call(
            lambda: create_buying_workspace.sync_detailed(
                client=self._client, x_tenant_id="", body=configuration, idempotency_key=request_key
            ),
            BuyingSpaceWithSessions,
            retry=True,
        )

    def workspace(self, id: UUID) -> BuyingSpaceWorkspace:
        return call(
            lambda: read_buying_workspace.sync_detailed(client=self._client, x_tenant_id="", id=id),
            BuyingSpaceWorkspace,
            retry=True,
        )

    def shortlist(
        self, id: UUID, configuration: AddBuyingSpaceSellerRequest, *, request_key: str
    ) -> BuyingSpaceSeller:
        return call(
            lambda: shortlist_buying_supplier.sync_detailed(
                client=self._client,
                x_tenant_id="",
                id=id,
                body=configuration,
                idempotency_key=request_key,
            ),
            BuyingSpaceSeller,
            retry=True,
        )

    def draft_outreach(
        self,
        id: UUID,
        configuration: DraftBuyingSpaceSellerAgentOutreachRequest,
        *,
        request_key: str,
    ) -> BuyingSpaceOutreachBatch:
        return call(
            lambda: draft_buying_outreach.sync_detailed(
                client=self._client,
                x_tenant_id="",
                id=id,
                body=configuration,
                idempotency_key=request_key,
            ),
            BuyingSpaceOutreachBatch,
            retry=True,
        )

    def outreach(self, id: UUID) -> BuyingOutreachList:
        return call(
            lambda: list_buying_outreach.sync_detailed(client=self._client, x_tenant_id="", id=id),
            BuyingOutreachList,
            retry=True,
        )

    def outreach_batch(self, id: UUID, batch_id: UUID) -> BuyingSpaceOutreachBatch:
        return call(
            lambda: get_buying_outreach.sync_detailed(
                client=self._client, x_tenant_id="", id=id, batch_id=batch_id
            ),
            BuyingSpaceOutreachBatch,
            retry=True,
        )

    def approve_outreach(
        self, id: UUID, configuration: ApproveBuyingSpaceSellerAgentOutreachRequest
    ) -> BuyingSpaceOutreachBatch:
        return call(
            lambda: approve_buying_outreach.sync_detailed(
                client=self._client, x_tenant_id="", id=id, body=configuration
            ),
            BuyingSpaceOutreachBatch,
            retry=True,
        )

    def open_supplier_session(
        self, id: UUID, seller_id: UUID, *, request_key: str
    ) -> BuyingSpaceSeller:
        return call(
            lambda: open_buying_supplier_session.sync_detailed(
                client=self._client,
                x_tenant_id="",
                id=id,
                seller_id=seller_id,
                idempotency_key=request_key,
            ),
            BuyingSpaceSeller,
            retry=True,
        )

    def __init__(self, client: TransportClient) -> None:
        self._client = client

    def overviews(self, workspace_id: UUID) -> BuyingOverviewList:
        return call(
            lambda: list_buying_overviews.sync_detailed(
                client=self._client, id=workspace_id, x_tenant_id=""
            ),
            BuyingOverviewList,
            retry=True,
        )

    def retry_overview(
        self, workspace_id: UUID, overview_id: UUID, *, request_key: str
    ) -> BuyingOverview:
        return call(
            lambda: retry_buying_overview.sync_detailed(
                client=self._client,
                id=workspace_id,
                overview_id=overview_id,
                x_tenant_id="",
                idempotency_key=request_key,
            ),
            BuyingOverview,
            retry=True,
        )

    def set_overview_source(
        self, workspace_id: UUID, seller_id: UUID, *, enabled: bool, request_key: str
    ) -> BuyingOverviewList:
        return call(
            lambda: set_buying_overview_source.sync_detailed(
                client=self._client,
                id=workspace_id,
                seller_id=seller_id,
                x_tenant_id="",
                idempotency_key=request_key,
                body=BuyingOverviewSourceSetting(enabled=enabled),
            ),
            BuyingOverviewList,
            retry=True,
        )


class AsyncBuying:
    async def create(
        self, configuration: CreateBuyingSpaceRequest, *, request_key: str
    ) -> BuyingSpaceWithSessions:
        return await acall(
            lambda: create_buying_workspace.asyncio_detailed(
                client=self._client, x_tenant_id="", body=configuration, idempotency_key=request_key
            ),
            BuyingSpaceWithSessions,
            retry=True,
        )

    async def workspace(self, id: UUID) -> BuyingSpaceWorkspace:
        return await acall(
            lambda: read_buying_workspace.asyncio_detailed(
                client=self._client, x_tenant_id="", id=id
            ),
            BuyingSpaceWorkspace,
            retry=True,
        )

    async def shortlist(
        self, id: UUID, configuration: AddBuyingSpaceSellerRequest, *, request_key: str
    ) -> BuyingSpaceSeller:
        return await acall(
            lambda: shortlist_buying_supplier.asyncio_detailed(
                client=self._client,
                x_tenant_id="",
                id=id,
                body=configuration,
                idempotency_key=request_key,
            ),
            BuyingSpaceSeller,
            retry=True,
        )

    async def draft_outreach(
        self,
        id: UUID,
        configuration: DraftBuyingSpaceSellerAgentOutreachRequest,
        *,
        request_key: str,
    ) -> BuyingSpaceOutreachBatch:
        return await acall(
            lambda: draft_buying_outreach.asyncio_detailed(
                client=self._client,
                x_tenant_id="",
                id=id,
                body=configuration,
                idempotency_key=request_key,
            ),
            BuyingSpaceOutreachBatch,
            retry=True,
        )

    async def outreach(self, id: UUID) -> BuyingOutreachList:
        return await acall(
            lambda: list_buying_outreach.asyncio_detailed(
                client=self._client, x_tenant_id="", id=id
            ),
            BuyingOutreachList,
            retry=True,
        )

    async def outreach_batch(self, id: UUID, batch_id: UUID) -> BuyingSpaceOutreachBatch:
        return await acall(
            lambda: get_buying_outreach.asyncio_detailed(
                client=self._client, x_tenant_id="", id=id, batch_id=batch_id
            ),
            BuyingSpaceOutreachBatch,
            retry=True,
        )

    async def approve_outreach(
        self, id: UUID, configuration: ApproveBuyingSpaceSellerAgentOutreachRequest
    ) -> BuyingSpaceOutreachBatch:
        return await acall(
            lambda: approve_buying_outreach.asyncio_detailed(
                client=self._client, x_tenant_id="", id=id, body=configuration
            ),
            BuyingSpaceOutreachBatch,
            retry=True,
        )

    async def open_supplier_session(
        self, id: UUID, seller_id: UUID, *, request_key: str
    ) -> BuyingSpaceSeller:
        return await acall(
            lambda: open_buying_supplier_session.asyncio_detailed(
                client=self._client,
                x_tenant_id="",
                id=id,
                seller_id=seller_id,
                idempotency_key=request_key,
            ),
            BuyingSpaceSeller,
            retry=True,
        )

    def __init__(self, client: TransportClient) -> None:
        self._client = client

    async def overviews(self, workspace_id: UUID) -> BuyingOverviewList:
        return await acall(
            lambda: list_buying_overviews.asyncio_detailed(
                client=self._client, id=workspace_id, x_tenant_id=""
            ),
            BuyingOverviewList,
            retry=True,
        )

    async def retry_overview(
        self, workspace_id: UUID, overview_id: UUID, *, request_key: str
    ) -> BuyingOverview:
        return await acall(
            lambda: retry_buying_overview.asyncio_detailed(
                client=self._client,
                id=workspace_id,
                overview_id=overview_id,
                x_tenant_id="",
                idempotency_key=request_key,
            ),
            BuyingOverview,
            retry=True,
        )

    async def set_overview_source(
        self, workspace_id: UUID, seller_id: UUID, *, enabled: bool, request_key: str
    ) -> BuyingOverviewList:
        return await acall(
            lambda: set_buying_overview_source.asyncio_detailed(
                client=self._client,
                id=workspace_id,
                seller_id=seller_id,
                x_tenant_id="",
                idempotency_key=request_key,
                body=BuyingOverviewSourceSetting(enabled=enabled),
            ),
            BuyingOverviewList,
            retry=True,
        )
