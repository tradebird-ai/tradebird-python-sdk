from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.list_work_diagnostics_kind import ListWorkDiagnosticsKind
from ...models.work_diagnostic_page import WorkDiagnosticPage
from ...types import UNSET, Response, Unset


def _get_kwargs(
    agent_run_id: UUID,
    *,
    cursor: str | Unset = UNSET,
    attempt_id: UUID | Unset = UNSET,
    kind: ListWorkDiagnosticsKind | Unset = UNSET,
    limit: int | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["cursor"] = cursor

    json_attempt_id: str | Unset = UNSET
    if not isinstance(attempt_id, Unset):
        json_attempt_id = str(attempt_id)
    params["attempt_id"] = json_attempt_id

    json_kind: str | Unset = UNSET
    if not isinstance(kind, Unset):
        json_kind = kind.value

    params["kind"] = json_kind

    params["limit"] = limit

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/workspace/agent-runs/{agent_run_id}/diagnostics".format(
            agent_run_id=quote(str(agent_run_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | WorkDiagnosticPage:
    if response.status_code == 200:
        response_200 = WorkDiagnosticPage.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | WorkDiagnosticPage]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    agent_run_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    cursor: str | Unset = UNSET,
    attempt_id: UUID | Unset = UNSET,
    kind: ListWorkDiagnosticsKind | Unset = UNSET,
    limit: int | Unset = UNSET,
) -> Response[Error | WorkDiagnosticPage]:
    """List agent run diagnostics

    Args:
        agent_run_id (UUID):
        cursor (str | Unset):
        attempt_id (UUID | Unset):
        kind (ListWorkDiagnosticsKind | Unset):
        limit (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | WorkDiagnosticPage]
    """

    kwargs = _get_kwargs(
        agent_run_id=agent_run_id,
        cursor=cursor,
        attempt_id=attempt_id,
        kind=kind,
        limit=limit,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    agent_run_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    cursor: str | Unset = UNSET,
    attempt_id: UUID | Unset = UNSET,
    kind: ListWorkDiagnosticsKind | Unset = UNSET,
    limit: int | Unset = UNSET,
) -> Error | WorkDiagnosticPage | None:
    """List agent run diagnostics

    Args:
        agent_run_id (UUID):
        cursor (str | Unset):
        attempt_id (UUID | Unset):
        kind (ListWorkDiagnosticsKind | Unset):
        limit (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | WorkDiagnosticPage
    """

    return sync_detailed(
        agent_run_id=agent_run_id,
        client=client,
        cursor=cursor,
        attempt_id=attempt_id,
        kind=kind,
        limit=limit,
    ).parsed


async def asyncio_detailed(
    agent_run_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    cursor: str | Unset = UNSET,
    attempt_id: UUID | Unset = UNSET,
    kind: ListWorkDiagnosticsKind | Unset = UNSET,
    limit: int | Unset = UNSET,
) -> Response[Error | WorkDiagnosticPage]:
    """List agent run diagnostics

    Args:
        agent_run_id (UUID):
        cursor (str | Unset):
        attempt_id (UUID | Unset):
        kind (ListWorkDiagnosticsKind | Unset):
        limit (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | WorkDiagnosticPage]
    """

    kwargs = _get_kwargs(
        agent_run_id=agent_run_id,
        cursor=cursor,
        attempt_id=attempt_id,
        kind=kind,
        limit=limit,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    agent_run_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    cursor: str | Unset = UNSET,
    attempt_id: UUID | Unset = UNSET,
    kind: ListWorkDiagnosticsKind | Unset = UNSET,
    limit: int | Unset = UNSET,
) -> Error | WorkDiagnosticPage | None:
    """List agent run diagnostics

    Args:
        agent_run_id (UUID):
        cursor (str | Unset):
        attempt_id (UUID | Unset):
        kind (ListWorkDiagnosticsKind | Unset):
        limit (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | WorkDiagnosticPage
    """

    return (
        await asyncio_detailed(
            agent_run_id=agent_run_id,
            client=client,
            cursor=cursor,
            attempt_id=attempt_id,
            kind=kind,
            limit=limit,
        )
    ).parsed
