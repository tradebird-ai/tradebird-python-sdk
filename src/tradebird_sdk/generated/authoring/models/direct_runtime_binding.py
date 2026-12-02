from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.direct_runtime_binding_configuration import DirectRuntimeBindingConfiguration
    from ..models.direct_runtime_binding_secrets import DirectRuntimeBindingSecrets


T = TypeVar("T", bound="DirectRuntimeBinding")


@_attrs_define
class DirectRuntimeBinding:
    """
    Attributes:
        configuration (DirectRuntimeBindingConfiguration):
        secrets (DirectRuntimeBindingSecrets):
        origin_fields (list[str]):
    """

    configuration: DirectRuntimeBindingConfiguration
    secrets: DirectRuntimeBindingSecrets
    origin_fields: list[str]

    def to_dict(self) -> dict[str, Any]:
        configuration = self.configuration.to_dict()

        secrets = self.secrets.to_dict()

        origin_fields = self.origin_fields

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "configuration": configuration,
                "secrets": secrets,
                "origin_fields": origin_fields,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.direct_runtime_binding_configuration import (
            DirectRuntimeBindingConfiguration,  # noqa: PLC0415
        )
        from ..models.direct_runtime_binding_secrets import (
            DirectRuntimeBindingSecrets,  # noqa: PLC0415
        )

        d = dict(src_dict)
        configuration = DirectRuntimeBindingConfiguration.from_dict(d.pop("configuration"))

        secrets = DirectRuntimeBindingSecrets.from_dict(d.pop("secrets"))

        origin_fields = cast(list[str], d.pop("origin_fields"))

        direct_runtime_binding = cls(
            configuration=configuration,
            secrets=secrets,
            origin_fields=origin_fields,
        )

        return direct_runtime_binding
