from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.currency_object import CurrencyObject

T = TypeVar("T", bound="Currency")


@_attrs_define
class Currency:
    """
    Attributes:
        object_ (CurrencyObject):
        code (str): ISO 4217 currency code.
        name (str):
        symbol (str):
        decimal_places (int):
    """

    object_: CurrencyObject
    code: str
    name: str
    symbol: str
    decimal_places: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.value

        code = self.code

        name = self.name

        symbol = self.symbol

        decimal_places = self.decimal_places

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "code": code,
                "name": name,
                "symbol": symbol,
                "decimal_places": decimal_places,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        object_ = CurrencyObject(d.pop("object"))

        code = d.pop("code")

        name = d.pop("name")

        symbol = d.pop("symbol")

        decimal_places = d.pop("decimal_places")

        currency = cls(
            object_=object_,
            code=code,
            name=name,
            symbol=symbol,
            decimal_places=decimal_places,
        )

        currency.additional_properties = d
        return currency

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
