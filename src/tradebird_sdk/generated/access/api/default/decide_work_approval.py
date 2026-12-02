from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.work_approval import WorkApproval
from ...models.work_approval_decision import WorkApprovalDecision
from ...types import Response


def _get_kwargs(
    agent_run_id: UUID,
    request_id: UUID,
    *,
    body: WorkApprovalDecision,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/workspace/agent-runs/{agent_run_id}/approvals/{request_id}".format(
            agent_run_id=quote(str(agent_run_id), safe=""),
            request_id=quote(str(request_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | WorkApproval:
    if response.status_code == 200:
        response_200 = WorkApproval.from_dict(response.json())

        return response_200

    if response.status_code == 409:
        response_409 = Error.from_dict(response.json())

        return response_409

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
    agent_run_id: UUID,
    request_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: WorkApprovalDecision,
) -> Response[Error | WorkApproval]:
    """Approve or decline an agent run action

     Record an assigned reviewer's decision on the exact action shown by [Get an agent run approval
    request](#tag/agent-runs/GET/workspace/agent-runs/{agent_run_id}/approvals/{request_id}). This
    requires `agents:write` and current human reviewer authority. Send `approved: true` to authorize the
    action or `approved: false` to decline it.

    The response includes the current status and the recorded `approved` decision once the request is
    resolved. Use [Get an agent run](#tag/agent-runs/GET/workspace/agent-runs/{agent_run_id}) to follow
    execution. If the response is lost, reuse the same `request_key` and decision. A changed decision
    under the same key or an approval that has become stale returns `409`.

    Args:
        agent_run_id (UUID):
        request_id (UUID):
        body (WorkApprovalDecision):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | WorkApproval]
    """

    kwargs = _get_kwargs(
        agent_run_id=agent_run_id,
        request_id=request_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    agent_run_id: UUID,
    request_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: WorkApprovalDecision,
) -> Error | WorkApproval | None:
    """Approve or decline an agent run action

     Record an assigned reviewer's decision on the exact action shown by [Get an agent run approval
    request](#tag/agent-runs/GET/workspace/agent-runs/{agent_run_id}/approvals/{request_id}). This
    requires `agents:write` and current human reviewer authority. Send `approved: true` to authorize the
    action or `approved: false` to decline it.

    The response includes the current status and the recorded `approved` decision once the request is
    resolved. Use [Get an agent run](#tag/agent-runs/GET/workspace/agent-runs/{agent_run_id}) to follow
    execution. If the response is lost, reuse the same `request_key` and decision. A changed decision
    under the same key or an approval that has become stale returns `409`.

    Args:
        agent_run_id (UUID):
        request_id (UUID):
        body (WorkApprovalDecision):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | WorkApproval
    """

    return sync_detailed(
        agent_run_id=agent_run_id,
        request_id=request_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    agent_run_id: UUID,
    request_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: WorkApprovalDecision,
) -> Response[Error | WorkApproval]:
    """Approve or decline an agent run action

     Record an assigned reviewer's decision on the exact action shown by [Get an agent run approval
    request](#tag/agent-runs/GET/workspace/agent-runs/{agent_run_id}/approvals/{request_id}). This
    requires `agents:write` and current human reviewer authority. Send `approved: true` to authorize the
    action or `approved: false` to decline it.

    The response includes the current status and the recorded `approved` decision once the request is
    resolved. Use [Get an agent run](#tag/agent-runs/GET/workspace/agent-runs/{agent_run_id}) to follow
    execution. If the response is lost, reuse the same `request_key` and decision. A changed decision
    under the same key or an approval that has become stale returns `409`.

    Args:
        agent_run_id (UUID):
        request_id (UUID):
        body (WorkApprovalDecision):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | WorkApproval]
    """

    kwargs = _get_kwargs(
        agent_run_id=agent_run_id,
        request_id=request_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    agent_run_id: UUID,
    request_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: WorkApprovalDecision,
) -> Error | WorkApproval | None:
    """Approve or decline an agent run action

     Record an assigned reviewer's decision on the exact action shown by [Get an agent run approval
    request](#tag/agent-runs/GET/workspace/agent-runs/{agent_run_id}/approvals/{request_id}). This
    requires `agents:write` and current human reviewer authority. Send `approved: true` to authorize the
    action or `approved: false` to decline it.

    The response includes the current status and the recorded `approved` decision once the request is
    resolved. Use [Get an agent run](#tag/agent-runs/GET/workspace/agent-runs/{agent_run_id}) to follow
    execution. If the response is lost, reuse the same `request_key` and decision. A changed decision
    under the same key or an approval that has become stale returns `409`.

    Args:
        agent_run_id (UUID):
        request_id (UUID):
        body (WorkApprovalDecision):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | WorkApproval
    """

    return (
        await asyncio_detailed(
            agent_run_id=agent_run_id,
            request_id=request_id,
            client=client,
            body=body,
        )
    ).parsed
