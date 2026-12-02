from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.network_live_handler_output_schema import NetworkLiveHandlerOutputSchema


T = TypeVar("T", bound="NetworkLiveHandler")


@_attrs_define
class NetworkLiveHandler:
    """Explicit read entrypoint in the inspected image; no arbitrary Python import paths or caller-selected functions.

    Attributes:
        key (str):
        output_schema (NetworkLiveHandlerOutputSchema):
    """

    key: str
    output_schema: NetworkLiveHandlerOutputSchema

    def to_dict(self) -> dict[str, Any]:
        key = self.key

        output_schema = self.output_schema.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "key": key,
                "output_schema": output_schema,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.network_live_handler_output_schema import (
            NetworkLiveHandlerOutputSchema,  # noqa: PLC0415
        )

        d = dict(src_dict)
        key = d.pop("key")

        output_schema = NetworkLiveHandlerOutputSchema.from_dict(d.pop("output_schema"))

        network_live_handler = cls(
            key=key,
            output_schema=output_schema,
        )

        return network_live_handler
