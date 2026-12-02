from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.webhook_selectable_event import WebhookSelectableEvent

T = TypeVar("T", bound="WebhookEventDefinition")


@_attrs_define
class WebhookEventDefinition:
    """
    Attributes:
        type_ (WebhookSelectableEvent):
        description (str):
    """

    type_: WebhookSelectableEvent
    description: str

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_.value

        description = self.description

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "type": type_,
                "description": description,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        type_ = WebhookSelectableEvent(d.pop("type"))

        description = d.pop("description")

        webhook_event_definition = cls(
            type_=type_,
            description=description,
        )

        return webhook_event_definition
