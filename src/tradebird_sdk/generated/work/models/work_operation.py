from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.work_operation_status import WorkOperationStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.work_connection import WorkConnection
    from ..models.work_operation_arguments import WorkOperationArguments
    from ..models.work_operation_result import WorkOperationResult


T = TypeVar("T", bound="WorkOperation")


@_attrs_define
class WorkOperation:
    """
    Attributes:
        connections (list[WorkConnection]):
        id (UUID):
        key (str):
        arguments (WorkOperationArguments):
        destination (str):
        status (WorkOperationStatus):
        result (WorkOperationResult | Unset):
    """

    connections: list[WorkConnection]
    id: UUID
    key: str
    arguments: WorkOperationArguments
    destination: str
    status: WorkOperationStatus
    result: WorkOperationResult | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        connections = []
        for connections_item_data in self.connections:
            connections_item = connections_item_data.to_dict()
            connections.append(connections_item)

        id = str(self.id)

        key = self.key

        arguments = self.arguments.to_dict()

        destination = self.destination

        status = self.status.value

        result: dict[str, Any] | Unset = UNSET
        if not isinstance(self.result, Unset):
            result = self.result.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "connections": connections,
                "id": id,
                "key": key,
                "arguments": arguments,
                "destination": destination,
                "status": status,
            }
        )
        if result is not UNSET:
            field_dict["result"] = result

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.work_connection import WorkConnection  # noqa: PLC0415
        from ..models.work_operation_arguments import WorkOperationArguments  # noqa: PLC0415
        from ..models.work_operation_result import WorkOperationResult  # noqa: PLC0415

        d = dict(src_dict)
        connections = []
        _connections = d.pop("connections")
        for connections_item_data in _connections:
            connections_item = WorkConnection.from_dict(connections_item_data)

            connections.append(connections_item)

        id = UUID(d.pop("id"))

        key = d.pop("key")

        arguments = WorkOperationArguments.from_dict(d.pop("arguments"))

        destination = d.pop("destination")

        status = WorkOperationStatus(d.pop("status"))

        _result = d.pop("result", UNSET)
        result: WorkOperationResult | Unset
        if isinstance(_result, Unset):
            result = UNSET
        else:
            result = WorkOperationResult.from_dict(_result)

        work_operation = cls(
            connections=connections,
            id=id,
            key=key,
            arguments=arguments,
            destination=destination,
            status=status,
            result=result,
        )

        return work_operation
