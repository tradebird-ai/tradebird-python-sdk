from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

T = TypeVar("T", bound="SupplierInquiryMessage")


@_attrs_define
class SupplierInquiryMessage:
    """
    Attributes:
        id (UUID):
        company_id (UUID):
        text (str):
    """

    id: UUID
    company_id: UUID
    text: str

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        company_id = str(self.company_id)

        text = self.text

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "company_id": company_id,
                "text": text,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        company_id = UUID(d.pop("company_id"))

        text = d.pop("text")

        supplier_inquiry_message = cls(
            id=id,
            company_id=company_id,
            text=text,
        )

        return supplier_inquiry_message
