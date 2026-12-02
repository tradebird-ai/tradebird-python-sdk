"""Bounded Git bundle transfers using the generated HTTP contract."""

from __future__ import annotations

import asyncio
from collections.abc import AsyncIterator, Iterator
from typing import BinaryIO
from uuid import UUID

from .._transport import ProtocolError
from ..generated.authoring.client import Client as TransportClient
from ..generated.authoring.models.authoring_version import AuthoringVersion

MAX_HISTORY_BYTES = 5 * 1024**3
CHUNK = 1024 * 1024


def chunks(source: BinaryIO) -> Iterator[bytes]:
    total = 0
    while data := source.read(CHUNK):
        total += len(data)
        if total > MAX_HISTORY_BYTES:
            raise ValueError("Git history exceeds the 5 GiB transfer limit; no history was pruned")
        yield data


async def achunks(source: BinaryIO) -> AsyncIterator[bytes]:
    total = 0
    while data := await asyncio.to_thread(source.read, CHUNK):
        total += len(data)
        if total > MAX_HISTORY_BYTES:
            raise ValueError("Git history exceeds the 5 GiB transfer limit; no history was pruned")
        yield data


class RepositoryTransfers:
    _client: TransportClient

    def export_repository(self, project_id: UUID, destination: BinaryIO) -> int:
        """Write the complete Git bundle. Discard partial output on failure."""
        total = 0
        with self._client.get_httpx_client().stream(
            "GET", f"/api/v1/workspace/agent-projects/{project_id}/repository", timeout=300
        ) as response:
            response.raise_for_status()
            for data in response.iter_bytes(CHUNK):
                total += len(data)
                if total > MAX_HISTORY_BYTES:
                    raise ProtocolError("Git bundle exceeds its transfer limit")
                destination.write(data)
        return total

    def import_repository(
        self,
        project_id: UUID,
        source: BinaryIO,
        *,
        editor_session_id: UUID,
        editor_generation: int,
        branch: str = "refs/heads/main",
        idempotency_key: str,
    ) -> AuthoringVersion:
        """Import into an empty project. Rewind source before an explicit retry."""
        response = self._client.get_httpx_client().request(
            "POST",
            f"/api/v1/workspace/agent-projects/{project_id}/repository",
            params={
                "editor_session_id": str(editor_session_id),
                "editor_generation": editor_generation,
                "branch": branch,
            },
            headers={
                "Idempotency-Key": idempotency_key,
                "Content-Type": "application/octet-stream",
            },
            content=chunks(source),
            timeout=300,
        )
        response.raise_for_status()
        return AuthoringVersion.from_dict(response.json())


class AsyncRepositoryTransfers:
    _client: TransportClient

    async def export_repository(self, project_id: UUID, destination: BinaryIO) -> int:
        """Write the complete Git bundle. Discard partial output on failure."""
        total = 0
        async with self._client.get_async_httpx_client().stream(
            "GET", f"/api/v1/workspace/agent-projects/{project_id}/repository", timeout=300
        ) as response:
            response.raise_for_status()
            async for data in response.aiter_bytes(CHUNK):
                total += len(data)
                if total > MAX_HISTORY_BYTES:
                    raise ProtocolError("Git bundle exceeds its transfer limit")
                await asyncio.to_thread(destination.write, data)
        return total

    async def import_repository(
        self,
        project_id: UUID,
        source: BinaryIO,
        *,
        editor_session_id: UUID,
        editor_generation: int,
        branch: str = "refs/heads/main",
        idempotency_key: str,
    ) -> AuthoringVersion:
        """Import into an empty project. Rewind source before an explicit retry."""
        response = await self._client.get_async_httpx_client().request(
            "POST",
            f"/api/v1/workspace/agent-projects/{project_id}/repository",
            params={
                "editor_session_id": str(editor_session_id),
                "editor_generation": editor_generation,
                "branch": branch,
            },
            headers={
                "Idempotency-Key": idempotency_key,
                "Content-Type": "application/octet-stream",
            },
            content=achunks(source),
            timeout=300,
        )
        response.raise_for_status()
        return AuthoringVersion.from_dict(response.json())
