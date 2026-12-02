from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.work_inspection_usage_provenance import WorkInspectionUsageProvenance

T = TypeVar("T", bound="WorkInspectionUsage")


@_attrs_define
class WorkInspectionUsage:
    """
    Attributes:
        provider (str):
        model (str):
        input_tokens (int):
        output_tokens (int):
        provenance (WorkInspectionUsageProvenance):
    """

    provider: str
    model: str
    input_tokens: int
    output_tokens: int
    provenance: WorkInspectionUsageProvenance

    def to_dict(self) -> dict[str, Any]:
        provider = self.provider

        model = self.model

        input_tokens = self.input_tokens

        output_tokens = self.output_tokens

        provenance = self.provenance.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "provider": provider,
                "model": model,
                "input_tokens": input_tokens,
                "output_tokens": output_tokens,
                "provenance": provenance,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        provider = d.pop("provider")

        model = d.pop("model")

        input_tokens = d.pop("input_tokens")

        output_tokens = d.pop("output_tokens")

        provenance = WorkInspectionUsageProvenance(d.pop("provenance"))

        work_inspection_usage = cls(
            provider=provider,
            model=model,
            input_tokens=input_tokens,
            output_tokens=output_tokens,
            provenance=provenance,
        )

        return work_inspection_usage
