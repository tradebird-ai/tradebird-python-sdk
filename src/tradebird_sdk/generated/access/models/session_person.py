from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.session_person_role import SessionPersonRole

T = TypeVar("T", bound="SessionPerson")


@_attrs_define
class SessionPerson:
    """
    Attributes:
        user_id (UUID):
        tenant_id (UUID):
        name (str):
        role (SessionPersonRole):
    """

    user_id: UUID
    tenant_id: UUID
    name: str
    role: SessionPersonRole
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        user_id = str(self.user_id)

        tenant_id = str(self.tenant_id)

        name = self.name

        role = self.role.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "user_id": user_id,
                "tenant_id": tenant_id,
                "name": name,
                "role": role,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        user_id = UUID(d.pop("user_id"))

        tenant_id = UUID(d.pop("tenant_id"))

        name = d.pop("name")

        role = SessionPersonRole(d.pop("role"))

        session_person = cls(
            user_id=user_id,
            tenant_id=tenant_id,
            name=name,
            role=role,
        )

        session_person.additional_properties = d
        return session_person

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
