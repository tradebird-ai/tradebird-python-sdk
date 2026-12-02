from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

T = TypeVar("T", bound="WorkBuildHandoff")


@_attrs_define
class WorkBuildHandoff:
    """Private continuation into agent building. This is a proposed handoff, not evidence that a build started or authority
    to publish.

        Attributes:
            prompt (str):
            origin_conversation_id (UUID):
    """

    prompt: str
    origin_conversation_id: UUID

    def to_dict(self) -> dict[str, Any]:
        prompt = self.prompt

        origin_conversation_id = str(self.origin_conversation_id)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "prompt": prompt,
                "origin_conversation_id": origin_conversation_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        prompt = d.pop("prompt")

        origin_conversation_id = UUID(d.pop("origin_conversation_id"))

        work_build_handoff = cls(
            prompt=prompt,
            origin_conversation_id=origin_conversation_id,
        )

        return work_build_handoff
