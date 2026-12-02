from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ...client import AuthenticatedClient, Client
from ...models.agent_sharing_grant import AgentSharingGrant
from ...models.approve_agent_sharing import ApproveAgentSharing
from ...models.error import Error
from ...types import Response


def _get_kwargs(
    agent_id: UUID,
    *,
    body: ApproveAgentSharing,
    idempotency_key: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["Idempotency-Key"] = idempotency_key

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/workspace/agents/{agent_id}/sharing/grants".format(
            agent_id=quote(str(agent_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> AgentSharingGrant | Error:
    if response.status_code == 200:
        response_200 = AgentSharingGrant.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[AgentSharingGrant | Error]:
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
    body: ApproveAgentSharing,
    idempotency_key: str,
) -> Response[AgentSharingGrant | Error]:
    """Approve an item for sharing in a buyer conversation

     Approve one exact current item for this identified buyer conversation. Requires a human manager and
    conversation access. An assessment, key, runtime or skill cannot grant this approval. Does not send
    a message.

    Args:
        agent_id (UUID):
        idempotency_key (str):
        body (ApproveAgentSharing):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AgentSharingGrant | Error]
    """

    kwargs = _get_kwargs(
        agent_id=agent_id,
        body=body,
        idempotency_key=idempotency_key,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    agent_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: ApproveAgentSharing,
    idempotency_key: str,
) -> AgentSharingGrant | Error | None:
    """Approve an item for sharing in a buyer conversation

     Approve one exact current item for this identified buyer conversation. Requires a human manager and
    conversation access. An assessment, key, runtime or skill cannot grant this approval. Does not send
    a message.

    Args:
        agent_id (UUID):
        idempotency_key (str):
        body (ApproveAgentSharing):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AgentSharingGrant | Error
    """

    return sync_detailed(
        agent_id=agent_id,
        client=client,
        body=body,
        idempotency_key=idempotency_key,
    ).parsed


async def asyncio_detailed(
    agent_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: ApproveAgentSharing,
    idempotency_key: str,
) -> Response[AgentSharingGrant | Error]:
    """Approve an item for sharing in a buyer conversation

     Approve one exact current item for this identified buyer conversation. Requires a human manager and
    conversation access. An assessment, key, runtime or skill cannot grant this approval. Does not send
    a message.

    Args:
        agent_id (UUID):
        idempotency_key (str):
        body (ApproveAgentSharing):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AgentSharingGrant | Error]
    """

    kwargs = _get_kwargs(
        agent_id=agent_id,
        body=body,
        idempotency_key=idempotency_key,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    agent_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: ApproveAgentSharing,
    idempotency_key: str,
) -> AgentSharingGrant | Error | None:
    """Approve an item for sharing in a buyer conversation

     Approve one exact current item for this identified buyer conversation. Requires a human manager and
    conversation access. An assessment, key, runtime or skill cannot grant this approval. Does not send
    a message.

    Args:
        agent_id (UUID):
        idempotency_key (str):
        body (ApproveAgentSharing):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AgentSharingGrant | Error
    """

    return (
        await asyncio_detailed(
            agent_id=agent_id,
            client=client,
            body=body,
            idempotency_key=idempotency_key,
        )
    ).parsed
