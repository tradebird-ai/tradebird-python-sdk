from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.authoring_grant_input_level import AuthoringGrantInputLevel
from ..types import UNSET, Unset

T = TypeVar("T", bound="AuthoringGrantInput")


@_attrs_define
class AuthoringGrantInput:
    """
    Attributes:
        company (bool):
        level (AuthoringGrantInputLevel):
        user_id (UUID | Unset):
        group_id (UUID | Unset):
    """

    company: bool
    level: AuthoringGrantInputLevel
    user_id: UUID | Unset = UNSET
    group_id: UUID | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        company = self.company

        level = self.level.value

        user_id: str | Unset = UNSET
        if not isinstance(self.user_id, Unset):
            user_id = str(self.user_id)

        group_id: str | Unset = UNSET
        if not isinstance(self.group_id, Unset):
            group_id = str(self.group_id)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "company": company,
                "level": level,
            }
        )
        if user_id is not UNSET:
            field_dict["user_id"] = user_id
        if group_id is not UNSET:
            field_dict["group_id"] = group_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        company = d.pop("company")

        level = AuthoringGrantInputLevel(d.pop("level"))

        _user_id = d.pop("user_id", UNSET)
        user_id: UUID | Unset
        if isinstance(_user_id, Unset):
            user_id = UNSET
        else:
            user_id = UUID(_user_id)

        _group_id = d.pop("group_id", UNSET)
        group_id: UUID | Unset
        if isinstance(_group_id, Unset):
            group_id = UNSET
        else:
            group_id = UUID(_group_id)

        authoring_grant_input = cls(
            company=company,
            level=level,
            user_id=user_id,
            group_id=group_id,
        )

        return authoring_grant_input
