from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ...client import AuthenticatedClient, Client
from ...models.authoring_file import AuthoringFile
from ...models.error import Error
from ...types import UNSET, Response, Unset


def _get_kwargs(
    project_id: UUID,
    *,
    version_id: UUID | Unset = UNSET,
    path: str,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_version_id: str | Unset = UNSET
    if not isinstance(version_id, Unset):
        json_version_id = str(version_id)
    params["version_id"] = json_version_id

    params["path"] = path

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/workspace/agent-projects/{project_id}/file".format(
            project_id=quote(str(project_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> AuthoringFile | Error:
    if response.status_code == 200:
        response_200 = AuthoringFile.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[AuthoringFile | Error]:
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
    version_id: UUID | Unset = UNSET,
    path: str,
) -> Response[AuthoringFile | Error]:
    """Read an agent project file

    Args:
        project_id (UUID):
        version_id (UUID | Unset):
        path (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AuthoringFile | Error]
    """

    kwargs = _get_kwargs(
        project_id=project_id,
        version_id=version_id,
        path=path,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    project_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    version_id: UUID | Unset = UNSET,
    path: str,
) -> AuthoringFile | Error | None:
    """Read an agent project file

    Args:
        project_id (UUID):
        version_id (UUID | Unset):
        path (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AuthoringFile | Error
    """

    return sync_detailed(
        project_id=project_id,
        client=client,
        version_id=version_id,
        path=path,
    ).parsed


async def asyncio_detailed(
    project_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    version_id: UUID | Unset = UNSET,
    path: str,
) -> Response[AuthoringFile | Error]:
    """Read an agent project file

    Args:
        project_id (UUID):
        version_id (UUID | Unset):
        path (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AuthoringFile | Error]
    """

    kwargs = _get_kwargs(
        project_id=project_id,
        version_id=version_id,
        path=path,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    project_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    version_id: UUID | Unset = UNSET,
    path: str,
) -> AuthoringFile | Error | None:
    """Read an agent project file

    Args:
        project_id (UUID):
        version_id (UUID | Unset):
        path (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AuthoringFile | Error
    """

    return (
        await asyncio_detailed(
            project_id=project_id,
            client=client,
            version_id=version_id,
            path=path,
        )
    ).parsed
