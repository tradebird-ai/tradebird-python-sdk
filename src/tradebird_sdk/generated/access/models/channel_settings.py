from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.channel_delivery_status import ChannelDeliveryStatus
    from ..models.channel_destination import ChannelDestination
    from ..models.channel_installation import ChannelInstallation
    from ..models.channel_messaging_policy import ChannelMessagingPolicy
    from ..models.channel_person_link import ChannelPersonLink


T = TypeVar("T", bound="ChannelSettings")


@_attrs_define
class ChannelSettings:
    """
    Attributes:
        deliveries (list[ChannelDeliveryStatus]): Recent delivery status for the current person, without private message
            contents. Unknown outcomes are never automatically resent.
        installations (list[ChannelInstallation]):
        links (list[ChannelPersonLink]):
        can_manage (bool):
        messaging_policy (ChannelMessagingPolicy | Unset):
        destinations (list[ChannelDestination] | Unset):
    """

    deliveries: list[ChannelDeliveryStatus]
    installations: list[ChannelInstallation]
    links: list[ChannelPersonLink]
    can_manage: bool
    messaging_policy: ChannelMessagingPolicy | Unset = UNSET
    destinations: list[ChannelDestination] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        deliveries = []
        for deliveries_item_data in self.deliveries:
            deliveries_item = deliveries_item_data.to_dict()
            deliveries.append(deliveries_item)

        installations = []
        for installations_item_data in self.installations:
            installations_item = installations_item_data.to_dict()
            installations.append(installations_item)

        links = []
        for links_item_data in self.links:
            links_item = links_item_data.to_dict()
            links.append(links_item)

        can_manage = self.can_manage

        messaging_policy: dict[str, Any] | Unset = UNSET
        if not isinstance(self.messaging_policy, Unset):
            messaging_policy = self.messaging_policy.to_dict()

        destinations: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.destinations, Unset):
            destinations = []
            for destinations_item_data in self.destinations:
                destinations_item = destinations_item_data.to_dict()
                destinations.append(destinations_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "deliveries": deliveries,
                "installations": installations,
                "links": links,
                "can_manage": can_manage,
            }
        )
        if messaging_policy is not UNSET:
            field_dict["messaging_policy"] = messaging_policy
        if destinations is not UNSET:
            field_dict["destinations"] = destinations

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.channel_delivery_status import ChannelDeliveryStatus  # noqa: PLC0415
        from ..models.channel_destination import ChannelDestination  # noqa: PLC0415
        from ..models.channel_installation import ChannelInstallation  # noqa: PLC0415
        from ..models.channel_messaging_policy import ChannelMessagingPolicy  # noqa: PLC0415
        from ..models.channel_person_link import ChannelPersonLink  # noqa: PLC0415

        d = dict(src_dict)
        deliveries = []
        _deliveries = d.pop("deliveries")
        for deliveries_item_data in _deliveries:
            deliveries_item = ChannelDeliveryStatus.from_dict(deliveries_item_data)

            deliveries.append(deliveries_item)

        installations = []
        _installations = d.pop("installations")
        for installations_item_data in _installations:
            installations_item = ChannelInstallation.from_dict(installations_item_data)

            installations.append(installations_item)

        links = []
        _links = d.pop("links")
        for links_item_data in _links:
            links_item = ChannelPersonLink.from_dict(links_item_data)

            links.append(links_item)

        can_manage = d.pop("can_manage")

        _messaging_policy = d.pop("messaging_policy", UNSET)
        messaging_policy: ChannelMessagingPolicy | Unset
        if isinstance(_messaging_policy, Unset):
            messaging_policy = UNSET
        else:
            messaging_policy = ChannelMessagingPolicy.from_dict(_messaging_policy)

        _destinations = d.pop("destinations", UNSET)
        destinations: list[ChannelDestination] | Unset = UNSET
        if _destinations is not UNSET:
            destinations = []
            for destinations_item_data in _destinations:
                destinations_item = ChannelDestination.from_dict(destinations_item_data)

                destinations.append(destinations_item)

        channel_settings = cls(
            deliveries=deliveries,
            installations=installations,
            links=links,
            can_manage=can_manage,
            messaging_policy=messaging_policy,
            destinations=destinations,
        )

        channel_settings.additional_properties = d
        return channel_settings

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
