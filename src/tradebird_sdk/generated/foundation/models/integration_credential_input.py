from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..models.integration_credential_method import IntegrationCredentialMethod

if TYPE_CHECKING:
    from ..models.integration_credential_input_values import IntegrationCredentialInputValues


T = TypeVar("T", bound="IntegrationCredentialInput")


@_attrs_define
class IntegrationCredentialInput:
    """
    Attributes:
        method (IntegrationCredentialMethod):
        values (IntegrationCredentialInputValues):
    """

    method: IntegrationCredentialMethod
    values: IntegrationCredentialInputValues

    def to_dict(self) -> dict[str, Any]:
        method = self.method.value

        values = self.values.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "method": method,
                "values": values,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.integration_credential_input_values import (
            IntegrationCredentialInputValues,  # noqa: PLC0415
        )

        d = dict(src_dict)
        method = IntegrationCredentialMethod(d.pop("method"))

        values = IntegrationCredentialInputValues.from_dict(d.pop("values"))

        integration_credential_input = cls(
            method=method,
            values=values,
        )

        return integration_credential_input
