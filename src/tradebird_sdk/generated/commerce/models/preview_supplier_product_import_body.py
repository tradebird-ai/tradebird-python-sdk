from __future__ import annotations

from collections.abc import Mapping
from io import BytesIO
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .. import types
from ..models.preview_supplier_product_import_body_mode import PreviewSupplierProductImportBodyMode
from ..types import UNSET, File, Unset

T = TypeVar("T", bound="PreviewSupplierProductImportBody")


@_attrs_define
class PreviewSupplierProductImportBody:
    """
    Attributes:
        file (File):
        mode (PreviewSupplierProductImportBodyMode | Unset):  Default: PreviewSupplierProductImportBodyMode.UPSERT.
    """

    file: File
    mode: PreviewSupplierProductImportBodyMode | Unset = PreviewSupplierProductImportBodyMode.UPSERT
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        file = self.file.to_tuple()

        mode: str | Unset = UNSET
        if not isinstance(self.mode, Unset):
            mode = self.mode.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "file": file,
            }
        )
        if mode is not UNSET:
            field_dict["mode"] = mode

        return field_dict

    def to_multipart(self) -> types.RequestFiles:
        files: types.RequestFiles = []

        files.append(("file", self.file.to_tuple()))

        if not isinstance(self.mode, Unset):
            files.append(("mode", (None, str(self.mode.value).encode(), "text/plain")))

        for prop_name, prop in self.additional_properties.items():
            files.append((prop_name, (None, str(prop).encode(), "text/plain")))

        return files

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        file = File(payload=BytesIO(d.pop("file")))

        _mode = d.pop("mode", UNSET)
        mode: PreviewSupplierProductImportBodyMode | Unset
        if isinstance(_mode, Unset):
            mode = UNSET
        else:
            mode = PreviewSupplierProductImportBodyMode(_mode)

        preview_supplier_product_import_body = cls(
            file=file,
            mode=mode,
        )

        preview_supplier_product_import_body.additional_properties = d
        return preview_supplier_product_import_body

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
