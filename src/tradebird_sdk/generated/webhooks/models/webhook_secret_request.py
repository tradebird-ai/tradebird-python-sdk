from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.webhook_secret_request_status import WebhookSecretRequestStatus

if TYPE_CHECKING:
    from ..models.webhook_subscription import WebhookSubscription


T = TypeVar("T", bound="WebhookSecretRequest")


@_attrs_define
class WebhookSecretRequest:
    """
    Attributes:
        id (UUID):
        status (WebhookSecretRequestStatus):
        subscription (WebhookSubscription):
        generation (int):
        immediate (bool):
        expires_at (datetime.datetime):
    """

    id: UUID
    status: WebhookSecretRequestStatus
    subscription: WebhookSubscription
    generation: int
    immediate: bool
    expires_at: datetime.datetime

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        status = self.status.value

        subscription = self.subscription.to_dict()

        generation = self.generation

        immediate = self.immediate

        expires_at = self.expires_at.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "status": status,
                "subscription": subscription,
                "generation": generation,
                "immediate": immediate,
                "expires_at": expires_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.webhook_subscription import WebhookSubscription  # noqa: PLC0415

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        status = WebhookSecretRequestStatus(d.pop("status"))

        subscription = WebhookSubscription.from_dict(d.pop("subscription"))

        generation = d.pop("generation")

        immediate = d.pop("immediate")

        expires_at = datetime.datetime.fromisoformat(d.pop("expires_at"))

        webhook_secret_request = cls(
            id=id,
            status=status,
            subscription=subscription,
            generation=generation,
            immediate=immediate,
            expires_at=expires_at,
        )

        return webhook_secret_request
