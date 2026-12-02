from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.channel_delivery_status_provider import ChannelDeliveryStatusProvider
from ..models.channel_delivery_status_state import ChannelDeliveryStatusState

T = TypeVar("T", bound="ChannelDeliveryStatus")


@_attrs_define
class ChannelDeliveryStatus:
    """
    Attributes:
        id (UUID):
        provider (ChannelDeliveryStatusProvider):
        state (ChannelDeliveryStatusState):
        updated_at (datetime.datetime):
    """

    id: UUID
    provider: ChannelDeliveryStatusProvider
    state: ChannelDeliveryStatusState
    updated_at: datetime.datetime

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        provider = self.provider.value

        state = self.state.value

        updated_at = self.updated_at.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "provider": provider,
                "state": state,
                "updated_at": updated_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        provider = ChannelDeliveryStatusProvider(d.pop("provider"))

        state = ChannelDeliveryStatusState(d.pop("state"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        channel_delivery_status = cls(
            id=id,
            provider=provider,
            state=state,
            updated_at=updated_at,
        )

        return channel_delivery_status
