from http import HTTPStatus
from typing import Any
from uuid import UUID

import httpx

from ...client import AuthenticatedClient, Client
from ...models.customer_record_list import CustomerRecordList
from ...models.error import Error
from ...models.list_customer_records_kind import ListCustomerRecordsKind
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    kind: ListCustomerRecordsKind,
    query: str | Unset = UNSET,
    starting_after: UUID | Unset = UNSET,
    x_tenant_id: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["X-Tenant-Id"] = x_tenant_id

    params: dict[str, Any] = {}

    json_kind = kind.value
    params["kind"] = json_kind

    params["query"] = query

    json_starting_after: str | Unset = UNSET
    if not isinstance(starting_after, Unset):
        json_starting_after = str(starting_after)
    params["starting_after"] = json_starting_after

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/workspace/customers",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> CustomerRecordList | Error:
    if response.status_code == 200:
        response_200 = CustomerRecordList.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[CustomerRecordList | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    kind: ListCustomerRecordsKind,
    query: str | Unset = UNSET,
    starting_after: UUID | Unset = UNSET,
    x_tenant_id: str,
) -> Response[CustomerRecordList | Error]:
    """List customer records

    Args:
        kind (ListCustomerRecordsKind):
        query (str | Unset):
        starting_after (UUID | Unset):
        x_tenant_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CustomerRecordList | Error]
    """

    kwargs = _get_kwargs(
        kind=kind,
        query=query,
        starting_after=starting_after,
        x_tenant_id=x_tenant_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    kind: ListCustomerRecordsKind,
    query: str | Unset = UNSET,
    starting_after: UUID | Unset = UNSET,
    x_tenant_id: str,
) -> CustomerRecordList | Error | None:
    """List customer records

    Args:
        kind (ListCustomerRecordsKind):
        query (str | Unset):
        starting_after (UUID | Unset):
        x_tenant_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CustomerRecordList | Error
    """

    return sync_detailed(
        client=client,
        kind=kind,
        query=query,
        starting_after=starting_after,
        x_tenant_id=x_tenant_id,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    kind: ListCustomerRecordsKind,
    query: str | Unset = UNSET,
    starting_after: UUID | Unset = UNSET,
    x_tenant_id: str,
) -> Response[CustomerRecordList | Error]:
    """List customer records

    Args:
        kind (ListCustomerRecordsKind):
        query (str | Unset):
        starting_after (UUID | Unset):
        x_tenant_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CustomerRecordList | Error]
    """

    kwargs = _get_kwargs(
        kind=kind,
        query=query,
        starting_after=starting_after,
        x_tenant_id=x_tenant_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    kind: ListCustomerRecordsKind,
    query: str | Unset = UNSET,
    starting_after: UUID | Unset = UNSET,
    x_tenant_id: str,
) -> CustomerRecordList | Error | None:
    """List customer records

    Args:
        kind (ListCustomerRecordsKind):
        query (str | Unset):
        starting_after (UUID | Unset):
        x_tenant_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CustomerRecordList | Error
    """

    return (
        await asyncio_detailed(
            client=client,
            kind=kind,
            query=query,
            starting_after=starting_after,
            x_tenant_id=x_tenant_id,
        )
    ).parsed
