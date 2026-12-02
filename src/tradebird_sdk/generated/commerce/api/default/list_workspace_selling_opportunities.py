from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.workspace_selling_opportunity_page import WorkspaceSellingOpportunityPage
from ...models.workspace_selling_opportunity_query import WorkspaceSellingOpportunityQuery
from ...types import Response


def _get_kwargs(
    *,
    body: WorkspaceSellingOpportunityQuery,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/workspace/insights/selling/opportunities/query",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | WorkspaceSellingOpportunityPage | None:
    if response.status_code == 200:
        response_200 = WorkspaceSellingOpportunityPage.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())

        return response_403

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | WorkspaceSellingOpportunityPage]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: WorkspaceSellingOpportunityQuery,
) -> Response[Error | WorkspaceSellingOpportunityPage]:
    """List selling opportunities

     Read the existing application projection under the actual person's current membership and resource
    visibility. Requires conversations:read. Supports delegated OAuth and personal keys; company
    credentials cannot impersonate a person. Does not send, publish or approve anything.

    Args:
        body (WorkspaceSellingOpportunityQuery):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | WorkspaceSellingOpportunityPage]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: WorkspaceSellingOpportunityQuery,
) -> Error | WorkspaceSellingOpportunityPage | None:
    """List selling opportunities

     Read the existing application projection under the actual person's current membership and resource
    visibility. Requires conversations:read. Supports delegated OAuth and personal keys; company
    credentials cannot impersonate a person. Does not send, publish or approve anything.

    Args:
        body (WorkspaceSellingOpportunityQuery):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | WorkspaceSellingOpportunityPage
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: WorkspaceSellingOpportunityQuery,
) -> Response[Error | WorkspaceSellingOpportunityPage]:
    """List selling opportunities

     Read the existing application projection under the actual person's current membership and resource
    visibility. Requires conversations:read. Supports delegated OAuth and personal keys; company
    credentials cannot impersonate a person. Does not send, publish or approve anything.

    Args:
        body (WorkspaceSellingOpportunityQuery):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | WorkspaceSellingOpportunityPage]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: WorkspaceSellingOpportunityQuery,
) -> Error | WorkspaceSellingOpportunityPage | None:
    """List selling opportunities

     Read the existing application projection under the actual person's current membership and resource
    visibility. Requires conversations:read. Supports delegated OAuth and personal keys; company
    credentials cannot impersonate a person. Does not send, publish or approve anything.

    Args:
        body (WorkspaceSellingOpportunityQuery):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | WorkspaceSellingOpportunityPage
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
