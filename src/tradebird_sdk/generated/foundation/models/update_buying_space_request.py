from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.buying_space_title_source import BuyingSpaceTitleSource
from ..types import UNSET, Unset

T = TypeVar("T", bound="UpdateBuyingSpaceRequest")


@_attrs_define
class UpdateBuyingSpaceRequest:
    """
    Attributes:
        title (str | Unset):
        title_source (BuyingSpaceTitleSource | Unset):
    """

    title: str | Unset = UNSET
    title_source: BuyingSpaceTitleSource | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        title = self.title

        title_source: str | Unset = UNSET
        if not isinstance(self.title_source, Unset):
            title_source = self.title_source.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if title is not UNSET:
            field_dict["title"] = title
        if title_source is not UNSET:
            field_dict["title_source"] = title_source

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        title = d.pop("title", UNSET)

        _title_source = d.pop("title_source", UNSET)
        title_source: BuyingSpaceTitleSource | Unset
        if isinstance(_title_source, Unset):
            title_source = UNSET
        else:
            title_source = BuyingSpaceTitleSource(_title_source)

        update_buying_space_request = cls(
            title=title,
            title_source=title_source,
        )

        update_buying_space_request.additional_properties = d
        return update_buying_space_request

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
