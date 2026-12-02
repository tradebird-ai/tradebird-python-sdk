from __future__ import annotations

from uuid import UUID

from .._transport import acall, call
from ..generated.foundation.api.default import (
    browse_session_context,
    get_session_context,
    read_session_context_messages,
)
from ..generated.foundation.client import Client as TransportClient
from ..generated.foundation.models.session_context_catalogue import SessionContextCatalogue
from ..generated.foundation.models.session_context_query import SessionContextQuery
from ..generated.foundation.models.session_message_catalogue import SessionMessageCatalogue
from ..generated.foundation.models.session_message_query import SessionMessageQuery
from ..generated.foundation.models.trade_session_workspace import TradeSessionWorkspace


class SessionContext:
    def __init__(self, client: TransportClient) -> None:
        self._client = client

    def browse_context(self, configuration: SessionContextQuery) -> SessionContextCatalogue:
        """Discover only sessions you participate in. Filter by buying_space_id for related supplier sessions."""
        return call(
            lambda: browse_session_context.sync_detailed(
                client=self._client, x_tenant_id="", body=configuration
            ),
            SessionContextCatalogue,
            retry=True,
        )

    def context(self, id: UUID) -> TradeSessionWorkspace:
        """Read the role-aware session workspace and permitted parent buying context. Private chats belong only to you."""
        return call(
            lambda: get_session_context.sync_detailed(client=self._client, x_tenant_id="", id=id),
            TradeSessionWorkspace,
            retry=True,
        )

    def messages(self, id: UUID, configuration: SessionMessageQuery) -> SessionMessageCatalogue:
        """Read permitted session messages and attachments. Shared is the default; private includes only your own advisor history."""
        return call(
            lambda: read_session_context_messages.sync_detailed(
                client=self._client, x_tenant_id="", id=id, body=configuration
            ),
            SessionMessageCatalogue,
            retry=True,
        )


class AsyncSessionContext:
    def __init__(self, client: TransportClient) -> None:
        self._client = client

    async def browse_context(self, configuration: SessionContextQuery) -> SessionContextCatalogue:
        """Discover only sessions you participate in. Filter by buying_space_id for related supplier sessions."""
        return await acall(
            lambda: browse_session_context.asyncio_detailed(
                client=self._client, x_tenant_id="", body=configuration
            ),
            SessionContextCatalogue,
            retry=True,
        )

    async def context(self, id: UUID) -> TradeSessionWorkspace:
        """Read the role-aware session workspace and permitted parent buying context. Private chats belong only to you."""
        return await acall(
            lambda: get_session_context.asyncio_detailed(
                client=self._client, x_tenant_id="", id=id
            ),
            TradeSessionWorkspace,
            retry=True,
        )

    async def messages(
        self, id: UUID, configuration: SessionMessageQuery
    ) -> SessionMessageCatalogue:
        """Read permitted session messages and attachments. Shared is the default; private includes only your own advisor history."""
        return await acall(
            lambda: read_session_context_messages.asyncio_detailed(
                client=self._client, x_tenant_id="", id=id, body=configuration
            ),
            SessionMessageCatalogue,
            retry=True,
        )
