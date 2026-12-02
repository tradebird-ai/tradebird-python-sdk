from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.network_request_state import NetworkRequestState
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.network_request_result import NetworkRequestResult


T = TypeVar("T", bound="NetworkRequest")


@_attrs_define
class NetworkRequest:
    """Buyer-safe saved execution state. Waiting means further authorization or team input is needed; the buyer may
    continue other discussion. Reading status never runs or restarts work. Private prompts, inputs and errors are
    absent.

        Attributes:
            id (UUID):
            conversation_id (UUID):
            state (NetworkRequestState):
            result (NetworkRequestResult | Unset):
    """

    id: UUID
    conversation_id: UUID
    state: NetworkRequestState
    result: NetworkRequestResult | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        conversation_id = str(self.conversation_id)

        state = self.state.value

        result: dict[str, Any] | Unset = UNSET
        if not isinstance(self.result, Unset):
            result = self.result.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "conversation_id": conversation_id,
                "state": state,
            }
        )
        if result is not UNSET:
            field_dict["result"] = result

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.network_request_result import NetworkRequestResult  # noqa: PLC0415

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        conversation_id = UUID(d.pop("conversation_id"))

        state = NetworkRequestState(d.pop("state"))

        _result = d.pop("result", UNSET)
        result: NetworkRequestResult | Unset
        if isinstance(_result, Unset):
            result = UNSET
        else:
            result = NetworkRequestResult.from_dict(_result)

        network_request = cls(
            id=id,
            conversation_id=conversation_id,
            state=state,
            result=result,
        )

        return network_request
