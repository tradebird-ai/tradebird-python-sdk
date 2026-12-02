from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="CompanyCreditPublicAgent")


@_attrs_define
class CompanyCreditPublicAgent:
    """
    Attributes:
        agent_id (UUID):
        name (str):
        cap_microcredits (int | None):
        used_microcredits (int):
        reserved_microcredits (int):
    """

    agent_id: UUID
    name: str
    cap_microcredits: int | None
    used_microcredits: int
    reserved_microcredits: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        agent_id = str(self.agent_id)

        name = self.name

        cap_microcredits: int | None
        cap_microcredits = self.cap_microcredits

        used_microcredits = self.used_microcredits

        reserved_microcredits = self.reserved_microcredits

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "agent_id": agent_id,
                "name": name,
                "cap_microcredits": cap_microcredits,
                "used_microcredits": used_microcredits,
                "reserved_microcredits": reserved_microcredits,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        agent_id = UUID(d.pop("agent_id"))

        name = d.pop("name")

        def _parse_cap_microcredits(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        cap_microcredits = _parse_cap_microcredits(d.pop("cap_microcredits"))

        used_microcredits = d.pop("used_microcredits")

        reserved_microcredits = d.pop("reserved_microcredits")

        company_credit_public_agent = cls(
            agent_id=agent_id,
            name=name,
            cap_microcredits=cap_microcredits,
            used_microcredits=used_microcredits,
            reserved_microcredits=reserved_microcredits,
        )

        company_credit_public_agent.additional_properties = d
        return company_credit_public_agent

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
