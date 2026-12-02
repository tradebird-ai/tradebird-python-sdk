from __future__ import annotations

from uuid import UUID

from .._transport import acall, call
from ..generated.webhooks.api.default import (
    attach_webhook_resource,
    create_webhook,
    detach_webhook_resource,
    get_webhook,
    get_webhook_catalogue,
    list_webhook_attempts,
    list_webhook_deliveries,
    list_webhook_events,
    list_webhook_grants,
    list_webhooks,
    redeliver_webhook,
    rotate_webhook_secret,
    send_webhook_test_event,
    set_webhook_status,
    update_webhook,
)
from ..generated.webhooks.client import Client as TransportClient
from ..generated.webhooks.models.webhook_attempt_list import WebhookAttemptList
from ..generated.webhooks.models.webhook_catalogue import WebhookCatalogue
from ..generated.webhooks.models.webhook_configuration import WebhookConfiguration
from ..generated.webhooks.models.webhook_created import WebhookCreated
from ..generated.webhooks.models.webhook_delivery import WebhookDelivery
from ..generated.webhooks.models.webhook_delivery_list import WebhookDeliveryList
from ..generated.webhooks.models.webhook_event_page import WebhookEventPage
from ..generated.webhooks.models.webhook_grant import WebhookGrant
from ..generated.webhooks.models.webhook_grant_input import WebhookGrantInput
from ..generated.webhooks.models.webhook_grant_list import WebhookGrantList
from ..generated.webhooks.models.webhook_replay import WebhookReplay
from ..generated.webhooks.models.webhook_result import WebhookResult
from ..generated.webhooks.models.webhook_rotation import WebhookRotation
from ..generated.webhooks.models.webhook_secret_handoff import WebhookSecretHandoff
from ..generated.webhooks.models.webhook_status_change import WebhookStatusChange
from ..generated.webhooks.models.webhook_subscription import WebhookSubscription
from ..generated.webhooks.models.webhook_subscription_list import WebhookSubscriptionList
from ..generated.webhooks.types import UNSET, Unset


class Webhooks:
    def __init__(self, client: TransportClient) -> None:
        self._client = client

    def catalogue(self) -> WebhookCatalogue:
        return call(
            lambda: get_webhook_catalogue.sync_detailed(client=self._client),
            WebhookCatalogue,
            retry=True,
        )

    def list(self) -> WebhookSubscriptionList:
        return call(
            lambda: list_webhooks.sync_detailed(client=self._client),
            WebhookSubscriptionList,
            retry=True,
        )

    def create(self, configuration: WebhookConfiguration, *, request_key: str) -> WebhookCreated:
        return call(
            lambda: create_webhook.sync_detailed(
                client=self._client, body=configuration, idempotency_key=request_key
            ),
            WebhookCreated,
            retry=True,
        )

    def get(self, id: UUID) -> WebhookSubscription:
        return call(
            lambda: get_webhook.sync_detailed(client=self._client, id=id),
            WebhookSubscription,
            retry=True,
        )

    def update(self, id: UUID, configuration: WebhookConfiguration) -> WebhookSubscription:
        return call(
            lambda: update_webhook.sync_detailed(client=self._client, id=id, body=configuration),
            WebhookSubscription,
            retry=False,
        )

    def set_status(self, id: UUID, configuration: WebhookStatusChange) -> WebhookSubscription:
        return call(
            lambda: set_webhook_status.sync_detailed(
                client=self._client, id=id, body=configuration
            ),
            WebhookSubscription,
            retry=False,
        )

    def grants(self, id: UUID, *, before: UUID | Unset = UNSET) -> WebhookGrantList:
        return call(
            lambda: list_webhook_grants.sync_detailed(client=self._client, id=id, before=before),
            WebhookGrantList,
            retry=True,
        )

    def attach(self, id: UUID, configuration: WebhookGrantInput) -> WebhookGrant:
        return call(
            lambda: attach_webhook_resource.sync_detailed(
                client=self._client, id=id, body=configuration
            ),
            WebhookGrant,
            retry=False,
        )

    def detach(self, id: UUID, grant_id: UUID) -> WebhookResult:
        return call(
            lambda: detach_webhook_resource.sync_detailed(
                client=self._client, id=id, grant_id=grant_id
            ),
            WebhookResult,
            retry=False,
        )

    def rotate(
        self, id: UUID, configuration: WebhookRotation, *, request_key: str
    ) -> WebhookSecretHandoff:
        return call(
            lambda: rotate_webhook_secret.sync_detailed(
                client=self._client, id=id, body=configuration, idempotency_key=request_key
            ),
            WebhookSecretHandoff,
            retry=True,
        )

    def send_test_event(self, id: UUID, configuration: WebhookReplay) -> WebhookDelivery:
        return call(
            lambda: send_webhook_test_event.sync_detailed(client=self._client, id=id, body=configuration),
            WebhookDelivery,
            retry=False,
        )

    def events(self, id: UUID, *, cursor: str | Unset = UNSET) -> WebhookEventPage:
        return call(
            lambda: list_webhook_events.sync_detailed(client=self._client, id=id, cursor=cursor),
            WebhookEventPage,
            retry=True,
        )

    def deliveries(self, id: UUID, *, before: UUID | Unset = UNSET) -> WebhookDeliveryList:
        return call(
            lambda: list_webhook_deliveries.sync_detailed(
                client=self._client, id=id, before=before
            ),
            WebhookDeliveryList,
            retry=True,
        )

    def attempts(self, id: UUID, delivery_id: UUID) -> WebhookAttemptList:
        return call(
            lambda: list_webhook_attempts.sync_detailed(
                client=self._client, id=id, delivery_id=delivery_id
            ),
            WebhookAttemptList,
            retry=True,
        )

    def redeliver(self, id: UUID, delivery_id: UUID, configuration: WebhookReplay) -> WebhookDelivery:
        return call(
            lambda: redeliver_webhook.sync_detailed(
                client=self._client, id=id, delivery_id=delivery_id, body=configuration
            ),
            WebhookDelivery,
            retry=False,
        )


