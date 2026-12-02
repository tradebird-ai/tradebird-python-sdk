from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.work_child_result_status import WorkChildResultStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.work_child_result_result import WorkChildResultResult


T = TypeVar("T", bound="WorkChildResult")


@_attrs_define
class WorkChildResult:
    """
    Attributes:
        id (UUID):
        status (WorkChildResultStatus):
        result (WorkChildResultResult | Unset):
    """

    id: UUID
    status: WorkChildResultStatus
    result: WorkChildResultResult | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        status = self.status.value

        result: dict[str, Any] | Unset = UNSET
        if not isinstance(self.result, Unset):
            result = self.result.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "status": status,
            }
        )
        if result is not UNSET:
            field_dict["result"] = result

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.work_child_result_result import WorkChildResultResult  # noqa: PLC0415

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        status = WorkChildResultStatus(d.pop("status"))

        _result = d.pop("result", UNSET)
        result: WorkChildResultResult | Unset
        if isinstance(_result, Unset):
            result = UNSET
        else:
            result = WorkChildResultResult.from_dict(_result)

        work_child_result = cls(
            id=id,
            status=status,
            result=result,
        )

        return work_child_result
