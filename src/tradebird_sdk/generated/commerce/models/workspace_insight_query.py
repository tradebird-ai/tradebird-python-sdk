from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.workspace_insight_query_range import WorkspaceInsightQueryRange
from ..types import UNSET, Unset

T = TypeVar("T", bound="WorkspaceInsightQuery")


@_attrs_define
class WorkspaceInsightQuery:
    """
    Attributes:
        range_ (WorkspaceInsightQueryRange | Unset):
        start_date (str | Unset): Inclusive UTC date YYYY-MM-DD. Supply both dates instead of range.
        end_date (str | Unset): Inclusive UTC date YYYY-MM-DD.
    """

    range_: WorkspaceInsightQueryRange | Unset = UNSET
    start_date: str | Unset = UNSET
    end_date: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        range_: str | Unset = UNSET
        if not isinstance(self.range_, Unset):
            range_ = self.range_.value

        start_date = self.start_date

        end_date = self.end_date

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if range_ is not UNSET:
            field_dict["range"] = range_
        if start_date is not UNSET:
            field_dict["start_date"] = start_date
        if end_date is not UNSET:
            field_dict["end_date"] = end_date

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _range_ = d.pop("range", UNSET)
        range_: WorkspaceInsightQueryRange | Unset
        if isinstance(_range_, Unset):
            range_ = UNSET
        else:
            range_ = WorkspaceInsightQueryRange(_range_)

        start_date = d.pop("start_date", UNSET)

        end_date = d.pop("end_date", UNSET)

        workspace_insight_query = cls(
            range_=range_,
            start_date=start_date,
            end_date=end_date,
        )

        return workspace_insight_query
