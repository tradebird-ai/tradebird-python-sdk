from http import HTTPStatus
from typing import Any, cast

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.workspace_close import WorkspaceClose
from ...types import Response


def _get_kwargs(
    *,
    body: WorkspaceClose,
    idempotency_key: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["Idempotency-Key"] = idempotency_key

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/workspace/closure",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | Error:
    if response.status_code == 204:
        response_204 = cast(Any, None)
        return response_204

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: WorkspaceClose,
    idempotency_key: str,
) -> Response[Any | Error]:
    """Close a company workspace

     Close the selected Live workspace and unpublish its supplier profile. Requires workspace:write,
    owner authority, and exact workspace ID/name confirmation. All credentials for this workspace lose
    access on commit.

    Args:
        idempotency_key (str):
        body (WorkspaceClose):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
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
    body: WorkspaceClose,
    idempotency_key: str,
) -> Any | Error | None:
    """Close a company workspace

     Close the selected Live workspace and unpublish its supplier profile. Requires workspace:write,
    owner authority, and exact workspace ID/name confirmation. All credentials for this workspace lose
    access on commit.

    Args:
        idempotency_key (str):
        body (WorkspaceClose):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
    """

    return sync_detailed(
        client=client,
        body=body,
        idempotency_key=idempotency_key,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: WorkspaceClose,
    idempotency_key: str,
) -> Response[Any | Error]:
    """Close a company workspace

     Close the selected Live workspace and unpublish its supplier profile. Requires workspace:write,
    owner authority, and exact workspace ID/name confirmation. All credentials for this workspace lose
    access on commit.

    Args:
        idempotency_key (str):
        body (WorkspaceClose):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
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
    body: WorkspaceClose,
    idempotency_key: str,
) -> Any | Error | None:
    """Close a company workspace

     Close the selected Live workspace and unpublish its supplier profile. Requires workspace:write,
    owner authority, and exact workspace ID/name confirmation. All credentials for this workspace lose
    access on commit.

    Args:
        idempotency_key (str):
        body (WorkspaceClose):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            idempotency_key=idempotency_key,
        )
    ).parsed
