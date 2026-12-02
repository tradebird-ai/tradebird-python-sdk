from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.buying_space_context_section import BuyingSpaceContextSection
    from ..models.buying_space_decision_context import BuyingSpaceDecisionContext
    from ..models.buying_space_next_step import BuyingSpaceNextStep


T = TypeVar("T", bound="BuyingSpaceContext")


@_attrs_define
class BuyingSpaceContext:
    """
    Attributes:
        need (BuyingSpaceContextSection):
        next_steps (list[BuyingSpaceNextStep]):
        options (BuyingSpaceContextSection):
        sellers (BuyingSpaceContextSection):
        sessions (BuyingSpaceContextSection):
        open_questions (BuyingSpaceContextSection):
        files (BuyingSpaceContextSection):
        decision (BuyingSpaceDecisionContext):
    """

    need: BuyingSpaceContextSection
    next_steps: list[BuyingSpaceNextStep]
    options: BuyingSpaceContextSection
    sellers: BuyingSpaceContextSection
    sessions: BuyingSpaceContextSection
    open_questions: BuyingSpaceContextSection
    files: BuyingSpaceContextSection
    decision: BuyingSpaceDecisionContext
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        need = self.need.to_dict()

        next_steps = []
        for next_steps_item_data in self.next_steps:
            next_steps_item = next_steps_item_data.to_dict()
            next_steps.append(next_steps_item)

        options = self.options.to_dict()

        sellers = self.sellers.to_dict()

        sessions = self.sessions.to_dict()

        open_questions = self.open_questions.to_dict()

        files = self.files.to_dict()

        decision = self.decision.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "need": need,
                "next_steps": next_steps,
                "options": options,
                "sellers": sellers,
                "sessions": sessions,
                "open_questions": open_questions,
                "files": files,
                "decision": decision,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.buying_space_context_section import BuyingSpaceContextSection  # noqa: PLC0415
        from ..models.buying_space_decision_context import (
            BuyingSpaceDecisionContext,  # noqa: PLC0415
        )
        from ..models.buying_space_next_step import BuyingSpaceNextStep  # noqa: PLC0415

        d = dict(src_dict)
        need = BuyingSpaceContextSection.from_dict(d.pop("need"))

        next_steps = []
        _next_steps = d.pop("next_steps")
        for next_steps_item_data in _next_steps:
            next_steps_item = BuyingSpaceNextStep.from_dict(next_steps_item_data)

            next_steps.append(next_steps_item)

        options = BuyingSpaceContextSection.from_dict(d.pop("options"))

        sellers = BuyingSpaceContextSection.from_dict(d.pop("sellers"))

        sessions = BuyingSpaceContextSection.from_dict(d.pop("sessions"))

        open_questions = BuyingSpaceContextSection.from_dict(d.pop("open_questions"))

        files = BuyingSpaceContextSection.from_dict(d.pop("files"))

        decision = BuyingSpaceDecisionContext.from_dict(d.pop("decision"))

        buying_space_context = cls(
            need=need,
            next_steps=next_steps,
            options=options,
            sellers=sellers,
            sessions=sessions,
            open_questions=open_questions,
            files=files,
            decision=decision,
        )

        buying_space_context.additional_properties = d
        return buying_space_context

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
