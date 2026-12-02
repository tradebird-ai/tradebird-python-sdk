from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.coding_event_kind import CodingEventKind
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.coding_event_payload import CodingEventPayload


T = TypeVar("T", bound="CodingEvent")


@_attrs_define
class CodingEvent:
    """
    Attributes:
        id (int):
        kind (CodingEventKind):
        payload (CodingEventPayload):
        created_at (datetime.datetime):
        request_id (UUID | Unset):
    """

    id: int
    kind: CodingEventKind
    payload: CodingEventPayload
    created_at: datetime.datetime
    request_id: UUID | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        kind = self.kind.value

        payload = self.payload.to_dict()

        created_at = self.created_at.isoformat()

        request_id: str | Unset = UNSET
        if not isinstance(self.request_id, Unset):
            request_id = str(self.request_id)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "kind": kind,
                "payload": payload,
                "created_at": created_at,
            }
        )
        if request_id is not UNSET:
            field_dict["request_id"] = request_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.coding_event_payload import CodingEventPayload  # noqa: PLC0415

        d = dict(src_dict)
        id = d.pop("id")

        kind = CodingEventKind(d.pop("kind"))

        payload = CodingEventPayload.from_dict(d.pop("payload"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        _request_id = d.pop("request_id", UNSET)
        request_id: UUID | Unset
        if isinstance(_request_id, Unset):
            request_id = UNSET
        else:
            request_id = UUID(_request_id)

        coding_event = cls(
            id=id,
            kind=kind,
            payload=payload,
            created_at=created_at,
            request_id=request_id,
        )

        return coding_event
