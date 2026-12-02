from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ...client import AuthenticatedClient, Client
from ...models.authoring_version import AuthoringVersion
from ...models.error import Error
from ...types import UNSET, File, Response


def _get_kwargs(
    project_id: UUID,
    *,
    body: File,
    editor_session_id: UUID,
    editor_generation: int,
    branch: str,
    idempotency_key: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["Idempotency-Key"] = idempotency_key

    params: dict[str, Any] = {}

    json_editor_session_id = str(editor_session_id)
    params["editor_session_id"] = json_editor_session_id

    params["editor_generation"] = editor_generation

    params["branch"] = branch

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/workspace/agent-projects/{project_id}/repository".format(
            project_id=quote(str(project_id), safe=""),
        ),
        "params": params,
    }

    _kwargs["content"] = body.payload.read()
    headers["Content-Type"] = "application/octet-stream"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> AuthoringVersion | Error:
    if response.status_code == 200:
        response_200 = AuthoringVersion.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[AuthoringVersion | Error]:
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
    body: File,
    editor_session_id: UUID,
    editor_generation: int,
    branch: str,
    idempotency_key: str,
) -> Response[AuthoringVersion | Error]:
    """Import an agent project repository

    Args:
        project_id (UUID):
        editor_session_id (UUID):
        editor_generation (int):
        branch (str):
        idempotency_key (str):
        body (File):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AuthoringVersion | Error]
    """

    kwargs = _get_kwargs(
        project_id=project_id,
        body=body,
        editor_session_id=editor_session_id,
        editor_generation=editor_generation,
        branch=branch,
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
    body: File,
    editor_session_id: UUID,
    editor_generation: int,
    branch: str,
    idempotency_key: str,
) -> AuthoringVersion | Error | None:
    """Import an agent project repository

    Args:
        project_id (UUID):
        editor_session_id (UUID):
        editor_generation (int):
        branch (str):
        idempotency_key (str):
        body (File):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AuthoringVersion | Error
    """

    return sync_detailed(
        project_id=project_id,
        client=client,
        body=body,
        editor_session_id=editor_session_id,
        editor_generation=editor_generation,
        branch=branch,
        idempotency_key=idempotency_key,
    ).parsed


async def asyncio_detailed(
    project_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: File,
    editor_session_id: UUID,
    editor_generation: int,
    branch: str,
    idempotency_key: str,
) -> Response[AuthoringVersion | Error]:
    """Import an agent project repository

    Args:
        project_id (UUID):
        editor_session_id (UUID):
        editor_generation (int):
        branch (str):
        idempotency_key (str):
        body (File):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AuthoringVersion | Error]
    """

    kwargs = _get_kwargs(
        project_id=project_id,
        body=body,
        editor_session_id=editor_session_id,
        editor_generation=editor_generation,
        branch=branch,
        idempotency_key=idempotency_key,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    project_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: File,
    editor_session_id: UUID,
    editor_generation: int,
    branch: str,
    idempotency_key: str,
) -> AuthoringVersion | Error | None:
    """Import an agent project repository

    Args:
        project_id (UUID):
        editor_session_id (UUID):
        editor_generation (int):
        branch (str):
        idempotency_key (str):
        body (File):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AuthoringVersion | Error
    """

    return (
        await asyncio_detailed(
            project_id=project_id,
            client=client,
            body=body,
            editor_session_id=editor_session_id,
            editor_generation=editor_generation,
            branch=branch,
            idempotency_key=idempotency_key,
        )
    ).parsed
