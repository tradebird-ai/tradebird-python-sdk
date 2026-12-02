from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

T = TypeVar("T", bound="UnpublishAgent")


@_attrs_define
class UnpublishAgent:
    """
    Attributes:
        expected_revision_id (UUID):
    """

    expected_revision_id: UUID

    def to_dict(self) -> dict[str, Any]:
        expected_revision_id = str(self.expected_revision_id)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "expected_revision_id": expected_revision_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        expected_revision_id = UUID(d.pop("expected_revision_id"))

        unpublish_agent = cls(
            expected_revision_id=expected_revision_id,
        )

        return unpublish_agent
