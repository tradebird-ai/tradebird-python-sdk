from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..models.network_tool_description_access import NetworkToolDescriptionAccess
from ..models.network_tool_description_effect import NetworkToolDescriptionEffect

if TYPE_CHECKING:
    from ..models.network_tool_description_input_schema import NetworkToolDescriptionInputSchema
    from ..models.network_tool_description_output_schema import NetworkToolDescriptionOutputSchema


T = TypeVar("T", bound="NetworkToolDescription")


@_attrs_define
class NetworkToolDescription:
    """
    Attributes:
        key (str):
        version (str):
        title (str):
        description (str):
        access (NetworkToolDescriptionAccess):
        effect (NetworkToolDescriptionEffect):
        input_schema (NetworkToolDescriptionInputSchema):
        output_schema (NetworkToolDescriptionOutputSchema):
    """

    key: str
    version: str
    title: str
    description: str
    access: NetworkToolDescriptionAccess
    effect: NetworkToolDescriptionEffect
    input_schema: NetworkToolDescriptionInputSchema
    output_schema: NetworkToolDescriptionOutputSchema

    def to_dict(self) -> dict[str, Any]:
        key = self.key

        version = self.version

        title = self.title

        description = self.description

        access = self.access.value

        effect = self.effect.value

        input_schema = self.input_schema.to_dict()

        output_schema = self.output_schema.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "key": key,
                "version": version,
                "title": title,
                "description": description,
                "access": access,
                "effect": effect,
                "input_schema": input_schema,
                "output_schema": output_schema,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.network_tool_description_input_schema import (
            NetworkToolDescriptionInputSchema,  # noqa: PLC0415
        )
        from ..models.network_tool_description_output_schema import (
            NetworkToolDescriptionOutputSchema,  # noqa: PLC0415
        )

        d = dict(src_dict)
        key = d.pop("key")

        version = d.pop("version")

        title = d.pop("title")

        description = d.pop("description")

        access = NetworkToolDescriptionAccess(d.pop("access"))

        effect = NetworkToolDescriptionEffect(d.pop("effect"))

        input_schema = NetworkToolDescriptionInputSchema.from_dict(d.pop("input_schema"))

        output_schema = NetworkToolDescriptionOutputSchema.from_dict(d.pop("output_schema"))

        network_tool_description = cls(
            key=key,
            version=version,
            title=title,
            description=description,
            access=access,
            effect=effect,
            input_schema=input_schema,
            output_schema=output_schema,
        )

        return network_tool_description
