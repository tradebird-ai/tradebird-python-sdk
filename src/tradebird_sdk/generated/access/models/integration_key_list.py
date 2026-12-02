from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.integration_key import IntegrationKey


T = TypeVar("T", bound="IntegrationKeyList")


@_attrs_define
class IntegrationKeyList:
    """
    Attributes:
        data (list[IntegrationKey]):
        next_before (None | UUID):
    """

    data: list[IntegrationKey]
    next_before: None | UUID

    def to_dict(self) -> dict[str, Any]:
        data = []
        for data_item_data in self.data:
            data_item = data_item_data.to_dict()
            data.append(data_item)

        next_before: None | str
        if isinstance(self.next_before, UUID):
            next_before = str(self.next_before)
        else:
            next_before = self.next_before

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "data": data,
                "next_before": next_before,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.integration_key import IntegrationKey  # noqa: PLC0415

        d = dict(src_dict)
        data = []
        _data = d.pop("data")
        for data_item_data in _data:
            data_item = IntegrationKey.from_dict(data_item_data)

            data.append(data_item)

        def _parse_next_before(data: object) -> None | UUID:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                next_before_type_0 = UUID(data)

                return next_before_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | UUID, data)

        next_before = _parse_next_before(d.pop("next_before"))

        integration_key_list = cls(
            data=data,
            next_before=next_before,
        )

        return integration_key_list
