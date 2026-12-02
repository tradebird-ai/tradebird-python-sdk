from http import HTTPStatus
from typing import Any
from uuid import UUID

import httpx

from ...client import AuthenticatedClient, Client
from ...models.buying_workspace_page import BuyingWorkspacePage
from ...models.error import Error
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    before: UUID | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_before: str | Unset = UNSET
    if not isinstance(before, Unset):
        json_before = str(before)
    params["before"] = json_before

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/workspace/buying",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> BuyingWorkspacePage | Error:
    if response.status_code == 200:
        response_200 = BuyingWorkspacePage.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[BuyingWorkspacePage | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    before: UUID | Unset = UNSET,
) -> Response[BuyingWorkspacePage | Error]:
    """List buying spaces

     Lists currently permitted space metadata. Company keys require explicit space grants; session counts
    include only separately granted sessions. Filtering precedes pagination.

    Args:
        before (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BuyingWorkspacePage | Error]
    """

    kwargs = _get_kwargs(
        before=before,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    before: UUID | Unset = UNSET,
) -> BuyingWorkspacePage | Error | None:
    """List buying spaces

     Lists currently permitted space metadata. Company keys require explicit space grants; session counts
    include only separately granted sessions. Filtering precedes pagination.

    Args:
        before (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BuyingWorkspacePage | Error
    """

    return sync_detailed(
        client=client,
        before=before,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    before: UUID | Unset = UNSET,
) -> Response[BuyingWorkspacePage | Error]:
    """List buying spaces

     Lists currently permitted space metadata. Company keys require explicit space grants; session counts
    include only separately granted sessions. Filtering precedes pagination.

    Args:
        before (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BuyingWorkspacePage | Error]
    """

    kwargs = _get_kwargs(
        before=before,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    before: UUID | Unset = UNSET,
) -> BuyingWorkspacePage | Error | None:
    """List buying spaces

     Lists currently permitted space metadata. Company keys require explicit space grants; session counts
    include only separately granted sessions. Filtering precedes pagination.

    Args:
        before (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BuyingWorkspacePage | Error
    """

    return (
        await asyncio_detailed(
            client=client,
            before=before,
        )
    ).parsed
