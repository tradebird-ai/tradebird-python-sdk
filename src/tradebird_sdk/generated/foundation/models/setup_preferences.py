from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.connection_owner import ConnectionOwner

T = TypeVar("T", bound="SetupPreferences")


@_attrs_define
class SetupPreferences:
    """
    Attributes:
        owner (ConnectionOwner):
        capabilities (list[str]):
    """

    owner: ConnectionOwner
    capabilities: list[str]

    def to_dict(self) -> dict[str, Any]:
        owner = self.owner.value

        capabilities = self.capabilities

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "owner": owner,
                "capabilities": capabilities,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        owner = ConnectionOwner(d.pop("owner"))

        capabilities = cast(list[str], d.pop("capabilities"))

        setup_preferences = cls(
            owner=owner,
            capabilities=capabilities,
        )

        return setup_preferences
