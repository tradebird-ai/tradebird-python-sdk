from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.connection_action_configuration_properties import (
        ConnectionActionConfigurationProperties,
    )


T = TypeVar("T", bound="ConnectionActionConfiguration")


@_attrs_define
class ConnectionActionConfiguration:
    """
    Attributes:
        key (str):
        version (str):
        schema_hash (str):
        properties (ConnectionActionConfigurationProperties):
        configuration_id (UUID | Unset):
    """

    key: str
    version: str
    schema_hash: str
    properties: ConnectionActionConfigurationProperties
    configuration_id: UUID | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        key = self.key

        version = self.version

        schema_hash = self.schema_hash

        properties = self.properties.to_dict()

        configuration_id: str | Unset = UNSET
        if not isinstance(self.configuration_id, Unset):
            configuration_id = str(self.configuration_id)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "key": key,
                "version": version,
                "schema_hash": schema_hash,
                "properties": properties,
            }
        )
        if configuration_id is not UNSET:
            field_dict["configuration_id"] = configuration_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.connection_action_configuration_properties import (
            ConnectionActionConfigurationProperties,  # noqa: PLC0415
        )

        d = dict(src_dict)
        key = d.pop("key")

        version = d.pop("version")

        schema_hash = d.pop("schema_hash")

        properties = ConnectionActionConfigurationProperties.from_dict(d.pop("properties"))

        _configuration_id = d.pop("configuration_id", UNSET)
        configuration_id: UUID | Unset
        if isinstance(_configuration_id, Unset):
            configuration_id = UNSET
        else:
            configuration_id = UUID(_configuration_id)

        connection_action_configuration = cls(
            key=key,
            version=version,
            schema_hash=schema_hash,
            properties=properties,
            configuration_id=configuration_id,
        )

        return connection_action_configuration
