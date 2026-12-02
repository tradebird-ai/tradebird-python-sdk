from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.account_deletion_request import AccountDeletionRequest


T = TypeVar("T", bound="BrowserAccountDeletionDetails")


@_attrs_define
class BrowserAccountDeletionDetails:
    """
    Attributes:
        request (AccountDeletionRequest):
        account_email (str):
    """

    request: AccountDeletionRequest
    account_email: str

    def to_dict(self) -> dict[str, Any]:
        request = self.request.to_dict()

        account_email = self.account_email

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "request": request,
                "account_email": account_email,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.account_deletion_request import AccountDeletionRequest  # noqa: PLC0415

        d = dict(src_dict)
        request = AccountDeletionRequest.from_dict(d.pop("request"))

        account_email = d.pop("account_email")

        browser_account_deletion_details = cls(
            request=request,
            account_email=account_email,
        )

        return browser_account_deletion_details
