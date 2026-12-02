from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.webhook_event_resource_type import WebhookEventResourceType

T = TypeVar("T", bound="WebhookEventResource")


@_attrs_define
class WebhookEventResource:
    """
    Attributes:
        type_ (WebhookEventResourceType):
        id (UUID):
    """

    type_: WebhookEventResourceType
    id: UUID

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_.value

        id = str(self.id)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "type": type_,
                "id": id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        type_ = WebhookEventResourceType(d.pop("type"))

        id = UUID(d.pop("id"))

        webhook_event_resource = cls(
            type_=type_,
            id=id,
        )

        return webhook_event_resource
