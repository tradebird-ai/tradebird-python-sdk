from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.work_buyer_assessment import WorkBuyerAssessment
from ...models.work_buyer_assessment_receipt import WorkBuyerAssessmentReceipt
from ...types import Response


def _get_kwargs(
    attempt_id: UUID,
    *,
    body: WorkBuyerAssessment,
    idempotency_key: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["Idempotency-Key"] = idempotency_key

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/runner/work/{attempt_id}/qualification".format(
            attempt_id=quote(str(attempt_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | WorkBuyerAssessmentReceipt:
    if response.status_code == 200:
        response_200 = WorkBuyerAssessmentReceipt.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | WorkBuyerAssessmentReceipt]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    attempt_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: WorkBuyerAssessment,
    idempotency_key: str,
) -> Response[Error | WorkBuyerAssessmentReceipt]:
    """Record an assessment under the pinned company rule for this work's server-resolved buyer context.
    Does not grant human approval, share identity or publish.

    Args:
        attempt_id (UUID):
        idempotency_key (str):
        body (WorkBuyerAssessment): Concise factual assessment evidence, not private chain-of-
            thought. Buyer identity/context and assessing work are supplied by Tradebird, never
            arguments.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | WorkBuyerAssessmentReceipt]
    """

    kwargs = _get_kwargs(
        attempt_id=attempt_id,
        body=body,
        idempotency_key=idempotency_key,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    attempt_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: WorkBuyerAssessment,
    idempotency_key: str,
) -> Error | WorkBuyerAssessmentReceipt | None:
    """Record an assessment under the pinned company rule for this work's server-resolved buyer context.
    Does not grant human approval, share identity or publish.

    Args:
        attempt_id (UUID):
        idempotency_key (str):
        body (WorkBuyerAssessment): Concise factual assessment evidence, not private chain-of-
            thought. Buyer identity/context and assessing work are supplied by Tradebird, never
            arguments.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | WorkBuyerAssessmentReceipt
    """

    return sync_detailed(
        attempt_id=attempt_id,
        client=client,
        body=body,
        idempotency_key=idempotency_key,
    ).parsed


async def asyncio_detailed(
    attempt_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: WorkBuyerAssessment,
    idempotency_key: str,
) -> Response[Error | WorkBuyerAssessmentReceipt]:
    """Record an assessment under the pinned company rule for this work's server-resolved buyer context.
    Does not grant human approval, share identity or publish.

    Args:
        attempt_id (UUID):
        idempotency_key (str):
        body (WorkBuyerAssessment): Concise factual assessment evidence, not private chain-of-
            thought. Buyer identity/context and assessing work are supplied by Tradebird, never
            arguments.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | WorkBuyerAssessmentReceipt]
    """

    kwargs = _get_kwargs(
        attempt_id=attempt_id,
        body=body,
        idempotency_key=idempotency_key,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    attempt_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: WorkBuyerAssessment,
    idempotency_key: str,
) -> Error | WorkBuyerAssessmentReceipt | None:
    """Record an assessment under the pinned company rule for this work's server-resolved buyer context.
    Does not grant human approval, share identity or publish.

    Args:
        attempt_id (UUID):
        idempotency_key (str):
        body (WorkBuyerAssessment): Concise factual assessment evidence, not private chain-of-
            thought. Buyer identity/context and assessing work are supplied by Tradebird, never
            arguments.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | WorkBuyerAssessmentReceipt
    """

    return (
        await asyncio_detailed(
            attempt_id=attempt_id,
            client=client,
            body=body,
            idempotency_key=idempotency_key,
        )
    ).parsed
