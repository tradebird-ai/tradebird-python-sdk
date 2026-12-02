from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.webhook_secret_handoff import WebhookSecretHandoff
    from ..models.webhook_subscription import WebhookSubscription


T = TypeVar("T", bound="WebhookCreated")


@_attrs_define
class WebhookCreated:
    """
    Attributes:
        subscription (WebhookSubscription):
        handoff (WebhookSecretHandoff):
    """

    subscription: WebhookSubscription
    handoff: WebhookSecretHandoff

    def to_dict(self) -> dict[str, Any]:
        subscription = self.subscription.to_dict()

        handoff = self.handoff.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "subscription": subscription,
                "handoff": handoff,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.webhook_secret_handoff import WebhookSecretHandoff  # noqa: PLC0415
        from ..models.webhook_subscription import WebhookSubscription  # noqa: PLC0415

        d = dict(src_dict)
        subscription = WebhookSubscription.from_dict(d.pop("subscription"))

        handoff = WebhookSecretHandoff.from_dict(d.pop("handoff"))

        webhook_created = cls(
            subscription=subscription,
            handoff=handoff,
        )

        return webhook_created
