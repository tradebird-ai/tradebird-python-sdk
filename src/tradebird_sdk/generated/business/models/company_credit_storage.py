from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="CompanyCreditStorage")


@_attrs_define
class CompanyCreditStorage:
    """
    Attributes:
        measured_bytes (int):
        included_bytes (int):
        archived (bool):
        recoverable_until (datetime.datetime | None | Unset):
    """

    measured_bytes: int
    included_bytes: int
    archived: bool
    recoverable_until: datetime.datetime | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        measured_bytes = self.measured_bytes

        included_bytes = self.included_bytes

        archived = self.archived

        recoverable_until: None | str | Unset
        if isinstance(self.recoverable_until, Unset):
            recoverable_until = UNSET
        elif isinstance(self.recoverable_until, datetime.datetime):
            recoverable_until = self.recoverable_until.isoformat()
        else:
            recoverable_until = self.recoverable_until

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "measured_bytes": measured_bytes,
                "included_bytes": included_bytes,
                "archived": archived,
            }
        )
        if recoverable_until is not UNSET:
            field_dict["recoverable_until"] = recoverable_until

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        measured_bytes = d.pop("measured_bytes")

        included_bytes = d.pop("included_bytes")

        archived = d.pop("archived")

        def _parse_recoverable_until(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                recoverable_until_type_0 = datetime.datetime.fromisoformat(data)

                return recoverable_until_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        recoverable_until = _parse_recoverable_until(d.pop("recoverable_until", UNSET))

        company_credit_storage = cls(
            measured_bytes=measured_bytes,
            included_bytes=included_bytes,
            archived=archived,
            recoverable_until=recoverable_until,
        )

        return company_credit_storage
