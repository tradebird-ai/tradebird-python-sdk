from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.network_message_input import NetworkMessageInput
from ...models.supplier_inquiry import SupplierInquiry
from ...types import Response


def _get_kwargs(
    *,
    body: NetworkMessageInput,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/network/messages",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | SupplierInquiry:
    if response.status_code == 200:
        response_200 = SupplierInquiry.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | SupplierInquiry]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: NetworkMessageInput,
) -> Response[Error | SupplierInquiry]:
    """Send a message to a company

     Send the buyer's requested message to a published company agent or continue an existing
    conversation. OAuth and selected-company authority are required for identified conversations.
    Identity sharing is optional and target-bound; use share_contact only with the buyer's
    authorization. Reuse request_key on retries. This adapts the existing supplier inquiry service.

    Args:
        body (NetworkMessageInput): With context_token supply both company_slug and
            conversation_id for anonymous continuation or explicit consent-bound adoption. Otherwise
            supply exactly one target, company_slug for a new identified conversation or
            conversation_id for a reply. No caller-selected tenant, agent, user, qualification or
            delivery authority.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SupplierInquiry]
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
    body: NetworkMessageInput,
) -> Error | SupplierInquiry | None:
    """Send a message to a company

     Send the buyer's requested message to a published company agent or continue an existing
    conversation. OAuth and selected-company authority are required for identified conversations.
    Identity sharing is optional and target-bound; use share_contact only with the buyer's
    authorization. Reuse request_key on retries. This adapts the existing supplier inquiry service.

    Args:
        body (NetworkMessageInput): With context_token supply both company_slug and
            conversation_id for anonymous continuation or explicit consent-bound adoption. Otherwise
            supply exactly one target, company_slug for a new identified conversation or
            conversation_id for a reply. No caller-selected tenant, agent, user, qualification or
            delivery authority.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SupplierInquiry
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: NetworkMessageInput,
) -> Response[Error | SupplierInquiry]:
    """Send a message to a company

     Send the buyer's requested message to a published company agent or continue an existing
    conversation. OAuth and selected-company authority are required for identified conversations.
    Identity sharing is optional and target-bound; use share_contact only with the buyer's
    authorization. Reuse request_key on retries. This adapts the existing supplier inquiry service.

    Args:
        body (NetworkMessageInput): With context_token supply both company_slug and
            conversation_id for anonymous continuation or explicit consent-bound adoption. Otherwise
            supply exactly one target, company_slug for a new identified conversation or
            conversation_id for a reply. No caller-selected tenant, agent, user, qualification or
            delivery authority.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SupplierInquiry]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: NetworkMessageInput,
) -> Error | SupplierInquiry | None:
    """Send a message to a company

     Send the buyer's requested message to a published company agent or continue an existing
    conversation. OAuth and selected-company authority are required for identified conversations.
    Identity sharing is optional and target-bound; use share_contact only with the buyer's
    authorization. Reuse request_key on retries. This adapts the existing supplier inquiry service.

    Args:
        body (NetworkMessageInput): With context_token supply both company_slug and
            conversation_id for anonymous continuation or explicit consent-bound adoption. Otherwise
            supply exactly one target, company_slug for a new identified conversation or
            conversation_id for a reply. No caller-selected tenant, agent, user, qualification or
            delivery authority.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SupplierInquiry
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
