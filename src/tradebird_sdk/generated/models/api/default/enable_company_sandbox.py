from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.model_access_error import ModelAccessError
from ...models.sandbox_enable import SandboxEnable
from ...models.sandbox_status import SandboxStatus
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: SandboxEnable | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/api/v1/workspace/sandbox",
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ModelAccessError | SandboxStatus:
    if response.status_code == 200:
        response_200 = SandboxStatus.from_dict(response.json())

        return response_200

    response_default = ModelAccessError.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ModelAccessError | SandboxStatus]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: SandboxEnable | Unset = UNSET,
) -> Response[ModelAccessError | SandboxStatus]:
    """Enable the company's sandbox

     Requires sandbox:write and company administration. Company service keys must select a current Live
    administrator as owner_user_id. No Live credentials or data are copied.

    Args:
        body (SandboxEnable | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ModelAccessError | SandboxStatus]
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
    body: SandboxEnable | Unset = UNSET,
) -> ModelAccessError | SandboxStatus | None:
    """Enable the company's sandbox

     Requires sandbox:write and company administration. Company service keys must select a current Live
    administrator as owner_user_id. No Live credentials or data are copied.

    Args:
        body (SandboxEnable | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ModelAccessError | SandboxStatus
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: SandboxEnable | Unset = UNSET,
) -> Response[ModelAccessError | SandboxStatus]:
    """Enable the company's sandbox

     Requires sandbox:write and company administration. Company service keys must select a current Live
    administrator as owner_user_id. No Live credentials or data are copied.

    Args:
        body (SandboxEnable | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ModelAccessError | SandboxStatus]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: SandboxEnable | Unset = UNSET,
) -> ModelAccessError | SandboxStatus | None:
    """Enable the company's sandbox

     Requires sandbox:write and company administration. Company service keys must select a current Live
    administrator as owner_user_id. No Live credentials or data are copied.

    Args:
        body (SandboxEnable | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ModelAccessError | SandboxStatus
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
