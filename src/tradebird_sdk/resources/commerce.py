from __future__ import annotations

from io import BytesIO
from uuid import UUID

import httpx

from .._transport import (
    ProtocolError,
    TransportError,
    acall,
    call,
    check_async_response,
    check_response,
)
from ..generated.commerce.api.default import (
    apply_supplier_research,
    cancel_supplier_claim,
    create_supplier_claim,
    edit_supplier_profile,
    get_supplier_claim,
    get_supplier_research,
    list_buying_workspaces,
    list_supplier_research,
    patch_supplier_profile,
    prepare_supplier_agent,
    preview_supplier_profile,
    publish_supplier_profile,
    read_supplier_profile,
    remove_buying_supplier,
    resend_supplier_claim,
    set_buying_outreach_state,
    start_supplier_research,
    update_buying_brief,
)
from ..generated.commerce.api.selling import (
    preview_supplier_product_import,
    upload_supplier_media_asset,
)
from ..generated.commerce.client import Client as TransportClient
from ..generated.commerce.models.apply_supplier_research import ApplySupplierResearch
from ..generated.commerce.models.buying_space_brief import BuyingSpaceBrief
from ..generated.commerce.models.buying_space_outreach_batch import BuyingSpaceOutreachBatch
from ..generated.commerce.models.buying_space_with_sessions import BuyingSpaceWithSessions
from ..generated.commerce.models.buying_workspace_page import BuyingWorkspacePage
from ..generated.commerce.models.marketplace_company_claim_create_for_workspace import (
    MarketplaceCompanyClaimCreateForWorkspace,
)
from ..generated.commerce.models.marketplace_company_claim_response import (
    MarketplaceCompanyClaimResponse,
)
from ..generated.commerce.models.operation_done import OperationDone
from ..generated.commerce.models.outreach_state import OutreachState
from ..generated.commerce.models.prepare_supplier_agent import PrepareSupplierAgent
from ..generated.commerce.models.prepared_supplier_agent import PreparedSupplierAgent
from ..generated.commerce.models.preview_supplier_product_import_body import (
    PreviewSupplierProductImportBody,
)
from ..generated.commerce.models.publish_seller_profile_request import PublishSellerProfileRequest
from ..generated.commerce.models.seller_media_asset import SellerMediaAsset
from ..generated.commerce.models.seller_media_kind import SellerMediaKind
from ..generated.commerce.models.seller_product_import_preview import SellerProductImportPreview
from ..generated.commerce.models.seller_profile import SellerProfile
from ..generated.commerce.models.seller_profile_preview import SellerProfilePreview
from ..generated.commerce.models.seller_profile_workspace import SellerProfileWorkspace
from ..generated.commerce.models.start_supplier_research import StartSupplierResearch
from ..generated.commerce.models.supplier_profile_patch import SupplierProfilePatch
from ..generated.commerce.models.supplier_research import SupplierResearch
from ..generated.commerce.models.supplier_research_list import SupplierResearchList
from ..generated.commerce.models.upload_supplier_media_asset_body import (
    UploadSupplierMediaAssetBody,
)
from ..generated.commerce.models.upload_supplier_media_asset_body_media_kind import (
    UploadSupplierMediaAssetBodyMediaKind,
)
from ..generated.commerce.models.upsert_seller_profile_request import UpsertSellerProfileRequest
from ..generated.commerce.types import UNSET, File, Unset


def _validate_file(content: bytes, request_key: str, limit: int) -> None:
    if not content or len(content) > limit:
        raise ValueError(f"Supply nonempty file content of at most {limit} bytes")
    if not request_key or request_key.strip() != request_key or len(request_key) > 200:
        raise ValueError("Supply a stable nonempty request_key up to 200 characters")


