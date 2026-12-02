from http import HTTPStatus
from typing import Any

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
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["Idempotency-Key"] = idempotency_key

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/workspace/api-key-requests",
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
) -> Response[Error | KeyRequest]:
    """Request an API key

     Request a one-time browser handoff for a new key within your current authority. Reuse the same
    Idempotency-Key and input after an uncertain response. Use [Get an API key request](#tag/workspace-
    and-account/GET/workspace/api-key-requests/{id}) to check its status. The key is available only
    through the secure claim step.

    Args:
        idempotency_key (str):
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
) -> Error | KeyRequest | None:
    """Request an API key

     Request a one-time browser handoff for a new key within your current authority. Reuse the same
    Idempotency-Key and input after an uncertain response. Use [Get an API key request](#tag/workspace-
    and-account/GET/workspace/api-key-requests/{id}) to check its status. The key is available only
    through the secure claim step.

    Args:
        idempotency_key (str):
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
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: KeyConfiguration,
    idempotency_key: str,
) -> Response[Error | KeyRequest]:
    """Request an API key

     Request a one-time browser handoff for a new key within your current authority. Reuse the same
    Idempotency-Key and input after an uncertain response. Use [Get an API key request](#tag/workspace-
    and-account/GET/workspace/api-key-requests/{id}) to check its status. The key is available only
    through the secure claim step.

    Args:
        idempotency_key (str):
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
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: KeyConfiguration,
    idempotency_key: str,
) -> Error | KeyRequest | None:
    """Request an API key

     Request a one-time browser handoff for a new key within your current authority. Reuse the same
    Idempotency-Key and input after an uncertain response. Use [Get an API key request](#tag/workspace-
    and-account/GET/workspace/api-key-requests/{id}) to check its status. The key is available only
    through the secure claim step.

    Args:
        idempotency_key (str):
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
        )
    ).parsed
