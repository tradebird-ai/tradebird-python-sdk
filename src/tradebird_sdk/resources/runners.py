from __future__ import annotations

from .._transport import acall, call
from ..generated.foundation.api.default import enroll_runner
from ..generated.foundation.client import Client as TransportClient
from ..generated.foundation.models.runner_credential import RunnerCredential
from ..generated.foundation.models.runner_enrollment import RunnerEnrollment


class Runners:
    def __init__(self, client: TransportClient) -> None:
        self._client = client

    def enroll(self, configuration: RunnerEnrollment) -> RunnerCredential:
        return call(
            lambda: enroll_runner.sync_detailed(
                client=self._client, body=configuration, x_tenant_id=""
            ),
            RunnerCredential,
            retry=False,
        )


class AsyncRunners:
    def __init__(self, client: TransportClient) -> None:
        self._client = client

    async def enroll(self, configuration: RunnerEnrollment) -> RunnerCredential:
        return await acall(
            lambda: enroll_runner.asyncio_detailed(
                client=self._client, body=configuration, x_tenant_id=""
            ),
            RunnerCredential,
            retry=False,
        )
