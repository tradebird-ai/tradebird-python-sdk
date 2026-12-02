from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.company_lead import CompanyLead


T = TypeVar("T", bound="CompanyLeadPage")


@_attrs_define
class CompanyLeadPage:
    """
    Attributes:
        data (list[CompanyLead]):
        has_more (bool):
        next_cursor (UUID | Unset):
    """

    data: list[CompanyLead]
    has_more: bool
    next_cursor: UUID | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        data = []
        for data_item_data in self.data:
            data_item = data_item_data.to_dict()
            data.append(data_item)

        has_more = self.has_more

        next_cursor: str | Unset = UNSET
        if not isinstance(self.next_cursor, Unset):
            next_cursor = str(self.next_cursor)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "data": data,
                "has_more": has_more,
            }
        )
        if next_cursor is not UNSET:
            field_dict["next_cursor"] = next_cursor

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.company_lead import CompanyLead  # noqa: PLC0415

        d = dict(src_dict)
        data = []
        _data = d.pop("data")
        for data_item_data in _data:
            data_item = CompanyLead.from_dict(data_item_data)

            data.append(data_item)

        has_more = d.pop("has_more")

        _next_cursor = d.pop("next_cursor", UNSET)
        next_cursor: UUID | Unset
        if isinstance(_next_cursor, Unset):
            next_cursor = UNSET
        else:
            next_cursor = UUID(_next_cursor)

        company_lead_page = cls(
            data=data,
            has_more=has_more,
            next_cursor=next_cursor,
        )

        return company_lead_page
