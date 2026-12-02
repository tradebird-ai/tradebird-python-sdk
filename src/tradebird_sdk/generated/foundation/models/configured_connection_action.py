from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.connection_action_configuration import ConnectionActionConfiguration
    from ..models.connection_action_definition import ConnectionActionDefinition


T = TypeVar("T", bound="ConfiguredConnectionAction")


@_attrs_define
class ConfiguredConnectionAction:
    """
    Attributes:
        action (ConnectionActionConfiguration):
        definition (ConnectionActionDefinition):
    """

    action: ConnectionActionConfiguration
    definition: ConnectionActionDefinition

    def to_dict(self) -> dict[str, Any]:
        action = self.action.to_dict()

        definition = self.definition.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "action": action,
                "definition": definition,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.connection_action_configuration import (
            ConnectionActionConfiguration,  # noqa: PLC0415
        )
        from ..models.connection_action_definition import (
            ConnectionActionDefinition,  # noqa: PLC0415
        )

        d = dict(src_dict)
        action = ConnectionActionConfiguration.from_dict(d.pop("action"))

        definition = ConnectionActionDefinition.from_dict(d.pop("definition"))

        configured_connection_action = cls(
            action=action,
            definition=definition,
        )

        return configured_connection_action
