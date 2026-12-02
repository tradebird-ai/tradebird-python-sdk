from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.create_document_request import CreateDocumentRequest
from ...models.document import Document
from ...models.error import Error
from ...types import Response


def _get_kwargs(
    *,
    body: CreateDocumentRequest,
    idempotency_key: str,
    x_tenant_id: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["Idempotency-Key"] = idempotency_key

    headers["X-Tenant-Id"] = x_tenant_id

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/workspace/documents",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Document | Error:
    if response.status_code == 200:
        response_200 = Document.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Document | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: CreateDocumentRequest,
    idempotency_key: str,
    x_tenant_id: str,
) -> Response[Document | Error]:
    """Create document record

     Create a metadata record for your own previously uploaded file. Company keys require current source
    write access and retain the source grant ceiling; private conversation links are unavailable. This
    reuses admitted bytes and never accepts arbitrary storage URLs.

    Args:
        idempotency_key (str):
        x_tenant_id (str):
        body (CreateDocumentRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Document | Error]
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
    body: CreateDocumentRequest,
    idempotency_key: str,
    x_tenant_id: str,
) -> Document | Error | None:
    """Create document record

     Create a metadata record for your own previously uploaded file. Company keys require current source
    write access and retain the source grant ceiling; private conversation links are unavailable. This
    reuses admitted bytes and never accepts arbitrary storage URLs.

    Args:
        idempotency_key (str):
        x_tenant_id (str):
        body (CreateDocumentRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Document | Error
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
    body: CreateDocumentRequest,
    idempotency_key: str,
    x_tenant_id: str,
) -> Response[Document | Error]:
    """Create document record

     Create a metadata record for your own previously uploaded file. Company keys require current source
    write access and retain the source grant ceiling; private conversation links are unavailable. This
    reuses admitted bytes and never accepts arbitrary storage URLs.

    Args:
        idempotency_key (str):
        x_tenant_id (str):
        body (CreateDocumentRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Document | Error]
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
    body: CreateDocumentRequest,
    idempotency_key: str,
    x_tenant_id: str,
) -> Document | Error | None:
    """Create document record

     Create a metadata record for your own previously uploaded file. Company keys require current source
    write access and retain the source grant ceiling; private conversation links are unavailable. This
    reuses admitted bytes and never accepts arbitrary storage URLs.

    Args:
        idempotency_key (str):
        x_tenant_id (str):
        body (CreateDocumentRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Document | Error
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            idempotency_key=idempotency_key,
            x_tenant_id=x_tenant_id,
        )
    ).parsed