class Commerce:
    def preview_product_import(
        self, filename: str, content: bytes, *, request_key: str
    ) -> SellerProductImportPreview:
        """Preview a CSV up to 32 MiB. Apply the returned run separately after review."""
        _validate_file(content, request_key, 32 << 20)
        return call(
            lambda: preview_supplier_product_import.sync_detailed(
                client=self._client,
                idempotency_key=request_key,
                body=PreviewSupplierProductImportBody(
                    file=File(payload=BytesIO(content), file_name=filename, mime_type="text/csv")
                ),
            ),
            SellerProductImportPreview,
            retry=True,
        )

    def upload_media(
        self,
        filename: str,
        content: bytes,
        mime_type: str,
        *,
        request_key: str,
        alt_text: str = "",
        caption: str = "",
        media_kind: SellerMediaKind = SellerMediaKind.IMAGE,
    ) -> SellerMediaAsset:
        """Upload an image up to 10 MiB. Retry identical bytes with the same key."""
        _validate_file(content, request_key, 10 << 20)
        if media_kind not in (SellerMediaKind.IMAGE, SellerMediaKind.LOGO):
            raise ValueError("Uploaded media must be an image or logo")
        return call(
            lambda: upload_supplier_media_asset.sync_detailed(
                client=self._client,
                idempotency_key=request_key,
                body=UploadSupplierMediaAssetBody(
                    file=File(payload=BytesIO(content), file_name=filename, mime_type=mime_type),
                    media_kind=UploadSupplierMediaAssetBodyMediaKind(media_kind.value),
                    alt_text=alt_text,
                    caption=caption,
                ),
            ),
            SellerMediaAsset,
            retry=True,
        )

    def download_media(self, id: UUID) -> bytes:
        """Download an authorized uploaded image. URL-only assets have no stored file."""
        try:
            with self._client.get_httpx_client().stream(
                "GET", f"/api/v1/workspace/supplier/media/{id}/file"
            ) as response:
                check_response(response)
                content = bytearray()
                for chunk in response.iter_bytes():
                    if len(content) + len(chunk) > 10 << 20:
                        raise ProtocolError("Supplier media exceeds the download limit")
                    content.extend(chunk)
                return bytes(content)
        except httpx.TransportError as exc:
            raise TransportError("No definite Tradebird response") from exc

    def patch_supplier_profile(self, configuration: SupplierProfilePatch) -> SellerProfile:
        return call(
            lambda: patch_supplier_profile.sync_detailed(client=self._client, body=configuration),
            SellerProfile,
            retry=False,
        )

    def start_supplier_research(self, configuration: StartSupplierResearch) -> SupplierResearch:
        return call(
            lambda: start_supplier_research.sync_detailed(client=self._client, body=configuration),
            SupplierResearch,
            retry=False,
        )

    def list_supplier_research(self) -> SupplierResearchList:
        return call(
            lambda: list_supplier_research.sync_detailed(client=self._client),
            SupplierResearchList,
            retry=True,
        )

    def get_supplier_research(self, id: UUID) -> SupplierResearch:
        return call(
            lambda: get_supplier_research.sync_detailed(client=self._client, id=id),
            SupplierResearch,
            retry=True,
        )

    def apply_supplier_research(
        self, id: UUID, configuration: ApplySupplierResearch
    ) -> SellerProfileWorkspace:
        return call(
            lambda: apply_supplier_research.sync_detailed(
                client=self._client, id=id, body=configuration
            ),
            SellerProfileWorkspace,
            retry=False,
        )

    def prepare_supplier_agent(self, configuration: PrepareSupplierAgent) -> PreparedSupplierAgent:
        return call(
            lambda: prepare_supplier_agent.sync_detailed(client=self._client, body=configuration),
            PreparedSupplierAgent,
            retry=False,
        )

    def __init__(self, client: TransportClient) -> None:
        self._client = client

    def list_buying_workspaces(self, *, before: UUID | Unset = UNSET) -> BuyingWorkspacePage:
        return call(
            lambda: list_buying_workspaces.sync_detailed(client=self._client, before=before),
            BuyingWorkspacePage,
            retry=True,
        )

    def update_buying_brief(
        self, id: UUID, configuration: BuyingSpaceBrief
    ) -> BuyingSpaceWithSessions:
        return call(
            lambda: update_buying_brief.sync_detailed(
                client=self._client, id=id, body=configuration
            ),
            BuyingSpaceWithSessions,
            retry=False,
        )

    def remove_buying_supplier(self, id: UUID, supplier_id: UUID) -> OperationDone:
        return call(
            lambda: remove_buying_supplier.sync_detailed(
                client=self._client, id=id, supplier_id=supplier_id
            ),
            OperationDone,
            retry=False,
        )

    def set_buying_outreach_state(
        self, id: UUID, batch_id: UUID, configuration: OutreachState
    ) -> BuyingSpaceOutreachBatch:
        return call(
            lambda: set_buying_outreach_state.sync_detailed(
                client=self._client, id=id, batch_id=batch_id, body=configuration
            ),
            BuyingSpaceOutreachBatch,
            retry=False,
        )

    def read_supplier_profile(self) -> SellerProfileWorkspace:
        return call(
            lambda: read_supplier_profile.sync_detailed(client=self._client),
            SellerProfileWorkspace,
            retry=True,
        )

    def edit_supplier_profile(self, configuration: UpsertSellerProfileRequest) -> SellerProfile:
        return call(
            lambda: edit_supplier_profile.sync_detailed(client=self._client, body=configuration),
            SellerProfile,
            retry=False,
        )

    def preview_supplier_profile(self) -> SellerProfilePreview:
        return call(
            lambda: preview_supplier_profile.sync_detailed(client=self._client),
            SellerProfilePreview,
            retry=True,
        )

    def publish_supplier_profile(
        self, configuration: PublishSellerProfileRequest
    ) -> SellerProfileWorkspace:
        return call(
            lambda: publish_supplier_profile.sync_detailed(client=self._client, body=configuration),
            SellerProfileWorkspace,
            retry=True,
        )

    def create_supplier_claim(
        self, configuration: MarketplaceCompanyClaimCreateForWorkspace
    ) -> MarketplaceCompanyClaimResponse:
        return call(
            lambda: create_supplier_claim.sync_detailed(client=self._client, body=configuration),
            MarketplaceCompanyClaimResponse,
            retry=False,
        )

    def get_supplier_claim(self, id: UUID) -> MarketplaceCompanyClaimResponse:
        return call(
            lambda: get_supplier_claim.sync_detailed(client=self._client, id=id),
            MarketplaceCompanyClaimResponse,
            retry=True,
        )

    def cancel_supplier_claim(self, id: UUID) -> OperationDone:
        return call(
            lambda: cancel_supplier_claim.sync_detailed(client=self._client, id=id),
            OperationDone,
            retry=False,
        )

    def resend_supplier_claim(self, id: UUID) -> MarketplaceCompanyClaimResponse:
        return call(
            lambda: resend_supplier_claim.sync_detailed(client=self._client, id=id),
            MarketplaceCompanyClaimResponse,
            retry=False,
        )


