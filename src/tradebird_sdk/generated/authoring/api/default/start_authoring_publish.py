from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ...client import AuthenticatedClient, Client
from ...models.agent_project_operation import AgentProjectOperation
from ...models.error import Error
from ...models.start_agent_project_operation import StartAgentProjectOperation
from ...types import Response


def _get_kwargs(
    project_id: UUID,
    *,
    body: StartAgentProjectOperation,
    idempotency_key: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["Idempotency-Key"] = idempotency_key

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/workspace/agent-projects/{project_id}/publish".format(
            project_id=quote(str(project_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> AgentProjectOperation | Error:
    if response.status_code == 200:
        response_200 = AgentProjectOperation.from_dict(response.json())

        return response_200

    if response.status_code == 409:
        response_409 = Error.from_dict(response.json())

        return response_409

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[AgentProjectOperation | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    project_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: StartAgentProjectOperation,
    idempotency_key: str,
) -> Response[AgentProjectOperation | Error]:
    """ Review and publish an agent project

     Prepare a publication review for a saved `snapshot_id` and its completed, inspected `build_id` from
    [Build an agent project snapshot](#tag/build-and-publish-agents/POST/workspace/agent-
    projects/{project_id}/build). Send `confirm: false` and `agent_ids: []`. This returns a review
    without publishing. Inspect `publication.agents` for the revisions being prepared and any blocked
    agents.

    When the review is ready and the authorized person confirms it, send `confirm: true`, the same
    `snapshot_id`, the review response `id` as `review_id`, and `agent_ids: []`. Omit `build_id` and
    `agent_keys` from this second request. Confirmation queues publication of the reviewed snapshot.
    Poll [Get an agent project operation](#tag/build-and-publish-agents/GET/workspace/agent-
    projects/{project_id}/operations/{operation_id}) with the same review ID and check each agent's
    outcome.

    Use a separate `Idempotency-Key` for each step and reuse that step's key and input after a lost
    response. Retries return the current operation. A review can be confirmed once.

    **Prepare the review.** Set `PROJECT_ID`, `SNAPSHOT_ID`, and `BUILD_ID`
    from the project, its saved snapshot, and its completed build. Set
    `TRADEBIRD_API_BASE_URL` and `TRADEBIRD_TOKEN` for your deployment.

    ```bash
    curl --fail-with-body "$TRADEBIRD_API_BASE_URL/workspace/agent-projects/$PROJECT_ID/publish" \\
      -H "Authorization: Bearer $TRADEBIRD_TOKEN" \\
      -H "Content-Type: application/json" \\
      -H "Idempotency-Key: $REVIEW_KEY" \\
      -d "{\\"snapshot_id\\":\\"$SNAPSHOT_ID\\",\\"build_id\\":\\"$BUILD_ID\\",\\"age
    nt_ids\\":[],\\"confirm\\":false}"
    ```

    **Confirm the review.** After the authorized person confirms, set
    `REVIEW_ID` to `id` from the first response. Choose a unique `CONFIRM_KEY`
    distinct from the `REVIEW_KEY` chosen for the first request.

    ```bash
    curl --fail-with-body "$TRADEBIRD_API_BASE_URL/workspace/agent-projects/$PROJECT_ID/publish" \\
      -H "Authorization: Bearer $TRADEBIRD_TOKEN" \\
      -H "Content-Type: application/json" \\
      -H "Idempotency-Key: $CONFIRM_KEY" \\
      -d "{\\"snapshot_id\\":\\"$SNAPSHOT_ID\\",\\"review_id\\":\\"$REVIEW_ID\\",\\"a
    gent_ids\\":[],\\"confirm\\":true}"
    ```

    Args:
        project_id (UUID):
        idempotency_key (str):
        body (StartAgentProjectOperation):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AgentProjectOperation | Error]
     """

    kwargs = _get_kwargs(
        project_id=project_id,
        body=body,
        idempotency_key=idempotency_key,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    project_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: StartAgentProjectOperation,
    idempotency_key: str,
) -> AgentProjectOperation | Error | None:
    """ Review and publish an agent project

     Prepare a publication review for a saved `snapshot_id` and its completed, inspected `build_id` from
    [Build an agent project snapshot](#tag/build-and-publish-agents/POST/workspace/agent-
    projects/{project_id}/build). Send `confirm: false` and `agent_ids: []`. This returns a review
    without publishing. Inspect `publication.agents` for the revisions being prepared and any blocked
    agents.

    When the review is ready and the authorized person confirms it, send `confirm: true`, the same
    `snapshot_id`, the review response `id` as `review_id`, and `agent_ids: []`. Omit `build_id` and
    `agent_keys` from this second request. Confirmation queues publication of the reviewed snapshot.
    Poll [Get an agent project operation](#tag/build-and-publish-agents/GET/workspace/agent-
    projects/{project_id}/operations/{operation_id}) with the same review ID and check each agent's
    outcome.

    Use a separate `Idempotency-Key` for each step and reuse that step's key and input after a lost
    response. Retries return the current operation. A review can be confirmed once.

    **Prepare the review.** Set `PROJECT_ID`, `SNAPSHOT_ID`, and `BUILD_ID`
    from the project, its saved snapshot, and its completed build. Set
    `TRADEBIRD_API_BASE_URL` and `TRADEBIRD_TOKEN` for your deployment.

    ```bash
    curl --fail-with-body "$TRADEBIRD_API_BASE_URL/workspace/agent-projects/$PROJECT_ID/publish" \\
      -H "Authorization: Bearer $TRADEBIRD_TOKEN" \\
      -H "Content-Type: application/json" \\
      -H "Idempotency-Key: $REVIEW_KEY" \\
      -d "{\\"snapshot_id\\":\\"$SNAPSHOT_ID\\",\\"build_id\\":\\"$BUILD_ID\\",\\"age
    nt_ids\\":[],\\"confirm\\":false}"
    ```

    **Confirm the review.** After the authorized person confirms, set
    `REVIEW_ID` to `id` from the first response. Choose a unique `CONFIRM_KEY`
    distinct from the `REVIEW_KEY` chosen for the first request.

    ```bash
    curl --fail-with-body "$TRADEBIRD_API_BASE_URL/workspace/agent-projects/$PROJECT_ID/publish" \\
      -H "Authorization: Bearer $TRADEBIRD_TOKEN" \\
      -H "Content-Type: application/json" \\
      -H "Idempotency-Key: $CONFIRM_KEY" \\
      -d "{\\"snapshot_id\\":\\"$SNAPSHOT_ID\\",\\"review_id\\":\\"$REVIEW_ID\\",\\"a
    gent_ids\\":[],\\"confirm\\":true}"
    ```

    Args:
        project_id (UUID):
        idempotency_key (str):
        body (StartAgentProjectOperation):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AgentProjectOperation | Error
     """

    return sync_detailed(
        project_id=project_id,
        client=client,
        body=body,
        idempotency_key=idempotency_key,
    ).parsed


async def asyncio_detailed(
    project_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: StartAgentProjectOperation,
    idempotency_key: str,
) -> Response[AgentProjectOperation | Error]:
    """ Review and publish an agent project

     Prepare a publication review for a saved `snapshot_id` and its completed, inspected `build_id` from
    [Build an agent project snapshot](#tag/build-and-publish-agents/POST/workspace/agent-
    projects/{project_id}/build). Send `confirm: false` and `agent_ids: []`. This returns a review
    without publishing. Inspect `publication.agents` for the revisions being prepared and any blocked
    agents.

    When the review is ready and the authorized person confirms it, send `confirm: true`, the same
    `snapshot_id`, the review response `id` as `review_id`, and `agent_ids: []`. Omit `build_id` and
    `agent_keys` from this second request. Confirmation queues publication of the reviewed snapshot.
    Poll [Get an agent project operation](#tag/build-and-publish-agents/GET/workspace/agent-
    projects/{project_id}/operations/{operation_id}) with the same review ID and check each agent's
    outcome.

    Use a separate `Idempotency-Key` for each step and reuse that step's key and input after a lost
    response. Retries return the current operation. A review can be confirmed once.

    **Prepare the review.** Set `PROJECT_ID`, `SNAPSHOT_ID`, and `BUILD_ID`
    from the project, its saved snapshot, and its completed build. Set
    `TRADEBIRD_API_BASE_URL` and `TRADEBIRD_TOKEN` for your deployment.

    ```bash
    curl --fail-with-body "$TRADEBIRD_API_BASE_URL/workspace/agent-projects/$PROJECT_ID/publish" \\
      -H "Authorization: Bearer $TRADEBIRD_TOKEN" \\
      -H "Content-Type: application/json" \\
      -H "Idempotency-Key: $REVIEW_KEY" \\
      -d "{\\"snapshot_id\\":\\"$SNAPSHOT_ID\\",\\"build_id\\":\\"$BUILD_ID\\",\\"age
    nt_ids\\":[],\\"confirm\\":false}"
    ```

    **Confirm the review.** After the authorized person confirms, set
    `REVIEW_ID` to `id` from the first response. Choose a unique `CONFIRM_KEY`
    distinct from the `REVIEW_KEY` chosen for the first request.

    ```bash
    curl --fail-with-body "$TRADEBIRD_API_BASE_URL/workspace/agent-projects/$PROJECT_ID/publish" \\
      -H "Authorization: Bearer $TRADEBIRD_TOKEN" \\
      -H "Content-Type: application/json" \\
      -H "Idempotency-Key: $CONFIRM_KEY" \\
      -d "{\\"snapshot_id\\":\\"$SNAPSHOT_ID\\",\\"review_id\\":\\"$REVIEW_ID\\",\\"a
    gent_ids\\":[],\\"confirm\\":true}"
    ```

    Args:
        project_id (UUID):
        idempotency_key (str):
        body (StartAgentProjectOperation):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AgentProjectOperation | Error]
     """

    kwargs = _get_kwargs(
        project_id=project_id,
        body=body,
        idempotency_key=idempotency_key,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    project_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: StartAgentProjectOperation,
    idempotency_key: str,
) -> AgentProjectOperation | Error | None:
    """ Review and publish an agent project

     Prepare a publication review for a saved `snapshot_id` and its completed, inspected `build_id` from
    [Build an agent project snapshot](#tag/build-and-publish-agents/POST/workspace/agent-
    projects/{project_id}/build). Send `confirm: false` and `agent_ids: []`. This returns a review
    without publishing. Inspect `publication.agents` for the revisions being prepared and any blocked
    agents.

    When the review is ready and the authorized person confirms it, send `confirm: true`, the same
    `snapshot_id`, the review response `id` as `review_id`, and `agent_ids: []`. Omit `build_id` and
    `agent_keys` from this second request. Confirmation queues publication of the reviewed snapshot.
    Poll [Get an agent project operation](#tag/build-and-publish-agents/GET/workspace/agent-
    projects/{project_id}/operations/{operation_id}) with the same review ID and check each agent's
    outcome.

    Use a separate `Idempotency-Key` for each step and reuse that step's key and input after a lost
    response. Retries return the current operation. A review can be confirmed once.

    **Prepare the review.** Set `PROJECT_ID`, `SNAPSHOT_ID`, and `BUILD_ID`
    from the project, its saved snapshot, and its completed build. Set
    `TRADEBIRD_API_BASE_URL` and `TRADEBIRD_TOKEN` for your deployment.

    ```bash
    curl --fail-with-body "$TRADEBIRD_API_BASE_URL/workspace/agent-projects/$PROJECT_ID/publish" \\
      -H "Authorization: Bearer $TRADEBIRD_TOKEN" \\
      -H "Content-Type: application/json" \\
      -H "Idempotency-Key: $REVIEW_KEY" \\
      -d "{\\"snapshot_id\\":\\"$SNAPSHOT_ID\\",\\"build_id\\":\\"$BUILD_ID\\",\\"age
    nt_ids\\":[],\\"confirm\\":false}"
    ```

    **Confirm the review.** After the authorized person confirms, set
    `REVIEW_ID` to `id` from the first response. Choose a unique `CONFIRM_KEY`
    distinct from the `REVIEW_KEY` chosen for the first request.

    ```bash
    curl --fail-with-body "$TRADEBIRD_API_BASE_URL/workspace/agent-projects/$PROJECT_ID/publish" \\
      -H "Authorization: Bearer $TRADEBIRD_TOKEN" \\
      -H "Content-Type: application/json" \\
      -H "Idempotency-Key: $CONFIRM_KEY" \\
      -d "{\\"snapshot_id\\":\\"$SNAPSHOT_ID\\",\\"review_id\\":\\"$REVIEW_ID\\",\\"a
    gent_ids\\":[],\\"confirm\\":true}"
    ```

    Args:
        project_id (UUID):
        idempotency_key (str):
        body (StartAgentProjectOperation):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AgentProjectOperation | Error
     """

    return (
        await asyncio_detailed(
            project_id=project_id,
            client=client,
            body=body,
            idempotency_key=idempotency_key,
        )
    ).parsed
