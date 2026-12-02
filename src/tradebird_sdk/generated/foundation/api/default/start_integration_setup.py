from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.setup import Setup
from ...models.setup_request import SetupRequest
from ...types import Response


def _get_kwargs(
    *,
    body: SetupRequest,
    idempotency_key: str,
    x_tenant_id: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["Idempotency-Key"] = idempotency_key

    headers["X-Tenant-Id"] = x_tenant_id

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/workspace/integration-setups",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | Setup:
    if response.status_code == 200:
        response_200 = Setup.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | Setup]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: SetupRequest,
    idempotency_key: str,
    x_tenant_id: str,
) -> Response[Error | Setup]:
    """Start an app connection setup

     Create a setup request for an app from [List apps you can
    connect](#tag/connections/GET/workspace/integration-apps). Save the returned ID to follow the setup
    and complete authorization.

    Args:
        idempotency_key (str):
        x_tenant_id (str):
        body (SetupRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Setup]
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
    body: SetupRequest,
    idempotency_key: str,
    x_tenant_id: str,
) -> Error | Setup | None:
    """Start an app connection setup

     Create a setup request for an app from [List apps you can
    connect](#tag/connections/GET/workspace/integration-apps). Save the returned ID to follow the setup
    and complete authorization.

    Args:
        idempotency_key (str):
        x_tenant_id (str):
        body (SetupRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Setup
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
    body: SetupRequest,
    idempotency_key: str,
    x_tenant_id: str,
) -> Response[Error | Setup]:
    """Start an app connection setup

     Create a setup request for an app from [List apps you can
    connect](#tag/connections/GET/workspace/integration-apps). Save the returned ID to follow the setup
    and complete authorization.

    Args:
        idempotency_key (str):
        x_tenant_id (str):
        body (SetupRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Setup]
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
    body: SetupRequest,
    idempotency_key: str,
    x_tenant_id: str,
) -> Error | Setup | None:
    """Start an app connection setup

     Create a setup request for an app from [List apps you can
    connect](#tag/connections/GET/workspace/integration-apps). Save the returned ID to follow the setup
    and complete authorization.

    Args:
        idempotency_key (str):
        x_tenant_id (str):
        body (SetupRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Setup
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            idempotency_key=idempotency_key,
            x_tenant_id=x_tenant_id,
        )
    ).parsed
