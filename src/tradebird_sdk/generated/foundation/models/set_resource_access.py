from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.company_key_resource_access import CompanyKeyResourceAccess
    from ..models.resource_grant import ResourceGrant


T = TypeVar("T", bound="SetResourceAccess")


@_attrs_define
class SetResourceAccess:
    """
    Attributes:
        grants (list[ResourceGrant]):
        key_grants (list[CompanyKeyResourceAccess] | Unset): Explicit company-key access. Omission preserves existing
            grants. An empty list revokes all key grants on this resource.
    """

    grants: list[ResourceGrant]
    key_grants: list[CompanyKeyResourceAccess] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        grants = []
        for grants_item_data in self.grants:
            grants_item = grants_item_data.to_dict()
            grants.append(grants_item)

        key_grants: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.key_grants, Unset):
            key_grants = []
            for key_grants_item_data in self.key_grants:
                key_grants_item = key_grants_item_data.to_dict()
                key_grants.append(key_grants_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "grants": grants,
            }
        )
        if key_grants is not UNSET:
            field_dict["key_grants"] = key_grants

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.company_key_resource_access import CompanyKeyResourceAccess  # noqa: PLC0415
        from ..models.resource_grant import ResourceGrant  # noqa: PLC0415

        d = dict(src_dict)
        grants = []
        _grants = d.pop("grants")
        for grants_item_data in _grants:
            grants_item = ResourceGrant.from_dict(grants_item_data)

            grants.append(grants_item)

        _key_grants = d.pop("key_grants", UNSET)
        key_grants: list[CompanyKeyResourceAccess] | Unset = UNSET
        if _key_grants is not UNSET:
            key_grants = []
            for key_grants_item_data in _key_grants:
                key_grants_item = CompanyKeyResourceAccess.from_dict(key_grants_item_data)

                key_grants.append(key_grants_item)

        set_resource_access = cls(
            grants=grants,
            key_grants=key_grants,
        )

        return set_resource_access
