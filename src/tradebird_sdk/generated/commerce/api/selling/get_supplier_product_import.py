from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.seller_product_import_preview import SellerProductImportPreview
from ...types import Response


def _get_kwargs(
    import_run_id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/workspace/supplier/product-imports/{import_run_id}".format(
            import_run_id=quote(str(import_run_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | SellerProductImportPreview | None:
    if response.status_code == 200:
        response_200 = SellerProductImportPreview.from_dict(response.json())

        return response_200

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())

        return response_401

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())

        return response_404

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | SellerProductImportPreview]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    import_run_id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | SellerProductImportPreview]:
    """Get a supplier product import preview

     Requires supplier:read for reads, or supplier:write and current company administrator authority for
    changes. Draft catalogue changes do not publish the supplier profile.

    Args:
        import_run_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SellerProductImportPreview]
    """

    kwargs = _get_kwargs(
        import_run_id=import_run_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    import_run_id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> Error | SellerProductImportPreview | None:
    """Get a supplier product import preview

     Requires supplier:read for reads, or supplier:write and current company administrator authority for
    changes. Draft catalogue changes do not publish the supplier profile.

    Args:
        import_run_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SellerProductImportPreview
    """

    return sync_detailed(
        import_run_id=import_run_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    import_run_id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | SellerProductImportPreview]:
    """Get a supplier product import preview

     Requires supplier:read for reads, or supplier:write and current company administrator authority for
    changes. Draft catalogue changes do not publish the supplier profile.

    Args:
        import_run_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SellerProductImportPreview]
    """

    kwargs = _get_kwargs(
        import_run_id=import_run_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    import_run_id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> Error | SellerProductImportPreview | None:
    """Get a supplier product import preview

     Requires supplier:read for reads, or supplier:write and current company administrator authority for
    changes. Draft catalogue changes do not publish the supplier profile.

    Args:
        import_run_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SellerProductImportPreview
    """

    return (
        await asyncio_detailed(
            import_run_id=import_run_id,
            client=client,
        )
    ).parsed
