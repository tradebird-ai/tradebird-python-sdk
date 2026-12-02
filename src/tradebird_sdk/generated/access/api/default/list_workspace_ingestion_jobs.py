import datetime
from http import HTTPStatus
from typing import Any
from uuid import UUID

import httpx

from ...client import AuthenticatedClient, Client
from ...models.document_ingestion_status import DocumentIngestionStatus
from ...models.error import Error
from ...models.workspace_ingestion_job_page import WorkspaceIngestionJobPage
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    limit: int | Unset = 50,
    before: UUID | Unset = UNSET,
    batch_id: UUID | Unset = UNSET,
    status: DocumentIngestionStatus | Unset = UNSET,
    created_after: datetime.datetime | Unset = UNSET,
    created_before: datetime.datetime | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["limit"] = limit

    json_before: str | Unset = UNSET
    if not isinstance(before, Unset):
        json_before = str(before)
    params["before"] = json_before

    json_batch_id: str | Unset = UNSET
    if not isinstance(batch_id, Unset):
        json_batch_id = str(batch_id)
    params["batch_id"] = json_batch_id

    json_status: str | Unset = UNSET
    if not isinstance(status, Unset):
        json_status = status.value

    params["status"] = json_status

    json_created_after: str | Unset = UNSET
    if not isinstance(created_after, Unset):
        json_created_after = created_after.isoformat()
    params["created_after"] = json_created_after

    json_created_before: str | Unset = UNSET
    if not isinstance(created_before, Unset):
        json_created_before = created_before.isoformat()
    params["created_before"] = json_created_before

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/workspace/ingestion/jobs",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | WorkspaceIngestionJobPage:
    if response.status_code == 200:
        response_200 = WorkspaceIngestionJobPage.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | WorkspaceIngestionJobPage]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 50,
    before: UUID | Unset = UNSET,
    batch_id: UUID | Unset = UNSET,
    status: DocumentIngestionStatus | Unset = UNSET,
    created_after: datetime.datetime | Unset = UNSET,
    created_before: datetime.datetime | Unset = UNSET,
) -> Response[Error | WorkspaceIngestionJobPage]:
    """List document processing jobs

     List document processing jobs you can currently read. Requires knowledge:read. Company keys require
    an explicit current document grant. Access is filtered before pagination; private documents remain
    private. Date bounds are inclusive after and exclusive before.

    Args:
        limit (int | Unset):  Default: 50.
        before (UUID | Unset):
        batch_id (UUID | Unset):
        status (DocumentIngestionStatus | Unset):
        created_after (datetime.datetime | Unset):
        created_before (datetime.datetime | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | WorkspaceIngestionJobPage]
    """

    kwargs = _get_kwargs(
        limit=limit,
        before=before,
        batch_id=batch_id,
        status=status,
        created_after=created_after,
        created_before=created_before,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 50,
    before: UUID | Unset = UNSET,
    batch_id: UUID | Unset = UNSET,
    status: DocumentIngestionStatus | Unset = UNSET,
    created_after: datetime.datetime | Unset = UNSET,
    created_before: datetime.datetime | Unset = UNSET,
) -> Error | WorkspaceIngestionJobPage | None:
    """List document processing jobs

     List document processing jobs you can currently read. Requires knowledge:read. Company keys require
    an explicit current document grant. Access is filtered before pagination; private documents remain
    private. Date bounds are inclusive after and exclusive before.

    Args:
        limit (int | Unset):  Default: 50.
        before (UUID | Unset):
        batch_id (UUID | Unset):
        status (DocumentIngestionStatus | Unset):
        created_after (datetime.datetime | Unset):
        created_before (datetime.datetime | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | WorkspaceIngestionJobPage
    """

    return sync_detailed(
        client=client,
        limit=limit,
        before=before,
        batch_id=batch_id,
        status=status,
        created_after=created_after,
        created_before=created_before,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 50,
    before: UUID | Unset = UNSET,
    batch_id: UUID | Unset = UNSET,
    status: DocumentIngestionStatus | Unset = UNSET,
    created_after: datetime.datetime | Unset = UNSET,
    created_before: datetime.datetime | Unset = UNSET,
) -> Response[Error | WorkspaceIngestionJobPage]:
    """List document processing jobs

     List document processing jobs you can currently read. Requires knowledge:read. Company keys require
    an explicit current document grant. Access is filtered before pagination; private documents remain
    private. Date bounds are inclusive after and exclusive before.

    Args:
        limit (int | Unset):  Default: 50.
        before (UUID | Unset):
        batch_id (UUID | Unset):
        status (DocumentIngestionStatus | Unset):
        created_after (datetime.datetime | Unset):
        created_before (datetime.datetime | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | WorkspaceIngestionJobPage]
    """

    kwargs = _get_kwargs(
        limit=limit,
        before=before,
        batch_id=batch_id,
        status=status,
        created_after=created_after,
        created_before=created_before,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 50,
    before: UUID | Unset = UNSET,
    batch_id: UUID | Unset = UNSET,
    status: DocumentIngestionStatus | Unset = UNSET,
    created_after: datetime.datetime | Unset = UNSET,
    created_before: datetime.datetime | Unset = UNSET,
) -> Error | WorkspaceIngestionJobPage | None:
    """List document processing jobs

     List document processing jobs you can currently read. Requires knowledge:read. Company keys require
    an explicit current document grant. Access is filtered before pagination; private documents remain
    private. Date bounds are inclusive after and exclusive before.

    Args:
        limit (int | Unset):  Default: 50.
        before (UUID | Unset):
        batch_id (UUID | Unset):
        status (DocumentIngestionStatus | Unset):
        created_after (datetime.datetime | Unset):
        created_before (datetime.datetime | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | WorkspaceIngestionJobPage
    """

    return (
        await asyncio_detailed(
            client=client,
            limit=limit,
            before=before,
            batch_id=batch_id,
            status=status,
            created_after=created_after,
            created_before=created_before,
        )
    ).parsed
