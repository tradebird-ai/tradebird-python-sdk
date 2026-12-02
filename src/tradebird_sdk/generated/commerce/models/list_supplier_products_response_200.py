from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.list_envelope_object import ListEnvelopeObject
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.selling_product import SellingProduct


T = TypeVar("T", bound="ListSupplierProductsResponse200")


@_attrs_define
class ListSupplierProductsResponse200:
    """
    Attributes:
        object_ (ListEnvelopeObject):
        has_more (bool):
        data (list[SellingProduct]):
        next_cursor (None | str | Unset):
    """

    object_: ListEnvelopeObject
    has_more: bool
    data: list[SellingProduct]
    next_cursor: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.value

        has_more = self.has_more

        data = []
        for data_item_data in self.data:
            data_item = data_item_data.to_dict()
            data.append(data_item)

        next_cursor: None | str | Unset
        if isinstance(self.next_cursor, Unset):
            next_cursor = UNSET
        else:
            next_cursor = self.next_cursor

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "has_more": has_more,
                "data": data,
            }
        )
        if next_cursor is not UNSET:
            field_dict["next_cursor"] = next_cursor

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.selling_product import SellingProduct  # noqa: PLC0415

        d = dict(src_dict)
        object_ = ListEnvelopeObject(d.pop("object"))

        has_more = d.pop("has_more")

        data = []
        _data = d.pop("data")
        for data_item_data in _data:
            data_item = SellingProduct.from_dict(data_item_data)

            data.append(data_item)

        def _parse_next_cursor(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        next_cursor = _parse_next_cursor(d.pop("next_cursor", UNSET))

        list_supplier_products_response_200 = cls(
            object_=object_,
            has_more=has_more,
            data=data,
            next_cursor=next_cursor,
        )

        list_supplier_products_response_200.additional_properties = d
        return list_supplier_products_response_200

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
