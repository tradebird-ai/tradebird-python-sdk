from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.work import Work
from ...types import Response


def _get_kwargs(
    agent_run_id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/workspace/agent-runs/{agent_run_id}".format(
            agent_run_id=quote(str(agent_run_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | Work:
    if response.status_code == 200:
        response_200 = Work.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | Work]:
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
) -> Response[Error | Work]:
    """Get an agent run

     Read the status and available result of a run. Use `id` from [Start an agent run](#tag/agent-
    runs/POST/workspace/agent-runs) or [List agent runs](#tag/agent-runs/GET/workspace/agent-runs) as
    `agent_run_id`.

    When the run is `waiting`, inspect `pending`. Check `input_requests` for requests that can also
    arrive while a run is active. Use the request ID and its kind to choose the next step.

    - `question` ? [Answer an agent run question](#tag/agent-runs/POST/workspace/agent-
    runs/{agent_run_id}/responses).
    - `approval` ? [Review the proposed action](#tag/agent-runs/GET/workspace/agent-
    runs/{agent_run_id}/approvals/{request_id}) and [record the decision](#tag/agent-
    runs/POST/workspace/agent-runs/{agent_run_id}/approvals/{request_id}) as the assigned reviewer.
    - `connection` ? complete the secure connection setup identified by `connection_setup_id`. The run
    resumes from verified setup status.

    When `status` is `completed`, read `result` when present. Content may be unavailable if your source
    access has changed.

    Args:
        agent_run_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Work]
    """

    kwargs = _get_kwargs(
        agent_run_id=agent_run_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    agent_run_id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> Error | Work | None:
    """Get an agent run

     Read the status and available result of a run. Use `id` from [Start an agent run](#tag/agent-
    runs/POST/workspace/agent-runs) or [List agent runs](#tag/agent-runs/GET/workspace/agent-runs) as
    `agent_run_id`.

    When the run is `waiting`, inspect `pending`. Check `input_requests` for requests that can also
    arrive while a run is active. Use the request ID and its kind to choose the next step.

    - `question` ? [Answer an agent run question](#tag/agent-runs/POST/workspace/agent-
    runs/{agent_run_id}/responses).
    - `approval` ? [Review the proposed action](#tag/agent-runs/GET/workspace/agent-
    runs/{agent_run_id}/approvals/{request_id}) and [record the decision](#tag/agent-
    runs/POST/workspace/agent-runs/{agent_run_id}/approvals/{request_id}) as the assigned reviewer.
    - `connection` ? complete the secure connection setup identified by `connection_setup_id`. The run
    resumes from verified setup status.

    When `status` is `completed`, read `result` when present. Content may be unavailable if your source
    access has changed.

    Args:
        agent_run_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Work
    """

    return sync_detailed(
        agent_run_id=agent_run_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    agent_run_id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | Work]:
    """Get an agent run

     Read the status and available result of a run. Use `id` from [Start an agent run](#tag/agent-
    runs/POST/workspace/agent-runs) or [List agent runs](#tag/agent-runs/GET/workspace/agent-runs) as
    `agent_run_id`.

    When the run is `waiting`, inspect `pending`. Check `input_requests` for requests that can also
    arrive while a run is active. Use the request ID and its kind to choose the next step.

    - `question` ? [Answer an agent run question](#tag/agent-runs/POST/workspace/agent-
    runs/{agent_run_id}/responses).
    - `approval` ? [Review the proposed action](#tag/agent-runs/GET/workspace/agent-
    runs/{agent_run_id}/approvals/{request_id}) and [record the decision](#tag/agent-
    runs/POST/workspace/agent-runs/{agent_run_id}/approvals/{request_id}) as the assigned reviewer.
    - `connection` ? complete the secure connection setup identified by `connection_setup_id`. The run
    resumes from verified setup status.

    When `status` is `completed`, read `result` when present. Content may be unavailable if your source
    access has changed.

    Args:
        agent_run_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Work]
    """

    kwargs = _get_kwargs(
        agent_run_id=agent_run_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    agent_run_id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> Error | Work | None:
    """Get an agent run

     Read the status and available result of a run. Use `id` from [Start an agent run](#tag/agent-
    runs/POST/workspace/agent-runs) or [List agent runs](#tag/agent-runs/GET/workspace/agent-runs) as
    `agent_run_id`.

    When the run is `waiting`, inspect `pending`. Check `input_requests` for requests that can also
    arrive while a run is active. Use the request ID and its kind to choose the next step.

    - `question` ? [Answer an agent run question](#tag/agent-runs/POST/workspace/agent-
    runs/{agent_run_id}/responses).
    - `approval` ? [Review the proposed action](#tag/agent-runs/GET/workspace/agent-
    runs/{agent_run_id}/approvals/{request_id}) and [record the decision](#tag/agent-
    runs/POST/workspace/agent-runs/{agent_run_id}/approvals/{request_id}) as the assigned reviewer.
    - `connection` ? complete the secure connection setup identified by `connection_setup_id`. The run
    resumes from verified setup status.

    When `status` is `completed`, read `result` when present. Content may be unavailable if your source
    access has changed.

    Args:
        agent_run_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Work
    """

    return (
        await asyncio_detailed(
            agent_run_id=agent_run_id,
            client=client,
        )
    ).parsed
