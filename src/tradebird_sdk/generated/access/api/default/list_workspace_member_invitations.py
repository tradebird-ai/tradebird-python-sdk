from http import HTTPStatus
from typing import Any
from uuid import UUID

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.workspace_member_invitation_page import WorkspaceMemberInvitationPage
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    before: UUID | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_before: str | Unset = UNSET
    if not isinstance(before, Unset):
        json_before = str(before)
    params["before"] = json_before

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/workspace/member-invitations",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | WorkspaceMemberInvitationPage:
    if response.status_code == 200:
        response_200 = WorkspaceMemberInvitationPage.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | WorkspaceMemberInvitationPage]:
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
) -> Response[Error | WorkspaceMemberInvitationPage]:
    """List workspace member invitations

     List pending workspace membership invitations. Requires workspace:read and current administrator
    authority. Acceptance remains bound to the intended recipient.

    Args:
        before (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | WorkspaceMemberInvitationPage]
    """

    kwargs = _get_kwargs(
        before=before,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    before: UUID | Unset = UNSET,
) -> Error | WorkspaceMemberInvitationPage | None:
    """List workspace member invitations

     List pending workspace membership invitations. Requires workspace:read and current administrator
    authority. Acceptance remains bound to the intended recipient.

    Args:
        before (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | WorkspaceMemberInvitationPage
    """

    return sync_detailed(
        client=client,
        before=before,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    before: UUID | Unset = UNSET,
) -> Response[Error | WorkspaceMemberInvitationPage]:
    """List workspace member invitations

     List pending workspace membership invitations. Requires workspace:read and current administrator
    authority. Acceptance remains bound to the intended recipient.

    Args:
        before (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | WorkspaceMemberInvitationPage]
    """

    kwargs = _get_kwargs(
        before=before,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    before: UUID | Unset = UNSET,
) -> Error | WorkspaceMemberInvitationPage | None:
    """List workspace member invitations

     List pending workspace membership invitations. Requires workspace:read and current administrator
    authority. Acceptance remains bound to the intended recipient.

    Args:
        before (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | WorkspaceMemberInvitationPage
    """

    return (
        await asyncio_detailed(
            client=client,
            before=before,
        )
    ).parsed
