from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="AuthoringUsage")


@_attrs_define
class AuthoringUsage:
    """Administrator-only lifetime engineering counters. Request elapsed time includes waiting. Placement lifetime includes
    suspended storage and uncertain creation; it is not billable compute or an invoice. Provider metering is qualified
    separately.

        Attributes:
            coding_active_milliseconds (int):
            coding_elapsed_milliseconds (int):
            build_elapsed_milliseconds (int):
            uncertain_placements (int):
            retained_placements (int):
            placement_lifetime_milliseconds (int):
    """

    coding_active_milliseconds: int
    coding_elapsed_milliseconds: int
    build_elapsed_milliseconds: int
    uncertain_placements: int
    retained_placements: int
    placement_lifetime_milliseconds: int

    def to_dict(self) -> dict[str, Any]:
        coding_active_milliseconds = self.coding_active_milliseconds

        coding_elapsed_milliseconds = self.coding_elapsed_milliseconds

        build_elapsed_milliseconds = self.build_elapsed_milliseconds

        uncertain_placements = self.uncertain_placements

        retained_placements = self.retained_placements

        placement_lifetime_milliseconds = self.placement_lifetime_milliseconds

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "coding_active_milliseconds": coding_active_milliseconds,
                "coding_elapsed_milliseconds": coding_elapsed_milliseconds,
                "build_elapsed_milliseconds": build_elapsed_milliseconds,
                "uncertain_placements": uncertain_placements,
                "retained_placements": retained_placements,
                "placement_lifetime_milliseconds": placement_lifetime_milliseconds,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        coding_active_milliseconds = d.pop("coding_active_milliseconds")

        coding_elapsed_milliseconds = d.pop("coding_elapsed_milliseconds")

        build_elapsed_milliseconds = d.pop("build_elapsed_milliseconds")

        uncertain_placements = d.pop("uncertain_placements")

        retained_placements = d.pop("retained_placements")

        placement_lifetime_milliseconds = d.pop("placement_lifetime_milliseconds")

        authoring_usage = cls(
            coding_active_milliseconds=coding_active_milliseconds,
            coding_elapsed_milliseconds=coding_elapsed_milliseconds,
            build_elapsed_milliseconds=build_elapsed_milliseconds,
            uncertain_placements=uncertain_placements,
            retained_placements=retained_placements,
            placement_lifetime_milliseconds=placement_lifetime_milliseconds,
        )

        return authoring_usage
