from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="StartSupplierResearch")


@_attrs_define
class StartSupplierResearch:
    """
    Attributes:
        expected_draft_revision (str):
    """

    expected_draft_revision: str

    def to_dict(self) -> dict[str, Any]:
        expected_draft_revision = self.expected_draft_revision

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "expected_draft_revision": expected_draft_revision,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        expected_draft_revision = d.pop("expected_draft_revision")

        start_supplier_research = cls(
            expected_draft_revision=expected_draft_revision,
        )

        return start_supplier_research
