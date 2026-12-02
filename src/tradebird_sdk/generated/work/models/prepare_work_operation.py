from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.prepare_work_operation_arguments import PrepareWorkOperationArguments


T = TypeVar("T", bound="PrepareWorkOperation")


@_attrs_define
class PrepareWorkOperation:
    """
    Attributes:
        key (str):
        arguments (PrepareWorkOperationArguments):
        destination (str):
    """

    key: str
    arguments: PrepareWorkOperationArguments
    destination: str

    def to_dict(self) -> dict[str, Any]:
        key = self.key

        arguments = self.arguments.to_dict()

        destination = self.destination

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "key": key,
                "arguments": arguments,
                "destination": destination,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.prepare_work_operation_arguments import (
            PrepareWorkOperationArguments,  # noqa: PLC0415
        )

        d = dict(src_dict)
        key = d.pop("key")

        arguments = PrepareWorkOperationArguments.from_dict(d.pop("arguments"))

        destination = d.pop("destination")

        prepare_work_operation = cls(
            key=key,
            arguments=arguments,
            destination=destination,
        )

        return prepare_work_operation
