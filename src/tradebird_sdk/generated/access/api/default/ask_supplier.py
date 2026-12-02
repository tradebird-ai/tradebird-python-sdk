from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.supplier_inquiry import SupplierInquiry
from ...models.supplier_inquiry_input import SupplierInquiryInput
from ...types import Response


def _get_kwargs(
    *,
    body: SupplierInquiryInput,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/workspace/supplier-inquiries",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | SupplierInquiry:
    if response.status_code == 200:
        response_200 = SupplierInquiry.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | SupplierInquiry]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: SupplierInquiryInput,
) -> Response[Error | SupplierInquiry]:
    """Send a supplier inquiry

     Send the buyer's exact requested question to one publicly published supplier agent. Requires
    delegated human company access and explicit send intent. Reuse request_key on retry; no human wait
    is held open.

    Args:
        body (SupplierInquiryInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SupplierInquiry]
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
    body: SupplierInquiryInput,
) -> Error | SupplierInquiry | None:
    """Send a supplier inquiry

     Send the buyer's exact requested question to one publicly published supplier agent. Requires
    delegated human company access and explicit send intent. Reuse request_key on retry; no human wait
    is held open.

    Args:
        body (SupplierInquiryInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SupplierInquiry
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: SupplierInquiryInput,
) -> Response[Error | SupplierInquiry]:
    """Send a supplier inquiry

     Send the buyer's exact requested question to one publicly published supplier agent. Requires
    delegated human company access and explicit send intent. Reuse request_key on retry; no human wait
    is held open.

    Args:
        body (SupplierInquiryInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SupplierInquiry]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: SupplierInquiryInput,
) -> Error | SupplierInquiry | None:
    """Send a supplier inquiry

     Send the buyer's exact requested question to one publicly published supplier agent. Requires
    delegated human company access and explicit send intent. Reuse request_key on retry; no human wait
    is held open.

    Args:
        body (SupplierInquiryInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SupplierInquiry
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
