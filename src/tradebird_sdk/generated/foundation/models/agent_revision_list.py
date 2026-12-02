from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.agent_revision import AgentRevision


T = TypeVar("T", bound="AgentRevisionList")


@_attrs_define
class AgentRevisionList:
    """
    Attributes:
        data (list[AgentRevision]):
        next_before_number (int | Unset): Use as before_number for the next page; omitted after the final page.
    """

    data: list[AgentRevision]
    next_before_number: int | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        data = []
        for data_item_data in self.data:
            data_item = data_item_data.to_dict()
            data.append(data_item)

        next_before_number = self.next_before_number

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "data": data,
            }
        )
        if next_before_number is not UNSET:
            field_dict["next_before_number"] = next_before_number

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.agent_revision import AgentRevision  # noqa: PLC0415

        d = dict(src_dict)
        data = []
        _data = d.pop("data")
        for data_item_data in _data:
            data_item = AgentRevision.from_dict(data_item_data)

            data.append(data_item)

        next_before_number = d.pop("next_before_number", UNSET)

        agent_revision_list = cls(
            data=data,
            next_before_number=next_before_number,
        )

        return agent_revision_list
