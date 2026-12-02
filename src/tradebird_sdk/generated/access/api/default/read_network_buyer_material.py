from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.network_buyer_material_input import NetworkBuyerMaterialInput
from ...models.network_material import NetworkMaterial
from ...types import Response


def _get_kwargs(
    *,
    body: NetworkBuyerMaterialInput,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/network/material",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | NetworkMaterial:
    if response.status_code == 200:
        response_200 = NetworkMaterial.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | NetworkMaterial]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: NetworkBuyerMaterialInput,
) -> Response[Error | NetworkMaterial]:
    """Read shared material in a buyer conversation

     Read published material for the authenticated buyer's exact conversation. Target-bound identity
    sharing, current qualification, exact human approval and current sources are checked when required.
    Unknown and unavailable paths are indistinguishable. Does not start reasoning or send a message.

    Args:
        body (NetworkBuyerMaterialInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | NetworkMaterial]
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
    body: NetworkBuyerMaterialInput,
) -> Error | NetworkMaterial | None:
    """Read shared material in a buyer conversation

     Read published material for the authenticated buyer's exact conversation. Target-bound identity
    sharing, current qualification, exact human approval and current sources are checked when required.
    Unknown and unavailable paths are indistinguishable. Does not start reasoning or send a message.

    Args:
        body (NetworkBuyerMaterialInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | NetworkMaterial
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: NetworkBuyerMaterialInput,
) -> Response[Error | NetworkMaterial]:
    """Read shared material in a buyer conversation

     Read published material for the authenticated buyer's exact conversation. Target-bound identity
    sharing, current qualification, exact human approval and current sources are checked when required.
    Unknown and unavailable paths are indistinguishable. Does not start reasoning or send a message.

    Args:
        body (NetworkBuyerMaterialInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | NetworkMaterial]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: NetworkBuyerMaterialInput,
) -> Error | NetworkMaterial | None:
    """Read shared material in a buyer conversation

     Read published material for the authenticated buyer's exact conversation. Target-bound identity
    sharing, current qualification, exact human approval and current sources are checked when required.
    Unknown and unavailable paths are indistinguishable. Does not start reasoning or send a message.

    Args:
        body (NetworkBuyerMaterialInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | NetworkMaterial
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
