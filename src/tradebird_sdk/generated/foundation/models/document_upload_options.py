from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.document_type import DocumentType
from ..models.document_upload_options_knowledge_root_kind import (
    DocumentUploadOptionsKnowledgeRootKind,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="DocumentUploadOptions")


@_attrs_define
class DocumentUploadOptions:
    """
    Attributes:
        knowledge_parent_id (UUID | Unset): Existing managed shared folder destination. Required for company keys.
            Cannot be combined with knowledge_path or a personal root.
        buying_space_id (UUID | Unset):
        conversation_id (UUID | Unset):
        document_type (DocumentType | Unset):
        knowledge_root_kind (DocumentUploadOptionsKnowledgeRootKind | Unset):  Default:
            DocumentUploadOptionsKnowledgeRootKind.PERSONAL.
        knowledge_path (str | Unset):
    """

    knowledge_parent_id: UUID | Unset = UNSET
    buying_space_id: UUID | Unset = UNSET
    conversation_id: UUID | Unset = UNSET
    document_type: DocumentType | Unset = UNSET
    knowledge_root_kind: DocumentUploadOptionsKnowledgeRootKind | Unset = (
        DocumentUploadOptionsKnowledgeRootKind.PERSONAL
    )
    knowledge_path: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        knowledge_parent_id: str | Unset = UNSET
        if not isinstance(self.knowledge_parent_id, Unset):
            knowledge_parent_id = str(self.knowledge_parent_id)

        buying_space_id: str | Unset = UNSET
        if not isinstance(self.buying_space_id, Unset):
            buying_space_id = str(self.buying_space_id)

        conversation_id: str | Unset = UNSET
        if not isinstance(self.conversation_id, Unset):
            conversation_id = str(self.conversation_id)

        document_type: str | Unset = UNSET
        if not isinstance(self.document_type, Unset):
            document_type = self.document_type.value

        knowledge_root_kind: str | Unset = UNSET
        if not isinstance(self.knowledge_root_kind, Unset):
            knowledge_root_kind = self.knowledge_root_kind.value

        knowledge_path = self.knowledge_path

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if knowledge_parent_id is not UNSET:
            field_dict["knowledge_parent_id"] = knowledge_parent_id
        if buying_space_id is not UNSET:
            field_dict["buying_space_id"] = buying_space_id
        if conversation_id is not UNSET:
            field_dict["conversation_id"] = conversation_id
        if document_type is not UNSET:
            field_dict["document_type"] = document_type
        if knowledge_root_kind is not UNSET:
            field_dict["knowledge_root_kind"] = knowledge_root_kind
        if knowledge_path is not UNSET:
            field_dict["knowledge_path"] = knowledge_path

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _knowledge_parent_id = d.pop("knowledge_parent_id", UNSET)
        knowledge_parent_id: UUID | Unset
        if isinstance(_knowledge_parent_id, Unset):
            knowledge_parent_id = UNSET
        else:
            knowledge_parent_id = UUID(_knowledge_parent_id)

        _buying_space_id = d.pop("buying_space_id", UNSET)
        buying_space_id: UUID | Unset
        if isinstance(_buying_space_id, Unset):
            buying_space_id = UNSET
        else:
            buying_space_id = UUID(_buying_space_id)

        _conversation_id = d.pop("conversation_id", UNSET)
        conversation_id: UUID | Unset
        if isinstance(_conversation_id, Unset):
            conversation_id = UNSET
        else:
            conversation_id = UUID(_conversation_id)

        _document_type = d.pop("document_type", UNSET)
        document_type: DocumentType | Unset
        if isinstance(_document_type, Unset):
            document_type = UNSET
        else:
            document_type = DocumentType(_document_type)

        _knowledge_root_kind = d.pop("knowledge_root_kind", UNSET)
        knowledge_root_kind: DocumentUploadOptionsKnowledgeRootKind | Unset
        if isinstance(_knowledge_root_kind, Unset):
            knowledge_root_kind = UNSET
        else:
            knowledge_root_kind = DocumentUploadOptionsKnowledgeRootKind(_knowledge_root_kind)

        knowledge_path = d.pop("knowledge_path", UNSET)

        document_upload_options = cls(
            knowledge_parent_id=knowledge_parent_id,
            buying_space_id=buying_space_id,
            conversation_id=conversation_id,
            document_type=document_type,
            knowledge_root_kind=knowledge_root_kind,
            knowledge_path=knowledge_path,
        )

        return document_upload_options
