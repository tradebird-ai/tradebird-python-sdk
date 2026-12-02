from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.direct_connection_details_configuration import (
        DirectConnectionDetailsConfiguration,
    )


T = TypeVar("T", bound="DirectConnectionDetails")


@_attrs_define
class DirectConnectionDetails:
    """
    Attributes:
        configuration (DirectConnectionDetailsConfiguration):
        secret_fields (list[str]):
        configuration_version (UUID):
        configured (bool): Required values are stored; this does not verify external account identity.
        credential_version (UUID | Unset):
    """

    configuration: DirectConnectionDetailsConfiguration
    secret_fields: list[str]
    configuration_version: UUID
    configured: bool
    credential_version: UUID | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        configuration = self.configuration.to_dict()

        secret_fields = self.secret_fields

        configuration_version = str(self.configuration_version)

        configured = self.configured

        credential_version: str | Unset = UNSET
        if not isinstance(self.credential_version, Unset):
            credential_version = str(self.credential_version)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "configuration": configuration,
                "secret_fields": secret_fields,
                "configuration_version": configuration_version,
                "configured": configured,
            }
        )
        if credential_version is not UNSET:
            field_dict["credential_version"] = credential_version

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.direct_connection_details_configuration import (
            DirectConnectionDetailsConfiguration,  # noqa: PLC0415
        )

        d = dict(src_dict)
        configuration = DirectConnectionDetailsConfiguration.from_dict(d.pop("configuration"))

        secret_fields = cast(list[str], d.pop("secret_fields"))

        configuration_version = UUID(d.pop("configuration_version"))

        configured = d.pop("configured")

        _credential_version = d.pop("credential_version", UNSET)
        credential_version: UUID | Unset
        if isinstance(_credential_version, Unset):
            credential_version = UNSET
        else:
            credential_version = UUID(_credential_version)

        direct_connection_details = cls(
            configuration=configuration,
            secret_fields=secret_fields,
            configuration_version=configuration_version,
            configured=configured,
            credential_version=credential_version,
        )

        return direct_connection_details
