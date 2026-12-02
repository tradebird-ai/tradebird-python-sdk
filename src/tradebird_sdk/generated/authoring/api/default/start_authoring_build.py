from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ...client import AuthenticatedClient, Client
from ...models.agent_project_operation import AgentProjectOperation
from ...models.error import Error
from ...models.start_agent_project_operation import StartAgentProjectOperation
from ...types import Response


def _get_kwargs(
    project_id: UUID,
    *,
    body: StartAgentProjectOperation,
    idempotency_key: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["Idempotency-Key"] = idempotency_key

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/workspace/agent-projects/{project_id}/build".format(
            project_id=quote(str(project_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> AgentProjectOperation | Error:
    if response.status_code == 200:
        response_200 = AgentProjectOperation.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[AgentProjectOperation | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    project_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: StartAgentProjectOperation,
    idempotency_key: str,
) -> Response[AgentProjectOperation | Error]:
    """Build an agent project snapshot

     Start a hosted build of a saved project snapshot. Get the snapshot from the project source or
    version history. Save the response `id` and poll [Get an agent project operation](#tag/build-and-
    publish-agents/GET/workspace/agent-projects/{project_id}/operations/{operation_id}). A completed,
    inspected build of the same snapshot can be used to [prepare publication](#tag/build-and-publish-
    agents/POST/workspace/agent-projects/{project_id}/publish).

    Retry the same request with its original `Idempotency-Key` to recover the current build operation.
    Changed input under that key returns `409`.

    Args:
        project_id (UUID):
        idempotency_key (str):
        body (StartAgentProjectOperation):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AgentProjectOperation | Error]
    """

    kwargs = _get_kwargs(
        project_id=project_id,
        body=body,
        idempotency_key=idempotency_key,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    project_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: StartAgentProjectOperation,
    idempotency_key: str,
) -> AgentProjectOperation | Error | None:
    """Build an agent project snapshot

     Start a hosted build of a saved project snapshot. Get the snapshot from the project source or
    version history. Save the response `id` and poll [Get an agent project operation](#tag/build-and-
    publish-agents/GET/workspace/agent-projects/{project_id}/operations/{operation_id}). A completed,
    inspected build of the same snapshot can be used to [prepare publication](#tag/build-and-publish-
    agents/POST/workspace/agent-projects/{project_id}/publish).

    Retry the same request with its original `Idempotency-Key` to recover the current build operation.
    Changed input under that key returns `409`.

    Args:
        project_id (UUID):
        idempotency_key (str):
        body (StartAgentProjectOperation):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AgentProjectOperation | Error
    """

    return sync_detailed(
        project_id=project_id,
        client=client,
        body=body,
        idempotency_key=idempotency_key,
    ).parsed


async def asyncio_detailed(
    project_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: StartAgentProjectOperation,
    idempotency_key: str,
) -> Response[AgentProjectOperation | Error]:
    """Build an agent project snapshot

     Start a hosted build of a saved project snapshot. Get the snapshot from the project source or
    version history. Save the response `id` and poll [Get an agent project operation](#tag/build-and-
    publish-agents/GET/workspace/agent-projects/{project_id}/operations/{operation_id}). A completed,
    inspected build of the same snapshot can be used to [prepare publication](#tag/build-and-publish-
    agents/POST/workspace/agent-projects/{project_id}/publish).

    Retry the same request with its original `Idempotency-Key` to recover the current build operation.
    Changed input under that key returns `409`.

    Args:
        project_id (UUID):
        idempotency_key (str):
        body (StartAgentProjectOperation):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AgentProjectOperation | Error]
    """

    kwargs = _get_kwargs(
        project_id=project_id,
        body=body,
        idempotency_key=idempotency_key,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    project_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: StartAgentProjectOperation,
    idempotency_key: str,
) -> AgentProjectOperation | Error | None:
    """Build an agent project snapshot

     Start a hosted build of a saved project snapshot. Get the snapshot from the project source or
    version history. Save the response `id` and poll [Get an agent project operation](#tag/build-and-
    publish-agents/GET/workspace/agent-projects/{project_id}/operations/{operation_id}). A completed,
    inspected build of the same snapshot can be used to [prepare publication](#tag/build-and-publish-
    agents/POST/workspace/agent-projects/{project_id}/publish).

    Retry the same request with its original `Idempotency-Key` to recover the current build operation.
    Changed input under that key returns `409`.

    Args:
        project_id (UUID):
        idempotency_key (str):
        body (StartAgentProjectOperation):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AgentProjectOperation | Error
    """

    return (
        await asyncio_detailed(
            project_id=project_id,
            client=client,
            body=body,
            idempotency_key=idempotency_key,
        )
    ).parsed
