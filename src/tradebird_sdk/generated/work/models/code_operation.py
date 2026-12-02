from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.code_operation_effect import CodeOperationEffect

if TYPE_CHECKING:
    from ..models.code_operation_input_schema import CodeOperationInputSchema
    from ..models.code_operation_output_schema import CodeOperationOutputSchema


T = TypeVar("T", bound="CodeOperation")


@_attrs_define
class CodeOperation:
    """
    Attributes:
        key (str):
        description (str):
        effect (CodeOperationEffect):
        connections (list[str]):
        input_schema (CodeOperationInputSchema):
        output_schema (CodeOperationOutputSchema):
        lookup (bool):
    """

    key: str
    description: str
    effect: CodeOperationEffect
    connections: list[str]
    input_schema: CodeOperationInputSchema
    output_schema: CodeOperationOutputSchema
    lookup: bool

    def to_dict(self) -> dict[str, Any]:
        key = self.key

        description = self.description

        effect = self.effect.value

        connections = self.connections

        input_schema = self.input_schema.to_dict()

        output_schema = self.output_schema.to_dict()

        lookup = self.lookup

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "key": key,
                "description": description,
                "effect": effect,
                "connections": connections,
                "input_schema": input_schema,
                "output_schema": output_schema,
                "lookup": lookup,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.code_operation_input_schema import CodeOperationInputSchema  # noqa: PLC0415
        from ..models.code_operation_output_schema import CodeOperationOutputSchema  # noqa: PLC0415

        d = dict(src_dict)
        key = d.pop("key")

        description = d.pop("description")

        effect = CodeOperationEffect(d.pop("effect"))

        connections = cast(list[str], d.pop("connections"))

        input_schema = CodeOperationInputSchema.from_dict(d.pop("input_schema"))

        output_schema = CodeOperationOutputSchema.from_dict(d.pop("output_schema"))

        lookup = d.pop("lookup")

        code_operation = cls(
            key=key,
            description=description,
            effect=effect,
            connections=connections,
            input_schema=input_schema,
            output_schema=output_schema,
            lookup=lookup,
        )

        return code_operation
