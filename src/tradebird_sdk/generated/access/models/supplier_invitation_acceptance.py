from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="SupplierInvitationAcceptance")


@_attrs_define
class SupplierInvitationAcceptance:
    """
    Attributes:
        token (str):
        responsible_user_id (UUID | Unset): Required for a company service key; an explicit current colleague, separate
            from the authenticated actor.
    """

    token: str
    responsible_user_id: UUID | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        token = self.token

        responsible_user_id: str | Unset = UNSET
        if not isinstance(self.responsible_user_id, Unset):
            responsible_user_id = str(self.responsible_user_id)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "token": token,
            }
        )
        if responsible_user_id is not UNSET:
            field_dict["responsible_user_id"] = responsible_user_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        token = d.pop("token")

        _responsible_user_id = d.pop("responsible_user_id", UNSET)
        responsible_user_id: UUID | Unset
        if isinstance(_responsible_user_id, Unset):
            responsible_user_id = UNSET
        else:
            responsible_user_id = UUID(_responsible_user_id)

        supplier_invitation_acceptance = cls(
            token=token,
            responsible_user_id=responsible_user_id,
        )

        return supplier_invitation_acceptance
