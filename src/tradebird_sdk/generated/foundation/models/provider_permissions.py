from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.provider_permissions_status import ProviderPermissionsStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="ProviderPermissions")


@_attrs_define
class ProviderPermissions:
    """
    Attributes:
        status (ProviderPermissionsStatus):
        scopes (list[str]):
        verified_at (datetime.datetime | Unset):
    """

    status: ProviderPermissionsStatus
    scopes: list[str]
    verified_at: datetime.datetime | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        status = self.status.value

        scopes = self.scopes

        verified_at: str | Unset = UNSET
        if not isinstance(self.verified_at, Unset):
            verified_at = self.verified_at.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "status": status,
                "scopes": scopes,
            }
        )
        if verified_at is not UNSET:
            field_dict["verified_at"] = verified_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        status = ProviderPermissionsStatus(d.pop("status"))

        scopes = cast(list[str], d.pop("scopes"))

        _verified_at = d.pop("verified_at", UNSET)
        verified_at: datetime.datetime | Unset
        if isinstance(_verified_at, Unset):
            verified_at = UNSET
        else:
            verified_at = datetime.datetime.fromisoformat(_verified_at)

        provider_permissions = cls(
            status=status,
            scopes=scopes,
            verified_at=verified_at,
        )

        return provider_permissions
