from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="ModelPolicy")


@_attrs_define
class ModelPolicy:
    """
    Attributes:
        allowed_models (list[str]):
        default_model (None | str):
        sandbox_cap_usd_micros (int | None): Null removes the sandbox sub-limit; the company allowance still applies.
            Legacy policies start at zero. Automatically provisioned starter workspaces share their company allowance
            without a separate sandbox cap.
    """

    allowed_models: list[str]
    default_model: None | str
    sandbox_cap_usd_micros: int | None

    def to_dict(self) -> dict[str, Any]:
        allowed_models = self.allowed_models

        default_model: None | str
        default_model = self.default_model

        sandbox_cap_usd_micros: int | None
        sandbox_cap_usd_micros = self.sandbox_cap_usd_micros

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "allowed_models": allowed_models,
                "default_model": default_model,
                "sandbox_cap_usd_micros": sandbox_cap_usd_micros,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        allowed_models = cast(list[str], d.pop("allowed_models"))

        def _parse_default_model(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        default_model = _parse_default_model(d.pop("default_model"))

        def _parse_sandbox_cap_usd_micros(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        sandbox_cap_usd_micros = _parse_sandbox_cap_usd_micros(d.pop("sandbox_cap_usd_micros"))

        model_policy = cls(
            allowed_models=allowed_models,
            default_model=default_model,
            sandbox_cap_usd_micros=sandbox_cap_usd_micros,
        )

        return model_policy
