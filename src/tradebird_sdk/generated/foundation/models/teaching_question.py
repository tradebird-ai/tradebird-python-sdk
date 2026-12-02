from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.teaching_question_choices_item import TeachingQuestionChoicesItem


T = TypeVar("T", bound="TeachingQuestion")


@_attrs_define
class TeachingQuestion:
    """
    Attributes:
        id (str):
        prompt (str):
        choices (list[TeachingQuestionChoicesItem]):
    """

    id: str
    prompt: str
    choices: list[TeachingQuestionChoicesItem]

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        prompt = self.prompt

        choices = []
        for choices_item_data in self.choices:
            choices_item = choices_item_data.to_dict()
            choices.append(choices_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "prompt": prompt,
                "choices": choices,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.teaching_question_choices_item import (
            TeachingQuestionChoicesItem,  # noqa: PLC0415
        )

        d = dict(src_dict)
        id = d.pop("id")

        prompt = d.pop("prompt")

        choices = []
        _choices = d.pop("choices")
        for choices_item_data in _choices:
            choices_item = TeachingQuestionChoicesItem.from_dict(choices_item_data)

            choices.append(choices_item)

        teaching_question = cls(
            id=id,
            prompt=prompt,
            choices=choices,
        )

        return teaching_question
