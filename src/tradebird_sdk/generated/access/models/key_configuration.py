from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define

from ..models.api_key_kind import APIKeyKind
from ..models.api_key_role import APIKeyRole
from ..models.external_scope import ExternalScope
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.api_key_resource_grant import APIKeyResourceGrant


T = TypeVar("T", bound="KeyConfiguration")


@_attrs_define
class KeyConfiguration:
    """
    Attributes:
        name (str):
        scopes (list[ExternalScope]):
        expires_at (datetime.datetime | None):
        claiming_user_id (UUID | Unset): Required for company-service callers. An explicitly selected current
            administrator must claim the secret in the browser.
        key_kind (APIKeyKind | Unset):
        service_role (APIKeyRole | Unset):
        resource_grants (list[APIKeyResourceGrant] | Unset):
    """

    name: str
    scopes: list[ExternalScope]
    expires_at: datetime.datetime | None
    claiming_user_id: UUID | Unset = UNSET
    key_kind: APIKeyKind | Unset = UNSET
    service_role: APIKeyRole | Unset = UNSET
    resource_grants: list[APIKeyResourceGrant] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        scopes = []
        for scopes_item_data in self.scopes:
            scopes_item = scopes_item_data.value
            scopes.append(scopes_item)

        expires_at: None | str
        if isinstance(self.expires_at, datetime.datetime):
            expires_at = self.expires_at.isoformat()
        else:
            expires_at = self.expires_at

        claiming_user_id: str | Unset = UNSET
        if not isinstance(self.claiming_user_id, Unset):
            claiming_user_id = str(self.claiming_user_id)

        key_kind: str | Unset = UNSET
        if not isinstance(self.key_kind, Unset):
            key_kind = self.key_kind.value

        service_role: str | Unset = UNSET
        if not isinstance(self.service_role, Unset):
            service_role = self.service_role.value

        resource_grants: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.resource_grants, Unset):
            resource_grants = []
            for resource_grants_item_data in self.resource_grants:
                resource_grants_item = resource_grants_item_data.to_dict()
                resource_grants.append(resource_grants_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "name": name,
                "scopes": scopes,
                "expires_at": expires_at,
            }
        )
        if claiming_user_id is not UNSET:
            field_dict["claiming_user_id"] = claiming_user_id
        if key_kind is not UNSET:
            field_dict["key_kind"] = key_kind
        if service_role is not UNSET:
            field_dict["service_role"] = service_role
        if resource_grants is not UNSET:
            field_dict["resource_grants"] = resource_grants

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.api_key_resource_grant import APIKeyResourceGrant  # noqa: PLC0415

        d = dict(src_dict)
        name = d.pop("name")

        scopes = []
        _scopes = d.pop("scopes")
        for scopes_item_data in _scopes:
            scopes_item = ExternalScope(scopes_item_data)

            scopes.append(scopes_item)

        def _parse_expires_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                expires_at_type_0 = datetime.datetime.fromisoformat(data)

                return expires_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        expires_at = _parse_expires_at(d.pop("expires_at"))

        _claiming_user_id = d.pop("claiming_user_id", UNSET)
        claiming_user_id: UUID | Unset
        if isinstance(_claiming_user_id, Unset):
            claiming_user_id = UNSET
        else:
            claiming_user_id = UUID(_claiming_user_id)

        _key_kind = d.pop("key_kind", UNSET)
        key_kind: APIKeyKind | Unset
        if isinstance(_key_kind, Unset):
            key_kind = UNSET
        else:
            key_kind = APIKeyKind(_key_kind)

        _service_role = d.pop("service_role", UNSET)
        service_role: APIKeyRole | Unset
        if isinstance(_service_role, Unset):
            service_role = UNSET
        else:
            service_role = APIKeyRole(_service_role)

        _resource_grants = d.pop("resource_grants", UNSET)
        resource_grants: list[APIKeyResourceGrant] | Unset = UNSET
        if _resource_grants is not UNSET:
            resource_grants = []
            for resource_grants_item_data in _resource_grants:
                resource_grants_item = APIKeyResourceGrant.from_dict(resource_grants_item_data)

                resource_grants.append(resource_grants_item)

        key_configuration = cls(
            name=name,
            scopes=scopes,
            expires_at=expires_at,
            claiming_user_id=claiming_user_id,
            key_kind=key_kind,
            service_role=service_role,
            resource_grants=resource_grants,
        )

        return key_configuration
