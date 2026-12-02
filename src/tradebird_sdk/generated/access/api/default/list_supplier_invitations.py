from http import HTTPStatus
from typing import Any
from uuid import UUID

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.invitation_status import InvitationStatus
from ...models.supplier_invitation_page import SupplierInvitationPage
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    before: UUID | Unset = UNSET,
    limit: int | Unset = 50,
    status: InvitationStatus | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_before: str | Unset = UNSET
    if not isinstance(before, Unset):
        json_before = str(before)
    params["before"] = json_before

    params["limit"] = limit

    json_status: str | Unset = UNSET
    if not isinstance(status, Unset):
        json_status = status.value

    params["status"] = json_status

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/workspace/supplier-invitations",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | SupplierInvitationPage:
    if response.status_code == 200:
        response_200 = SupplierInvitationPage.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | SupplierInvitationPage]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    before: UUID | Unset = UNSET,
    limit: int | Unset = 50,
    status: InvitationStatus | Unset = UNSET,
) -> Response[Error | SupplierInvitationPage]:
    """List supplier invitations

     List authorized supplier invitations, filtering private buying history before pagination. Requires
    conversations:read. Member-join invitations are excluded.

    Args:
        before (UUID | Unset):
        limit (int | Unset):  Default: 50.
        status (InvitationStatus | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SupplierInvitationPage]
    """

    kwargs = _get_kwargs(
        before=before,
        limit=limit,
        status=status,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    before: UUID | Unset = UNSET,
    limit: int | Unset = 50,
    status: InvitationStatus | Unset = UNSET,
) -> Error | SupplierInvitationPage | None:
    """List supplier invitations

     List authorized supplier invitations, filtering private buying history before pagination. Requires
    conversations:read. Member-join invitations are excluded.

    Args:
        before (UUID | Unset):
        limit (int | Unset):  Default: 50.
        status (InvitationStatus | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SupplierInvitationPage
    """

    return sync_detailed(
        client=client,
        before=before,
        limit=limit,
        status=status,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    before: UUID | Unset = UNSET,
    limit: int | Unset = 50,
    status: InvitationStatus | Unset = UNSET,
) -> Response[Error | SupplierInvitationPage]:
    """List supplier invitations

     List authorized supplier invitations, filtering private buying history before pagination. Requires
    conversations:read. Member-join invitations are excluded.

    Args:
        before (UUID | Unset):
        limit (int | Unset):  Default: 50.
        status (InvitationStatus | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SupplierInvitationPage]
    """

    kwargs = _get_kwargs(
        before=before,
        limit=limit,
        status=status,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    before: UUID | Unset = UNSET,
    limit: int | Unset = 50,
    status: InvitationStatus | Unset = UNSET,
) -> Error | SupplierInvitationPage | None:
    """List supplier invitations

     List authorized supplier invitations, filtering private buying history before pagination. Requires
    conversations:read. Member-join invitations are excluded.

    Args:
        before (UUID | Unset):
        limit (int | Unset):  Default: 50.
        status (InvitationStatus | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SupplierInvitationPage
    """

    return (
        await asyncio_detailed(
            client=client,
            before=before,
            limit=limit,
            status=status,
        )
    ).parsed
