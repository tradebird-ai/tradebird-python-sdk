from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.seller_product_import_row_action import SellerProductImportRowAction
from ..models.seller_product_import_row_object import SellerProductImportRowObject
from ..models.seller_product_import_row_target_type import SellerProductImportRowTargetType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.seller_product_import_row_normalized_row import (
        SellerProductImportRowNormalizedRow,
    )
    from ..models.seller_product_import_row_source_row import SellerProductImportRowSourceRow


T = TypeVar("T", bound="SellerProductImportRow")


@_attrs_define
class SellerProductImportRow:
    """
    Attributes:
        object_ (SellerProductImportRowObject):
        id (UUID):
        row_number (int):
        source_row (SellerProductImportRowSourceRow):
        normalized_row (SellerProductImportRowNormalizedRow):
        action (SellerProductImportRowAction):
        target_type (SellerProductImportRowTargetType):
        error_code (str):
        error_message (str):
        created_at (datetime.datetime):
        updated_at (datetime.datetime):
        target_id (None | Unset | UUID):
    """

    object_: SellerProductImportRowObject
    id: UUID
    row_number: int
    source_row: SellerProductImportRowSourceRow
    normalized_row: SellerProductImportRowNormalizedRow
    action: SellerProductImportRowAction
    target_type: SellerProductImportRowTargetType
    error_code: str
    error_message: str
    created_at: datetime.datetime
    updated_at: datetime.datetime
    target_id: None | Unset | UUID = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.value

        id = str(self.id)

        row_number = self.row_number

        source_row = self.source_row.to_dict()

        normalized_row = self.normalized_row.to_dict()

        action = self.action.value

        target_type = self.target_type.value

        error_code = self.error_code

        error_message = self.error_message

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        target_id: None | str | Unset
        if isinstance(self.target_id, Unset):
            target_id = UNSET
        elif isinstance(self.target_id, UUID):
            target_id = str(self.target_id)
        else:
            target_id = self.target_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "id": id,
                "row_number": row_number,
                "source_row": source_row,
                "normalized_row": normalized_row,
                "action": action,
                "target_type": target_type,
                "error_code": error_code,
                "error_message": error_message,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )
        if target_id is not UNSET:
            field_dict["target_id"] = target_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.seller_product_import_row_normalized_row import (
            SellerProductImportRowNormalizedRow,  # noqa: PLC0415
        )
        from ..models.seller_product_import_row_source_row import (
            SellerProductImportRowSourceRow,  # noqa: PLC0415
        )

        d = dict(src_dict)
        object_ = SellerProductImportRowObject(d.pop("object"))

        id = UUID(d.pop("id"))

        row_number = d.pop("row_number")

        source_row = SellerProductImportRowSourceRow.from_dict(d.pop("source_row"))

        normalized_row = SellerProductImportRowNormalizedRow.from_dict(d.pop("normalized_row"))

        action = SellerProductImportRowAction(d.pop("action"))

        target_type = SellerProductImportRowTargetType(d.pop("target_type"))

        error_code = d.pop("error_code")

        error_message = d.pop("error_message")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        def _parse_target_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                target_id_type_0 = UUID(data)

                return target_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        target_id = _parse_target_id(d.pop("target_id", UNSET))

        seller_product_import_row = cls(
            object_=object_,
            id=id,
            row_number=row_number,
            source_row=source_row,
            normalized_row=normalized_row,
            action=action,
            target_type=target_type,
            error_code=error_code,
            error_message=error_message,
            created_at=created_at,
            updated_at=updated_at,
            target_id=target_id,
        )

        seller_product_import_row.additional_properties = d
        return seller_product_import_row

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
