from http import HTTPStatus
from typing import Any
from uuid import UUID

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.key_configuration import KeyConfiguration
from ...models.key_request import KeyRequest
from ...types import Response


def _get_kwargs(
    *,
    body: KeyConfiguration,
    idempotency_key: str,
    x_tenant_id: UUID,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["Idempotency-Key"] = idempotency_key

    headers["X-Tenant-Id"] = x_tenant_id

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/settings/integrations/api-key-requests",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | KeyRequest:
    if response.status_code == 201:
        response_201 = KeyRequest.from_dict(response.json())

        return response_201

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | KeyRequest]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: KeyConfiguration,
    idempotency_key: str,
    x_tenant_id: UUID,
) -> Response[Error | KeyRequest]:
    """Rechecks current authority. Mutations require a stable Idempotency-Key; secret claims are one-time.

    Args:
        idempotency_key (str):
        x_tenant_id (UUID):
        body (KeyConfiguration):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | KeyRequest]
    """

    kwargs = _get_kwargs(
        body=body,
        idempotency_key=idempotency_key,
        x_tenant_id=x_tenant_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: KeyConfiguration,
    idempotency_key: str,
    x_tenant_id: UUID,
) -> Error | KeyRequest | None:
    """Rechecks current authority. Mutations require a stable Idempotency-Key; secret claims are one-time.

    Args:
        idempotency_key (str):
        x_tenant_id (UUID):
        body (KeyConfiguration):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | KeyRequest
    """

    return sync_detailed(
        client=client,
        body=body,
        idempotency_key=idempotency_key,
        x_tenant_id=x_tenant_id,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: KeyConfiguration,
    idempotency_key: str,
    x_tenant_id: UUID,
) -> Response[Error | KeyRequest]:
    """Rechecks current authority. Mutations require a stable Idempotency-Key; secret claims are one-time.

    Args:
        idempotency_key (str):
        x_tenant_id (UUID):
        body (KeyConfiguration):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | KeyRequest]
    """

    kwargs = _get_kwargs(
        body=body,
        idempotency_key=idempotency_key,
        x_tenant_id=x_tenant_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: KeyConfiguration,
    idempotency_key: str,
    x_tenant_id: UUID,
) -> Error | KeyRequest | None:
    """Rechecks current authority. Mutations require a stable Idempotency-Key; secret claims are one-time.

    Args:
        idempotency_key (str):
        x_tenant_id (UUID):
        body (KeyConfiguration):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | KeyRequest
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            idempotency_key=idempotency_key,
            x_tenant_id=x_tenant_id,
        )
    ).parsed
