from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.replace_integration_credentials_values import ReplaceIntegrationCredentialsValues


T = TypeVar("T", bound="ReplaceIntegrationCredentials")


@_attrs_define
class ReplaceIntegrationCredentials:
    """
    Attributes:
        configuration_version (UUID):
        values (ReplaceIntegrationCredentialsValues): Full replacement supplied through protected input, never chat or
            logs.
        previous_version (UUID | Unset): Omit only when no credential version has been configured.
    """

    configuration_version: UUID
    values: ReplaceIntegrationCredentialsValues
    previous_version: UUID | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        configuration_version = str(self.configuration_version)

        values = self.values.to_dict()

        previous_version: str | Unset = UNSET
        if not isinstance(self.previous_version, Unset):
            previous_version = str(self.previous_version)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "configuration_version": configuration_version,
                "values": values,
            }
        )
        if previous_version is not UNSET:
            field_dict["previous_version"] = previous_version

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.replace_integration_credentials_values import (
            ReplaceIntegrationCredentialsValues,  # noqa: PLC0415
        )

        d = dict(src_dict)
        configuration_version = UUID(d.pop("configuration_version"))

        values = ReplaceIntegrationCredentialsValues.from_dict(d.pop("values"))

        _previous_version = d.pop("previous_version", UNSET)
        previous_version: UUID | Unset
        if isinstance(_previous_version, Unset):
            previous_version = UNSET
        else:
            previous_version = UUID(_previous_version)

        replace_integration_credentials = cls(
            configuration_version=configuration_version,
            values=values,
            previous_version=previous_version,
        )

        return replace_integration_credentials
