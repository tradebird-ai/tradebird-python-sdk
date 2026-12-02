from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="WorkObservation")


@_attrs_define
class WorkObservation:
    """
    Attributes:
        issue_key (str):
        description (str):
    """

    issue_key: str
    description: str

    def to_dict(self) -> dict[str, Any]:
        issue_key = self.issue_key

        description = self.description

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "issue_key": issue_key,
                "description": description,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        issue_key = d.pop("issue_key")

        description = d.pop("description")

        work_observation = cls(
            issue_key=issue_key,
            description=description,
        )

        return work_observation
