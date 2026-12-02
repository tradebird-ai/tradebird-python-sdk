from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.resource_grant import ResourceGrant


T = TypeVar("T", bound="CreateSharedFolder")


@_attrs_define
class CreateSharedFolder:
    """
    Attributes:
        name (str):
        grants (list[ResourceGrant]):
    """

    name: str
    grants: list[ResourceGrant]

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        grants = []
        for grants_item_data in self.grants:
            grants_item = grants_item_data.to_dict()
            grants.append(grants_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "name": name,
                "grants": grants,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.resource_grant import ResourceGrant  # noqa: PLC0415

        d = dict(src_dict)
        name = d.pop("name")

        grants = []
        _grants = d.pop("grants")
        for grants_item_data in _grants:
            grants_item = ResourceGrant.from_dict(grants_item_data)

            grants.append(grants_item)

        create_shared_folder = cls(
            name=name,
            grants=grants,
        )

        return create_shared_folder
