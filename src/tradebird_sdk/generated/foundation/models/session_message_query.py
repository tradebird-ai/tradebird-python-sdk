from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.session_message_query_layer import SessionMessageQueryLayer
from ..types import UNSET, Unset

T = TypeVar("T", bound="SessionMessageQuery")


@_attrs_define
class SessionMessageQuery:
    """
    Attributes:
        layer (SessionMessageQueryLayer | Unset):  Default: SessionMessageQueryLayer.SHARED.
        limit (int | Unset):  Default: 20.
        before (UUID | Unset):
        after (UUID | Unset):
    """

    layer: SessionMessageQueryLayer | Unset = SessionMessageQueryLayer.SHARED
    limit: int | Unset = 20
    before: UUID | Unset = UNSET
    after: UUID | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        layer: str | Unset = UNSET
        if not isinstance(self.layer, Unset):
            layer = self.layer.value

        limit = self.limit

        before: str | Unset = UNSET
        if not isinstance(self.before, Unset):
            before = str(self.before)

        after: str | Unset = UNSET
        if not isinstance(self.after, Unset):
            after = str(self.after)

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if layer is not UNSET:
            field_dict["layer"] = layer
        if limit is not UNSET:
            field_dict["limit"] = limit
        if before is not UNSET:
            field_dict["before"] = before
        if after is not UNSET:
            field_dict["after"] = after

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _layer = d.pop("layer", UNSET)
        layer: SessionMessageQueryLayer | Unset
        if isinstance(_layer, Unset):
            layer = UNSET
        else:
            layer = SessionMessageQueryLayer(_layer)

        limit = d.pop("limit", UNSET)

        _before = d.pop("before", UNSET)
        before: UUID | Unset
        if isinstance(_before, Unset):
            before = UNSET
        else:
            before = UUID(_before)

        _after = d.pop("after", UNSET)
        after: UUID | Unset
        if isinstance(_after, Unset):
            after = UNSET
        else:
            after = UUID(_after)

        session_message_query = cls(
            layer=layer,
            limit=limit,
            before=before,
            after=after,
        )

        return session_message_query
