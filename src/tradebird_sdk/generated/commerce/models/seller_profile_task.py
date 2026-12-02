from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.seller_profile_task_code import SellerProfileTaskCode

T = TypeVar("T", bound="SellerProfileTask")


@_attrs_define
class SellerProfileTask:
    """
    Attributes:
        code (SellerProfileTaskCode):
        complete (bool):
    """

    code: SellerProfileTaskCode
    complete: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        code = self.code.value

        complete = self.complete

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "code": code,
                "complete": complete,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        code = SellerProfileTaskCode(d.pop("code"))

        complete = d.pop("complete")

        seller_profile_task = cls(
            code=code,
            complete=complete,
        )

        seller_profile_task.additional_properties = d
        return seller_profile_task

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
