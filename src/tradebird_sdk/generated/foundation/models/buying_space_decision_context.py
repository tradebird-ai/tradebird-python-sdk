from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.buying_space_decision_context_status import BuyingSpaceDecisionContextStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="BuyingSpaceDecisionContext")


@_attrs_define
class BuyingSpaceDecisionContext:
    """
    Attributes:
        status (BuyingSpaceDecisionContextStatus):
        summary (None | str | Unset):
        awarded_session_id (None | Unset | UUID):
    """

    status: BuyingSpaceDecisionContextStatus
    summary: None | str | Unset = UNSET
    awarded_session_id: None | Unset | UUID = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        status = self.status.value

        summary: None | str | Unset
        if isinstance(self.summary, Unset):
            summary = UNSET
        else:
            summary = self.summary

        awarded_session_id: None | str | Unset
        if isinstance(self.awarded_session_id, Unset):
            awarded_session_id = UNSET
        elif isinstance(self.awarded_session_id, UUID):
            awarded_session_id = str(self.awarded_session_id)
        else:
            awarded_session_id = self.awarded_session_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "status": status,
            }
        )
        if summary is not UNSET:
            field_dict["summary"] = summary
        if awarded_session_id is not UNSET:
            field_dict["awarded_session_id"] = awarded_session_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        status = BuyingSpaceDecisionContextStatus(d.pop("status"))

        def _parse_summary(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        summary = _parse_summary(d.pop("summary", UNSET))

        def _parse_awarded_session_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                awarded_session_id_type_0 = UUID(data)

                return awarded_session_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        awarded_session_id = _parse_awarded_session_id(d.pop("awarded_session_id", UNSET))

        buying_space_decision_context = cls(
            status=status,
            summary=summary,
            awarded_session_id=awarded_session_id,
        )

        buying_space_decision_context.additional_properties = d
        return buying_space_decision_context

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
