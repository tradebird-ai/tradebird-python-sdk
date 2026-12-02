from __future__ import annotations

from uuid import UUID

from .._transport import acall, call
from ..generated.foundation.api.default import (
    authorize_integration_setup,
    cancel_integration_setup,
    configure_integration_connection,
    confirm_integration_setup,
    create_direct_connection,
    get_integration_connection,
    get_integration_setup,
    list_integration_apps,
    list_integration_connections,
    list_integration_grants,
    list_integration_setup_accounts,
    replace_integration_credentials,
    revoke_integration_connection,
    set_integration_binding,
    set_integration_grant,
    start_integration_setup,
)
from ..generated.foundation.client import Client as TransportClient
from ..generated.foundation.models.configure_direct_connection import ConfigureDirectConnection
from ..generated.foundation.models.confirm_integration_setup import ConfirmIntegrationSetup
from ..generated.foundation.models.connection import Connection
from ..generated.foundation.models.connection_binding import ConnectionBinding
from ..generated.foundation.models.connection_grant import ConnectionGrant
from ..generated.foundation.models.connection_grant_list import ConnectionGrantList
from ..generated.foundation.models.connection_list import ConnectionList
from ..generated.foundation.models.direct_connection_configuration import (
    DirectConnectionConfiguration,
)
from ..generated.foundation.models.integration_app_list import IntegrationAppList
from ..generated.foundation.models.integration_setup_account_list import IntegrationSetupAccountList
from ..generated.foundation.models.replace_integration_credentials import (
    ReplaceIntegrationCredentials,
)
from ..generated.foundation.models.setup import Setup
from ..generated.foundation.models.setup_authorization import SetupAuthorization
from ..generated.foundation.models.setup_request import SetupRequest
from ..generated.foundation.types import UNSET


class Connections:
    def __init__(self, client: TransportClient) -> None:
        self._client = client

    def apps(self, query: str = "", after: str | None = None) -> IntegrationAppList:
        return call(
            lambda: list_integration_apps.sync_detailed(
                client=self._client,
                x_tenant_id="",
                q=query,
                after=after if after is not None else UNSET,
            ),
            IntegrationAppList,
            retry=True,
        )

    def authorize_setup(self, id: UUID) -> SetupAuthorization:
        """Return a short-lived consent URL for the person; never log or persist it."""
        return call(
            lambda: authorize_integration_setup.sync_detailed(
                client=self._client, x_tenant_id="", id=id
            ),
            SetupAuthorization,
            retry=False,
        )

    def setup_accounts(self, id: UUID) -> IntegrationSetupAccountList:
        return call(
            lambda: list_integration_setup_accounts.sync_detailed(
                client=self._client, x_tenant_id="", id=id
            ),
            IntegrationSetupAccountList,
            retry=True,
        )

    def confirm_setup(self, id: UUID, account_id: str) -> Setup:
        return call(
            lambda: confirm_integration_setup.sync_detailed(
                client=self._client,
                x_tenant_id="",
                id=id,
                body=ConfirmIntegrationSetup(account_id=account_id),
            ),
            Setup,
            retry=True,
        )

    def cancel_setup(self, id: UUID) -> None:
        return call(
            lambda: cancel_integration_setup.sync_detailed(
                client=self._client, x_tenant_id="", id=id
            ),
            type(None),
            retry=True,
        )

    def list(
        self,
    ) -> ConnectionList:
        return call(
            lambda: list_integration_connections.sync_detailed(client=self._client, x_tenant_id=""),
            ConnectionList,
            retry=True,
        )

    def setup(self, configuration: SetupRequest, request_key: str) -> Setup:
        return call(
            lambda: start_integration_setup.sync_detailed(
                client=self._client, body=configuration, idempotency_key=request_key, x_tenant_id=""
            ),
            Setup,
            retry=True,
        )

    def get_setup(self, id: UUID) -> Setup:
        return call(
            lambda: get_integration_setup.sync_detailed(client=self._client, id=id, x_tenant_id=""),
            Setup,
            retry=True,
        )

    def get(self, id: UUID) -> Connection:
        return call(
            lambda: get_integration_connection.sync_detailed(
                client=self._client,
                x_tenant_id="",
                id=id,
            ),
            Connection,
            retry=True,
        )

    def create(self, configuration: DirectConnectionConfiguration, request_key: str) -> Connection:
        return call(
            lambda: create_direct_connection.sync_detailed(
                client=self._client,
                x_tenant_id="",
                body=configuration,
                idempotency_key=request_key,
            ),
            Connection,
            retry=True,
        )

    def configure(
        self, id: UUID, configuration: ConfigureDirectConnection, request_key: str
    ) -> Connection:
        """Update nonsecret settings using the current configuration version."""
        return call(
            lambda: configure_integration_connection.sync_detailed(
                client=self._client,
                x_tenant_id="",
                id=id,
                body=configuration,
                idempotency_key=request_key,
            ),
            Connection,
            retry=True,
        )

    def grants(self, id: UUID) -> ConnectionGrantList:
        return call(
            lambda: list_integration_grants.sync_detailed(
                client=self._client, x_tenant_id="", id=id
            ),
            ConnectionGrantList,
            retry=True,
        )

    def replace_credentials(
        self, id: UUID, configuration: ReplaceIntegrationCredentials, request_key: str
    ) -> Connection:
        """Supply values from protected input, never chat, argv or request logs."""
        return call(
            lambda: replace_integration_credentials.sync_detailed(
                client=self._client,
                x_tenant_id="",
                id=id,
                body=configuration,
                idempotency_key=request_key,
            ),
            Connection,
            retry=True,
        )

    def grant(self, id: UUID, configuration: ConnectionGrant, request_key: str) -> None:
        return call(
            lambda: set_integration_grant.sync_detailed(
                client=self._client,
                x_tenant_id="",
                id=id,
                body=configuration,
                idempotency_key=request_key,
            ),
            type(None),
            retry=True,
        )

    def bind(self, configuration: ConnectionBinding, request_key: str) -> None:
        return call(
            lambda: set_integration_binding.sync_detailed(
                client=self._client,
                x_tenant_id="",
                body=configuration,
                idempotency_key=request_key,
            ),
            type(None),
            retry=True,
        )

    def revoke(self, id: UUID, request_key: str) -> None:
        return call(
            lambda: revoke_integration_connection.sync_detailed(
                client=self._client,
                x_tenant_id="",
                id=id,
                idempotency_key=request_key,
            ),
            type(None),
            retry=True,
        )


