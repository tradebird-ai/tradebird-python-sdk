from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.company_billing_overview import CompanyBillingOverview
from ...models.error import Error
from ...models.resume_company_subscription import ResumeCompanySubscription
from ...types import Response


def _get_kwargs(
    *,
    body: ResumeCompanySubscription,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/workspace/billing/resumption",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> CompanyBillingOverview | Error | None:
    if response.status_code == 200:
        response_200 = CompanyBillingOverview.from_dict(response.json())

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

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())

        return response_404

    if response.status_code == 409:
        response_409 = Error.from_dict(response.json())

        return response_409

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())

        return response_500

    if response.status_code == 503:
        response_503 = Error.from_dict(response.json())

        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[CompanyBillingOverview | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: ResumeCompanySubscription,
) -> Response[CompanyBillingOverview | Error]:
    """Resume company subscription renewal

     Undo scheduled cancellation before the paid period ends. The renewal date and scheduled credit
    downgrade are preserved. Renewal does not trigger a charge, grant credits, enable top-ups, or resume
    agent runs.

    Args:
        body (ResumeCompanySubscription):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CompanyBillingOverview | Error]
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
    body: ResumeCompanySubscription,
) -> CompanyBillingOverview | Error | None:
    """Resume company subscription renewal

     Undo scheduled cancellation before the paid period ends. The renewal date and scheduled credit
    downgrade are preserved. Renewal does not trigger a charge, grant credits, enable top-ups, or resume
    agent runs.

    Args:
        body (ResumeCompanySubscription):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CompanyBillingOverview | Error
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: ResumeCompanySubscription,
) -> Response[CompanyBillingOverview | Error]:
    """Resume company subscription renewal

     Undo scheduled cancellation before the paid period ends. The renewal date and scheduled credit
    downgrade are preserved. Renewal does not trigger a charge, grant credits, enable top-ups, or resume
    agent runs.

    Args:
        body (ResumeCompanySubscription):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CompanyBillingOverview | Error]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: ResumeCompanySubscription,
) -> CompanyBillingOverview | Error | None:
    """Resume company subscription renewal

     Undo scheduled cancellation before the paid period ends. The renewal date and scheduled credit
    downgrade are preserved. Renewal does not trigger a charge, grant credits, enable top-ups, or resume
    agent runs.

    Args:
        body (ResumeCompanySubscription):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CompanyBillingOverview | Error
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
