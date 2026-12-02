from __future__ import annotations

from uuid import UUID

from .._transport import acall, call
from ..generated.foundation.api.default import (
    get_personal_preferences,
    get_work_scratchpad,
    save_personal_preferences,
    update_work_scratchpad,
)
from ..generated.foundation.client import Client as TransportClient
from ..generated.foundation.models.personal_preferences import PersonalPreferences
from ..generated.foundation.models.work_scratchpad import WorkScratchpad
from ..generated.foundation.models.work_scratchpad_update import WorkScratchpadUpdate


class Personal:
    def __init__(self, client: TransportClient) -> None:
        self._client = client

    def get(self) -> PersonalPreferences:
        return call(
            lambda: get_personal_preferences.sync_detailed(client=self._client, x_tenant_id=""),
            PersonalPreferences,
            retry=True,
        )

    def save(self, configuration: PersonalPreferences, *, request_key: str) -> PersonalPreferences:
        return call(
            lambda: save_personal_preferences.sync_detailed(
                client=self._client, x_tenant_id="", body=configuration, idempotency_key=request_key
            ),
            PersonalPreferences,
            retry=True,
        )

    def scratchpad(self, id: UUID) -> WorkScratchpad:
        return call(
            lambda: get_work_scratchpad.sync_detailed(client=self._client, x_tenant_id="", id=id),
            WorkScratchpad,
            retry=True,
        )

    def update_scratchpad(
        self, id: UUID, configuration: WorkScratchpadUpdate, *, request_key: str
    ) -> WorkScratchpad:
        return call(
            lambda: update_work_scratchpad.sync_detailed(
                client=self._client,
                x_tenant_id="",
                id=id,
                body=configuration,
                idempotency_key=request_key,
            ),
            WorkScratchpad,
            retry=True,
        )


class AsyncPersonal:
    def __init__(self, client: TransportClient) -> None:
        self._client = client

    async def get(self) -> PersonalPreferences:
        return await acall(
            lambda: get_personal_preferences.asyncio_detailed(client=self._client, x_tenant_id=""),
            PersonalPreferences,
            retry=True,
        )

    async def save(
        self, configuration: PersonalPreferences, *, request_key: str
    ) -> PersonalPreferences:
        return await acall(
            lambda: save_personal_preferences.asyncio_detailed(
                client=self._client, x_tenant_id="", body=configuration, idempotency_key=request_key
            ),
            PersonalPreferences,
            retry=True,
        )

    async def scratchpad(self, id: UUID) -> WorkScratchpad:
        return await acall(
            lambda: get_work_scratchpad.asyncio_detailed(
                client=self._client, x_tenant_id="", id=id
            ),
            WorkScratchpad,
            retry=True,
        )

    async def update_scratchpad(
        self, id: UUID, configuration: WorkScratchpadUpdate, *, request_key: str
    ) -> WorkScratchpad:
        return await acall(
            lambda: update_work_scratchpad.asyncio_detailed(
                client=self._client,
                x_tenant_id="",
                id=id,
                body=configuration,
                idempotency_key=request_key,
            ),
            WorkScratchpad,
            retry=True,
        )
