from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.create_invitation_request import CreateInvitationRequest
from ...models.error import Error
from ...models.invitation import Invitation
from ...types import Response


def _get_kwargs(
    *,
    body: CreateInvitationRequest,
    idempotency_key: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["Idempotency-Key"] = idempotency_key

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/workspace/supplier-invitations",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | Invitation:
    if response.status_code == 200:
        response_200 = Invitation.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | Invitation]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: CreateInvitationRequest,
    idempotency_key: str,
) -> Response[Error | Invitation]:
    """Create supplier invitation

     Invite a supplier with the exact supplied recipient and message. Requires conversations:write.
    Company keys need a service administrator role and an explicit current responsible_user_id; attached
    buying spaces also need an explicit write grant. Reuse the request key after uncertain results. This
    sends the invitation but does not publish a profile or send a supplier inquiry.

    Args:
        idempotency_key (str):
        body (CreateInvitationRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Invitation]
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
    body: CreateInvitationRequest,
    idempotency_key: str,
) -> Error | Invitation | None:
    """Create supplier invitation

     Invite a supplier with the exact supplied recipient and message. Requires conversations:write.
    Company keys need a service administrator role and an explicit current responsible_user_id; attached
    buying spaces also need an explicit write grant. Reuse the request key after uncertain results. This
    sends the invitation but does not publish a profile or send a supplier inquiry.

    Args:
        idempotency_key (str):
        body (CreateInvitationRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Invitation
    """

    return sync_detailed(
        client=client,
        body=body,
        idempotency_key=idempotency_key,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: CreateInvitationRequest,
    idempotency_key: str,
) -> Response[Error | Invitation]:
    """Create supplier invitation

     Invite a supplier with the exact supplied recipient and message. Requires conversations:write.
    Company keys need a service administrator role and an explicit current responsible_user_id; attached
    buying spaces also need an explicit write grant. Reuse the request key after uncertain results. This
    sends the invitation but does not publish a profile or send a supplier inquiry.

    Args:
        idempotency_key (str):
        body (CreateInvitationRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Invitation]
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
    body: CreateInvitationRequest,
    idempotency_key: str,
) -> Error | Invitation | None:
    """Create supplier invitation

     Invite a supplier with the exact supplied recipient and message. Requires conversations:write.
    Company keys need a service administrator role and an explicit current responsible_user_id; attached
    buying spaces also need an explicit write grant. Reuse the request key after uncertain results. This
    sends the invitation but does not publish a profile or send a supplier inquiry.

    Args:
        idempotency_key (str):
        body (CreateInvitationRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Invitation
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            idempotency_key=idempotency_key,
        )
    ).parsed
