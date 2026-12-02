from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

T = TypeVar("T", bound="ChannelMessagingPolicy")


@_attrs_define
class ChannelMessagingPolicy:
    """
    Attributes:
        restricted (bool): False allows active internal Slack people and joined internal channels. True limits outgoing
            messages to selected destinations. This never grants private data or action access.
        destination_ids (list[UUID]):
    """

    restricted: bool
    destination_ids: list[UUID]

    def to_dict(self) -> dict[str, Any]:
        restricted = self.restricted

        destination_ids = []
        for destination_ids_item_data in self.destination_ids:
            destination_ids_item = str(destination_ids_item_data)
            destination_ids.append(destination_ids_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "restricted": restricted,
                "destination_ids": destination_ids,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        restricted = d.pop("restricted")

        destination_ids = []
        _destination_ids = d.pop("destination_ids")
        for destination_ids_item_data in _destination_ids:
            destination_ids_item = UUID(destination_ids_item_data)

            destination_ids.append(destination_ids_item)

        channel_messaging_policy = cls(
            restricted=restricted,
            destination_ids=destination_ids,
        )

        return channel_messaging_policy
