from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="SupplierInquiryReply")


@_attrs_define
class SupplierInquiryReply:
    """
    Attributes:
        message (str):
        request_key (str):
        share_contact (bool | Unset): Explicitly share the originating buyer contact. May be used with an empty message.
    """

    message: str
    request_key: str
    share_contact: bool | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        message = self.message

        request_key = self.request_key

        share_contact = self.share_contact

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "message": message,
                "request_key": request_key,
            }
        )
        if share_contact is not UNSET:
            field_dict["share_contact"] = share_contact

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        message = d.pop("message")

        request_key = d.pop("request_key")

        share_contact = d.pop("share_contact", UNSET)

        supplier_inquiry_reply = cls(
            message=message,
            request_key=request_key,
            share_contact=share_contact,
        )

        return supplier_inquiry_reply
