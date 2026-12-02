from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.supplier_profile_read_section import SupplierProfileReadSection
from ..types import UNSET, Unset

T = TypeVar("T", bound="SupplierProfileRead")


@_attrs_define
class SupplierProfileRead:
    """
    Attributes:
        section (SupplierProfileReadSection | Unset):  Default: SupplierProfileReadSection.SUMMARY.
        id (UUID | Unset): Read one capability, photo, product or service by its workspace-owned ID.
        offset (int | Unset):  Default: 0.
        limit (int | Unset):  Default: 10.
    """

    section: SupplierProfileReadSection | Unset = SupplierProfileReadSection.SUMMARY
    id: UUID | Unset = UNSET
    offset: int | Unset = 0
    limit: int | Unset = 10

    def to_dict(self) -> dict[str, Any]:
        section: str | Unset = UNSET
        if not isinstance(self.section, Unset):
            section = self.section.value

        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        offset = self.offset

        limit = self.limit

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if section is not UNSET:
            field_dict["section"] = section
        if id is not UNSET:
            field_dict["id"] = id
        if offset is not UNSET:
            field_dict["offset"] = offset
        if limit is not UNSET:
            field_dict["limit"] = limit

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _section = d.pop("section", UNSET)
        section: SupplierProfileReadSection | Unset
        if isinstance(_section, Unset):
            section = UNSET
        else:
            section = SupplierProfileReadSection(_section)

        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id, Unset):
            id = UNSET
        else:
            id = UUID(_id)

        offset = d.pop("offset", UNSET)

        limit = d.pop("limit", UNSET)

        supplier_profile_read = cls(
            section=section,
            id=id,
            offset=offset,
            limit=limit,
        )

        return supplier_profile_read