class AsyncWebhooks:
    def __init__(self, client: TransportClient) -> None:
        self._client = client

    async def catalogue(self) -> WebhookCatalogue:
        return await acall(
            lambda: get_webhook_catalogue.asyncio_detailed(client=self._client),
            WebhookCatalogue,
            retry=True,
        )

    async def list(self) -> WebhookSubscriptionList:
        return await acall(
            lambda: list_webhooks.asyncio_detailed(client=self._client),
            WebhookSubscriptionList,
            retry=True,
        )

    async def create(
        self, configuration: WebhookConfiguration, *, request_key: str
    ) -> WebhookCreated:
        return await acall(
            lambda: create_webhook.asyncio_detailed(
                client=self._client, body=configuration, idempotency_key=request_key
            ),
            WebhookCreated,
            retry=True,
        )

    async def get(self, id: UUID) -> WebhookSubscription:
        return await acall(
            lambda: get_webhook.asyncio_detailed(client=self._client, id=id),
            WebhookSubscription,
            retry=True,
        )

    async def update(self, id: UUID, configuration: WebhookConfiguration) -> WebhookSubscription:
        return await acall(
            lambda: update_webhook.asyncio_detailed(client=self._client, id=id, body=configuration),
            WebhookSubscription,
            retry=False,
        )

    async def set_status(self, id: UUID, configuration: WebhookStatusChange) -> WebhookSubscription:
        return await acall(
            lambda: set_webhook_status.asyncio_detailed(
                client=self._client, id=id, body=configuration
            ),
            WebhookSubscription,
            retry=False,
        )

    async def grants(self, id: UUID, *, before: UUID | Unset = UNSET) -> WebhookGrantList:
        return await acall(
            lambda: list_webhook_grants.asyncio_detailed(client=self._client, id=id, before=before),
            WebhookGrantList,
            retry=True,
        )

    async def attach(self, id: UUID, configuration: WebhookGrantInput) -> WebhookGrant:
        return await acall(
            lambda: attach_webhook_resource.asyncio_detailed(
                client=self._client, id=id, body=configuration
            ),
            WebhookGrant,
            retry=False,
        )

    async def detach(self, id: UUID, grant_id: UUID) -> WebhookResult:
        return await acall(
            lambda: detach_webhook_resource.asyncio_detailed(
                client=self._client, id=id, grant_id=grant_id
            ),
            WebhookResult,
            retry=False,
        )

    async def rotate(
        self, id: UUID, configuration: WebhookRotation, *, request_key: str
    ) -> WebhookSecretHandoff:
        return await acall(
            lambda: rotate_webhook_secret.asyncio_detailed(
                client=self._client, id=id, body=configuration, idempotency_key=request_key
            ),
            WebhookSecretHandoff,
            retry=True,
        )

    async def send_test_event(self, id: UUID, configuration: WebhookReplay) -> WebhookDelivery:
        return await acall(
            lambda: send_webhook_test_event.asyncio_detailed(client=self._client, id=id, body=configuration),
            WebhookDelivery,
            retry=False,
        )

    async def events(self, id: UUID, *, cursor: str | Unset = UNSET) -> WebhookEventPage:
        return await acall(
            lambda: list_webhook_events.asyncio_detailed(client=self._client, id=id, cursor=cursor),
            WebhookEventPage,
            retry=True,
        )

    async def deliveries(self, id: UUID, *, before: UUID | Unset = UNSET) -> WebhookDeliveryList:
        return await acall(
            lambda: list_webhook_deliveries.asyncio_detailed(
                client=self._client, id=id, before=before
            ),
            WebhookDeliveryList,
            retry=True,
        )

    async def attempts(self, id: UUID, delivery_id: UUID) -> WebhookAttemptList:
        return await acall(
            lambda: list_webhook_attempts.asyncio_detailed(
                client=self._client, id=id, delivery_id=delivery_id
            ),
            WebhookAttemptList,
            retry=True,
        )

    async def redeliver(
        self, id: UUID, delivery_id: UUID, configuration: WebhookReplay
    ) -> WebhookDelivery:
        return await acall(
            lambda: redeliver_webhook.asyncio_detailed(
                client=self._client, id=id, delivery_id=delivery_id, body=configuration
            ),
            WebhookDelivery,
            retry=False,
        )
