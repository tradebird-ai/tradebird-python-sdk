from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.coding_handoff import CodingHandoff
from ...models.error import Error
from ...models.start_coding_handoff_funding import StartCodingHandoffFunding
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    funding: StartCodingHandoffFunding | Unset = StartCodingHandoffFunding.SUBSCRIPTION,
    idempotency_key: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["Idempotency-Key"] = idempotency_key

    params: dict[str, Any] = {}

    json_funding: str | Unset = UNSET
    if not isinstance(funding, Unset):
        json_funding = funding.value

    params["funding"] = json_funding

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/workspace/coding-connection/connect",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> CodingHandoff | Error:
    if response.status_code == 200:
        response_200 = CodingHandoff.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[CodingHandoff | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    funding: StartCodingHandoffFunding | Unset = StartCodingHandoffFunding.SUBSCRIPTION,
    idempotency_key: str,
) -> Response[CodingHandoff | Error]:
    """Start secure builder connection setup

    Args:
        funding (StartCodingHandoffFunding | Unset):  Default:
            StartCodingHandoffFunding.SUBSCRIPTION.
        idempotency_key (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CodingHandoff | Error]
    """

    kwargs = _get_kwargs(
        funding=funding,
        idempotency_key=idempotency_key,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    funding: StartCodingHandoffFunding | Unset = StartCodingHandoffFunding.SUBSCRIPTION,
    idempotency_key: str,
) -> CodingHandoff | Error | None:
    """Start secure builder connection setup

    Args:
        funding (StartCodingHandoffFunding | Unset):  Default:
            StartCodingHandoffFunding.SUBSCRIPTION.
        idempotency_key (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CodingHandoff | Error
    """

    return sync_detailed(
        client=client,
        funding=funding,
        idempotency_key=idempotency_key,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    funding: StartCodingHandoffFunding | Unset = StartCodingHandoffFunding.SUBSCRIPTION,
    idempotency_key: str,
) -> Response[CodingHandoff | Error]:
    """Start secure builder connection setup

    Args:
        funding (StartCodingHandoffFunding | Unset):  Default:
            StartCodingHandoffFunding.SUBSCRIPTION.
        idempotency_key (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CodingHandoff | Error]
    """

    kwargs = _get_kwargs(
        funding=funding,
        idempotency_key=idempotency_key,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    funding: StartCodingHandoffFunding | Unset = StartCodingHandoffFunding.SUBSCRIPTION,
    idempotency_key: str,
) -> CodingHandoff | Error | None:
    """Start secure builder connection setup

    Args:
        funding (StartCodingHandoffFunding | Unset):  Default:
            StartCodingHandoffFunding.SUBSCRIPTION.
        idempotency_key (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CodingHandoff | Error
    """

    return (
        await asyncio_detailed(
            client=client,
            funding=funding,
            idempotency_key=idempotency_key,
        )
    ).parsed
