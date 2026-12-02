from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.authoring_handover_delivery_state import AuthoringHandoverDeliveryState
from ..models.authoring_handover_delivery_transport import AuthoringHandoverDeliveryTransport

T = TypeVar("T", bound="AuthoringHandoverDelivery")


@_attrs_define
class AuthoringHandoverDelivery:
    """
    Attributes:
        id (UUID):
        transport (AuthoringHandoverDeliveryTransport):
        state (AuthoringHandoverDeliveryState):
    """

    id: UUID
    transport: AuthoringHandoverDeliveryTransport
    state: AuthoringHandoverDeliveryState

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        transport = self.transport.value

        state = self.state.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "transport": transport,
                "state": state,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        transport = AuthoringHandoverDeliveryTransport(d.pop("transport"))

        state = AuthoringHandoverDeliveryState(d.pop("state"))

        authoring_handover_delivery = cls(
            id=id,
            transport=transport,
            state=state,
        )

        return authoring_handover_delivery
