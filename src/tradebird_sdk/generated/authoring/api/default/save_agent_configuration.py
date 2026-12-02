from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ...client import AuthenticatedClient, Client
from ...models.authoring_version import AuthoringVersion
from ...models.error import Error
from ...models.save_agent_configuration import SaveAgentConfiguration
from ...types import Response


def _get_kwargs(
    project_id: UUID,
    *,
    body: SaveAgentConfiguration,
    idempotency_key: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["Idempotency-Key"] = idempotency_key

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/api/v1/workspace/agent-projects/{project_id}/agent-configuration".format(
            project_id=quote(str(project_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> AuthoringVersion | Error:
    if response.status_code == 200:
        response_200 = AuthoringVersion.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[AuthoringVersion | Error]:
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
    body: SaveAgentConfiguration,
    idempotency_key: str,
) -> Response[AuthoringVersion | Error]:
    """Save draft agent configuration

     Save configuration to the project's source. The returned source version can be inspected or built
    before a separate publication.

    Args:
        project_id (UUID):
        idempotency_key (str):
        body (SaveAgentConfiguration):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AuthoringVersion | Error]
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
    body: SaveAgentConfiguration,
    idempotency_key: str,
) -> AuthoringVersion | Error | None:
    """Save draft agent configuration

     Save configuration to the project's source. The returned source version can be inspected or built
    before a separate publication.

    Args:
        project_id (UUID):
        idempotency_key (str):
        body (SaveAgentConfiguration):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AuthoringVersion | Error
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
    body: SaveAgentConfiguration,
    idempotency_key: str,
) -> Response[AuthoringVersion | Error]:
    """Save draft agent configuration

     Save configuration to the project's source. The returned source version can be inspected or built
    before a separate publication.

    Args:
        project_id (UUID):
        idempotency_key (str):
        body (SaveAgentConfiguration):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AuthoringVersion | Error]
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
    body: SaveAgentConfiguration,
    idempotency_key: str,
) -> AuthoringVersion | Error | None:
    """Save draft agent configuration

     Save configuration to the project's source. The returned source version can be inspected or built
    before a separate publication.

    Args:
        project_id (UUID):
        idempotency_key (str):
        body (SaveAgentConfiguration):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AuthoringVersion | Error
    """

    return (
        await asyncio_detailed(
            project_id=project_id,
            client=client,
            body=body,
            idempotency_key=idempotency_key,
        )
    ).parsed
