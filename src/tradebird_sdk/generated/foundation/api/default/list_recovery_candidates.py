from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.recovery_candidate_list import RecoveryCandidateList
from ...models.recovery_resource_kind import RecoveryResourceKind
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    kind: RecoveryResourceKind,
    query: str | Unset = UNSET,
    x_tenant_id: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["X-Tenant-Id"] = x_tenant_id

    params: dict[str, Any] = {}

    json_kind = kind.value
    params["kind"] = json_kind

    params["query"] = query

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/workspace/access-recovery",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | RecoveryCandidateList:
    if response.status_code == 200:
        response_200 = RecoveryCandidateList.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | RecoveryCandidateList]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    kind: RecoveryResourceKind,
    query: str | Unset = UNSET,
    x_tenant_id: str,
) -> Response[Error | RecoveryCandidateList]:
    """List resources with recoverable access

     Administrator-only names and IDs of agents or shared folders without an active manager. Does not
    grant content access.

    Args:
        kind (RecoveryResourceKind):
        query (str | Unset):
        x_tenant_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | RecoveryCandidateList]
    """

    kwargs = _get_kwargs(
        kind=kind,
        query=query,
        x_tenant_id=x_tenant_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    kind: RecoveryResourceKind,
    query: str | Unset = UNSET,
    x_tenant_id: str,
) -> Error | RecoveryCandidateList | None:
    """List resources with recoverable access

     Administrator-only names and IDs of agents or shared folders without an active manager. Does not
    grant content access.

    Args:
        kind (RecoveryResourceKind):
        query (str | Unset):
        x_tenant_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | RecoveryCandidateList
    """

    return sync_detailed(
        client=client,
        kind=kind,
        query=query,
        x_tenant_id=x_tenant_id,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    kind: RecoveryResourceKind,
    query: str | Unset = UNSET,
    x_tenant_id: str,
) -> Response[Error | RecoveryCandidateList]:
    """List resources with recoverable access

     Administrator-only names and IDs of agents or shared folders without an active manager. Does not
    grant content access.

    Args:
        kind (RecoveryResourceKind):
        query (str | Unset):
        x_tenant_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | RecoveryCandidateList]
    """

    kwargs = _get_kwargs(
        kind=kind,
        query=query,
        x_tenant_id=x_tenant_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    kind: RecoveryResourceKind,
    query: str | Unset = UNSET,
    x_tenant_id: str,
) -> Error | RecoveryCandidateList | None:
    """List resources with recoverable access

     Administrator-only names and IDs of agents or shared folders without an active manager. Does not
    grant content access.

    Args:
        kind (RecoveryResourceKind):
        query (str | Unset):
        x_tenant_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | RecoveryCandidateList
    """

    return (
        await asyncio_detailed(
            client=client,
            kind=kind,
            query=query,
            x_tenant_id=x_tenant_id,
        )
    ).parsed
