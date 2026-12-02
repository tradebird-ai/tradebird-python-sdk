from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="MarketplaceMarketMapSource")


@_attrs_define
class MarketplaceMarketMapSource:
    """
    Attributes:
        id (UUID):
        title (str):
        publisher (None | str):
        url (str):
        accessed_at (datetime.date | None):
    """

    id: UUID
    title: str
    publisher: None | str
    url: str
    accessed_at: datetime.date | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        title = self.title

        publisher: None | str
        publisher = self.publisher

        url = self.url

        accessed_at: None | str
        if isinstance(self.accessed_at, datetime.date):
            accessed_at = self.accessed_at.isoformat()
        else:
            accessed_at = self.accessed_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "title": title,
                "publisher": publisher,
                "url": url,
                "accessedAt": accessed_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        title = d.pop("title")

        def _parse_publisher(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        publisher = _parse_publisher(d.pop("publisher"))

        url = d.pop("url")

        def _parse_accessed_at(data: object) -> datetime.date | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                accessed_at_type_0 = datetime.date.fromisoformat(data)

                return accessed_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None, data)

        accessed_at = _parse_accessed_at(d.pop("accessedAt"))

        marketplace_market_map_source = cls(
            id=id,
            title=title,
            publisher=publisher,
            url=url,
            accessed_at=accessed_at,
        )

        marketplace_market_map_source.additional_properties = d
        return marketplace_market_map_source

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
