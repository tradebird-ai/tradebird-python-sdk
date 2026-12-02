from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.account_deletion_confirmation_confirmation import (
    AccountDeletionConfirmationConfirmation,
)

T = TypeVar("T", bound="AccountDeletionConfirmation")


@_attrs_define
class AccountDeletionConfirmation:
    """
    Attributes:
        confirmation (AccountDeletionConfirmationConfirmation):
    """

    confirmation: AccountDeletionConfirmationConfirmation

    def to_dict(self) -> dict[str, Any]:
        confirmation = self.confirmation.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "confirmation": confirmation,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        confirmation = AccountDeletionConfirmationConfirmation(d.pop("confirmation"))

        account_deletion_confirmation = cls(
            confirmation=confirmation,
        )

        return account_deletion_confirmation
