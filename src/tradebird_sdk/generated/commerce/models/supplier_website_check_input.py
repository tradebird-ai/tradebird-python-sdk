from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="SupplierWebsiteCheckInput")


@_attrs_define
class SupplierWebsiteCheckInput:
    """
    Attributes:
        request_key (str):
        page_url (str):
    """

    request_key: str
    page_url: str

    def to_dict(self) -> dict[str, Any]:
        request_key = self.request_key

        page_url = self.page_url

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "request_key": request_key,
                "page_url": page_url,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        request_key = d.pop("request_key")

        page_url = d.pop("page_url")

        supplier_website_check_input = cls(
            request_key=request_key,
            page_url=page_url,
        )

        return supplier_website_check_input
