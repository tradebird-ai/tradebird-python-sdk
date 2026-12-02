from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.resource_access_context_kind import ResourceAccessContextKind
from ..models.resource_access_level import ResourceAccessLevel
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.access_person import AccessPerson
    from ..models.company_key_resource_access import CompanyKeyResourceAccess
    from ..models.resource_grant import ResourceGrant


T = TypeVar("T", bound="ResourceAccess")


@_attrs_define
class ResourceAccess:
    """
    Attributes:
        resource_id (UUID):
        context_kind (ResourceAccessContextKind):
        name (str):
        effective_access (ResourceAccessLevel):
        can_manage (bool):
        grants (list[ResourceGrant]):
        key_grants (list[CompanyKeyResourceAccess] | Unset): Explicit company-key access. Omission preserves existing
            grants. An empty list revokes all key grants on this resource.
        context_id (UUID | Unset):
        folder_id (UUID | Unset):
        matched_grants (list[ResourceGrant] | Unset):
        managers (list[AccessPerson] | Unset):
    """

    resource_id: UUID
    context_kind: ResourceAccessContextKind
    name: str
    effective_access: ResourceAccessLevel
    can_manage: bool
    grants: list[ResourceGrant]
    key_grants: list[CompanyKeyResourceAccess] | Unset = UNSET
    context_id: UUID | Unset = UNSET
    folder_id: UUID | Unset = UNSET
    matched_grants: list[ResourceGrant] | Unset = UNSET
    managers: list[AccessPerson] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        resource_id = str(self.resource_id)

        context_kind = self.context_kind.value

        name = self.name

        effective_access = self.effective_access.value

        can_manage = self.can_manage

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

        context_id: str | Unset = UNSET
        if not isinstance(self.context_id, Unset):
            context_id = str(self.context_id)

        folder_id: str | Unset = UNSET
        if not isinstance(self.folder_id, Unset):
            folder_id = str(self.folder_id)

        matched_grants: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.matched_grants, Unset):
            matched_grants = []
            for matched_grants_item_data in self.matched_grants:
                matched_grants_item = matched_grants_item_data.to_dict()
                matched_grants.append(matched_grants_item)

        managers: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.managers, Unset):
            managers = []
            for managers_item_data in self.managers:
                managers_item = managers_item_data.to_dict()
                managers.append(managers_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "resource_id": resource_id,
                "context_kind": context_kind,
                "name": name,
                "effective_access": effective_access,
                "can_manage": can_manage,
                "grants": grants,
            }
        )
        if key_grants is not UNSET:
            field_dict["key_grants"] = key_grants
        if context_id is not UNSET:
            field_dict["context_id"] = context_id
        if folder_id is not UNSET:
            field_dict["folder_id"] = folder_id
        if matched_grants is not UNSET:
            field_dict["matched_grants"] = matched_grants
        if managers is not UNSET:
            field_dict["managers"] = managers

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.access_person import AccessPerson  # noqa: PLC0415
        from ..models.company_key_resource_access import CompanyKeyResourceAccess  # noqa: PLC0415
        from ..models.resource_grant import ResourceGrant  # noqa: PLC0415

        d = dict(src_dict)
        resource_id = UUID(d.pop("resource_id"))

        context_kind = ResourceAccessContextKind(d.pop("context_kind"))

        name = d.pop("name")

        effective_access = ResourceAccessLevel(d.pop("effective_access"))

        can_manage = d.pop("can_manage")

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

        _context_id = d.pop("context_id", UNSET)
        context_id: UUID | Unset
        if isinstance(_context_id, Unset):
            context_id = UNSET
        else:
            context_id = UUID(_context_id)

        _folder_id = d.pop("folder_id", UNSET)
        folder_id: UUID | Unset
        if isinstance(_folder_id, Unset):
            folder_id = UNSET
        else:
            folder_id = UUID(_folder_id)

        _matched_grants = d.pop("matched_grants", UNSET)
        matched_grants: list[ResourceGrant] | Unset = UNSET
        if _matched_grants is not UNSET:
            matched_grants = []
            for matched_grants_item_data in _matched_grants:
                matched_grants_item = ResourceGrant.from_dict(matched_grants_item_data)

                matched_grants.append(matched_grants_item)

        _managers = d.pop("managers", UNSET)
        managers: list[AccessPerson] | Unset = UNSET
        if _managers is not UNSET:
            managers = []
            for managers_item_data in _managers:
                managers_item = AccessPerson.from_dict(managers_item_data)

                managers.append(managers_item)

        resource_access = cls(
            resource_id=resource_id,
            context_kind=context_kind,
            name=name,
            effective_access=effective_access,
            can_manage=can_manage,
            grants=grants,
            key_grants=key_grants,
            context_id=context_id,
            folder_id=folder_id,
            matched_grants=matched_grants,
            managers=managers,
        )

        return resource_access
