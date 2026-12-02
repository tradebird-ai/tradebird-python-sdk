from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.knowledge_replacement import KnowledgeReplacement


T = TypeVar("T", bound="EditKnowledgeContent")


@_attrs_define
class EditKnowledgeContent:
    """
    Attributes:
        base_version_id (UUID):
        replacements (list[KnowledgeReplacement]):
    """

    base_version_id: UUID
    replacements: list[KnowledgeReplacement]

    def to_dict(self) -> dict[str, Any]:
        base_version_id = str(self.base_version_id)

        replacements = []
        for replacements_item_data in self.replacements:
            replacements_item = replacements_item_data.to_dict()
            replacements.append(replacements_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "base_version_id": base_version_id,
                "replacements": replacements,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.knowledge_replacement import KnowledgeReplacement  # noqa: PLC0415

        d = dict(src_dict)
        base_version_id = UUID(d.pop("base_version_id"))

        replacements = []
        _replacements = d.pop("replacements")
        for replacements_item_data in _replacements:
            replacements_item = KnowledgeReplacement.from_dict(replacements_item_data)

            replacements.append(replacements_item)

        edit_knowledge_content = cls(
            base_version_id=base_version_id,
            replacements=replacements,
        )

        return edit_knowledge_content
