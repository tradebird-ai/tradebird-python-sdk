from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.ask_tradebird_receipt_status import AskTradebirdReceiptStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="AskTradebirdReceipt")


@_attrs_define
class AskTradebirdReceipt:
    """
    Attributes:
        conversation_id (UUID):
        agent_run_id (UUID):
        status (AskTradebirdReceiptStatus):
        answer (str | Unset): The plain-text assistant answer when the run has completed and the caller can still read
            its content.
    """

    conversation_id: UUID
    agent_run_id: UUID
    status: AskTradebirdReceiptStatus
    answer: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        conversation_id = str(self.conversation_id)

        agent_run_id = str(self.agent_run_id)

        status = self.status.value

        answer = self.answer

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "conversation_id": conversation_id,
                "agent_run_id": agent_run_id,
                "status": status,
            }
        )
        if answer is not UNSET:
            field_dict["answer"] = answer

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        conversation_id = UUID(d.pop("conversation_id"))

        agent_run_id = UUID(d.pop("agent_run_id"))

        status = AskTradebirdReceiptStatus(d.pop("status"))

        answer = d.pop("answer", UNSET)

        ask_tradebird_receipt = cls(
            conversation_id=conversation_id,
            agent_run_id=agent_run_id,
            status=status,
            answer=answer,
        )

        return ask_tradebird_receipt
