from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.agent_connection_requirement import AgentConnectionRequirement
    from ..models.code_operation import CodeOperation
    from ..models.network_live_handler import NetworkLiveHandler


T = TypeVar("T", bound="CodeEntry")


@_attrs_define
class CodeEntry:
    """
    Attributes:
        key (str):
        operations (list[CodeOperation]):
        live_handlers (list[NetworkLiveHandler] | Unset):
        connections (list[AgentConnectionRequirement] | Unset):
    """

    key: str
    operations: list[CodeOperation]
    live_handlers: list[NetworkLiveHandler] | Unset = UNSET
    connections: list[AgentConnectionRequirement] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        key = self.key

        operations = []
        for operations_item_data in self.operations:
            operations_item = operations_item_data.to_dict()
            operations.append(operations_item)

        live_handlers: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.live_handlers, Unset):
            live_handlers = []
            for live_handlers_item_data in self.live_handlers:
                live_handlers_item = live_handlers_item_data.to_dict()
                live_handlers.append(live_handlers_item)

        connections: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.connections, Unset):
            connections = []
            for connections_item_data in self.connections:
                connections_item = connections_item_data.to_dict()
                connections.append(connections_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "key": key,
                "operations": operations,
            }
        )
        if live_handlers is not UNSET:
            field_dict["live_handlers"] = live_handlers
        if connections is not UNSET:
            field_dict["connections"] = connections

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.agent_connection_requirement import (
            AgentConnectionRequirement,  # noqa: PLC0415
        )
        from ..models.code_operation import CodeOperation  # noqa: PLC0415
        from ..models.network_live_handler import NetworkLiveHandler  # noqa: PLC0415

        d = dict(src_dict)
        key = d.pop("key")

        operations = []
        _operations = d.pop("operations")
        for operations_item_data in _operations:
            operations_item = CodeOperation.from_dict(operations_item_data)

            operations.append(operations_item)

        _live_handlers = d.pop("live_handlers", UNSET)
        live_handlers: list[NetworkLiveHandler] | Unset = UNSET
        if _live_handlers is not UNSET:
            live_handlers = []
            for live_handlers_item_data in _live_handlers:
                live_handlers_item = NetworkLiveHandler.from_dict(live_handlers_item_data)

                live_handlers.append(live_handlers_item)

        _connections = d.pop("connections", UNSET)
        connections: list[AgentConnectionRequirement] | Unset = UNSET
        if _connections is not UNSET:
            connections = []
            for connections_item_data in _connections:
                connections_item = AgentConnectionRequirement.from_dict(connections_item_data)

                connections.append(connections_item)

        code_entry = cls(
            key=key,
            operations=operations,
            live_handlers=live_handlers,
            connections=connections,
        )

        return code_entry
