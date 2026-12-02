from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.authoring_grant_level import AuthoringGrantLevel
from ..types import UNSET, Unset

T = TypeVar("T", bound="AuthoringGrant")


@_attrs_define
class AuthoringGrant:
    """
    Attributes:
        id (UUID):
        company (bool):
        level (AuthoringGrantLevel):
        user_id (UUID | Unset):
        group_id (UUID | Unset):
    """

    id: UUID
    company: bool
    level: AuthoringGrantLevel
    user_id: UUID | Unset = UNSET
    group_id: UUID | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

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
                "id": id,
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
        id = UUID(d.pop("id"))

        company = d.pop("company")

        level = AuthoringGrantLevel(d.pop("level"))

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

        authoring_grant = cls(
            id=id,
            company=company,
            level=level,
            user_id=user_id,
            group_id=group_id,
        )

        return authoring_grant
