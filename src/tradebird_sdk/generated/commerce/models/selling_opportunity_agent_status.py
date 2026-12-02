from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.agent_run_session_output_status import AgentRunSessionOutputStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="SellingOpportunityAgentStatus")


@_attrs_define
class SellingOpportunityAgentStatus:
    """
    Attributes:
        status (AgentRunSessionOutputStatus):
        open_gap_count (int):
        latest_run_id (None | Unset | UUID):
        latest_output_id (None | Unset | UUID):
        latest_summary (None | str | Unset):
        latest_draft_content (None | str | Unset):
    """

    status: AgentRunSessionOutputStatus
    open_gap_count: int
    latest_run_id: None | Unset | UUID = UNSET
    latest_output_id: None | Unset | UUID = UNSET
    latest_summary: None | str | Unset = UNSET
    latest_draft_content: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        status = self.status.value

        open_gap_count = self.open_gap_count

        latest_run_id: None | str | Unset
        if isinstance(self.latest_run_id, Unset):
            latest_run_id = UNSET
        elif isinstance(self.latest_run_id, UUID):
            latest_run_id = str(self.latest_run_id)
        else:
            latest_run_id = self.latest_run_id

        latest_output_id: None | str | Unset
        if isinstance(self.latest_output_id, Unset):
            latest_output_id = UNSET
        elif isinstance(self.latest_output_id, UUID):
            latest_output_id = str(self.latest_output_id)
        else:
            latest_output_id = self.latest_output_id

        latest_summary: None | str | Unset
        if isinstance(self.latest_summary, Unset):
            latest_summary = UNSET
        else:
            latest_summary = self.latest_summary

        latest_draft_content: None | str | Unset
        if isinstance(self.latest_draft_content, Unset):
            latest_draft_content = UNSET
        else:
            latest_draft_content = self.latest_draft_content

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "status": status,
                "open_gap_count": open_gap_count,
            }
        )
        if latest_run_id is not UNSET:
            field_dict["latest_run_id"] = latest_run_id
        if latest_output_id is not UNSET:
            field_dict["latest_output_id"] = latest_output_id
        if latest_summary is not UNSET:
            field_dict["latest_summary"] = latest_summary
        if latest_draft_content is not UNSET:
            field_dict["latest_draft_content"] = latest_draft_content

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        status = AgentRunSessionOutputStatus(d.pop("status"))

        open_gap_count = d.pop("open_gap_count")

        def _parse_latest_run_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                latest_run_id_type_0 = UUID(data)

                return latest_run_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        latest_run_id = _parse_latest_run_id(d.pop("latest_run_id", UNSET))

        def _parse_latest_output_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                latest_output_id_type_0 = UUID(data)

                return latest_output_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        latest_output_id = _parse_latest_output_id(d.pop("latest_output_id", UNSET))

        def _parse_latest_summary(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        latest_summary = _parse_latest_summary(d.pop("latest_summary", UNSET))

        def _parse_latest_draft_content(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        latest_draft_content = _parse_latest_draft_content(d.pop("latest_draft_content", UNSET))

        selling_opportunity_agent_status = cls(
            status=status,
            open_gap_count=open_gap_count,
            latest_run_id=latest_run_id,
            latest_output_id=latest_output_id,
            latest_summary=latest_summary,
            latest_draft_content=latest_draft_content,
        )

        selling_opportunity_agent_status.additional_properties = d
        return selling_opportunity_agent_status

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
