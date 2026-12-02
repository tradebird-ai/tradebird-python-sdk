from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.knowledge_version_summary import KnowledgeVersionSummary


T = TypeVar("T", bound="KnowledgeHistory")


@_attrs_define
class KnowledgeHistory:
    """Up to 50 versions, newest first. Use next_before_version for the next page.

    Attributes:
        versions (list[KnowledgeVersionSummary]):
        next_before_version (int | Unset):
    """

    versions: list[KnowledgeVersionSummary]
    next_before_version: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        versions = []
        for versions_item_data in self.versions:
            versions_item = versions_item_data.to_dict()
            versions.append(versions_item)

        next_before_version = self.next_before_version

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "versions": versions,
            }
        )
        if next_before_version is not UNSET:
            field_dict["next_before_version"] = next_before_version

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.knowledge_version_summary import KnowledgeVersionSummary  # noqa: PLC0415

        d = dict(src_dict)
        versions = []
        _versions = d.pop("versions")
        for versions_item_data in _versions:
            versions_item = KnowledgeVersionSummary.from_dict(versions_item_data)

            versions.append(versions_item)

        next_before_version = d.pop("next_before_version", UNSET)

        knowledge_history = cls(
            versions=versions,
            next_before_version=next_before_version,
        )

        knowledge_history.additional_properties = d
        return knowledge_history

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
