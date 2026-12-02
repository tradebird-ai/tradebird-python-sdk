from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

T = TypeVar("T", bound="PrepareReply")


@_attrs_define
class PrepareReply:
    """
    Attributes:
        request_key (str):
        session_id (UUID):
        content (str):
        document_ids (list[UUID]):
    """

    request_key: str
    session_id: UUID
    content: str
    document_ids: list[UUID]

    def to_dict(self) -> dict[str, Any]:
        request_key = self.request_key

        session_id = str(self.session_id)

        content = self.content

        document_ids = []
        for document_ids_item_data in self.document_ids:
            document_ids_item = str(document_ids_item_data)
            document_ids.append(document_ids_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "request_key": request_key,
                "session_id": session_id,
                "content": content,
                "document_ids": document_ids,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        request_key = d.pop("request_key")

        session_id = UUID(d.pop("session_id"))

        content = d.pop("content")

        document_ids = []
        _document_ids = d.pop("document_ids")
        for document_ids_item_data in _document_ids:
            document_ids_item = UUID(document_ids_item_data)

            document_ids.append(document_ids_item)

        prepare_reply = cls(
            request_key=request_key,
            session_id=session_id,
            content=content,
            document_ids=document_ids,
        )

        return prepare_reply
