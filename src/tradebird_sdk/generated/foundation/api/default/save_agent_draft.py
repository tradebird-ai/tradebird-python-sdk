from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ...client import AuthenticatedClient, Client
from ...models.agent_draft import AgentDraft
from ...models.error import Error
from ...models.save_agent_draft import SaveAgentDraft
from ...types import Response


def _get_kwargs(
    agent_id: UUID,
    *,
    body: SaveAgentDraft,
    idempotency_key: str,
    x_tenant_id: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["Idempotency-Key"] = idempotency_key

    headers["X-Tenant-Id"] = x_tenant_id

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/api/v1/workspace/agents/{agent_id}/draft".format(
            agent_id=quote(str(agent_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> AgentDraft | Error:
    if response.status_code == 200:
        response_200 = AgentDraft.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[AgentDraft | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    agent_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: SaveAgentDraft,
    idempotency_key: str,
    x_tenant_id: str,
) -> Response[AgentDraft | Error]:
    """Save an agent draft

     Save draft configuration for an existing agent. Use [Validate an agent candidate](#tag/build-and-
    publish-agents/POST/workspace/agents/{agent_id}/validate) to check a candidate or [Publish an agent
    revision](#tag/build-and-publish-agents/POST/workspace/agents/{agent_id}/publish) to activate it.

    Args:
        agent_id (UUID):
        idempotency_key (str):
        x_tenant_id (str):
        body (SaveAgentDraft): The first draft omits based_on_edit_token. Subsequent saves require
            the current token. Publication accepts a complete candidate independently of this draft
            precondition.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AgentDraft | Error]
    """

    kwargs = _get_kwargs(
        agent_id=agent_id,
        body=body,
        idempotency_key=idempotency_key,
        x_tenant_id=x_tenant_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    agent_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: SaveAgentDraft,
    idempotency_key: str,
    x_tenant_id: str,
) -> AgentDraft | Error | None:
    """Save an agent draft

     Save draft configuration for an existing agent. Use [Validate an agent candidate](#tag/build-and-
    publish-agents/POST/workspace/agents/{agent_id}/validate) to check a candidate or [Publish an agent
    revision](#tag/build-and-publish-agents/POST/workspace/agents/{agent_id}/publish) to activate it.

    Args:
        agent_id (UUID):
        idempotency_key (str):
        x_tenant_id (str):
        body (SaveAgentDraft): The first draft omits based_on_edit_token. Subsequent saves require
            the current token. Publication accepts a complete candidate independently of this draft
            precondition.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AgentDraft | Error
    """

    return sync_detailed(
        agent_id=agent_id,
        client=client,
        body=body,
        idempotency_key=idempotency_key,
        x_tenant_id=x_tenant_id,
    ).parsed


async def asyncio_detailed(
    agent_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: SaveAgentDraft,
    idempotency_key: str,
    x_tenant_id: str,
) -> Response[AgentDraft | Error]:
    """Save an agent draft

     Save draft configuration for an existing agent. Use [Validate an agent candidate](#tag/build-and-
    publish-agents/POST/workspace/agents/{agent_id}/validate) to check a candidate or [Publish an agent
    revision](#tag/build-and-publish-agents/POST/workspace/agents/{agent_id}/publish) to activate it.

    Args:
        agent_id (UUID):
        idempotency_key (str):
        x_tenant_id (str):
        body (SaveAgentDraft): The first draft omits based_on_edit_token. Subsequent saves require
            the current token. Publication accepts a complete candidate independently of this draft
            precondition.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AgentDraft | Error]
    """

    kwargs = _get_kwargs(
        agent_id=agent_id,
        body=body,
        idempotency_key=idempotency_key,
        x_tenant_id=x_tenant_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    agent_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: SaveAgentDraft,
    idempotency_key: str,
    x_tenant_id: str,
) -> AgentDraft | Error | None:
    """Save an agent draft

     Save draft configuration for an existing agent. Use [Validate an agent candidate](#tag/build-and-
    publish-agents/POST/workspace/agents/{agent_id}/validate) to check a candidate or [Publish an agent
    revision](#tag/build-and-publish-agents/POST/workspace/agents/{agent_id}/publish) to activate it.

    Args:
        agent_id (UUID):
        idempotency_key (str):
        x_tenant_id (str):
        body (SaveAgentDraft): The first draft omits based_on_edit_token. Subsequent saves require
            the current token. Publication accepts a complete candidate independently of this draft
            precondition.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AgentDraft | Error
    """

    return (
        await asyncio_detailed(
            agent_id=agent_id,
            client=client,
            body=body,
            idempotency_key=idempotency_key,
            x_tenant_id=x_tenant_id,
        )
    ).parsed
