from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.resource_grant import ResourceGrant


T = TypeVar("T", bound="CreateAgentIdentity")


@_attrs_define
class CreateAgentIdentity:
    """
    Attributes:
        name (str):
        grants (list[ResourceGrant] | Unset):
    """

    name: str
    grants: list[ResourceGrant] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        grants: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.grants, Unset):
            grants = []
            for grants_item_data in self.grants:
                grants_item = grants_item_data.to_dict()
                grants.append(grants_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "name": name,
            }
        )
        if grants is not UNSET:
            field_dict["grants"] = grants

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.resource_grant import ResourceGrant  # noqa: PLC0415

        d = dict(src_dict)
        name = d.pop("name")

        _grants = d.pop("grants", UNSET)
        grants: list[ResourceGrant] | Unset = UNSET
        if _grants is not UNSET:
            grants = []
            for grants_item_data in _grants:
                grants_item = ResourceGrant.from_dict(grants_item_data)

                grants.append(grants_item)

        create_agent_identity = cls(
            name=name,
            grants=grants,
        )

        return create_agent_identity
