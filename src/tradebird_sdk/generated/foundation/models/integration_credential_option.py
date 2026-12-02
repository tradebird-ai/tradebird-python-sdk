from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..models.integration_credential_method import IntegrationCredentialMethod
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.integration_credential_field import IntegrationCredentialField


T = TypeVar("T", bound="IntegrationCredentialOption")


@_attrs_define
class IntegrationCredentialOption:
    """
    Attributes:
        method (IntegrationCredentialMethod):
        fields (list[IntegrationCredentialField] | Unset):
    """

    method: IntegrationCredentialMethod
    fields: list[IntegrationCredentialField] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        method = self.method.value

        fields: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.fields, Unset):
            fields = []
            for fields_item_data in self.fields:
                fields_item = fields_item_data.to_dict()
                fields.append(fields_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "method": method,
            }
        )
        if fields is not UNSET:
            field_dict["fields"] = fields

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.integration_credential_field import (
            IntegrationCredentialField,  # noqa: PLC0415
        )

        d = dict(src_dict)
        method = IntegrationCredentialMethod(d.pop("method"))

        _fields = d.pop("fields", UNSET)
        fields: list[IntegrationCredentialField] | Unset = UNSET
        if _fields is not UNSET:
            fields = []
            for fields_item_data in _fields:
                fields_item = IntegrationCredentialField.from_dict(fields_item_data)

                fields.append(fields_item)

        integration_credential_option = cls(
            method=method,
            fields=fields,
        )

        return integration_credential_option
