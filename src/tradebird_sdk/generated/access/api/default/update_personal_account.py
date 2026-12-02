from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.personal_account_profile import PersonalAccountProfile
from ...models.personal_account_update import PersonalAccountUpdate
from ...types import Response


def _get_kwargs(
    *,
    body: PersonalAccountUpdate,
    idempotency_key: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["Idempotency-Key"] = idempotency_key

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/api/v1/workspace/personal/account",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | PersonalAccountProfile:
    if response.status_code == 200:
        response_200 = PersonalAccountProfile.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | PersonalAccountProfile]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: PersonalAccountUpdate,
    idempotency_key: str,
) -> Response[Error | PersonalAccountProfile]:
    """Update personal account

     Change your account language across workspaces. Requires account:write and person-bound credentials.

    Args:
        idempotency_key (str):
        body (PersonalAccountUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PersonalAccountProfile]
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
    body: PersonalAccountUpdate,
    idempotency_key: str,
) -> Error | PersonalAccountProfile | None:
    """Update personal account

     Change your account language across workspaces. Requires account:write and person-bound credentials.

    Args:
        idempotency_key (str):
        body (PersonalAccountUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PersonalAccountProfile
    """

    return sync_detailed(
        client=client,
        body=body,
        idempotency_key=idempotency_key,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: PersonalAccountUpdate,
    idempotency_key: str,
) -> Response[Error | PersonalAccountProfile]:
    """Update personal account

     Change your account language across workspaces. Requires account:write and person-bound credentials.

    Args:
        idempotency_key (str):
        body (PersonalAccountUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PersonalAccountProfile]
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
    body: PersonalAccountUpdate,
    idempotency_key: str,
) -> Error | PersonalAccountProfile | None:
    """Update personal account

     Change your account language across workspaces. Requires account:write and person-bound credentials.

    Args:
        idempotency_key (str):
        body (PersonalAccountUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PersonalAccountProfile
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            idempotency_key=idempotency_key,
        )
    ).parsed
