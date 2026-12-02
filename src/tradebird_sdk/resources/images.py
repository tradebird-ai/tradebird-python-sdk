"""Inert image uploads. The CLI handles Docker credentials without exposing them to chat."""

from __future__ import annotations

from uuid import UUID

from .._transport import acall, call
from ..generated.foundation.api.default import (
    complete_image_upload,
    create_image_upload,
    get_agent_code_artifact,
    get_image_upload,
    issue_image_upload_credentials,
)
from ..generated.foundation.client import Client as TransportClient
from ..generated.foundation.models.agent_code_artifact import AgentCodeArtifact
from ..generated.foundation.models.complete_image_upload import CompleteImageUpload
from ..generated.foundation.models.create_image_upload import CreateImageUpload
from ..generated.foundation.models.image_upload import ImageUpload
from ..generated.foundation.models.image_upload_credentials import ImageUploadCredentials


class Images:
    def __init__(self, client: TransportClient) -> None:
        self._client = client

    def create(self, configuration: CreateImageUpload, request_key: str) -> ImageUpload:
        return call(
            lambda: create_image_upload.sync_detailed(
                client=self._client, body=configuration, idempotency_key=request_key
            ),
            ImageUpload,
            retry=True,
        )

    def get(self, id: UUID) -> ImageUpload:
        return call(
            lambda: get_image_upload.sync_detailed(client=self._client, upload_id=id),
            ImageUpload,
            retry=True,
        )

    def credentials(self, id: UUID) -> ImageUploadCredentials:
        return call(
            lambda: issue_image_upload_credentials.sync_detailed(client=self._client, upload_id=id),
            ImageUploadCredentials,
            retry=False,
        )

    def complete(self, id: UUID, digest: str) -> ImageUpload:
        return call(
            lambda: complete_image_upload.sync_detailed(
                client=self._client, upload_id=id, body=CompleteImageUpload(digest=digest)
            ),
            ImageUpload,
            retry=True,
        )

    def artifact(self, agent_id: UUID, artifact_id: UUID) -> AgentCodeArtifact:
        return call(
            lambda: get_agent_code_artifact.sync_detailed(
                client=self._client, agent_id=agent_id, artifact_id=artifact_id
            ),
            AgentCodeArtifact,
            retry=True,
        )


class AsyncImages:
    def __init__(self, client: TransportClient) -> None:
        self._client = client

    async def create(self, configuration: CreateImageUpload, request_key: str) -> ImageUpload:
        return await acall(
            lambda: create_image_upload.asyncio_detailed(
                client=self._client, body=configuration, idempotency_key=request_key
            ),
            ImageUpload,
            retry=True,
        )

    async def get(self, id: UUID) -> ImageUpload:
        return await acall(
            lambda: get_image_upload.asyncio_detailed(client=self._client, upload_id=id),
            ImageUpload,
            retry=True,
        )

    async def credentials(self, id: UUID) -> ImageUploadCredentials:
        return await acall(
            lambda: issue_image_upload_credentials.asyncio_detailed(
                client=self._client, upload_id=id
            ),
            ImageUploadCredentials,
            retry=False,
        )

    async def complete(self, id: UUID, digest: str) -> ImageUpload:
        return await acall(
            lambda: complete_image_upload.asyncio_detailed(
                client=self._client, upload_id=id, body=CompleteImageUpload(digest=digest)
            ),
            ImageUpload,
            retry=True,
        )

    async def artifact(self, agent_id: UUID, artifact_id: UUID) -> AgentCodeArtifact:
        return await acall(
            lambda: get_agent_code_artifact.asyncio_detailed(
                client=self._client, agent_id=agent_id, artifact_id=artifact_id
            ),
            AgentCodeArtifact,
            retry=True,
        )
