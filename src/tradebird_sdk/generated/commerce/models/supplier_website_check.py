from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.supplier_website_check_result import SupplierWebsiteCheckResult
from ..models.supplier_website_check_status import SupplierWebsiteCheckStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="SupplierWebsiteCheck")


@_attrs_define
class SupplierWebsiteCheck:
    """
    Attributes:
        id (UUID):
        page_url (str):
        status (SupplierWebsiteCheckStatus):
        page_result (SupplierWebsiteCheckResult):
        footer_result (SupplierWebsiteCheckResult):
        llms_result (SupplierWebsiteCheckResult):
        destination_available (bool):
        created_at (datetime.datetime):
        checked_at (datetime.datetime | Unset):
    """

    id: UUID
    page_url: str
    status: SupplierWebsiteCheckStatus
    page_result: SupplierWebsiteCheckResult
    footer_result: SupplierWebsiteCheckResult
    llms_result: SupplierWebsiteCheckResult
    destination_available: bool
    created_at: datetime.datetime
    checked_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        page_url = self.page_url

        status = self.status.value

        page_result = self.page_result.value

        footer_result = self.footer_result.value

        llms_result = self.llms_result.value

        destination_available = self.destination_available

        created_at = self.created_at.isoformat()

        checked_at: str | Unset = UNSET
        if not isinstance(self.checked_at, Unset):
            checked_at = self.checked_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "page_url": page_url,
                "status": status,
                "page_result": page_result,
                "footer_result": footer_result,
                "llms_result": llms_result,
                "destination_available": destination_available,
                "created_at": created_at,
            }
        )
        if checked_at is not UNSET:
            field_dict["checked_at"] = checked_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        page_url = d.pop("page_url")

        status = SupplierWebsiteCheckStatus(d.pop("status"))

        page_result = SupplierWebsiteCheckResult(d.pop("page_result"))

        footer_result = SupplierWebsiteCheckResult(d.pop("footer_result"))

        llms_result = SupplierWebsiteCheckResult(d.pop("llms_result"))

        destination_available = d.pop("destination_available")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        _checked_at = d.pop("checked_at", UNSET)
        checked_at: datetime.datetime | Unset
        if isinstance(_checked_at, Unset):
            checked_at = UNSET
        else:
            checked_at = datetime.datetime.fromisoformat(_checked_at)

        supplier_website_check = cls(
            id=id,
            page_url=page_url,
            status=status,
            page_result=page_result,
            footer_result=footer_result,
            llms_result=llms_result,
            destination_available=destination_available,
            created_at=created_at,
            checked_at=checked_at,
        )

        supplier_website_check.additional_properties = d
        return supplier_website_check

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
