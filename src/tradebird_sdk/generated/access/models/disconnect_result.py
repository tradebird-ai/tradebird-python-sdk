from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.disconnect_result_provider_revocation_state import (
    DisconnectResultProviderRevocationState,
)

T = TypeVar("T", bound="DisconnectResult")


@_attrs_define
class DisconnectResult:
    """
    Attributes:
        revoked (bool):
        provider_revocation_state (DisconnectResultProviderRevocationState): Company-local disconnect does not request
            global provider revocation. Returns not_requested unless provider revocation was already completed. Pending is
            retained for compatibility with earlier clients.
    """

    revoked: bool
    provider_revocation_state: DisconnectResultProviderRevocationState

    def to_dict(self) -> dict[str, Any]:
        revoked = self.revoked

        provider_revocation_state = self.provider_revocation_state.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "revoked": revoked,
                "provider_revocation_state": provider_revocation_state,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        revoked = d.pop("revoked")

        provider_revocation_state = DisconnectResultProviderRevocationState(
            d.pop("provider_revocation_state")
        )

        disconnect_result = cls(
            revoked=revoked,
            provider_revocation_state=provider_revocation_state,
        )

        return disconnect_result
