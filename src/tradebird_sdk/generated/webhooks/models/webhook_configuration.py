from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.webhook_selectable_event import WebhookSelectableEvent
from ..types import UNSET, Unset

T = TypeVar("T", bound="WebhookConfiguration")


@_attrs_define
class WebhookConfiguration:
    """
    Attributes:
        name (str):
        url (str):
        events (list[WebhookSelectableEvent]):
        claiming_user_id (UUID | Unset): Current workspace administrator who will claim the signing secret in the
            browser. Required for company service keys; defaults to the authenticated person.
    """

    name: str
    url: str
    events: list[WebhookSelectableEvent]
    claiming_user_id: UUID | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        url = self.url

        events = []
        for events_item_data in self.events:
            events_item = events_item_data.value
            events.append(events_item)

        claiming_user_id: str | Unset = UNSET
        if not isinstance(self.claiming_user_id, Unset):
            claiming_user_id = str(self.claiming_user_id)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "name": name,
                "url": url,
                "events": events,
            }
        )
        if claiming_user_id is not UNSET:
            field_dict["claiming_user_id"] = claiming_user_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        url = d.pop("url")

        events = []
        _events = d.pop("events")
        for events_item_data in _events:
            events_item = WebhookSelectableEvent(events_item_data)

            events.append(events_item)

        _claiming_user_id = d.pop("claiming_user_id", UNSET)
        claiming_user_id: UUID | Unset
        if isinstance(_claiming_user_id, Unset):
            claiming_user_id = UNSET
        else:
            claiming_user_id = UUID(_claiming_user_id)

        webhook_configuration = cls(
            name=name,
            url=url,
            events=events,
            claiming_user_id=claiming_user_id,
        )

        return webhook_configuration
