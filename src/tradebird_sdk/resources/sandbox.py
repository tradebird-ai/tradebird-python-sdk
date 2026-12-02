from __future__ import annotations

from uuid import UUID

from .._transport import acall, call
from ..generated.models.api.default import (
    delete_company_sandbox,
    enable_company_sandbox,
    get_company_sandbox,
    set_sandbox_member_access,
)
from ..generated.models.client import Client as TransportClient
from ..generated.models.models.sandbox_enable import SandboxEnable
from ..generated.models.models.sandbox_member_access import SandboxMemberAccess
from ..generated.models.models.sandbox_status import SandboxStatus


class Sandbox:
    def __init__(self, client: TransportClient) -> None:
        self._client = client

    def get(self) -> SandboxStatus:
        return call(
            lambda: get_company_sandbox.sync_detailed(client=self._client),
            SandboxStatus,
            retry=True,
        )

    def enable(self, *, owner_user_id: UUID | None = None) -> SandboxStatus:
        return call(
            lambda: enable_company_sandbox.sync_detailed(client=self._client, body=SandboxEnable() if owner_user_id is None else SandboxEnable(owner_user_id=owner_user_id)),
            SandboxStatus,
            retry=True,
        )

    def set_access(self, body: SandboxMemberAccess) -> SandboxStatus:
        return call(
            lambda: set_sandbox_member_access.sync_detailed(client=self._client, body=body),
            SandboxStatus,
            retry=False,
        )

    def delete(self, sandbox_id: UUID) -> SandboxStatus:
        return call(
            lambda: delete_company_sandbox.sync_detailed(
                client=self._client, sandbox_id=sandbox_id
            ),
            SandboxStatus,
            retry=True,
        )


class AsyncSandbox:
    def __init__(self, client: TransportClient) -> None:
        self._client = client

    async def get(self) -> SandboxStatus:
        return await acall(
            lambda: get_company_sandbox.asyncio_detailed(client=self._client),
            SandboxStatus,
            retry=True,
        )

    async def enable(self, *, owner_user_id: UUID | None = None) -> SandboxStatus:
        return await acall(
            lambda: enable_company_sandbox.asyncio_detailed(client=self._client, body=SandboxEnable() if owner_user_id is None else SandboxEnable(owner_user_id=owner_user_id)),
            SandboxStatus,
            retry=True,
        )

    async def set_access(self, body: SandboxMemberAccess) -> SandboxStatus:
        return await acall(
            lambda: set_sandbox_member_access.asyncio_detailed(client=self._client, body=body),
            SandboxStatus,
            retry=False,
        )

    async def delete(self, sandbox_id: UUID) -> SandboxStatus:
        return await acall(
            lambda: delete_company_sandbox.asyncio_detailed(
                client=self._client, sandbox_id=sandbox_id
            ),
            SandboxStatus,
            retry=True,
        )
