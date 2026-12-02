from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.seller_product_import_run_object import SellerProductImportRunObject
from ..models.seller_product_import_run_source_format import SellerProductImportRunSourceFormat
from ..models.seller_product_import_source_system import SellerProductImportSourceSystem
from ..models.seller_product_import_status import SellerProductImportStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="SellerProductImportRun")


@_attrs_define
class SellerProductImportRun:
    """
    Attributes:
        object_ (SellerProductImportRunObject):
        id (UUID):
        source_format (SellerProductImportRunSourceFormat):
        source_system (SellerProductImportSourceSystem):
        status (SellerProductImportStatus):
        filename (str):
        content_sha256 (str):
        normalized_schema_version (int):
        row_count (int):
        processed_count (int):
        create_count (int):
        update_count (int):
        skip_count (int):
        error_count (int):
        mapped_columns (list[str]):
        ignored_columns (list[str]):
        created_at (datetime.datetime):
        updated_at (datetime.datetime):
        applied_at (datetime.datetime | None | Unset):
        apply_started_at (datetime.datetime | None | Unset):
        error_message (str | Unset):
    """

    object_: SellerProductImportRunObject
    id: UUID
    source_format: SellerProductImportRunSourceFormat
    source_system: SellerProductImportSourceSystem
    status: SellerProductImportStatus
    filename: str
    content_sha256: str
    normalized_schema_version: int
    row_count: int
    processed_count: int
    create_count: int
    update_count: int
    skip_count: int
    error_count: int
    mapped_columns: list[str]
    ignored_columns: list[str]
    created_at: datetime.datetime
    updated_at: datetime.datetime
    applied_at: datetime.datetime | None | Unset = UNSET
    apply_started_at: datetime.datetime | None | Unset = UNSET
    error_message: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.value

        id = str(self.id)

        source_format = self.source_format.value

        source_system = self.source_system.value

        status = self.status.value

        filename = self.filename

        content_sha256 = self.content_sha256

        normalized_schema_version = self.normalized_schema_version

        row_count = self.row_count

        processed_count = self.processed_count

        create_count = self.create_count

        update_count = self.update_count

        skip_count = self.skip_count

        error_count = self.error_count

        mapped_columns = self.mapped_columns

        ignored_columns = self.ignored_columns

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        applied_at: None | str | Unset
        if isinstance(self.applied_at, Unset):
            applied_at = UNSET
        elif isinstance(self.applied_at, datetime.datetime):
            applied_at = self.applied_at.isoformat()
        else:
            applied_at = self.applied_at

        apply_started_at: None | str | Unset
        if isinstance(self.apply_started_at, Unset):
            apply_started_at = UNSET
        elif isinstance(self.apply_started_at, datetime.datetime):
            apply_started_at = self.apply_started_at.isoformat()
        else:
            apply_started_at = self.apply_started_at

        error_message = self.error_message

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "id": id,
                "source_format": source_format,
                "source_system": source_system,
                "status": status,
                "filename": filename,
                "content_sha256": content_sha256,
                "normalized_schema_version": normalized_schema_version,
                "row_count": row_count,
                "processed_count": processed_count,
                "create_count": create_count,
                "update_count": update_count,
                "skip_count": skip_count,
                "error_count": error_count,
                "mapped_columns": mapped_columns,
                "ignored_columns": ignored_columns,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )
        if applied_at is not UNSET:
            field_dict["applied_at"] = applied_at
        if apply_started_at is not UNSET:
            field_dict["apply_started_at"] = apply_started_at
        if error_message is not UNSET:
            field_dict["error_message"] = error_message

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        object_ = SellerProductImportRunObject(d.pop("object"))

        id = UUID(d.pop("id"))

        source_format = SellerProductImportRunSourceFormat(d.pop("source_format"))

        source_system = SellerProductImportSourceSystem(d.pop("source_system"))

        status = SellerProductImportStatus(d.pop("status"))

        filename = d.pop("filename")

        content_sha256 = d.pop("content_sha256")

        normalized_schema_version = d.pop("normalized_schema_version")

        row_count = d.pop("row_count")

        processed_count = d.pop("processed_count")

        create_count = d.pop("create_count")

        update_count = d.pop("update_count")

        skip_count = d.pop("skip_count")

        error_count = d.pop("error_count")

        mapped_columns = cast(list[str], d.pop("mapped_columns"))

        ignored_columns = cast(list[str], d.pop("ignored_columns"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        def _parse_applied_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                applied_at_type_0 = datetime.datetime.fromisoformat(data)

                return applied_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        applied_at = _parse_applied_at(d.pop("applied_at", UNSET))

        def _parse_apply_started_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                apply_started_at_type_0 = datetime.datetime.fromisoformat(data)

                return apply_started_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        apply_started_at = _parse_apply_started_at(d.pop("apply_started_at", UNSET))

        error_message = d.pop("error_message", UNSET)

        seller_product_import_run = cls(
            object_=object_,
            id=id,
            source_format=source_format,
            source_system=source_system,
            status=status,
            filename=filename,
            content_sha256=content_sha256,
            normalized_schema_version=normalized_schema_version,
            row_count=row_count,
            processed_count=processed_count,
            create_count=create_count,
            update_count=update_count,
            skip_count=skip_count,
            error_count=error_count,
            mapped_columns=mapped_columns,
            ignored_columns=ignored_columns,
            created_at=created_at,
            updated_at=updated_at,
            applied_at=applied_at,
            apply_started_at=apply_started_at,
            error_message=error_message,
        )

        seller_product_import_run.additional_properties = d
        return seller_product_import_run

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
