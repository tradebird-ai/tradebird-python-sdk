from __future__ import annotations

from uuid import UUID

from .._transport import acall, call
from ..generated.foundation.api.default import (
    get_workspace_product_offers,
    record_workspace_business_email_candidate,
    search_workspace_entities,
    search_workspace_products,
)
from ..generated.foundation.client import Client as TransportClient
from ..generated.foundation.models.marketplace_business_email_candidate import (
    MarketplaceBusinessEmailCandidate,
)
from ..generated.foundation.models.product_search_offers_request import ProductSearchOffersRequest
from ..generated.foundation.models.product_search_offers_response import ProductSearchOffersResponse
from ..generated.foundation.models.product_search_request import ProductSearchRequest
from ..generated.foundation.models.product_search_response import ProductSearchResponse
from ..generated.foundation.models.record_marketplace_business_email_candidate_request import (
    RecordMarketplaceBusinessEmailCandidateRequest,
)
from ..generated.foundation.models.search_catalogue import SearchCatalogue
from ..generated.foundation.models.search_request import SearchRequest


class Discovery:
    def __init__(self, client: TransportClient) -> None:
        self._client = client

    def search(self, configuration: SearchRequest) -> SearchCatalogue:
        """Search permitted workspace content. Results include exact knowledge version evidence."""
        return call(
            lambda: search_workspace_entities.sync_detailed(
                client=self._client, x_tenant_id="", body=configuration
            ),
            SearchCatalogue,
            retry=True,
        )

    def products(self, configuration: ProductSearchRequest) -> ProductSearchResponse:
        """Search configured external product sources; never places an order."""
        return call(
            lambda: search_workspace_products.sync_detailed(
                client=self._client, x_tenant_id="", body=configuration
            ),
            ProductSearchResponse,
            retry=True,
        )

    def offers(self, configuration: ProductSearchOffersRequest) -> ProductSearchOffersResponse:
        """Get offers using a product result lookup key."""
        return call(
            lambda: get_workspace_product_offers.sync_detailed(
                client=self._client, x_tenant_id="", body=configuration
            ),
            ProductSearchOffersResponse,
            retry=True,
        )

    def record_contact(
        self,
        id: UUID,
        configuration: RecordMarketplaceBusinessEmailCandidateRequest,
        *,
        request_key: str,
    ) -> MarketplaceBusinessEmailCandidate:
        """Record contact evidence from an official company page; does not authorize outreach."""
        return call(
            lambda: record_workspace_business_email_candidate.sync_detailed(
                client=self._client,
                x_tenant_id="",
                body=configuration,
                id=id,
                idempotency_key=request_key,
            ),
            MarketplaceBusinessEmailCandidate,
            retry=True,
        )


class AsyncDiscovery:
    def __init__(self, client: TransportClient) -> None:
        self._client = client

    async def search(self, configuration: SearchRequest) -> SearchCatalogue:
        """Search permitted workspace content. Results include exact knowledge version evidence."""
        return await acall(
            lambda: search_workspace_entities.asyncio_detailed(
                client=self._client, x_tenant_id="", body=configuration
            ),
            SearchCatalogue,
            retry=True,
        )

    async def products(self, configuration: ProductSearchRequest) -> ProductSearchResponse:
        """Search configured external product sources; never places an order."""
        return await acall(
            lambda: search_workspace_products.asyncio_detailed(
                client=self._client, x_tenant_id="", body=configuration
            ),
            ProductSearchResponse,
            retry=True,
        )

    async def offers(
        self, configuration: ProductSearchOffersRequest
    ) -> ProductSearchOffersResponse:
        """Get offers using a product result lookup key."""
        return await acall(
            lambda: get_workspace_product_offers.asyncio_detailed(
                client=self._client, x_tenant_id="", body=configuration
            ),
            ProductSearchOffersResponse,
            retry=True,
        )

    async def record_contact(
        self,
        id: UUID,
        configuration: RecordMarketplaceBusinessEmailCandidateRequest,
        *,
        request_key: str,
    ) -> MarketplaceBusinessEmailCandidate:
        """Record contact evidence from an official company page; does not authorize outreach."""
        return await acall(
            lambda: record_workspace_business_email_candidate.asyncio_detailed(
                client=self._client,
                x_tenant_id="",
                body=configuration,
                id=id,
                idempotency_key=request_key,
            ),
            MarketplaceBusinessEmailCandidate,
            retry=True,
        )
