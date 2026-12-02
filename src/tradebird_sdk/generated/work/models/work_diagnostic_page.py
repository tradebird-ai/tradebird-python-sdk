from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.work_diagnostic import WorkDiagnostic


T = TypeVar("T", bound="WorkDiagnosticPage")


@_attrs_define
class WorkDiagnosticPage:
    """
    Attributes:
        data (list[WorkDiagnostic]):
        retention_days (int):
        complete (bool):
        next_cursor (str | Unset):
    """

    data: list[WorkDiagnostic]
    retention_days: int
    complete: bool
    next_cursor: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        data = []
        for data_item_data in self.data:
            data_item = data_item_data.to_dict()
            data.append(data_item)

        retention_days = self.retention_days

        complete = self.complete

        next_cursor = self.next_cursor

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "data": data,
                "retention_days": retention_days,
                "complete": complete,
            }
        )
        if next_cursor is not UNSET:
            field_dict["next_cursor"] = next_cursor

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.work_diagnostic import WorkDiagnostic  # noqa: PLC0415

        d = dict(src_dict)
        data = []
        _data = d.pop("data")
        for data_item_data in _data:
            data_item = WorkDiagnostic.from_dict(data_item_data)

            data.append(data_item)

        retention_days = d.pop("retention_days")

        complete = d.pop("complete")

        next_cursor = d.pop("next_cursor", UNSET)

        work_diagnostic_page = cls(
            data=data,
            retention_days=retention_days,
            complete=complete,
            next_cursor=next_cursor,
        )

        return work_diagnostic_page
