from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define

from ..models.api_key_kind import APIKeyKind
from ..models.api_key_role import APIKeyRole
from ..models.external_scope import ExternalScope
from ..models.integration_key_status import IntegrationKeyStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.api_key_resource_grant import APIKeyResourceGrant


T = TypeVar("T", bound="IntegrationKey")


@_attrs_define
class IntegrationKey:
    """
    Attributes:
        id (UUID):
        name (str):
        identifier (str):
        scopes (list[ExternalScope]):
        created_at (datetime.datetime):
        created_by_user_id (None | UUID):
        expires_at (datetime.datetime | None):
        revoked_at (datetime.datetime | None):
        last_used_at (datetime.datetime | None):
        revision (int):
        status (IntegrationKeyStatus):
        key_kind (APIKeyKind | Unset):
        service_role (APIKeyRole | Unset):
        resource_grants (list[APIKeyResourceGrant] | Unset):
        owner_user_id (None | Unset | UUID):
    """

    id: UUID
    name: str
    identifier: str
    scopes: list[ExternalScope]
    created_at: datetime.datetime
    created_by_user_id: None | UUID
    expires_at: datetime.datetime | None
    revoked_at: datetime.datetime | None
    last_used_at: datetime.datetime | None
    revision: int
    status: IntegrationKeyStatus
    key_kind: APIKeyKind | Unset = UNSET
    service_role: APIKeyRole | Unset = UNSET
    resource_grants: list[APIKeyResourceGrant] | Unset = UNSET
    owner_user_id: None | Unset | UUID = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        name = self.name

        identifier = self.identifier

        scopes = []
        for scopes_item_data in self.scopes:
            scopes_item = scopes_item_data.value
            scopes.append(scopes_item)

        created_at = self.created_at.isoformat()

        created_by_user_id: None | str
        if isinstance(self.created_by_user_id, UUID):
            created_by_user_id = str(self.created_by_user_id)
        else:
            created_by_user_id = self.created_by_user_id

        expires_at: None | str
        if isinstance(self.expires_at, datetime.datetime):
            expires_at = self.expires_at.isoformat()
        else:
            expires_at = self.expires_at

        revoked_at: None | str
        if isinstance(self.revoked_at, datetime.datetime):
            revoked_at = self.revoked_at.isoformat()
        else:
            revoked_at = self.revoked_at

        last_used_at: None | str
        if isinstance(self.last_used_at, datetime.datetime):
            last_used_at = self.last_used_at.isoformat()
        else:
            last_used_at = self.last_used_at

        revision = self.revision

        status = self.status.value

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

        owner_user_id: None | str | Unset
        if isinstance(self.owner_user_id, Unset):
            owner_user_id = UNSET
        elif isinstance(self.owner_user_id, UUID):
            owner_user_id = str(self.owner_user_id)
        else:
            owner_user_id = self.owner_user_id

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "name": name,
                "identifier": identifier,
                "scopes": scopes,
                "created_at": created_at,
                "created_by_user_id": created_by_user_id,
                "expires_at": expires_at,
                "revoked_at": revoked_at,
                "last_used_at": last_used_at,
                "revision": revision,
                "status": status,
            }
        )
        if key_kind is not UNSET:
            field_dict["key_kind"] = key_kind
        if service_role is not UNSET:
            field_dict["service_role"] = service_role
        if resource_grants is not UNSET:
            field_dict["resource_grants"] = resource_grants
        if owner_user_id is not UNSET:
            field_dict["owner_user_id"] = owner_user_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.api_key_resource_grant import APIKeyResourceGrant  # noqa: PLC0415

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        name = d.pop("name")

        identifier = d.pop("identifier")

        scopes = []
        _scopes = d.pop("scopes")
        for scopes_item_data in _scopes:
            scopes_item = ExternalScope(scopes_item_data)

            scopes.append(scopes_item)

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        def _parse_created_by_user_id(data: object) -> None | UUID:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                created_by_user_id_type_0 = UUID(data)

                return created_by_user_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | UUID, data)

        created_by_user_id = _parse_created_by_user_id(d.pop("created_by_user_id"))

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

        def _parse_revoked_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                revoked_at_type_0 = datetime.datetime.fromisoformat(data)

                return revoked_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        revoked_at = _parse_revoked_at(d.pop("revoked_at"))

        def _parse_last_used_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_used_at_type_0 = datetime.datetime.fromisoformat(data)

                return last_used_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        last_used_at = _parse_last_used_at(d.pop("last_used_at"))

        revision = d.pop("revision")

        status = IntegrationKeyStatus(d.pop("status"))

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

        def _parse_owner_user_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                owner_user_id_type_0 = UUID(data)

                return owner_user_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        owner_user_id = _parse_owner_user_id(d.pop("owner_user_id", UNSET))

        integration_key = cls(
            id=id,
            name=name,
            identifier=identifier,
            scopes=scopes,
            created_at=created_at,
            created_by_user_id=created_by_user_id,
            expires_at=expires_at,
            revoked_at=revoked_at,
            last_used_at=last_used_at,
            revision=revision,
            status=status,
            key_kind=key_kind,
            service_role=service_role,
            resource_grants=resource_grants,
            owner_user_id=owner_user_id,
        )

        return integration_key
