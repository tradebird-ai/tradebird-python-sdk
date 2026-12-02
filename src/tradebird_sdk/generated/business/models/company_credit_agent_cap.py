from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="CompanyCreditAgentCap")


@_attrs_define
class CompanyCreditAgentCap:
    """
    Attributes:
        cap_microcredits (int | None):
    """

    cap_microcredits: int | None

    def to_dict(self) -> dict[str, Any]:
        cap_microcredits: int | None
        cap_microcredits = self.cap_microcredits

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "cap_microcredits": cap_microcredits,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_cap_microcredits(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        cap_microcredits = _parse_cap_microcredits(d.pop("cap_microcredits"))

        company_credit_agent_cap = cls(
            cap_microcredits=cap_microcredits,
        )

        return company_credit_agent_cap
