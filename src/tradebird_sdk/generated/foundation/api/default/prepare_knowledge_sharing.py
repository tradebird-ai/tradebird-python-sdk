from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.approval_request import ApprovalRequest
from ...models.create_share_knowledge_approval_request import CreateShareKnowledgeApprovalRequest
from ...models.error import Error
from ...types import Response


def _get_kwargs(
    *,
    body: CreateShareKnowledgeApprovalRequest,
    idempotency_key: str,
    x_tenant_id: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["Idempotency-Key"] = idempotency_key

    headers["X-Tenant-Id"] = x_tenant_id

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/workspace/knowledge/sharing",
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
    *,
    client: AuthenticatedClient | Client,
    body: CreateShareKnowledgeApprovalRequest,
    idempotency_key: str,
    x_tenant_id: str,
) -> Response[ApprovalRequest | Error]:
    """Prepare a knowledge disclosure for approval

     Prepare an exact-version disclosure without sharing it. Human credentials retain their own approval.
    Company keys must name approver_user_id, a current colleague with source write access and any
    private-session participation. The response records the actual company key, assigned person,
    workspace and existing human review path. Preparing never impersonates that person. Only the
    assigned authenticated person may approve, with both their current authority and the creating key's
    current scopes/grants rechecked.

    Args:
        idempotency_key (str):
        x_tenant_id (str):
        body (CreateShareKnowledgeApprovalRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApprovalRequest | Error]
    """

    kwargs = _get_kwargs(
        body=body,
        idempotency_key=idempotency_key,
        x_tenant_id=x_tenant_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: CreateShareKnowledgeApprovalRequest,
    idempotency_key: str,
    x_tenant_id: str,
) -> ApprovalRequest | Error | None:
    """Prepare a knowledge disclosure for approval

     Prepare an exact-version disclosure without sharing it. Human credentials retain their own approval.
    Company keys must name approver_user_id, a current colleague with source write access and any
    private-session participation. The response records the actual company key, assigned person,
    workspace and existing human review path. Preparing never impersonates that person. Only the
    assigned authenticated person may approve, with both their current authority and the creating key's
    current scopes/grants rechecked.

    Args:
        idempotency_key (str):
        x_tenant_id (str):
        body (CreateShareKnowledgeApprovalRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApprovalRequest | Error
    """

    return sync_detailed(
        client=client,
        body=body,
        idempotency_key=idempotency_key,
        x_tenant_id=x_tenant_id,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: CreateShareKnowledgeApprovalRequest,
    idempotency_key: str,
    x_tenant_id: str,
) -> Response[ApprovalRequest | Error]:
    """Prepare a knowledge disclosure for approval

     Prepare an exact-version disclosure without sharing it. Human credentials retain their own approval.
    Company keys must name approver_user_id, a current colleague with source write access and any
    private-session participation. The response records the actual company key, assigned person,
    workspace and existing human review path. Preparing never impersonates that person. Only the
    assigned authenticated person may approve, with both their current authority and the creating key's
    current scopes/grants rechecked.

    Args:
        idempotency_key (str):
        x_tenant_id (str):
        body (CreateShareKnowledgeApprovalRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApprovalRequest | Error]
    """

    kwargs = _get_kwargs(
        body=body,
        idempotency_key=idempotency_key,
        x_tenant_id=x_tenant_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: CreateShareKnowledgeApprovalRequest,
    idempotency_key: str,
    x_tenant_id: str,
) -> ApprovalRequest | Error | None:
    """Prepare a knowledge disclosure for approval

     Prepare an exact-version disclosure without sharing it. Human credentials retain their own approval.
    Company keys must name approver_user_id, a current colleague with source write access and any
    private-session participation. The response records the actual company key, assigned person,
    workspace and existing human review path. Preparing never impersonates that person. Only the
    assigned authenticated person may approve, with both their current authority and the creating key's
    current scopes/grants rechecked.

    Args:
        idempotency_key (str):
        x_tenant_id (str):
        body (CreateShareKnowledgeApprovalRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApprovalRequest | Error
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            idempotency_key=idempotency_key,
            x_tenant_id=x_tenant_id,
        )
    ).parsed
