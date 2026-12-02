from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="IntegrationSetupAccount")


@_attrs_define
class IntegrationSetupAccount:
    """
    Attributes:
        id (str):
        name (str):
        healthy (bool):
    """

    id: str
    name: str
    healthy: bool

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        healthy = self.healthy

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "name": name,
                "healthy": healthy,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        name = d.pop("name")

        healthy = d.pop("healthy")

        integration_setup_account = cls(
            id=id,
            name=name,
            healthy=healthy,
        )

        return integration_setup_account
