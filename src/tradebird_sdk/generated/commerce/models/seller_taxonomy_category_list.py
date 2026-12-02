from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.seller_taxonomy_category_list_object import SellerTaxonomyCategoryListObject
from ..models.seller_taxonomy_root_kind import SellerTaxonomyRootKind
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.seller_taxonomy_category import SellerTaxonomyCategory


T = TypeVar("T", bound="SellerTaxonomyCategoryList")


@_attrs_define
class SellerTaxonomyCategoryList:
    """
    Attributes:
        object_ (SellerTaxonomyCategoryListObject):
        root_kind (SellerTaxonomyRootKind):
        data (list[SellerTaxonomyCategory]):
        taxonomy_pair_id (None | Unset | UUID): Present when categories come from an explicitly selected taxonomy pair.
        taxonomy_version_id (None | Unset | UUID): Present when categories come from an explicitly selected taxonomy
            pair.
    """

    object_: SellerTaxonomyCategoryListObject
    root_kind: SellerTaxonomyRootKind
    data: list[SellerTaxonomyCategory]
    taxonomy_pair_id: None | Unset | UUID = UNSET
    taxonomy_version_id: None | Unset | UUID = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.value

        root_kind = self.root_kind.value

        data = []
        for data_item_data in self.data:
            data_item = data_item_data.to_dict()
            data.append(data_item)

        taxonomy_pair_id: None | str | Unset
        if isinstance(self.taxonomy_pair_id, Unset):
            taxonomy_pair_id = UNSET
        elif isinstance(self.taxonomy_pair_id, UUID):
            taxonomy_pair_id = str(self.taxonomy_pair_id)
        else:
            taxonomy_pair_id = self.taxonomy_pair_id

        taxonomy_version_id: None | str | Unset
        if isinstance(self.taxonomy_version_id, Unset):
            taxonomy_version_id = UNSET
        elif isinstance(self.taxonomy_version_id, UUID):
            taxonomy_version_id = str(self.taxonomy_version_id)
        else:
            taxonomy_version_id = self.taxonomy_version_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "root_kind": root_kind,
                "data": data,
            }
        )
        if taxonomy_pair_id is not UNSET:
            field_dict["taxonomy_pair_id"] = taxonomy_pair_id
        if taxonomy_version_id is not UNSET:
            field_dict["taxonomy_version_id"] = taxonomy_version_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.seller_taxonomy_category import SellerTaxonomyCategory  # noqa: PLC0415

        d = dict(src_dict)
        object_ = SellerTaxonomyCategoryListObject(d.pop("object"))

        root_kind = SellerTaxonomyRootKind(d.pop("root_kind"))

        data = []
        _data = d.pop("data")
        for data_item_data in _data:
            data_item = SellerTaxonomyCategory.from_dict(data_item_data)

            data.append(data_item)

        def _parse_taxonomy_pair_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                taxonomy_pair_id_type_0 = UUID(data)

                return taxonomy_pair_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        taxonomy_pair_id = _parse_taxonomy_pair_id(d.pop("taxonomy_pair_id", UNSET))

        def _parse_taxonomy_version_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                taxonomy_version_id_type_0 = UUID(data)

                return taxonomy_version_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        taxonomy_version_id = _parse_taxonomy_version_id(d.pop("taxonomy_version_id", UNSET))

        seller_taxonomy_category_list = cls(
            object_=object_,
            root_kind=root_kind,
            data=data,
            taxonomy_pair_id=taxonomy_pair_id,
            taxonomy_version_id=taxonomy_version_id,
        )

        seller_taxonomy_category_list.additional_properties = d
        return seller_taxonomy_category_list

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
