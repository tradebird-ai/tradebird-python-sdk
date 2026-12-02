from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.managed_model_provider import ManagedModelProvider

T = TypeVar("T", bound="ManagedModel")


@_attrs_define
class ManagedModel:
    """
    Attributes:
        id (str):
        provider (ManagedModelProvider):
        model (str):
        input_limit (int):
        output_limit (int):
        allowed (bool):
    """

    id: str
    provider: ManagedModelProvider
    model: str
    input_limit: int
    output_limit: int
    allowed: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        provider = self.provider.value

        model = self.model

        input_limit = self.input_limit

        output_limit = self.output_limit

        allowed = self.allowed

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "provider": provider,
                "model": model,
                "input_limit": input_limit,
                "output_limit": output_limit,
                "allowed": allowed,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        provider = ManagedModelProvider(d.pop("provider"))

        model = d.pop("model")

        input_limit = d.pop("input_limit")

        output_limit = d.pop("output_limit")

        allowed = d.pop("allowed")

        managed_model = cls(
            id=id,
            provider=provider,
            model=model,
            input_limit=input_limit,
            output_limit=output_limit,
            allowed=allowed,
        )

        managed_model.additional_properties = d
        return managed_model

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
