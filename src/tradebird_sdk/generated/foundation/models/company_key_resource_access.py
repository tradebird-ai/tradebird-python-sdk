from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.company_key_resource_access_access_level import CompanyKeyResourceAccessAccessLevel
from ..types import UNSET, Unset

T = TypeVar("T", bound="CompanyKeyResourceAccess")


@_attrs_define
class CompanyKeyResourceAccess:
    """
    Attributes:
        key_id (UUID):
        access_level (CompanyKeyResourceAccessAccessLevel):
        name (str | Unset):
    """

    key_id: UUID
    access_level: CompanyKeyResourceAccessAccessLevel
    name: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        key_id = str(self.key_id)

        access_level = self.access_level.value

        name = self.name

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "key_id": key_id,
                "access_level": access_level,
            }
        )
        if name is not UNSET:
            field_dict["name"] = name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        key_id = UUID(d.pop("key_id"))

        access_level = CompanyKeyResourceAccessAccessLevel(d.pop("access_level"))

        name = d.pop("name", UNSET)

        company_key_resource_access = cls(
            key_id=key_id,
            access_level=access_level,
            name=name,
        )

        return company_key_resource_access
