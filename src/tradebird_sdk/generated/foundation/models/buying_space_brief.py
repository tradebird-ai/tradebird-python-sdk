from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="BuyingSpaceBrief")


@_attrs_define
class BuyingSpaceBrief:
    """
    Attributes:
        summary (str | Unset):
        specifications (str | Unset):
        quantity (str | Unset):
        delivery (str | Unset):
        budget (str | Unset):
        evaluation_criteria (str | Unset):
        notes (str | Unset):
    """

    summary: str | Unset = UNSET
    specifications: str | Unset = UNSET
    quantity: str | Unset = UNSET
    delivery: str | Unset = UNSET
    budget: str | Unset = UNSET
    evaluation_criteria: str | Unset = UNSET
    notes: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        summary = self.summary

        specifications = self.specifications

        quantity = self.quantity

        delivery = self.delivery

        budget = self.budget

        evaluation_criteria = self.evaluation_criteria

        notes = self.notes

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if summary is not UNSET:
            field_dict["summary"] = summary
        if specifications is not UNSET:
            field_dict["specifications"] = specifications
        if quantity is not UNSET:
            field_dict["quantity"] = quantity
        if delivery is not UNSET:
            field_dict["delivery"] = delivery
        if budget is not UNSET:
            field_dict["budget"] = budget
        if evaluation_criteria is not UNSET:
            field_dict["evaluation_criteria"] = evaluation_criteria
        if notes is not UNSET:
            field_dict["notes"] = notes

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        summary = d.pop("summary", UNSET)

        specifications = d.pop("specifications", UNSET)

        quantity = d.pop("quantity", UNSET)

        delivery = d.pop("delivery", UNSET)

        budget = d.pop("budget", UNSET)

        evaluation_criteria = d.pop("evaluation_criteria", UNSET)

        notes = d.pop("notes", UNSET)

        buying_space_brief = cls(
            summary=summary,
            specifications=specifications,
            quantity=quantity,
            delivery=delivery,
            budget=budget,
            evaluation_criteria=evaluation_criteria,
            notes=notes,
        )

        return buying_space_brief
