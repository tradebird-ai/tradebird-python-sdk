from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.key_request_status_status import KeyRequestStatusStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.key_configuration import KeyConfiguration


T = TypeVar("T", bound="KeyRequestStatus")


@_attrs_define
class KeyRequestStatus:
    """
    Attributes:
        id (UUID):
        configuration (KeyConfiguration):
        status (KeyRequestStatusStatus):
        expires_at (datetime.datetime):
        resulting_key_id (UUID | Unset):
    """

    id: UUID
    configuration: KeyConfiguration
    status: KeyRequestStatusStatus
    expires_at: datetime.datetime
    resulting_key_id: UUID | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        configuration = self.configuration.to_dict()

        status = self.status.value

        expires_at = self.expires_at.isoformat()

        resulting_key_id: str | Unset = UNSET
        if not isinstance(self.resulting_key_id, Unset):
            resulting_key_id = str(self.resulting_key_id)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "configuration": configuration,
                "status": status,
                "expires_at": expires_at,
            }
        )
        if resulting_key_id is not UNSET:
            field_dict["resulting_key_id"] = resulting_key_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.key_configuration import KeyConfiguration  # noqa: PLC0415

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        configuration = KeyConfiguration.from_dict(d.pop("configuration"))

        status = KeyRequestStatusStatus(d.pop("status"))

        expires_at = datetime.datetime.fromisoformat(d.pop("expires_at"))

        _resulting_key_id = d.pop("resulting_key_id", UNSET)
        resulting_key_id: UUID | Unset
        if isinstance(_resulting_key_id, Unset):
            resulting_key_id = UNSET
        else:
            resulting_key_id = UUID(_resulting_key_id)

        key_request_status = cls(
            id=id,
            configuration=configuration,
            status=status,
            expires_at=expires_at,
            resulting_key_id=resulting_key_id,
        )

        return key_request_status
