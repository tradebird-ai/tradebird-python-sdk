from __future__ import annotations

from .._transport import acall, call
from ..generated.models.api.default import (
    get_company_model_policy,
    get_company_model_usage,
    list_managed_models,
    set_company_model_policy,
)
from ..generated.models.client import Client as TransportClient
from ..generated.models.models.list_managed_models_response_200 import ListManagedModelsResponse200
from ..generated.models.models.model_policy import ModelPolicy
from ..generated.models.models.model_usage import ModelUsage


class Models:
    def __init__(self, client: TransportClient) -> None:
        self._client = client

    def list(self) -> ListManagedModelsResponse200:
        return call(
            lambda: list_managed_models.sync_detailed(client=self._client),
            ListManagedModelsResponse200,
            retry=True,
        )

    def policy(self) -> ModelPolicy:
        return call(
            lambda: get_company_model_policy.sync_detailed(client=self._client),
            ModelPolicy,
            retry=True,
        )

    def usage(self) -> ModelUsage:
        return call(
            lambda: get_company_model_usage.sync_detailed(client=self._client),
            ModelUsage,
            retry=True,
        )

    def configure(self, policy: ModelPolicy) -> ModelPolicy:
        return call(
            lambda: set_company_model_policy.sync_detailed(client=self._client, body=policy),
            ModelPolicy,
            retry=True,
        )


class AsyncModels:
    def __init__(self, client: TransportClient) -> None:
        self._client = client

    async def list(self) -> ListManagedModelsResponse200:
        return await acall(
            lambda: list_managed_models.asyncio_detailed(client=self._client),
            ListManagedModelsResponse200,
            retry=True,
        )

    async def policy(self) -> ModelPolicy:
        return await acall(
            lambda: get_company_model_policy.asyncio_detailed(client=self._client),
            ModelPolicy,
            retry=True,
        )

    async def usage(self) -> ModelUsage:
        return await acall(
            lambda: get_company_model_usage.asyncio_detailed(client=self._client),
            ModelUsage,
            retry=True,
        )

    async def configure(self, policy: ModelPolicy) -> ModelPolicy:
        return await acall(
            lambda: set_company_model_policy.asyncio_detailed(client=self._client, body=policy),
            ModelPolicy,
            retry=True,
        )
