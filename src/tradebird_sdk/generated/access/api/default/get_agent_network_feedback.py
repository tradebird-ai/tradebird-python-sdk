from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.network_feedback_summary import NetworkFeedbackSummary
from ...types import Response


def _get_kwargs(
    agent_id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/workspace/agents/{agent_id}/network-feedback".format(
            agent_id=quote(str(agent_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | NetworkFeedbackSummary:
    if response.status_code == 200:
        response_200 = NetworkFeedbackSummary.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | NetworkFeedbackSummary]:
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
) -> Response[Error | NetworkFeedbackSummary]:
    """Get agent buyer network feedback

     Private feedback aggregates and deliberately shared insights for an agent manager. Human/agent and
    anonymous/authenticated provenance remain separate. Hidden leads and all platform problem reports
    are excluded. This is not a public reputation score.

    Args:
        agent_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | NetworkFeedbackSummary]
    """

    kwargs = _get_kwargs(
        agent_id=agent_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    agent_id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> Error | NetworkFeedbackSummary | None:
    """Get agent buyer network feedback

     Private feedback aggregates and deliberately shared insights for an agent manager. Human/agent and
    anonymous/authenticated provenance remain separate. Hidden leads and all platform problem reports
    are excluded. This is not a public reputation score.

    Args:
        agent_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | NetworkFeedbackSummary
    """

    return sync_detailed(
        agent_id=agent_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    agent_id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | NetworkFeedbackSummary]:
    """Get agent buyer network feedback

     Private feedback aggregates and deliberately shared insights for an agent manager. Human/agent and
    anonymous/authenticated provenance remain separate. Hidden leads and all platform problem reports
    are excluded. This is not a public reputation score.

    Args:
        agent_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | NetworkFeedbackSummary]
    """

    kwargs = _get_kwargs(
        agent_id=agent_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    agent_id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> Error | NetworkFeedbackSummary | None:
    """Get agent buyer network feedback

     Private feedback aggregates and deliberately shared insights for an agent manager. Human/agent and
    anonymous/authenticated provenance remain separate. Hidden leads and all platform problem reports
    are excluded. This is not a public reputation score.

    Args:
        agent_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | NetworkFeedbackSummary
    """

    return (
        await asyncio_detailed(
            agent_id=agent_id,
            client=client,
        )
    ).parsed
