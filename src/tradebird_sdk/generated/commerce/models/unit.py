from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.unit_object import UnitObject
from ..models.unit_quantity_kind import UnitQuantityKind
from ..models.unit_scheme import UnitScheme
from ..types import UNSET, Unset

T = TypeVar("T", bound="Unit")


@_attrs_define
class Unit:
    """
    Attributes:
        object_ (UnitObject):
        code (str): Stable Tradebird unit code used in quantity and price-unit APIs.
        scheme (UnitScheme):
        external_code (str): Source standard code, such as a UN/ECE Rec20 or UCUM code.
        display_name (str):
        symbol (str):
        quantity_kind (UnitQuantityKind):
        aliases (list[str]):
        sort_order (int):
        deprecated_at (datetime.datetime | None | Unset):
    """

    object_: UnitObject
    code: str
    scheme: UnitScheme
    external_code: str
    display_name: str
    symbol: str
    quantity_kind: UnitQuantityKind
    aliases: list[str]
    sort_order: int
    deprecated_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.value

        code = self.code

        scheme = self.scheme.value

        external_code = self.external_code

        display_name = self.display_name

        symbol = self.symbol

        quantity_kind = self.quantity_kind.value

        aliases = self.aliases

        sort_order = self.sort_order

        deprecated_at: None | str | Unset
        if isinstance(self.deprecated_at, Unset):
            deprecated_at = UNSET
        elif isinstance(self.deprecated_at, datetime.datetime):
            deprecated_at = self.deprecated_at.isoformat()
        else:
            deprecated_at = self.deprecated_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "code": code,
                "scheme": scheme,
                "external_code": external_code,
                "display_name": display_name,
                "symbol": symbol,
                "quantity_kind": quantity_kind,
                "aliases": aliases,
                "sort_order": sort_order,
            }
        )
        if deprecated_at is not UNSET:
            field_dict["deprecated_at"] = deprecated_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        object_ = UnitObject(d.pop("object"))

        code = d.pop("code")

        scheme = UnitScheme(d.pop("scheme"))

        external_code = d.pop("external_code")

        display_name = d.pop("display_name")

        symbol = d.pop("symbol")

        quantity_kind = UnitQuantityKind(d.pop("quantity_kind"))

        aliases = cast(list[str], d.pop("aliases"))

        sort_order = d.pop("sort_order")

        def _parse_deprecated_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                deprecated_at_type_0 = datetime.datetime.fromisoformat(data)

                return deprecated_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        deprecated_at = _parse_deprecated_at(d.pop("deprecated_at", UNSET))

        unit = cls(
            object_=object_,
            code=code,
            scheme=scheme,
            external_code=external_code,
            display_name=display_name,
            symbol=symbol,
            quantity_kind=quantity_kind,
            aliases=aliases,
            sort_order=sort_order,
            deprecated_at=deprecated_at,
        )

        unit.additional_properties = d
        return unit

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
