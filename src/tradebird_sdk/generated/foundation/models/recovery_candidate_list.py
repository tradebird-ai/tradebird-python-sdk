from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.recovery_candidate import RecoveryCandidate


T = TypeVar("T", bound="RecoveryCandidateList")


@_attrs_define
class RecoveryCandidateList:
    """
    Attributes:
        data (list[RecoveryCandidate]):
        has_more (bool):
    """

    data: list[RecoveryCandidate]
    has_more: bool

    def to_dict(self) -> dict[str, Any]:
        data = []
        for data_item_data in self.data:
            data_item = data_item_data.to_dict()
            data.append(data_item)

        has_more = self.has_more

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "data": data,
                "has_more": has_more,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.recovery_candidate import RecoveryCandidate  # noqa: PLC0415

        d = dict(src_dict)
        data = []
        _data = d.pop("data")
        for data_item_data in _data:
            data_item = RecoveryCandidate.from_dict(data_item_data)

            data.append(data_item)

        has_more = d.pop("has_more")

        recovery_candidate_list = cls(
            data=data,
            has_more=has_more,
        )

        return recovery_candidate_list
