from __future__ import annotations

import ssl
from collections.abc import Callable
from types import TracebackType
from typing import Self
from uuid import UUID

import httpx

from ._transport import check_async_response, check_response, validate_url
from ._transport import credential as build_auth
from .generated.access.client import Client as AccessTransport
from .generated.authoring.client import Client as AuthoringTransport
from .generated.business.client import Client as RepliesTransport
from .generated.commerce.client import Client as CommerceTransport
from .generated.foundation.client import Client as FoundationTransport
from .generated.models.client import Client as ModelsTransport
from .generated.webhooks.client import Client as WebhooksTransport
from .generated.work.client import Client as WorkTransport
from .native import NativeModelConnection
from .resources.access import Access, AsyncAccess
from .resources.agents import Agents, AsyncAgents
from .resources.assistant_conversations import AssistantConversations, AsyncAssistantConversations
from .resources.buying import AsyncBuying, Buying
from .resources.commerce import AsyncCommerce, Commerce
from .resources.connections import AsyncConnections, Connections
from .resources.development import AsyncDevelopment, Development
from .resources.discovery import AsyncDiscovery, Discovery
from .resources.documents import AsyncDocuments, Documents
from .resources.execution import AsyncExecution
from .resources.images import AsyncImages, Images
from .resources.knowledge import AsyncKnowledge, Knowledge
from .resources.models import AsyncModels, Models
from .resources.operations_gen import AsyncOperations, Operations
from .resources.personal import AsyncPersonal, Personal
from .resources.replies import AsyncReplies, Replies
from .resources.runners import AsyncRunners, Runners
from .resources.sandbox import AsyncSandbox, Sandbox
from .resources.session_context import AsyncSessionContext, SessionContext
from .resources.sharing import AsyncSharing, Sharing
from .resources.webhooks import AsyncWebhooks, Webhooks
from .resources.work import AgentRuns, AsyncAgentRuns


class Client:
    def __init__(
        self,
        *,
        base_url: str,
        api_key: str | None = None,
        token_provider: Callable[[], str] | None = None,
        timeout: float = 10.0,
        transport: httpx.BaseTransport | None = None,
    ) -> None:
        validate_url(base_url)
        auth = build_auth(api_key, token_provider)
        self._auth = auth
        self._base_url = base_url.rstrip("/")
        self._http = httpx.Client(
            base_url=base_url,
            auth=auth,
            timeout=timeout,
            transport=transport,
            follow_redirects=False,
            trust_env=False,
            event_hooks={"response": [check_response]},
        )
        access = AccessTransport(base_url=base_url).set_httpx_client(self._http)
        work = WorkTransport(base_url=base_url).set_httpx_client(self._http)
        foundation = FoundationTransport(base_url=base_url).set_httpx_client(self._http)
        models = ModelsTransport(base_url=base_url).set_httpx_client(self._http)
        self.replies = Replies(RepliesTransport(base_url=base_url).set_httpx_client(self._http))
        self.webhooks = Webhooks(WebhooksTransport(base_url=base_url).set_httpx_client(self._http))
        self.commerce = Commerce(CommerceTransport(base_url=base_url).set_httpx_client(self._http))
        self.models = Models(models)
        self.sandbox = Sandbox(models)
        self.operations = Operations(base_url, self._http)
        self.assistant_conversations = AssistantConversations(self.operations.access)
        self.access = Access(access)
        self.agents = Agents(foundation, work)
        self.knowledge = Knowledge(foundation)
        self.buying = Buying(foundation)
        self.discovery = Discovery(foundation)
        self.sharing = Sharing(foundation)
        self.documents = Documents(foundation)
        self.personal = Personal(foundation)
        self.session_context = SessionContext(foundation)
        self.connections = Connections(foundation)
        self.images = Images(foundation)
        self.runners = Runners(foundation)
        self.agent_runs = AgentRuns(work)
        self.development = Development(
            AuthoringTransport(base_url=base_url).set_httpx_client(self._http)
        )

    def model_connection(
        self, request_key: str, *, connection_id: UUID | None = None
    ) -> NativeModelConnection:
        """Create native headers for one inference call; recreate them to refresh OAuth."""
        if not request_key or len(request_key) > 200 or any(c.isspace() for c in request_key):
            raise ValueError("A stable model request key without whitespace is required")
        headers = {"Authorization": "Bearer " + self._auth.token(), "Idempotency-Key": request_key}
        if connection_id is not None:
            headers["X-Tradebird-Model-Connection"] = str(connection_id)
        return NativeModelConnection(self._base_url + "/api/v1/workspace/models", headers)

    def __enter__(self) -> Self:
        return self

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc: BaseException | None,
        tb: TracebackType | None,
    ) -> None:
        self.close()

    def close(self) -> None:
        self._http.close()


