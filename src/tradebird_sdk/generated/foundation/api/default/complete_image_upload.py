from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ...client import AuthenticatedClient, Client
from ...models.complete_image_upload import CompleteImageUpload
from ...models.error import Error
from ...models.image_upload import ImageUpload
from ...types import Response


def _get_kwargs(
    upload_id: UUID,
    *,
    body: CompleteImageUpload,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/workspace/image-uploads/{upload_id}/complete".format(
            upload_id=quote(str(upload_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | ImageUpload:
    if response.status_code == 200:
        response_200 = ImageUpload.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | ImageUpload]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    upload_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: CompleteImageUpload,
) -> Response[Error | ImageUpload]:
    """Complete an agent image upload

     Submit the uploaded image for processing. Use [Get an agent image upload](#tag/build-and-publish-
    agents/GET/workspace/image-uploads/{upload_id}) to check its status.

    Args:
        upload_id (UUID):
        body (CompleteImageUpload):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ImageUpload]
    """

    kwargs = _get_kwargs(
        upload_id=upload_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    upload_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: CompleteImageUpload,
) -> Error | ImageUpload | None:
    """Complete an agent image upload

     Submit the uploaded image for processing. Use [Get an agent image upload](#tag/build-and-publish-
    agents/GET/workspace/image-uploads/{upload_id}) to check its status.

    Args:
        upload_id (UUID):
        body (CompleteImageUpload):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ImageUpload
    """

    return sync_detailed(
        upload_id=upload_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    upload_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: CompleteImageUpload,
) -> Response[Error | ImageUpload]:
    """Complete an agent image upload

     Submit the uploaded image for processing. Use [Get an agent image upload](#tag/build-and-publish-
    agents/GET/workspace/image-uploads/{upload_id}) to check its status.

    Args:
        upload_id (UUID):
        body (CompleteImageUpload):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ImageUpload]
    """

    kwargs = _get_kwargs(
        upload_id=upload_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    upload_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: CompleteImageUpload,
) -> Error | ImageUpload | None:
    """Complete an agent image upload

     Submit the uploaded image for processing. Use [Get an agent image upload](#tag/build-and-publish-
    agents/GET/workspace/image-uploads/{upload_id}) to check its status.

    Args:
        upload_id (UUID):
        body (CompleteImageUpload):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ImageUpload
    """

    return (
        await asyncio_detailed(
            upload_id=upload_id,
            client=client,
            body=body,
        )
    ).parsed
