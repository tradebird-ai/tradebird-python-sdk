from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.apply_supplier_research_fields_item import ApplySupplierResearchFieldsItem

T = TypeVar("T", bound="ApplySupplierResearch")


@_attrs_define
class ApplySupplierResearch:
    """
    Attributes:
        expected_draft_revision (str):
        fields (list[ApplySupplierResearchFieldsItem]):
    """

    expected_draft_revision: str
    fields: list[ApplySupplierResearchFieldsItem]

    def to_dict(self) -> dict[str, Any]:
        expected_draft_revision = self.expected_draft_revision

        fields = []
        for fields_item_data in self.fields:
            fields_item = fields_item_data.value
            fields.append(fields_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "expected_draft_revision": expected_draft_revision,
                "fields": fields,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        expected_draft_revision = d.pop("expected_draft_revision")

        fields = []
        _fields = d.pop("fields")
        for fields_item_data in _fields:
            fields_item = ApplySupplierResearchFieldsItem(fields_item_data)

            fields.append(fields_item)

        apply_supplier_research = cls(
            expected_draft_revision=expected_draft_revision,
            fields=fields,
        )

        return apply_supplier_research
