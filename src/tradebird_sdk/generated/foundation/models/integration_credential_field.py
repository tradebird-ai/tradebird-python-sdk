from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="IntegrationCredentialField")


@_attrs_define
class IntegrationCredentialField:
    """
    Attributes:
        key (str):
        label (str):
        required (bool):
        secret (bool):
        description (str | Unset):
        placeholder (str | Unset):
    """

    key: str
    label: str
    required: bool
    secret: bool
    description: str | Unset = UNSET
    placeholder: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        key = self.key

        label = self.label

        required = self.required

        secret = self.secret

        description = self.description

        placeholder = self.placeholder

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "key": key,
                "label": label,
                "required": required,
                "secret": secret,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if placeholder is not UNSET:
            field_dict["placeholder"] = placeholder

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        key = d.pop("key")

        label = d.pop("label")

        required = d.pop("required")

        secret = d.pop("secret")

        description = d.pop("description", UNSET)

        placeholder = d.pop("placeholder", UNSET)

        integration_credential_field = cls(
            key=key,
            label=label,
            required=required,
            secret=secret,
            description=description,
            placeholder=placeholder,
        )

        return integration_credential_field
