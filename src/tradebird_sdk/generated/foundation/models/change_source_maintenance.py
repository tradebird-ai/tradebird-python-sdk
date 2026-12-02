from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.change_source_maintenance_action import ChangeSourceMaintenanceAction

T = TypeVar("T", bound="ChangeSourceMaintenance")


@_attrs_define
class ChangeSourceMaintenance:
    """
    Attributes:
        expected_revision (int):
        action (ChangeSourceMaintenanceAction):
    """

    expected_revision: int
    action: ChangeSourceMaintenanceAction

    def to_dict(self) -> dict[str, Any]:
        expected_revision = self.expected_revision

        action = self.action.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "expected_revision": expected_revision,
                "action": action,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        expected_revision = d.pop("expected_revision")

        action = ChangeSourceMaintenanceAction(d.pop("action"))

        change_source_maintenance = cls(
            expected_revision=expected_revision,
            action=action,
        )

        return change_source_maintenance
