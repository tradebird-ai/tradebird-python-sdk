from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

T = TypeVar("T", bound="CompareKnowledgeContent")


@_attrs_define
class CompareKnowledgeContent:
    """
    Attributes:
        from_version_id (UUID):
        to_version_id (UUID):
    """

    from_version_id: UUID
    to_version_id: UUID

    def to_dict(self) -> dict[str, Any]:
        from_version_id = str(self.from_version_id)

        to_version_id = str(self.to_version_id)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "from_version_id": from_version_id,
                "to_version_id": to_version_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        from_version_id = UUID(d.pop("from_version_id"))

        to_version_id = UUID(d.pop("to_version_id"))

        compare_knowledge_content = cls(
            from_version_id=from_version_id,
            to_version_id=to_version_id,
        )

        return compare_knowledge_content
