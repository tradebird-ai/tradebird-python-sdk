from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.marketplace_company_removal_status import MarketplaceCompanyRemovalStatus

T = TypeVar("T", bound="MarketplaceCompanyRemoval")


@_attrs_define
class MarketplaceCompanyRemoval:
    """
    Attributes:
        id (UUID):
        status (MarketplaceCompanyRemovalStatus):
        verification_expires_at (datetime.datetime):
        verified_at (datetime.datetime | None):
        applied_at (datetime.datetime | None):
    """

    id: UUID
    status: MarketplaceCompanyRemovalStatus
    verification_expires_at: datetime.datetime
    verified_at: datetime.datetime | None
    applied_at: datetime.datetime | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        status = self.status.value

        verification_expires_at = self.verification_expires_at.isoformat()

        verified_at: None | str
        if isinstance(self.verified_at, datetime.datetime):
            verified_at = self.verified_at.isoformat()
        else:
            verified_at = self.verified_at

        applied_at: None | str
        if isinstance(self.applied_at, datetime.datetime):
            applied_at = self.applied_at.isoformat()
        else:
            applied_at = self.applied_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "status": status,
                "verificationExpiresAt": verification_expires_at,
                "verifiedAt": verified_at,
                "appliedAt": applied_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        status = MarketplaceCompanyRemovalStatus(d.pop("status"))

        verification_expires_at = datetime.datetime.fromisoformat(d.pop("verificationExpiresAt"))

        def _parse_verified_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                verified_at_type_0 = datetime.datetime.fromisoformat(data)

                return verified_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        verified_at = _parse_verified_at(d.pop("verifiedAt"))

        def _parse_applied_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                applied_at_type_0 = datetime.datetime.fromisoformat(data)

                return applied_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        applied_at = _parse_applied_at(d.pop("appliedAt"))

        marketplace_company_removal = cls(
            id=id,
            status=status,
            verification_expires_at=verification_expires_at,
            verified_at=verified_at,
            applied_at=applied_at,
        )

        marketplace_company_removal.additional_properties = d
        return marketplace_company_removal

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
