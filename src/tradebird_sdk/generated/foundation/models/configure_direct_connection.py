from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.direct_connection_configuration import DirectConnectionConfiguration


T = TypeVar("T", bound="ConfigureDirectConnection")


@_attrs_define
class ConfigureDirectConnection:
    """
    Attributes:
        configuration_version (UUID):
        configuration (DirectConnectionConfiguration):
    """

    configuration_version: UUID
    configuration: DirectConnectionConfiguration

    def to_dict(self) -> dict[str, Any]:
        configuration_version = str(self.configuration_version)

        configuration = self.configuration.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "configuration_version": configuration_version,
                "configuration": configuration,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.direct_connection_configuration import (
            DirectConnectionConfiguration,  # noqa: PLC0415
        )

        d = dict(src_dict)
        configuration_version = UUID(d.pop("configuration_version"))

        configuration = DirectConnectionConfiguration.from_dict(d.pop("configuration"))

        configure_direct_connection = cls(
            configuration_version=configuration_version,
            configuration=configuration,
        )

        return configure_direct_connection
