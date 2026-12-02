from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="SandboxEnable")


@_attrs_define
class SandboxEnable:
    """
    Attributes:
        owner_user_id (UUID | Unset): Initial sandbox owner. Defaults to the authenticated person. Required for company
            service keys; the selected person must currently administer the Live workspace.
    """

    owner_user_id: UUID | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        owner_user_id: str | Unset = UNSET
        if not isinstance(self.owner_user_id, Unset):
            owner_user_id = str(self.owner_user_id)

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if owner_user_id is not UNSET:
            field_dict["owner_user_id"] = owner_user_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _owner_user_id = d.pop("owner_user_id", UNSET)
        owner_user_id: UUID | Unset
        if isinstance(_owner_user_id, Unset):
            owner_user_id = UNSET
        else:
            owner_user_id = UUID(_owner_user_id)

        sandbox_enable = cls(
            owner_user_id=owner_user_id,
        )

        return sandbox_enable
