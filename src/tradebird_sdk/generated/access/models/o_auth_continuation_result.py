from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="OAuthContinuationResult")


@_attrs_define
class OAuthContinuationResult:
    """
    Attributes:
        redirect_url (str):
    """

    redirect_url: str

    def to_dict(self) -> dict[str, Any]:
        redirect_url = self.redirect_url

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "redirect_url": redirect_url,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        redirect_url = d.pop("redirect_url")

        o_auth_continuation_result = cls(
            redirect_url=redirect_url,
        )

        return o_auth_continuation_result
