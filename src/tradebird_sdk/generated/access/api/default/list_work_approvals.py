from http import HTTPStatus
from typing import Any
from uuid import UUID

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.work_approval_list import WorkApprovalList
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    after: UUID | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_after: str | Unset = UNSET
    if not isinstance(after, Unset):
        json_after = str(after)
    params["after"] = json_after

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/workspace/approvals",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | WorkApprovalList:
    if response.status_code == 200:
        response_200 = WorkApprovalList.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | WorkApprovalList]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    after: UUID | Unset = UNSET,
) -> Response[Error | WorkApprovalList]:
    """List agent run approval requests

     List action approvals assigned to the current reviewer. Use `agent_run_id` and `request_id` to [open
    the exact action](#tag/agent-runs/GET/workspace/agent-runs/{agent_run_id}/approvals/{request_id}).
    Pass `next_cursor` as `after` when present.

    Args:
        after (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | WorkApprovalList]
    """

    kwargs = _get_kwargs(
        after=after,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    after: UUID | Unset = UNSET,
) -> Error | WorkApprovalList | None:
    """List agent run approval requests

     List action approvals assigned to the current reviewer. Use `agent_run_id` and `request_id` to [open
    the exact action](#tag/agent-runs/GET/workspace/agent-runs/{agent_run_id}/approvals/{request_id}).
    Pass `next_cursor` as `after` when present.

    Args:
        after (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | WorkApprovalList
    """

    return sync_detailed(
        client=client,
        after=after,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    after: UUID | Unset = UNSET,
) -> Response[Error | WorkApprovalList]:
    """List agent run approval requests

     List action approvals assigned to the current reviewer. Use `agent_run_id` and `request_id` to [open
    the exact action](#tag/agent-runs/GET/workspace/agent-runs/{agent_run_id}/approvals/{request_id}).
    Pass `next_cursor` as `after` when present.

    Args:
        after (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | WorkApprovalList]
    """

    kwargs = _get_kwargs(
        after=after,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    after: UUID | Unset = UNSET,
) -> Error | WorkApprovalList | None:
    """List agent run approval requests

     List action approvals assigned to the current reviewer. Use `agent_run_id` and `request_id` to [open
    the exact action](#tag/agent-runs/GET/workspace/agent-runs/{agent_run_id}/approvals/{request_id}).
    Pass `next_cursor` as `after` when present.

    Args:
        after (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | WorkApprovalList
    """

    return (
        await asyncio_detailed(
            client=client,
            after=after,
        )
    ).parsed
