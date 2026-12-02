from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="PublishSellerProfileRequest")


@_attrs_define
class PublishSellerProfileRequest:
    """
    Attributes:
        expected_draft_revision (str | Unset):
    """

    expected_draft_revision: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        expected_draft_revision = self.expected_draft_revision

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if expected_draft_revision is not UNSET:
            field_dict["expected_draft_revision"] = expected_draft_revision

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        expected_draft_revision = d.pop("expected_draft_revision", UNSET)

        publish_seller_profile_request = cls(
            expected_draft_revision=expected_draft_revision,
        )

        publish_seller_profile_request.additional_properties = d
        return publish_seller_profile_request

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
