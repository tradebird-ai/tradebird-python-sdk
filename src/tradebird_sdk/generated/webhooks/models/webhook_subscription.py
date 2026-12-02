from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.webhook_selectable_event import WebhookSelectableEvent
from ..models.webhook_subscription_status import WebhookSubscriptionStatus

T = TypeVar("T", bound="WebhookSubscription")


@_attrs_define
class WebhookSubscription:
    """
    Attributes:
        id (UUID):
        name (str):
        url (str):
        events (list[WebhookSelectableEvent]):
        status (WebhookSubscriptionStatus):
        generation (int):
        signing_ready (bool):
        created_at (datetime.datetime):
    """

    id: UUID
    name: str
    url: str
    events: list[WebhookSelectableEvent]
    status: WebhookSubscriptionStatus
    generation: int
    signing_ready: bool
    created_at: datetime.datetime

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        name = self.name

        url = self.url

        events = []
        for events_item_data in self.events:
            events_item = events_item_data.value
            events.append(events_item)

        status = self.status.value

        generation = self.generation

        signing_ready = self.signing_ready

        created_at = self.created_at.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "name": name,
                "url": url,
                "events": events,
                "status": status,
                "generation": generation,
                "signing_ready": signing_ready,
                "created_at": created_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        name = d.pop("name")

        url = d.pop("url")

        events = []
        _events = d.pop("events")
        for events_item_data in _events:
            events_item = WebhookSelectableEvent(events_item_data)

            events.append(events_item)

        status = WebhookSubscriptionStatus(d.pop("status"))

        generation = d.pop("generation")

        signing_ready = d.pop("signing_ready")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        webhook_subscription = cls(
            id=id,
            name=name,
            url=url,
            events=events,
            status=status,
            generation=generation,
            signing_ready=signing_ready,
            created_at=created_at,
        )

        return webhook_subscription
