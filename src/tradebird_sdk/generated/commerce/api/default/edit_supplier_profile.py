from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.seller_profile import SellerProfile
from ...models.upsert_seller_profile_request import UpsertSellerProfileRequest
from ...types import Response


def _get_kwargs(
    *,
    body: UpsertSellerProfileRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/api/v1/workspace/supplier/profile",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | SellerProfile:
    if response.status_code == 200:
        response_200 = SellerProfile.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | SellerProfile]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: UpsertSellerProfileRequest,
) -> Response[Error | SellerProfile]:
    """Replace the supplier profile draft

     Submit the full draft with `expected_draft_revision` from [Get the supplier profile
    draft](#tag/selling/GET/workspace/supplier/profile). Include nullable fields required by the
    request. Use [Preview supplier profile
    publication](#tag/selling/GET/workspace/supplier/profile/preview) before publishing.

    Args:
        body (UpsertSellerProfileRequest): Complete replacement of the editable private company
            profile. Omitted fields are invalid.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SellerProfile]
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
    body: UpsertSellerProfileRequest,
) -> Error | SellerProfile | None:
    """Replace the supplier profile draft

     Submit the full draft with `expected_draft_revision` from [Get the supplier profile
    draft](#tag/selling/GET/workspace/supplier/profile). Include nullable fields required by the
    request. Use [Preview supplier profile
    publication](#tag/selling/GET/workspace/supplier/profile/preview) before publishing.

    Args:
        body (UpsertSellerProfileRequest): Complete replacement of the editable private company
            profile. Omitted fields are invalid.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SellerProfile
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: UpsertSellerProfileRequest,
) -> Response[Error | SellerProfile]:
    """Replace the supplier profile draft

     Submit the full draft with `expected_draft_revision` from [Get the supplier profile
    draft](#tag/selling/GET/workspace/supplier/profile). Include nullable fields required by the
    request. Use [Preview supplier profile
    publication](#tag/selling/GET/workspace/supplier/profile/preview) before publishing.

    Args:
        body (UpsertSellerProfileRequest): Complete replacement of the editable private company
            profile. Omitted fields are invalid.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SellerProfile]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: UpsertSellerProfileRequest,
) -> Error | SellerProfile | None:
    """Replace the supplier profile draft

     Submit the full draft with `expected_draft_revision` from [Get the supplier profile
    draft](#tag/selling/GET/workspace/supplier/profile). Include nullable fields required by the
    request. Use [Preview supplier profile
    publication](#tag/selling/GET/workspace/supplier/profile/preview) before publishing.

    Args:
        body (UpsertSellerProfileRequest): Complete replacement of the editable private company
            profile. Omitted fields are invalid.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SellerProfile
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
