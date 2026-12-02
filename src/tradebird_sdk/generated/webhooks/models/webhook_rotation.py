from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="WebhookRotation")


@_attrs_define
class WebhookRotation:
    """
    Attributes:
        immediate (bool):
        claiming_user_id (UUID | Unset): Current workspace administrator who will claim the signing secret in the
            browser. Required for company service keys; defaults to the authenticated person.
    """

    immediate: bool
    claiming_user_id: UUID | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        immediate = self.immediate

        claiming_user_id: str | Unset = UNSET
        if not isinstance(self.claiming_user_id, Unset):
            claiming_user_id = str(self.claiming_user_id)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "immediate": immediate,
            }
        )
        if claiming_user_id is not UNSET:
            field_dict["claiming_user_id"] = claiming_user_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        immediate = d.pop("immediate")

        _claiming_user_id = d.pop("claiming_user_id", UNSET)
        claiming_user_id: UUID | Unset
        if isinstance(_claiming_user_id, Unset):
            claiming_user_id = UNSET
        else:
            claiming_user_id = UUID(_claiming_user_id)

        webhook_rotation = cls(
            immediate=immediate,
            claiming_user_id=claiming_user_id,
        )

        return webhook_rotation
