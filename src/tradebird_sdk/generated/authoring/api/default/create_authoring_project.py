from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.authoring_project import AuthoringProject
from ...models.create_authoring_project import CreateAuthoringProject
from ...models.error import Error
from ...types import Response


def _get_kwargs(
    *,
    body: CreateAuthoringProject,
    idempotency_key: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["Idempotency-Key"] = idempotency_key

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/workspace/agent-projects",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> AuthoringProject | Error:
    if response.status_code == 200:
        response_200 = AuthoringProject.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[AuthoringProject | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: CreateAuthoringProject,
    idempotency_key: str,
) -> Response[AuthoringProject | Error]:
    """Create an agent project

     Create a project for agent source. Save its `id` as `project_id` for source, build, and builder
    conversation operations.

    Args:
        idempotency_key (str):
        body (CreateAuthoringProject):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AuthoringProject | Error]
    """

    kwargs = _get_kwargs(
        body=body,
        idempotency_key=idempotency_key,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: CreateAuthoringProject,
    idempotency_key: str,
) -> AuthoringProject | Error | None:
    """Create an agent project

     Create a project for agent source. Save its `id` as `project_id` for source, build, and builder
    conversation operations.

    Args:
        idempotency_key (str):
        body (CreateAuthoringProject):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AuthoringProject | Error
    """

    return sync_detailed(
        client=client,
        body=body,
        idempotency_key=idempotency_key,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: CreateAuthoringProject,
    idempotency_key: str,
) -> Response[AuthoringProject | Error]:
    """Create an agent project

     Create a project for agent source. Save its `id` as `project_id` for source, build, and builder
    conversation operations.

    Args:
        idempotency_key (str):
        body (CreateAuthoringProject):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AuthoringProject | Error]
    """

    kwargs = _get_kwargs(
        body=body,
        idempotency_key=idempotency_key,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: CreateAuthoringProject,
    idempotency_key: str,
) -> AuthoringProject | Error | None:
    """Create an agent project

     Create a project for agent source. Save its `id` as `project_id` for source, build, and builder
    conversation operations.

    Args:
        idempotency_key (str):
        body (CreateAuthoringProject):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AuthoringProject | Error
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            idempotency_key=idempotency_key,
        )
    ).parsed
