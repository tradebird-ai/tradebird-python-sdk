from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ...client import AuthenticatedClient, Client
from ...models.approval_request import ApprovalRequest
from ...models.error import Error
from ...models.knowledge_sharing_decision import KnowledgeSharingDecision
from ...types import Response


def _get_kwargs(
    id: UUID,
    *,
    body: KnowledgeSharingDecision,
    idempotency_key: str,
    x_tenant_id: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["Idempotency-Key"] = idempotency_key

    headers["X-Tenant-Id"] = x_tenant_id

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/workspace/knowledge/sharing/{id}/decision".format(
            id=quote(str(id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApprovalRequest | Error:
    if response.status_code == 200:
        response_200 = ApprovalRequest.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ApprovalRequest | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: KnowledgeSharingDecision,
    idempotency_key: str,
    x_tenant_id: str,
) -> Response[ApprovalRequest | Error]:
    """Approve or decline a knowledge disclosure

     Submit an explicit decision for your own or assigned exact-version request. Only the actual assigned
    person can approve or reject a company-origin proposal; the company key may cancel its own
    unadmitted request. Approval rechecks both the person and creating key, current source provenance,
    exact version and private-session participation. Reject/cancel can resolve a known own/assigned
    request after source access is withdrawn without revealing its preview.

    Args:
        id (UUID):
        idempotency_key (str):
        x_tenant_id (str):
        body (KnowledgeSharingDecision):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApprovalRequest | Error]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
        idempotency_key=idempotency_key,
        x_tenant_id=x_tenant_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: KnowledgeSharingDecision,
    idempotency_key: str,
    x_tenant_id: str,
) -> ApprovalRequest | Error | None:
    """Approve or decline a knowledge disclosure

     Submit an explicit decision for your own or assigned exact-version request. Only the actual assigned
    person can approve or reject a company-origin proposal; the company key may cancel its own
    unadmitted request. Approval rechecks both the person and creating key, current source provenance,
    exact version and private-session participation. Reject/cancel can resolve a known own/assigned
    request after source access is withdrawn without revealing its preview.

    Args:
        id (UUID):
        idempotency_key (str):
        x_tenant_id (str):
        body (KnowledgeSharingDecision):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApprovalRequest | Error
    """

    return sync_detailed(
        id=id,
        client=client,
        body=body,
        idempotency_key=idempotency_key,
        x_tenant_id=x_tenant_id,
    ).parsed


async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: KnowledgeSharingDecision,
    idempotency_key: str,
    x_tenant_id: str,
) -> Response[ApprovalRequest | Error]:
    """Approve or decline a knowledge disclosure

     Submit an explicit decision for your own or assigned exact-version request. Only the actual assigned
    person can approve or reject a company-origin proposal; the company key may cancel its own
    unadmitted request. Approval rechecks both the person and creating key, current source provenance,
    exact version and private-session participation. Reject/cancel can resolve a known own/assigned
    request after source access is withdrawn without revealing its preview.

    Args:
        id (UUID):
        idempotency_key (str):
        x_tenant_id (str):
        body (KnowledgeSharingDecision):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApprovalRequest | Error]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
        idempotency_key=idempotency_key,
        x_tenant_id=x_tenant_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: KnowledgeSharingDecision,
    idempotency_key: str,
    x_tenant_id: str,
) -> ApprovalRequest | Error | None:
    """Approve or decline a knowledge disclosure

     Submit an explicit decision for your own or assigned exact-version request. Only the actual assigned
    person can approve or reject a company-origin proposal; the company key may cancel its own
    unadmitted request. Approval rechecks both the person and creating key, current source provenance,
    exact version and private-session participation. Reject/cancel can resolve a known own/assigned
    request after source access is withdrawn without revealing its preview.

    Args:
        id (UUID):
        idempotency_key (str):
        x_tenant_id (str):
        body (KnowledgeSharingDecision):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApprovalRequest | Error
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            body=body,
            idempotency_key=idempotency_key,
            x_tenant_id=x_tenant_id,
        )
    ).parsed
