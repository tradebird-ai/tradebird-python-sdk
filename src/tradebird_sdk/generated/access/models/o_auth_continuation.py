from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.external_scope import ExternalScope

T = TypeVar("T", bound="OAuthContinuation")


@_attrs_define
class OAuthContinuation:
    """
    Attributes:
        external_auth_id (str):
        scopes (list[ExternalScope]): Tradebird permissions explicitly approved on this screen; checked against current
            authority. Provider identity scopes never grant these permissions.
    """

    external_auth_id: str
    scopes: list[ExternalScope]

    def to_dict(self) -> dict[str, Any]:
        external_auth_id = self.external_auth_id

        scopes = []
        for scopes_item_data in self.scopes:
            scopes_item = scopes_item_data.value
            scopes.append(scopes_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "external_auth_id": external_auth_id,
                "scopes": scopes,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        external_auth_id = d.pop("external_auth_id")

        scopes = []
        _scopes = d.pop("scopes")
        for scopes_item_data in _scopes:
            scopes_item = ExternalScope(scopes_item_data)

            scopes.append(scopes_item)

        o_auth_continuation = cls(
            external_auth_id=external_auth_id,
            scopes=scopes,
        )

        return o_auth_continuation
