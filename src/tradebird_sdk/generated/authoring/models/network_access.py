from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.network_access_requirement import NetworkAccessRequirement
from ..types import UNSET, Unset

T = TypeVar("T", bound="NetworkAccess")


@_attrs_define
class NetworkAccess:
    """Per-item buyer requirements in addition to current resource permissions. Qualified access requires a rule. Approved
    access requires an exact human grant and may also require a qualification rule. Caller claims never supply
    authority.

        Attributes:
            requirement (NetworkAccessRequirement):
            rule (str | Unset):
    """

    requirement: NetworkAccessRequirement
    rule: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        requirement = self.requirement.value

        rule = self.rule

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "requirement": requirement,
            }
        )
        if rule is not UNSET:
            field_dict["rule"] = rule

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        requirement = NetworkAccessRequirement(d.pop("requirement"))

        rule = d.pop("rule", UNSET)

        network_access = cls(
            requirement=requirement,
            rule=rule,
        )

        return network_access
