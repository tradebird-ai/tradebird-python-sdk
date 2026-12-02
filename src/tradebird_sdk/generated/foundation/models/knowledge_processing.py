from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.knowledge_processing_status import KnowledgeProcessingStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="KnowledgeProcessing")


@_attrs_define
class KnowledgeProcessing:
    """
    Attributes:
        source_id (UUID):
        version_id (UUID):
        status (KnowledgeProcessingStatus):
        generation (int):
        failure_code (str | Unset):
    """

    source_id: UUID
    version_id: UUID
    status: KnowledgeProcessingStatus
    generation: int
    failure_code: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        source_id = str(self.source_id)

        version_id = str(self.version_id)

        status = self.status.value

        generation = self.generation

        failure_code = self.failure_code

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "source_id": source_id,
                "version_id": version_id,
                "status": status,
                "generation": generation,
            }
        )
        if failure_code is not UNSET:
            field_dict["failure_code"] = failure_code

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        source_id = UUID(d.pop("source_id"))

        version_id = UUID(d.pop("version_id"))

        status = KnowledgeProcessingStatus(d.pop("status"))

        generation = d.pop("generation")

        failure_code = d.pop("failure_code", UNSET)

        knowledge_processing = cls(
            source_id=source_id,
            version_id=version_id,
            status=status,
            generation=generation,
            failure_code=failure_code,
        )

        return knowledge_processing
