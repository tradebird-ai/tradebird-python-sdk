from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.work_approval import WorkApproval
from ...types import Response


def _get_kwargs(
    work_id: UUID,
    request_id: UUID,
    *,
    x_tenant_id: UUID,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["X-Tenant-Id"] = x_tenant_id

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/settings/integrations/work/{work_id}/approvals/{request_id}".format(
            work_id=quote(str(work_id), safe=""),
            request_id=quote(str(request_id), safe=""),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | WorkApproval:
    if response.status_code == 200:
        response_200 = WorkApproval.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | WorkApproval]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    work_id: UUID,
    request_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    x_tenant_id: UUID,
) -> Response[Error | WorkApproval]:
    """
    Args:
        work_id (UUID):
        request_id (UUID):
        x_tenant_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | WorkApproval]
    """

    kwargs = _get_kwargs(
        work_id=work_id,
        request_id=request_id,
        x_tenant_id=x_tenant_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    work_id: UUID,
    request_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    x_tenant_id: UUID,
) -> Error | WorkApproval | None:
    """
    Args:
        work_id (UUID):
        request_id (UUID):
        x_tenant_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | WorkApproval
    """

    return sync_detailed(
        work_id=work_id,
        request_id=request_id,
        client=client,
        x_tenant_id=x_tenant_id,
    ).parsed


async def asyncio_detailed(
    work_id: UUID,
    request_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    x_tenant_id: UUID,
) -> Response[Error | WorkApproval]:
    """
    Args:
        work_id (UUID):
        request_id (UUID):
        x_tenant_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | WorkApproval]
    """

    kwargs = _get_kwargs(
        work_id=work_id,
        request_id=request_id,
        x_tenant_id=x_tenant_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    work_id: UUID,
    request_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    x_tenant_id: UUID,
) -> Error | WorkApproval | None:
    """
    Args:
        work_id (UUID):
        request_id (UUID):
        x_tenant_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | WorkApproval
    """

    return (
        await asyncio_detailed(
            work_id=work_id,
            request_id=request_id,
            client=client,
            x_tenant_id=x_tenant_id,
        )
    ).parsed
