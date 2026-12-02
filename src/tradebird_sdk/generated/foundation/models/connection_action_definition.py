from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.connection_action_definition_effect import ConnectionActionDefinitionEffect
from ..models.connection_action_definition_support import ConnectionActionDefinitionSupport
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.connection_action_definition_schema_type_0 import (
        ConnectionActionDefinitionSchemaType0,
    )
    from ..models.connection_action_property import ConnectionActionProperty


T = TypeVar("T", bound="ConnectionActionDefinition")


@_attrs_define
class ConnectionActionDefinition:
    """
    Attributes:
        key (str):
        name (str):
        version (str):
        description (str):
        effect (ConnectionActionDefinitionEffect):
        schema (ConnectionActionDefinitionSchemaType0 | None):
        schema_hash (str):
        properties (list[ConnectionActionProperty] | None):
        support (ConnectionActionDefinitionSupport | Unset):
        unsupported_reason (str | Unset):
        account_property (str | Unset):
    """

    key: str
    name: str
    version: str
    description: str
    effect: ConnectionActionDefinitionEffect
    schema: ConnectionActionDefinitionSchemaType0 | None
    schema_hash: str
    properties: list[ConnectionActionProperty] | None
    support: ConnectionActionDefinitionSupport | Unset = UNSET
    unsupported_reason: str | Unset = UNSET
    account_property: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.connection_action_definition_schema_type_0 import (
            ConnectionActionDefinitionSchemaType0,  # noqa: PLC0415
        )

        key = self.key

        name = self.name

        version = self.version

        description = self.description

        effect = self.effect.value

        schema: dict[str, Any] | None
        if isinstance(self.schema, ConnectionActionDefinitionSchemaType0):
            schema = self.schema.to_dict()
        else:
            schema = self.schema

        schema_hash = self.schema_hash

        properties: list[dict[str, Any]] | None
        if isinstance(self.properties, list):
            properties = []
            for properties_type_0_item_data in self.properties:
                properties_type_0_item = properties_type_0_item_data.to_dict()
                properties.append(properties_type_0_item)

        else:
            properties = self.properties

        support: str | Unset = UNSET
        if not isinstance(self.support, Unset):
            support = self.support.value

        unsupported_reason = self.unsupported_reason

        account_property = self.account_property

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "key": key,
                "name": name,
                "version": version,
                "description": description,
                "effect": effect,
                "schema": schema,
                "schema_hash": schema_hash,
                "properties": properties,
            }
        )
        if support is not UNSET:
            field_dict["support"] = support
        if unsupported_reason is not UNSET:
            field_dict["unsupported_reason"] = unsupported_reason
        if account_property is not UNSET:
            field_dict["account_property"] = account_property

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.connection_action_definition_schema_type_0 import (
            ConnectionActionDefinitionSchemaType0,  # noqa: PLC0415
        )
        from ..models.connection_action_property import ConnectionActionProperty  # noqa: PLC0415

        d = dict(src_dict)
        key = d.pop("key")

        name = d.pop("name")

        version = d.pop("version")

        description = d.pop("description")

        effect = ConnectionActionDefinitionEffect(d.pop("effect"))

        def _parse_schema(data: object) -> ConnectionActionDefinitionSchemaType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                schema_type_0 = ConnectionActionDefinitionSchemaType0.from_dict(data)

                return schema_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ConnectionActionDefinitionSchemaType0 | None, data)

        schema = _parse_schema(d.pop("schema"))

        schema_hash = d.pop("schema_hash")

        def _parse_properties(data: object) -> list[ConnectionActionProperty] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                properties_type_0 = []
                _properties_type_0 = data
                for properties_type_0_item_data in _properties_type_0:
                    properties_type_0_item = ConnectionActionProperty.from_dict(
                        properties_type_0_item_data
                    )

                    properties_type_0.append(properties_type_0_item)

                return properties_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ConnectionActionProperty] | None, data)

        properties = _parse_properties(d.pop("properties"))

        _support = d.pop("support", UNSET)
        support: ConnectionActionDefinitionSupport | Unset
        if isinstance(_support, Unset):
            support = UNSET
        else:
            support = ConnectionActionDefinitionSupport(_support)

        unsupported_reason = d.pop("unsupported_reason", UNSET)

        account_property = d.pop("account_property", UNSET)

        connection_action_definition = cls(
            key=key,
            name=name,
            version=version,
            description=description,
            effect=effect,
            schema=schema,
            schema_hash=schema_hash,
            properties=properties,
            support=support,
            unsupported_reason=unsupported_reason,
            account_property=account_property,
        )

        return connection_action_definition
