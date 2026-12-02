from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.network_message_feedback_result_error import NetworkMessageFeedbackResultError
from ..models.network_message_feedback_result_status import NetworkMessageFeedbackResultStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.network_feedback_receipt import NetworkFeedbackReceipt


T = TypeVar("T", bound="NetworkMessageFeedbackResult")


@_attrs_define
class NetworkMessageFeedbackResult:
    """
    Attributes:
        request_key (UUID):
        status (NetworkMessageFeedbackResultStatus):
        receipt (NetworkFeedbackReceipt | Unset):
        error (NetworkMessageFeedbackResultError | Unset):
    """

    request_key: UUID
    status: NetworkMessageFeedbackResultStatus
    receipt: NetworkFeedbackReceipt | Unset = UNSET
    error: NetworkMessageFeedbackResultError | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        request_key = str(self.request_key)

        status = self.status.value

        receipt: dict[str, Any] | Unset = UNSET
        if not isinstance(self.receipt, Unset):
            receipt = self.receipt.to_dict()

        error: str | Unset = UNSET
        if not isinstance(self.error, Unset):
            error = self.error.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "request_key": request_key,
                "status": status,
            }
        )
        if receipt is not UNSET:
            field_dict["receipt"] = receipt
        if error is not UNSET:
            field_dict["error"] = error

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.network_feedback_receipt import NetworkFeedbackReceipt  # noqa: PLC0415

        d = dict(src_dict)
        request_key = UUID(d.pop("request_key"))

        status = NetworkMessageFeedbackResultStatus(d.pop("status"))

        _receipt = d.pop("receipt", UNSET)
        receipt: NetworkFeedbackReceipt | Unset
        if isinstance(_receipt, Unset):
            receipt = UNSET
        else:
            receipt = NetworkFeedbackReceipt.from_dict(_receipt)

        _error = d.pop("error", UNSET)
        error: NetworkMessageFeedbackResultError | Unset
        if isinstance(_error, Unset):
            error = UNSET
        else:
            error = NetworkMessageFeedbackResultError(_error)

        network_message_feedback_result = cls(
            request_key=request_key,
            status=status,
            receipt=receipt,
            error=error,
        )

        return network_message_feedback_result
