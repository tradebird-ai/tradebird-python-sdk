from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="CreateCodingSessionInput")


@_attrs_define
class CreateCodingSessionInput:
    """
    Attributes:
        origin_conversation_id (UUID | Unset): Continue the caller's own private conversation. Source access is
            rechecked; no transcript is shared with project collaborators.
    """

    origin_conversation_id: UUID | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        origin_conversation_id: str | Unset = UNSET
        if not isinstance(self.origin_conversation_id, Unset):
            origin_conversation_id = str(self.origin_conversation_id)

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if origin_conversation_id is not UNSET:
            field_dict["origin_conversation_id"] = origin_conversation_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _origin_conversation_id = d.pop("origin_conversation_id", UNSET)
        origin_conversation_id: UUID | Unset
        if isinstance(_origin_conversation_id, Unset):
            origin_conversation_id = UNSET
        else:
            origin_conversation_id = UUID(_origin_conversation_id)

        create_coding_session_input = cls(
            origin_conversation_id=origin_conversation_id,
        )

        return create_coding_session_input
