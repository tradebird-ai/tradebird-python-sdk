from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

T = TypeVar("T", bound="DelegationReference")


@_attrs_define
class DelegationReference:
    """Reference only; A3 owns atomic child creation and parent waits.

    Attributes:
        parent_work_id (UUID):
        child_work_id (UUID):
    """

    parent_work_id: UUID
    child_work_id: UUID

    def to_dict(self) -> dict[str, Any]:
        parent_work_id = str(self.parent_work_id)

        child_work_id = str(self.child_work_id)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "parent_work_id": parent_work_id,
                "child_work_id": child_work_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        parent_work_id = UUID(d.pop("parent_work_id"))

        child_work_id = UUID(d.pop("child_work_id"))

        delegation_reference = cls(
            parent_work_id=parent_work_id,
            child_work_id=child_work_id,
        )

        return delegation_reference