class AsyncConnections:
    def __init__(self, client: TransportClient) -> None:
        self._client = client

    async def apps(self, query: str = "", after: str | None = None) -> IntegrationAppList:
        return await acall(
            lambda: list_integration_apps.asyncio_detailed(
                client=self._client,
                x_tenant_id="",
                q=query,
                after=after if after is not None else UNSET,
            ),
            IntegrationAppList,
            retry=True,
        )

    async def authorize_setup(self, id: UUID) -> SetupAuthorization:
        """Return a short-lived consent URL for the person; never log or persist it."""
        return await acall(
            lambda: authorize_integration_setup.asyncio_detailed(
                client=self._client, x_tenant_id="", id=id
            ),
            SetupAuthorization,
            retry=False,
        )

    async def setup_accounts(self, id: UUID) -> IntegrationSetupAccountList:
        return await acall(
            lambda: list_integration_setup_accounts.asyncio_detailed(
                client=self._client, x_tenant_id="", id=id
            ),
            IntegrationSetupAccountList,
            retry=True,
        )

    async def confirm_setup(self, id: UUID, account_id: str) -> Setup:
        return await acall(
            lambda: confirm_integration_setup.asyncio_detailed(
                client=self._client,
                x_tenant_id="",
                id=id,
                body=ConfirmIntegrationSetup(account_id=account_id),
            ),
            Setup,
            retry=True,
        )

    async def cancel_setup(self, id: UUID) -> None:
        return await acall(
            lambda: cancel_integration_setup.asyncio_detailed(
                client=self._client, x_tenant_id="", id=id
            ),
            type(None),
            retry=True,
        )

    async def list(
        self,
    ) -> ConnectionList:
        return await acall(
            lambda: list_integration_connections.asyncio_detailed(
                client=self._client, x_tenant_id=""
            ),
            ConnectionList,
            retry=True,
        )

    async def setup(self, configuration: SetupRequest, request_key: str) -> Setup:
        return await acall(
            lambda: start_integration_setup.asyncio_detailed(
                client=self._client, body=configuration, idempotency_key=request_key, x_tenant_id=""
            ),
            Setup,
            retry=True,
        )

    async def get_setup(self, id: UUID) -> Setup:
        return await acall(
            lambda: get_integration_setup.asyncio_detailed(
                client=self._client, id=id, x_tenant_id=""
            ),
            Setup,
            retry=True,
        )

    async def get(self, id: UUID) -> Connection:
        return await acall(
            lambda: get_integration_connection.asyncio_detailed(
                client=self._client,
                x_tenant_id="",
                id=id,
            ),
            Connection,
            retry=True,
        )

    async def create(
        self, configuration: DirectConnectionConfiguration, request_key: str
    ) -> Connection:
        return await acall(
            lambda: create_direct_connection.asyncio_detailed(
                client=self._client,
                x_tenant_id="",
                body=configuration,
                idempotency_key=request_key,
            ),
            Connection,
            retry=True,
        )

    async def configure(
        self, id: UUID, configuration: ConfigureDirectConnection, request_key: str
    ) -> Connection:
        """Update nonsecret settings using the current configuration version."""
        return await acall(
            lambda: configure_integration_connection.asyncio_detailed(
                client=self._client,
                x_tenant_id="",
                id=id,
                body=configuration,
                idempotency_key=request_key,
            ),
            Connection,
            retry=True,
        )

    async def grants(self, id: UUID) -> ConnectionGrantList:
        return await acall(
            lambda: list_integration_grants.asyncio_detailed(
                client=self._client, x_tenant_id="", id=id
            ),
            ConnectionGrantList,
            retry=True,
        )

    async def replace_credentials(
        self, id: UUID, configuration: ReplaceIntegrationCredentials, request_key: str
    ) -> Connection:
        """Supply values from protected input, never chat, argv or request logs."""
        return await acall(
            lambda: replace_integration_credentials.asyncio_detailed(
                client=self._client,
                x_tenant_id="",
                id=id,
                body=configuration,
                idempotency_key=request_key,
            ),
            Connection,
            retry=True,
        )

    async def grant(self, id: UUID, configuration: ConnectionGrant, request_key: str) -> None:
        return await acall(
            lambda: set_integration_grant.asyncio_detailed(
                client=self._client,
                x_tenant_id="",
                id=id,
                body=configuration,
                idempotency_key=request_key,
            ),
            type(None),
            retry=True,
        )

    async def bind(self, configuration: ConnectionBinding, request_key: str) -> None:
        return await acall(
            lambda: set_integration_binding.asyncio_detailed(
                client=self._client,
                x_tenant_id="",
                body=configuration,
                idempotency_key=request_key,
            ),
            type(None),
            retry=True,
        )

    async def revoke(self, id: UUID, request_key: str) -> None:
        return await acall(
            lambda: revoke_integration_connection.asyncio_detailed(
                client=self._client,
                x_tenant_id="",
                id=id,
                idempotency_key=request_key,
            ),
            type(None),
            retry=True,
        )
