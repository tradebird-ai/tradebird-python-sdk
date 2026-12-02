from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.publish_seller_profile_request import PublishSellerProfileRequest
from ...models.seller_profile_workspace import SellerProfileWorkspace
from ...types import Response


def _get_kwargs(
    *,
    body: PublishSellerProfileRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/workspace/supplier/profile/publish",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | SellerProfileWorkspace:
    if response.status_code == 200:
        response_200 = SellerProfileWorkspace.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | SellerProfileWorkspace]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: PublishSellerProfileRequest,
) -> Response[Error | SellerProfileWorkspace]:
    """Publish the reviewed supplier profile

     Publish the exact draft revision after review and explicit confirmation. A stale revision returns a
    conflict. After a lost response, reread the draft and publication state before retrying.

    Args:
        body (PublishSellerProfileRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SellerProfileWorkspace]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: PublishSellerProfileRequest,
) -> Error | SellerProfileWorkspace | None:
    """Publish the reviewed supplier profile

     Publish the exact draft revision after review and explicit confirmation. A stale revision returns a
    conflict. After a lost response, reread the draft and publication state before retrying.

    Args:
        body (PublishSellerProfileRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SellerProfileWorkspace
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: PublishSellerProfileRequest,
) -> Response[Error | SellerProfileWorkspace]:
    """Publish the reviewed supplier profile

     Publish the exact draft revision after review and explicit confirmation. A stale revision returns a
    conflict. After a lost response, reread the draft and publication state before retrying.

    Args:
        body (PublishSellerProfileRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SellerProfileWorkspace]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: PublishSellerProfileRequest,
) -> Error | SellerProfileWorkspace | None:
    """Publish the reviewed supplier profile

     Publish the exact draft revision after review and explicit confirmation. A stale revision returns a
    conflict. After a lost response, reread the draft and publication state before retrying.

    Args:
        body (PublishSellerProfileRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SellerProfileWorkspace
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
