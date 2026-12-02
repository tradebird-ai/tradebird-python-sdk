from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.seller_profile_preview import SellerProfilePreview
from ...types import Response


def _get_kwargs() -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/workspace/supplier/profile/preview",
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | SellerProfilePreview:
    if response.status_code == 200:
        response_200 = SellerProfilePreview.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | SellerProfilePreview]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | SellerProfilePreview]:
    """Preview supplier profile publication

     Review the public projection and changes for the selected draft revision. To make the reviewed
    version public, use [Publish the reviewed supplier
    profile](#tag/selling/POST/workspace/supplier/profile/publish) with the expected revision after
    confirmation.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SellerProfilePreview]
    """

    kwargs = _get_kwargs()

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
) -> Error | SellerProfilePreview | None:
    """Preview supplier profile publication

     Review the public projection and changes for the selected draft revision. To make the reviewed
    version public, use [Publish the reviewed supplier
    profile](#tag/selling/POST/workspace/supplier/profile/publish) with the expected revision after
    confirmation.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SellerProfilePreview
    """

    return sync_detailed(
        client=client,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | SellerProfilePreview]:
    """Preview supplier profile publication

     Review the public projection and changes for the selected draft revision. To make the reviewed
    version public, use [Publish the reviewed supplier
    profile](#tag/selling/POST/workspace/supplier/profile/publish) with the expected revision after
    confirmation.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SellerProfilePreview]
    """

    kwargs = _get_kwargs()

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
) -> Error | SellerProfilePreview | None:
    """Preview supplier profile publication

     Review the public projection and changes for the selected draft revision. To make the reviewed
    version public, use [Publish the reviewed supplier
    profile](#tag/selling/POST/workspace/supplier/profile/publish) with the expected revision after
    confirmation.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SellerProfilePreview
    """

    return (
        await asyncio_detailed(
            client=client,
        )
    ).parsed
