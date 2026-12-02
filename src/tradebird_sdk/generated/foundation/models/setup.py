from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define

from ..models.connection_owner import ConnectionOwner
from ..models.setup_reconnect_method import SetupReconnectMethod
from ..models.setup_status import SetupStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="Setup")


@_attrs_define
class Setup:
    """
    Attributes:
        id (UUID):
        status (SetupStatus):
        owner (ConnectionOwner):
        connector (str):
        expires_at (datetime.datetime):
        reconnect_method (SetupReconnectMethod | Unset): Authentication method of the connection being reconnected.
        connection_id (UUID | Unset):
        capabilities (list[str] | Unset):
        editable (bool | Unset): Preferences can be changed by the initiator before authorization; reconnections retain
            their ownership.
    """

    id: UUID
    status: SetupStatus
    owner: ConnectionOwner
    connector: str
    expires_at: datetime.datetime
    reconnect_method: SetupReconnectMethod | Unset = UNSET
    connection_id: UUID | Unset = UNSET
    capabilities: list[str] | Unset = UNSET
    editable: bool | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        status = self.status.value

        owner = self.owner.value

        connector = self.connector

        expires_at = self.expires_at.isoformat()

        reconnect_method: str | Unset = UNSET
        if not isinstance(self.reconnect_method, Unset):
            reconnect_method = self.reconnect_method.value

        connection_id: str | Unset = UNSET
        if not isinstance(self.connection_id, Unset):
            connection_id = str(self.connection_id)

        capabilities: list[str] | Unset = UNSET
        if not isinstance(self.capabilities, Unset):
            capabilities = self.capabilities

        editable = self.editable

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "status": status,
                "owner": owner,
                "connector": connector,
                "expires_at": expires_at,
            }
        )
        if reconnect_method is not UNSET:
            field_dict["reconnect_method"] = reconnect_method
        if connection_id is not UNSET:
            field_dict["connection_id"] = connection_id
        if capabilities is not UNSET:
            field_dict["capabilities"] = capabilities
        if editable is not UNSET:
            field_dict["editable"] = editable

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        status = SetupStatus(d.pop("status"))

        owner = ConnectionOwner(d.pop("owner"))

        connector = d.pop("connector")

        expires_at = datetime.datetime.fromisoformat(d.pop("expires_at"))

        _reconnect_method = d.pop("reconnect_method", UNSET)
        reconnect_method: SetupReconnectMethod | Unset
        if isinstance(_reconnect_method, Unset):
            reconnect_method = UNSET
        else:
            reconnect_method = SetupReconnectMethod(_reconnect_method)

        _connection_id = d.pop("connection_id", UNSET)
        connection_id: UUID | Unset
        if isinstance(_connection_id, Unset):
            connection_id = UNSET
        else:
            connection_id = UUID(_connection_id)

        capabilities = cast(list[str], d.pop("capabilities", UNSET))

        editable = d.pop("editable", UNSET)

        setup = cls(
            id=id,
            status=status,
            owner=owner,
            connector=connector,
            expires_at=expires_at,
            reconnect_method=reconnect_method,
            connection_id=connection_id,
            capabilities=capabilities,
            editable=editable,
        )

        return setup
