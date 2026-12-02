from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.insight_target_kind import InsightTargetKind
from ..types import UNSET, Unset

T = TypeVar("T", bound="InsightTarget")


@_attrs_define
class InsightTarget:
    """
    Attributes:
        kind (InsightTargetKind):
        id (UUID):
        buying_space_id (None | Unset | UUID):
        href (None | str | Unset):
    """

    kind: InsightTargetKind
    id: UUID
    buying_space_id: None | Unset | UUID = UNSET
    href: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        kind = self.kind.value

        id = str(self.id)

        buying_space_id: None | str | Unset
        if isinstance(self.buying_space_id, Unset):
            buying_space_id = UNSET
        elif isinstance(self.buying_space_id, UUID):
            buying_space_id = str(self.buying_space_id)
        else:
            buying_space_id = self.buying_space_id

        href: None | str | Unset
        if isinstance(self.href, Unset):
            href = UNSET
        else:
            href = self.href

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "kind": kind,
                "id": id,
            }
        )
        if buying_space_id is not UNSET:
            field_dict["buying_space_id"] = buying_space_id
        if href is not UNSET:
            field_dict["href"] = href

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        kind = InsightTargetKind(d.pop("kind"))

        id = UUID(d.pop("id"))

        def _parse_buying_space_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                buying_space_id_type_0 = UUID(data)

                return buying_space_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        buying_space_id = _parse_buying_space_id(d.pop("buying_space_id", UNSET))

        def _parse_href(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        href = _parse_href(d.pop("href", UNSET))

        insight_target = cls(
            kind=kind,
            id=id,
            buying_space_id=buying_space_id,
            href=href,
        )

        insight_target.additional_properties = d
        return insight_target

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
