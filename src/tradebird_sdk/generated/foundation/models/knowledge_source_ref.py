from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.knowledge_source_claim_kind import KnowledgeSourceClaimKind
from ..models.knowledge_source_type import KnowledgeSourceType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.knowledge_source_ref_metadata import KnowledgeSourceRefMetadata


T = TypeVar("T", bound="KnowledgeSourceRef")


@_attrs_define
class KnowledgeSourceRef:
    """
    Attributes:
        source_type (KnowledgeSourceType):
        claim_kind (KnowledgeSourceClaimKind):
        source_id (None | Unset | UUID):
        quote_text (str | Unset):
        source_summary (str | Unset):
        metadata (KnowledgeSourceRefMetadata | Unset):
    """

    source_type: KnowledgeSourceType
    claim_kind: KnowledgeSourceClaimKind
    source_id: None | Unset | UUID = UNSET
    quote_text: str | Unset = UNSET
    source_summary: str | Unset = UNSET
    metadata: KnowledgeSourceRefMetadata | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        source_type = self.source_type.value

        claim_kind = self.claim_kind.value

        source_id: None | str | Unset
        if isinstance(self.source_id, Unset):
            source_id = UNSET
        elif isinstance(self.source_id, UUID):
            source_id = str(self.source_id)
        else:
            source_id = self.source_id

        quote_text = self.quote_text

        source_summary = self.source_summary

        metadata: dict[str, Any] | Unset = UNSET
        if not isinstance(self.metadata, Unset):
            metadata = self.metadata.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "source_type": source_type,
                "claim_kind": claim_kind,
            }
        )
        if source_id is not UNSET:
            field_dict["source_id"] = source_id
        if quote_text is not UNSET:
            field_dict["quote_text"] = quote_text
        if source_summary is not UNSET:
            field_dict["source_summary"] = source_summary
        if metadata is not UNSET:
            field_dict["metadata"] = metadata

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.knowledge_source_ref_metadata import (
            KnowledgeSourceRefMetadata,  # noqa: PLC0415
        )

        d = dict(src_dict)
        source_type = KnowledgeSourceType(d.pop("source_type"))

        claim_kind = KnowledgeSourceClaimKind(d.pop("claim_kind"))

        def _parse_source_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                source_id_type_0 = UUID(data)

                return source_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        source_id = _parse_source_id(d.pop("source_id", UNSET))

        quote_text = d.pop("quote_text", UNSET)

        source_summary = d.pop("source_summary", UNSET)

        _metadata = d.pop("metadata", UNSET)
        metadata: KnowledgeSourceRefMetadata | Unset
        if isinstance(_metadata, Unset):
            metadata = UNSET
        else:
            metadata = KnowledgeSourceRefMetadata.from_dict(_metadata)

        knowledge_source_ref = cls(
            source_type=source_type,
            claim_kind=claim_kind,
            source_id=source_id,
            quote_text=quote_text,
            source_summary=source_summary,
            metadata=metadata,
        )

        knowledge_source_ref.additional_properties = d
        return knowledge_source_ref

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
