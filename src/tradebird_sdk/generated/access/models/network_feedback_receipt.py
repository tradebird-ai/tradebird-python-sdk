from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.network_feedback_receipt_kind import NetworkFeedbackReceiptKind
from ..types import UNSET, Unset

T = TypeVar("T", bound="NetworkFeedbackReceipt")


@_attrs_define
class NetworkFeedbackReceipt:
    """
    Attributes:
        id (UUID):
        revision (int):
        kind (NetworkFeedbackReceiptKind):
        edit_token (str | Unset): Returned only on the original anonymous creation. Keep it private if you want to edit
            or read this assessment. A lost token cannot be recovered from an idempotency key.
    """

    id: UUID
    revision: int
    kind: NetworkFeedbackReceiptKind
    edit_token: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        revision = self.revision

        kind = self.kind.value

        edit_token = self.edit_token

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "revision": revision,
                "kind": kind,
            }
        )
        if edit_token is not UNSET:
            field_dict["edit_token"] = edit_token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        revision = d.pop("revision")

        kind = NetworkFeedbackReceiptKind(d.pop("kind"))

        edit_token = d.pop("edit_token", UNSET)

        network_feedback_receipt = cls(
            id=id,
            revision=revision,
            kind=kind,
            edit_token=edit_token,
        )

        return network_feedback_receipt
