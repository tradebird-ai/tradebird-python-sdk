from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.channel_person_link_provider import ChannelPersonLinkProvider

T = TypeVar("T", bound="ChannelPersonLink")


@_attrs_define
class ChannelPersonLink:
    """
    Attributes:
        id (UUID):
        provider (ChannelPersonLinkProvider):
        name (str):
        preferred (bool):
    """

    id: UUID
    provider: ChannelPersonLinkProvider
    name: str
    preferred: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        provider = self.provider.value

        name = self.name

        preferred = self.preferred

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "provider": provider,
                "name": name,
                "preferred": preferred,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        provider = ChannelPersonLinkProvider(d.pop("provider"))

        name = d.pop("name")

        preferred = d.pop("preferred")

        channel_person_link = cls(
            id=id,
            provider=provider,
            name=name,
            preferred=preferred,
        )

        channel_person_link.additional_properties = d
        return channel_person_link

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
