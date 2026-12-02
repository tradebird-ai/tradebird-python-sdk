from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define

from ..models.connection_owner import ConnectionOwner
from ..models.credential_location import CredentialLocation
from ..types import UNSET, Unset

T = TypeVar("T", bound="SetupRequest")


@_attrs_define
class SetupRequest:
    """
    Attributes:
        owner (ConnectionOwner):
        connector (str):
        capabilities (list[str]):
        credential_location (CredentialLocation):
        reconnect_id (UUID | Unset):
    """

    owner: ConnectionOwner
    connector: str
    capabilities: list[str]
    credential_location: CredentialLocation
    reconnect_id: UUID | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        owner = self.owner.value

        connector = self.connector

        capabilities = self.capabilities

        credential_location = self.credential_location.value

        reconnect_id: str | Unset = UNSET
        if not isinstance(self.reconnect_id, Unset):
            reconnect_id = str(self.reconnect_id)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "owner": owner,
                "connector": connector,
                "capabilities": capabilities,
                "credential_location": credential_location,
            }
        )
        if reconnect_id is not UNSET:
            field_dict["reconnect_id"] = reconnect_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        owner = ConnectionOwner(d.pop("owner"))

        connector = d.pop("connector")

        capabilities = cast(list[str], d.pop("capabilities"))

        credential_location = CredentialLocation(d.pop("credential_location"))

        _reconnect_id = d.pop("reconnect_id", UNSET)
        reconnect_id: UUID | Unset
        if isinstance(_reconnect_id, Unset):
            reconnect_id = UNSET
        else:
            reconnect_id = UUID(_reconnect_id)

        setup_request = cls(
            owner=owner,
            connector=connector,
            capabilities=capabilities,
            credential_location=credential_location,
            reconnect_id=reconnect_id,
        )

        return setup_request
