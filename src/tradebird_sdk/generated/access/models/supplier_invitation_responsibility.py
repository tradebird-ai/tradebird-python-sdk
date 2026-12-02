from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

T = TypeVar("T", bound="SupplierInvitationResponsibility")


@_attrs_define
class SupplierInvitationResponsibility:
    """
    Attributes:
        responsible_user_id (UUID):
    """

    responsible_user_id: UUID

    def to_dict(self) -> dict[str, Any]:
        responsible_user_id = str(self.responsible_user_id)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "responsible_user_id": responsible_user_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        responsible_user_id = UUID(d.pop("responsible_user_id"))

        supplier_invitation_responsibility = cls(
            responsible_user_id=responsible_user_id,
        )

        return supplier_invitation_responsibility
