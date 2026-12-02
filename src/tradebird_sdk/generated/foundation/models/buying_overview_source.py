from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="BuyingOverviewSource")


@_attrs_define
class BuyingOverviewSource:
    """
    Attributes:
        seller_id (UUID):
        session_id (UUID):
        name (str):
        enabled (bool):
    """

    seller_id: UUID
    session_id: UUID
    name: str
    enabled: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        seller_id = str(self.seller_id)

        session_id = str(self.session_id)

        name = self.name

        enabled = self.enabled

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "seller_id": seller_id,
                "session_id": session_id,
                "name": name,
                "enabled": enabled,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        seller_id = UUID(d.pop("seller_id"))

        session_id = UUID(d.pop("session_id"))

        name = d.pop("name")

        enabled = d.pop("enabled")

        buying_overview_source = cls(
            seller_id=seller_id,
            session_id=session_id,
            name=name,
            enabled=enabled,
        )

        buying_overview_source.additional_properties = d
        return buying_overview_source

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
