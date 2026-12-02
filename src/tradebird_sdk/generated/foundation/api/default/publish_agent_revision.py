from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ...client import AuthenticatedClient, Client
from ...models.agent_candidate import AgentCandidate
from ...models.agent_revision import AgentRevision
from ...models.error import Error
from ...types import Response


def _get_kwargs(
    agent_id: UUID,
    *,
    body: AgentCandidate,
    idempotency_key: str,
    x_tenant_id: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["Idempotency-Key"] = idempotency_key

    headers["X-Tenant-Id"] = x_tenant_id

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/workspace/agents/{agent_id}/publish".format(
            agent_id=quote(str(agent_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> AgentRevision | Error:
    if response.status_code == 200:
        response_200 = AgentRevision.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[AgentRevision | Error]:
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
    body: AgentCandidate,
    idempotency_key: str,
    x_tenant_id: str,
) -> Response[AgentRevision | Error]:
    """Publish an agent revision

     Publish the supplied candidate as an active revision of an existing agent. Use [the agent
    draft](#tag/build-and-publish-agents/GET/workspace/agents/{agent_id}/draft) and [validate the
    candidate](#tag/build-and-publish-agents/POST/workspace/agents/{agent_id}/validate) before
    publishing. Current manage access and applicable publication checks are required. The response is
    the published revision. Use [project publication](#tag/build-and-publish-
    agents/POST/workspace/agent-projects/{project_id}/publish) when publishing a built project snapshot
    through review.

    Repeat the same candidate and `Idempotency-Key` after an uncertain response to recover the original
    revision. Changed input under that key returns `409`.

    Args:
        agent_id (UUID):
        idempotency_key (str):
        x_tenant_id (str):
        body (AgentCandidate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AgentRevision | Error]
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
    body: AgentCandidate,
    idempotency_key: str,
    x_tenant_id: str,
) -> AgentRevision | Error | None:
    """Publish an agent revision

     Publish the supplied candidate as an active revision of an existing agent. Use [the agent
    draft](#tag/build-and-publish-agents/GET/workspace/agents/{agent_id}/draft) and [validate the
    candidate](#tag/build-and-publish-agents/POST/workspace/agents/{agent_id}/validate) before
    publishing. Current manage access and applicable publication checks are required. The response is
    the published revision. Use [project publication](#tag/build-and-publish-
    agents/POST/workspace/agent-projects/{project_id}/publish) when publishing a built project snapshot
    through review.

    Repeat the same candidate and `Idempotency-Key` after an uncertain response to recover the original
    revision. Changed input under that key returns `409`.

    Args:
        agent_id (UUID):
        idempotency_key (str):
        x_tenant_id (str):
        body (AgentCandidate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AgentRevision | Error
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
    body: AgentCandidate,
    idempotency_key: str,
    x_tenant_id: str,
) -> Response[AgentRevision | Error]:
    """Publish an agent revision

     Publish the supplied candidate as an active revision of an existing agent. Use [the agent
    draft](#tag/build-and-publish-agents/GET/workspace/agents/{agent_id}/draft) and [validate the
    candidate](#tag/build-and-publish-agents/POST/workspace/agents/{agent_id}/validate) before
    publishing. Current manage access and applicable publication checks are required. The response is
    the published revision. Use [project publication](#tag/build-and-publish-
    agents/POST/workspace/agent-projects/{project_id}/publish) when publishing a built project snapshot
    through review.

    Repeat the same candidate and `Idempotency-Key` after an uncertain response to recover the original
    revision. Changed input under that key returns `409`.

    Args:
        agent_id (UUID):
        idempotency_key (str):
        x_tenant_id (str):
        body (AgentCandidate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AgentRevision | Error]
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
    body: AgentCandidate,
    idempotency_key: str,
    x_tenant_id: str,
) -> AgentRevision | Error | None:
    """Publish an agent revision

     Publish the supplied candidate as an active revision of an existing agent. Use [the agent
    draft](#tag/build-and-publish-agents/GET/workspace/agents/{agent_id}/draft) and [validate the
    candidate](#tag/build-and-publish-agents/POST/workspace/agents/{agent_id}/validate) before
    publishing. Current manage access and applicable publication checks are required. The response is
    the published revision. Use [project publication](#tag/build-and-publish-
    agents/POST/workspace/agent-projects/{project_id}/publish) when publishing a built project snapshot
    through review.

    Repeat the same candidate and `Idempotency-Key` after an uncertain response to recover the original
    revision. Changed input under that key returns `409`.

    Args:
        agent_id (UUID):
        idempotency_key (str):
        x_tenant_id (str):
        body (AgentCandidate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AgentRevision | Error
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
