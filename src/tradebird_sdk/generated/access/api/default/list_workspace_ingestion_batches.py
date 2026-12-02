from http import HTTPStatus
from typing import Any
from uuid import UUID

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.ingestion_batch_status import IngestionBatchStatus
from ...models.workspace_ingestion_batch_page import WorkspaceIngestionBatchPage
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    limit: int | Unset = 50,
    before: UUID | Unset = UNSET,
    status: IngestionBatchStatus | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["limit"] = limit

    json_before: str | Unset = UNSET
    if not isinstance(before, Unset):
        json_before = str(before)
    params["before"] = json_before

    json_status: str | Unset = UNSET
    if not isinstance(status, Unset):
        json_status = status.value

    params["status"] = json_status

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/workspace/ingestion/batches",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | WorkspaceIngestionBatchPage:
    if response.status_code == 200:
        response_200 = WorkspaceIngestionBatchPage.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | WorkspaceIngestionBatchPage]:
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
    status: IngestionBatchStatus | Unset = UNSET,
) -> Response[Error | WorkspaceIngestionBatchPage]:
    """List document processing batches

     List processing batches only when every document in the batch is currently visible to you. Requires
    knowledge:read. Company keys require current explicit grants for every document; unbound upload
    stages remain private.

    Args:
        limit (int | Unset):  Default: 50.
        before (UUID | Unset):
        status (IngestionBatchStatus | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | WorkspaceIngestionBatchPage]
    """

    kwargs = _get_kwargs(
        limit=limit,
        before=before,
        status=status,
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
    status: IngestionBatchStatus | Unset = UNSET,
) -> Error | WorkspaceIngestionBatchPage | None:
    """List document processing batches

     List processing batches only when every document in the batch is currently visible to you. Requires
    knowledge:read. Company keys require current explicit grants for every document; unbound upload
    stages remain private.

    Args:
        limit (int | Unset):  Default: 50.
        before (UUID | Unset):
        status (IngestionBatchStatus | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | WorkspaceIngestionBatchPage
    """

    return sync_detailed(
        client=client,
        limit=limit,
        before=before,
        status=status,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 50,
    before: UUID | Unset = UNSET,
    status: IngestionBatchStatus | Unset = UNSET,
) -> Response[Error | WorkspaceIngestionBatchPage]:
    """List document processing batches

     List processing batches only when every document in the batch is currently visible to you. Requires
    knowledge:read. Company keys require current explicit grants for every document; unbound upload
    stages remain private.

    Args:
        limit (int | Unset):  Default: 50.
        before (UUID | Unset):
        status (IngestionBatchStatus | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | WorkspaceIngestionBatchPage]
    """

    kwargs = _get_kwargs(
        limit=limit,
        before=before,
        status=status,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 50,
    before: UUID | Unset = UNSET,
    status: IngestionBatchStatus | Unset = UNSET,
) -> Error | WorkspaceIngestionBatchPage | None:
    """List document processing batches

     List processing batches only when every document in the batch is currently visible to you. Requires
    knowledge:read. Company keys require current explicit grants for every document; unbound upload
    stages remain private.

    Args:
        limit (int | Unset):  Default: 50.
        before (UUID | Unset):
        status (IngestionBatchStatus | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | WorkspaceIngestionBatchPage
    """

    return (
        await asyncio_detailed(
            client=client,
            limit=limit,
            before=before,
            status=status,
        )
    ).parsed
