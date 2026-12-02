from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define

from ..models.connection_owner import ConnectionOwner
from ..models.credential_location import CredentialLocation
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.direct_connection_details import DirectConnectionDetails
    from ..models.provider_permissions import ProviderPermissions


T = TypeVar("T", bound="Connection")


@_attrs_define
class Connection:
    """
    Attributes:
        id (UUID):
        owner (ConnectionOwner):
        connector (str):
        account_id (str):
        account_name (str):
        capabilities (list[str]):
        credential_location (CredentialLocation):
        revoked (bool):
        owner_user_id (UUID | Unset):
        direct (DirectConnectionDetails | Unset):
        provider_permissions (ProviderPermissions | Unset):
        company_use (bool | Unset):
        can_manage (bool | Unset):
    """

    id: UUID
    owner: ConnectionOwner
    connector: str
    account_id: str
    account_name: str
    capabilities: list[str]
    credential_location: CredentialLocation
    revoked: bool
    owner_user_id: UUID | Unset = UNSET
    direct: DirectConnectionDetails | Unset = UNSET
    provider_permissions: ProviderPermissions | Unset = UNSET
    company_use: bool | Unset = UNSET
    can_manage: bool | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        owner = self.owner.value

        connector = self.connector

        account_id = self.account_id

        account_name = self.account_name

        capabilities = self.capabilities

        credential_location = self.credential_location.value

        revoked = self.revoked

        owner_user_id: str | Unset = UNSET
        if not isinstance(self.owner_user_id, Unset):
            owner_user_id = str(self.owner_user_id)

        direct: dict[str, Any] | Unset = UNSET
        if not isinstance(self.direct, Unset):
            direct = self.direct.to_dict()

        provider_permissions: dict[str, Any] | Unset = UNSET
        if not isinstance(self.provider_permissions, Unset):
            provider_permissions = self.provider_permissions.to_dict()

        company_use = self.company_use

        can_manage = self.can_manage

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "owner": owner,
                "connector": connector,
                "account_id": account_id,
                "account_name": account_name,
                "capabilities": capabilities,
                "credential_location": credential_location,
                "revoked": revoked,
            }
        )
        if owner_user_id is not UNSET:
            field_dict["owner_user_id"] = owner_user_id
        if direct is not UNSET:
            field_dict["direct"] = direct
        if provider_permissions is not UNSET:
            field_dict["provider_permissions"] = provider_permissions
        if company_use is not UNSET:
            field_dict["company_use"] = company_use
        if can_manage is not UNSET:
            field_dict["can_manage"] = can_manage

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.direct_connection_details import DirectConnectionDetails  # noqa: PLC0415
        from ..models.provider_permissions import ProviderPermissions  # noqa: PLC0415

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        owner = ConnectionOwner(d.pop("owner"))

        connector = d.pop("connector")

        account_id = d.pop("account_id")

        account_name = d.pop("account_name")

        capabilities = cast(list[str], d.pop("capabilities"))

        credential_location = CredentialLocation(d.pop("credential_location"))

        revoked = d.pop("revoked")

        _owner_user_id = d.pop("owner_user_id", UNSET)
        owner_user_id: UUID | Unset
        if isinstance(_owner_user_id, Unset):
            owner_user_id = UNSET
        else:
            owner_user_id = UUID(_owner_user_id)

        _direct = d.pop("direct", UNSET)
        direct: DirectConnectionDetails | Unset
        if isinstance(_direct, Unset):
            direct = UNSET
        else:
            direct = DirectConnectionDetails.from_dict(_direct)

        _provider_permissions = d.pop("provider_permissions", UNSET)
        provider_permissions: ProviderPermissions | Unset
        if isinstance(_provider_permissions, Unset):
            provider_permissions = UNSET
        else:
            provider_permissions = ProviderPermissions.from_dict(_provider_permissions)

        company_use = d.pop("company_use", UNSET)

        can_manage = d.pop("can_manage", UNSET)

        connection = cls(
            id=id,
            owner=owner,
            connector=connector,
            account_id=account_id,
            account_name=account_name,
            capabilities=capabilities,
            credential_location=credential_location,
            revoked=revoked,
            owner_user_id=owner_user_id,
            direct=direct,
            provider_permissions=provider_permissions,
            company_use=company_use,
            can_manage=can_manage,
        )

        return connection
