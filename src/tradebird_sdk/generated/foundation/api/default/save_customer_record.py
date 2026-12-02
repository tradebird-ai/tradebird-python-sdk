from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ...client import AuthenticatedClient, Client
from ...models.customer_record import CustomerRecord
from ...models.error import Error
from ...models.save_customer_record import SaveCustomerRecord
from ...types import Response


def _get_kwargs(
    id: UUID,
    *,
    body: SaveCustomerRecord,
    x_tenant_id: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["X-Tenant-Id"] = x_tenant_id

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/api/v1/workspace/customers/{id}".format(
            id=quote(str(id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> CustomerRecord | Error:
    if response.status_code == 200:
        response_200 = CustomerRecord.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[CustomerRecord | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: SaveCustomerRecord,
    x_tenant_id: str,
) -> Response[CustomerRecord | Error]:
    """Save customer record

     Create with expected_revision 0 and a fresh caller-generated ID. Update with the current revision.
    Never matches or claims a public company by domain.

    Args:
        id (UUID):
        x_tenant_id (str):
        body (SaveCustomerRecord):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CustomerRecord | Error]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
        x_tenant_id=x_tenant_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: SaveCustomerRecord,
    x_tenant_id: str,
) -> CustomerRecord | Error | None:
    """Save customer record

     Create with expected_revision 0 and a fresh caller-generated ID. Update with the current revision.
    Never matches or claims a public company by domain.

    Args:
        id (UUID):
        x_tenant_id (str):
        body (SaveCustomerRecord):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CustomerRecord | Error
    """

    return sync_detailed(
        id=id,
        client=client,
        body=body,
        x_tenant_id=x_tenant_id,
    ).parsed


async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: SaveCustomerRecord,
    x_tenant_id: str,
) -> Response[CustomerRecord | Error]:
    """Save customer record

     Create with expected_revision 0 and a fresh caller-generated ID. Update with the current revision.
    Never matches or claims a public company by domain.

    Args:
        id (UUID):
        x_tenant_id (str):
        body (SaveCustomerRecord):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CustomerRecord | Error]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
        x_tenant_id=x_tenant_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: SaveCustomerRecord,
    x_tenant_id: str,
) -> CustomerRecord | Error | None:
    """Save customer record

     Create with expected_revision 0 and a fresh caller-generated ID. Update with the current revision.
    Never matches or claims a public company by domain.

    Args:
        id (UUID):
        x_tenant_id (str):
        body (SaveCustomerRecord):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CustomerRecord | Error
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            body=body,
            x_tenant_id=x_tenant_id,
        )
    ).parsed
