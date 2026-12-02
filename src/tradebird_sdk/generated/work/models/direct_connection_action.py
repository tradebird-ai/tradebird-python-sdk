from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.connection_action_configuration import ConnectionActionConfiguration


T = TypeVar("T", bound="DirectConnectionAction")


@_attrs_define
class DirectConnectionAction:
    """Execute this exact connector action in an agent run without a model turn. Use arguments {} and a standard agent.
    Check the run and operation status. If the action requires approval, use the agent run approval endpoint.

        Attributes:
            connection_id (UUID):
            action (ConnectionActionConfiguration):
    """

    connection_id: UUID
    action: ConnectionActionConfiguration

    def to_dict(self) -> dict[str, Any]:
        connection_id = str(self.connection_id)

        action = self.action.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "connection_id": connection_id,
                "action": action,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.connection_action_configuration import (
            ConnectionActionConfiguration,  # noqa: PLC0415
        )

        d = dict(src_dict)
        connection_id = UUID(d.pop("connection_id"))

        action = ConnectionActionConfiguration.from_dict(d.pop("action"))

        direct_connection_action = cls(
            connection_id=connection_id,
            action=action,
        )

        return direct_connection_action
