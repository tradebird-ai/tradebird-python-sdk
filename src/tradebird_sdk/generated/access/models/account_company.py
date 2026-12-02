from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.account_company_next_action import AccountCompanyNextAction

T = TypeVar("T", bound="AccountCompany")


@_attrs_define
class AccountCompany:
    """
    Attributes:
        id (UUID):
        name (str):
        slug (str):
        next_action (AccountCompanyNextAction): Reconnect using normal company consent before reading workspace data or
            sending inquiries. Company creation alone does not widen the current grant.
    """

    id: UUID
    name: str
    slug: str
    next_action: AccountCompanyNextAction

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        name = self.name

        slug = self.slug

        next_action = self.next_action.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "name": name,
                "slug": slug,
                "next_action": next_action,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        name = d.pop("name")

        slug = d.pop("slug")

        next_action = AccountCompanyNextAction(d.pop("next_action"))

        account_company = cls(
            id=id,
            name=name,
            slug=slug,
            next_action=next_action,
        )

        return account_company
