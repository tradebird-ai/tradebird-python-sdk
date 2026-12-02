from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.buying_space_brief import BuyingSpaceBrief


T = TypeVar("T", bound="CreateBuyingSpaceRequest")


@_attrs_define
class CreateBuyingSpaceRequest:
    """
    Attributes:
        title (str):
        brief (BuyingSpaceBrief | Unset):
    """

    title: str
    brief: BuyingSpaceBrief | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        title = self.title

        brief: dict[str, Any] | Unset = UNSET
        if not isinstance(self.brief, Unset):
            brief = self.brief.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "title": title,
            }
        )
        if brief is not UNSET:
            field_dict["brief"] = brief

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.buying_space_brief import BuyingSpaceBrief  # noqa: PLC0415

        d = dict(src_dict)
        title = d.pop("title")

        _brief = d.pop("brief", UNSET)
        brief: BuyingSpaceBrief | Unset
        if isinstance(_brief, Unset):
            brief = UNSET
        else:
            brief = BuyingSpaceBrief.from_dict(_brief)

        create_buying_space_request = cls(
            title=title,
            brief=brief,
        )

        create_buying_space_request.additional_properties = d
        return create_buying_space_request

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