class AsyncClient:
    def __init__(
        self,
        *,
        base_url: str,
        api_key: str | None = None,
        token_provider: Callable[[], str] | None = None,
        timeout: float = 10.0,
        transport: httpx.AsyncBaseTransport | None = None,
    ) -> None:
        validate_url(base_url)
        auth = build_auth(api_key, token_provider)
        self._auth = auth
        self._base_url = base_url.rstrip("/")
        self._http = httpx.AsyncClient(
            base_url=base_url,
            auth=auth,
            timeout=timeout,
            transport=transport,
            follow_redirects=False,
            trust_env=False,
            event_hooks={"response": [check_async_response]},
        )
        access = AccessTransport(base_url=base_url).set_async_httpx_client(self._http)
        work = WorkTransport(base_url=base_url).set_async_httpx_client(self._http)
        foundation = FoundationTransport(base_url=base_url).set_async_httpx_client(self._http)
        models = ModelsTransport(base_url=base_url).set_async_httpx_client(self._http)
        self.replies = AsyncReplies(
            RepliesTransport(base_url=base_url).set_async_httpx_client(self._http)
        )
        self.webhooks = AsyncWebhooks(
            WebhooksTransport(base_url=base_url).set_async_httpx_client(self._http)
        )
        self.commerce = AsyncCommerce(
            CommerceTransport(base_url=base_url).set_async_httpx_client(self._http)
        )
        self.models = AsyncModels(models)
        self.sandbox = AsyncSandbox(models)
        self.operations = AsyncOperations(base_url, self._http)
        self.assistant_conversations = AsyncAssistantConversations(self.operations.access)
        self.access = AsyncAccess(access)
        self.agents = AsyncAgents(foundation, work)
        self.knowledge = AsyncKnowledge(foundation)
        self.buying = AsyncBuying(foundation)
        self.discovery = AsyncDiscovery(foundation)
        self.sharing = AsyncSharing(foundation)
        self.documents = AsyncDocuments(foundation)
        self.personal = AsyncPersonal(foundation)
        self.session_context = AsyncSessionContext(foundation)
        self.connections = AsyncConnections(foundation)
        self.images = AsyncImages(foundation)
        self.runners = AsyncRunners(foundation)
        self.agent_runs = AsyncAgentRuns(work)
        self.development = AsyncDevelopment(
            AuthoringTransport(base_url=base_url).set_async_httpx_client(self._http)
        )

    def model_connection(
        self, request_key: str, *, connection_id: UUID | None = None
    ) -> NativeModelConnection:
        """Create native headers for one inference call; recreate them to refresh OAuth."""
        if not request_key or len(request_key) > 200 or any(c.isspace() for c in request_key):
            raise ValueError("A stable model request key without whitespace is required")
        headers = {"Authorization": "Bearer " + self._auth.token(), "Idempotency-Key": request_key}
        if connection_id is not None:
            headers["X-Tradebird-Model-Connection"] = str(connection_id)
        return NativeModelConnection(self._base_url + "/api/v1/workspace/models", headers)

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(
        self,
        exc_type: type[BaseException] | None,
        exc: BaseException | None,
        tb: TracebackType | None,
    ) -> None:
        await self.close()

    async def close(self) -> None:
        await self._http.aclose()


class RunnerClient:
    def __init__(
        self,
        *,
        base_url: str,
        credential: str,
        timeout: float = 10.0,
        workspace_timeout: float = 720.0,
        transport: httpx.AsyncBaseTransport | None = None,
        ssl_context: ssl.SSLContext | None = None,
    ) -> None:
        self._base_url = base_url.rstrip("/")
        self._credential = credential
        validate_url(base_url)
        auth = build_auth(credential, None)
        if workspace_timeout <= 0:
            raise ValueError("Workspace timeout must be positive")

        async def configure_workspace_timeout(request: httpx.Request) -> None:
            # A command may run for a minute plus placement startup. Heartbeats
            # retain the short normal timeout and run on independent requests.
            if (
                request.method == "POST"
                and request.url.path.startswith("/api/v1/runner/work/attempts/")
                and request.url.path.endswith("/workspace")
            ):
                request.extensions["timeout"] = httpx.Timeout(workspace_timeout).as_dict()

        self._http = httpx.AsyncClient(
            base_url=base_url,
            auth=auth,
            timeout=timeout,
            transport=transport,
            follow_redirects=False,
            trust_env=False,
            verify=ssl_context if ssl_context is not None else True,
            event_hooks={
                "request": [configure_workspace_timeout],
                "response": [check_async_response],
            },
        )
        work = WorkTransport(base_url=base_url).set_async_httpx_client(self._http)
        self.execution = AsyncExecution(work)

    def model_connection(self, attempt_id: UUID, request_key: str) -> NativeModelConnection:
        if not request_key or len(request_key) > 200 or request_key.strip() != request_key:
            raise ValueError("A stable model request key is required")
        return NativeModelConnection(
            self._base_url + "/api/v1/runner/models",
            {
                "Authorization": "Bearer " + self._credential,
                "X-Tradebird-Attempt": str(attempt_id),
                "Idempotency-Key": request_key,
            },
        )

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(
        self,
        exc_type: type[BaseException] | None,
        exc: BaseException | None,
        tb: TracebackType | None,
    ) -> None:
        await self.close()

    async def close(self) -> None:
        await self._http.aclose()