class AsyncCommerce:
    async def preview_product_import(
        self, filename: str, content: bytes, *, request_key: str
    ) -> SellerProductImportPreview:
        """Preview a CSV up to 32 MiB. Apply the returned run separately after review."""
        _validate_file(content, request_key, 32 << 20)
        return await acall(
            lambda: preview_supplier_product_import.asyncio_detailed(
                client=self._client,
                idempotency_key=request_key,
                body=PreviewSupplierProductImportBody(
                    file=File(payload=BytesIO(content), file_name=filename, mime_type="text/csv")
                ),
            ),
            SellerProductImportPreview,
            retry=True,
        )

    async def upload_media(
        self,
        filename: str,
        content: bytes,
        mime_type: str,
        *,
        request_key: str,
        alt_text: str = "",
        caption: str = "",
        media_kind: SellerMediaKind = SellerMediaKind.IMAGE,
    ) -> SellerMediaAsset:
        """Upload an image up to 10 MiB. Retry identical bytes with the same key."""
        _validate_file(content, request_key, 10 << 20)
        if media_kind not in (SellerMediaKind.IMAGE, SellerMediaKind.LOGO):
            raise ValueError("Uploaded media must be an image or logo")
        return await acall(
            lambda: upload_supplier_media_asset.asyncio_detailed(
                client=self._client,
                idempotency_key=request_key,
                body=UploadSupplierMediaAssetBody(
                    file=File(payload=BytesIO(content), file_name=filename, mime_type=mime_type),
                    media_kind=UploadSupplierMediaAssetBodyMediaKind(media_kind.value),
                    alt_text=alt_text,
                    caption=caption,
                ),
            ),
            SellerMediaAsset,
            retry=True,
        )

    async def download_media(self, id: UUID) -> bytes:
        """Download an authorized uploaded image. URL-only assets have no stored file."""
        try:
            async with self._client.get_async_httpx_client().stream(
                "GET", f"/api/v1/workspace/supplier/media/{id}/file"
            ) as response:
                await check_async_response(response)
                content = bytearray()
                async for chunk in response.aiter_bytes():
                    if len(content) + len(chunk) > 10 << 20:
                        raise ProtocolError("Supplier media exceeds the download limit")
                    content.extend(chunk)
                return bytes(content)
        except httpx.TransportError as exc:
            raise TransportError("No definite Tradebird response") from exc

    async def patch_supplier_profile(self, configuration: SupplierProfilePatch) -> SellerProfile:
        return await acall(
            lambda: patch_supplier_profile.asyncio_detailed(
                client=self._client, body=configuration
            ),
            SellerProfile,
            retry=False,
        )

    async def start_supplier_research(
        self, configuration: StartSupplierResearch
    ) -> SupplierResearch:
        return await acall(
            lambda: start_supplier_research.asyncio_detailed(
                client=self._client, body=configuration
            ),
            SupplierResearch,
            retry=False,
        )

    async def list_supplier_research(self) -> SupplierResearchList:
        return await acall(
            lambda: list_supplier_research.asyncio_detailed(client=self._client),
            SupplierResearchList,
            retry=True,
        )

    async def get_supplier_research(self, id: UUID) -> SupplierResearch:
        return await acall(
            lambda: get_supplier_research.asyncio_detailed(client=self._client, id=id),
            SupplierResearch,
            retry=True,
        )

    async def apply_supplier_research(
        self, id: UUID, configuration: ApplySupplierResearch
    ) -> SellerProfileWorkspace:
        return await acall(
            lambda: apply_supplier_research.asyncio_detailed(
                client=self._client, id=id, body=configuration
            ),
            SellerProfileWorkspace,
            retry=False,
        )

    async def prepare_supplier_agent(
        self, configuration: PrepareSupplierAgent
    ) -> PreparedSupplierAgent:
        return await acall(
            lambda: prepare_supplier_agent.asyncio_detailed(
                client=self._client, body=configuration
            ),
            PreparedSupplierAgent,
            retry=False,
        )

    def __init__(self, client: TransportClient) -> None:
        self._client = client

    async def list_buying_workspaces(self, *, before: UUID | Unset = UNSET) -> BuyingWorkspacePage:
        return await acall(
            lambda: list_buying_workspaces.asyncio_detailed(client=self._client, before=before),
            BuyingWorkspacePage,
            retry=True,
        )

    async def update_buying_brief(
        self, id: UUID, configuration: BuyingSpaceBrief
    ) -> BuyingSpaceWithSessions:
        return await acall(
            lambda: update_buying_brief.asyncio_detailed(
                client=self._client, id=id, body=configuration
            ),
            BuyingSpaceWithSessions,
            retry=False,
        )

    async def remove_buying_supplier(self, id: UUID, supplier_id: UUID) -> OperationDone:
        return await acall(
            lambda: remove_buying_supplier.asyncio_detailed(
                client=self._client, id=id, supplier_id=supplier_id
            ),
            OperationDone,
            retry=False,
        )

    async def set_buying_outreach_state(
        self, id: UUID, batch_id: UUID, configuration: OutreachState
    ) -> BuyingSpaceOutreachBatch:
        return await acall(
            lambda: set_buying_outreach_state.asyncio_detailed(
                client=self._client, id=id, batch_id=batch_id, body=configuration
            ),
            BuyingSpaceOutreachBatch,
            retry=False,
        )

    async def read_supplier_profile(self) -> SellerProfileWorkspace:
        return await acall(
            lambda: read_supplier_profile.asyncio_detailed(client=self._client),
            SellerProfileWorkspace,
            retry=True,
        )

    async def edit_supplier_profile(
        self, configuration: UpsertSellerProfileRequest
    ) -> SellerProfile:
        return await acall(
            lambda: edit_supplier_profile.asyncio_detailed(client=self._client, body=configuration),
            SellerProfile,
            retry=False,
        )

    async def preview_supplier_profile(self) -> SellerProfilePreview:
        return await acall(
            lambda: preview_supplier_profile.asyncio_detailed(client=self._client),
            SellerProfilePreview,
            retry=True,
        )

    async def publish_supplier_profile(
        self, configuration: PublishSellerProfileRequest
    ) -> SellerProfileWorkspace:
        return await acall(
            lambda: publish_supplier_profile.asyncio_detailed(
                client=self._client, body=configuration
            ),
            SellerProfileWorkspace,
            retry=True,
        )

    async def create_supplier_claim(
        self, configuration: MarketplaceCompanyClaimCreateForWorkspace
    ) -> MarketplaceCompanyClaimResponse:
        return await acall(
            lambda: create_supplier_claim.asyncio_detailed(client=self._client, body=configuration),
            MarketplaceCompanyClaimResponse,
            retry=False,
        )

    async def get_supplier_claim(self, id: UUID) -> MarketplaceCompanyClaimResponse:
        return await acall(
            lambda: get_supplier_claim.asyncio_detailed(client=self._client, id=id),
            MarketplaceCompanyClaimResponse,
            retry=True,
        )

    async def cancel_supplier_claim(self, id: UUID) -> OperationDone:
        return await acall(
            lambda: cancel_supplier_claim.asyncio_detailed(client=self._client, id=id),
            OperationDone,
            retry=False,
        )

    async def resend_supplier_claim(self, id: UUID) -> MarketplaceCompanyClaimResponse:
        return await acall(
            lambda: resend_supplier_claim.asyncio_detailed(client=self._client, id=id),
            MarketplaceCompanyClaimResponse,
            retry=False,
        )
