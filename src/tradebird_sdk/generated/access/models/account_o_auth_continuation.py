from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="AccountOAuthContinuation")


@_attrs_define
class AccountOAuthContinuation:
    """
    Attributes:
        external_auth_id (str):
        accepted (bool):
        terms_version (str):
        dpa_version (str):
    """

    external_auth_id: str
    accepted: bool
    terms_version: str
    dpa_version: str

    def to_dict(self) -> dict[str, Any]:
        external_auth_id = self.external_auth_id

        accepted = self.accepted

        terms_version = self.terms_version

        dpa_version = self.dpa_version

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "external_auth_id": external_auth_id,
                "accepted": accepted,
                "terms_version": terms_version,
                "dpa_version": dpa_version,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        external_auth_id = d.pop("external_auth_id")

        accepted = d.pop("accepted")

        terms_version = d.pop("terms_version")

        dpa_version = d.pop("dpa_version")

        account_o_auth_continuation = cls(
            external_auth_id=external_auth_id,
            accepted=accepted,
            terms_version=terms_version,
            dpa_version=dpa_version,
        )

        return account_o_auth_continuation
