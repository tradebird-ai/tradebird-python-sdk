from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.coding_auth_status_state import CodingAuthStatusState
from ..types import UNSET, Unset

T = TypeVar("T", bound="CodingAuthStatus")


@_attrs_define
class CodingAuthStatus:
    """
    Attributes:
        state (CodingAuthStatusState):
        code_required (bool):
        provider_url (str | Unset):
    """

    state: CodingAuthStatusState
    code_required: bool
    provider_url: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        state = self.state.value

        code_required = self.code_required

        provider_url = self.provider_url

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "state": state,
                "code_required": code_required,
            }
        )
        if provider_url is not UNSET:
            field_dict["provider_url"] = provider_url

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        state = CodingAuthStatusState(d.pop("state"))

        code_required = d.pop("code_required")

        provider_url = d.pop("provider_url", UNSET)

        coding_auth_status = cls(
            state=state,
            code_required=code_required,
            provider_url=provider_url,
        )

        return coding_auth_status
