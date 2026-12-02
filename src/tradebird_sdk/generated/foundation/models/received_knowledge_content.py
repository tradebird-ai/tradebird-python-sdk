from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.received_knowledge_content_object import ReceivedKnowledgeContentObject

if TYPE_CHECKING:
    from ..models.knowledge import Knowledge
    from ..models.knowledge_share import KnowledgeShare
    from ..models.knowledge_version import KnowledgeVersion


T = TypeVar("T", bound="ReceivedKnowledgeContent")


@_attrs_define
class ReceivedKnowledgeContent:
    """
    Attributes:
        object_ (ReceivedKnowledgeContentObject):
        share (KnowledgeShare):
        knowledge (Knowledge):
        version (KnowledgeVersion):
    """

    object_: ReceivedKnowledgeContentObject
    share: KnowledgeShare
    knowledge: Knowledge
    version: KnowledgeVersion
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.value

        share = self.share.to_dict()

        knowledge = self.knowledge.to_dict()

        version = self.version.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "share": share,
                "knowledge": knowledge,
                "version": version,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.knowledge import Knowledge  # noqa: PLC0415
        from ..models.knowledge_share import KnowledgeShare  # noqa: PLC0415
        from ..models.knowledge_version import KnowledgeVersion  # noqa: PLC0415

        d = dict(src_dict)
        object_ = ReceivedKnowledgeContentObject(d.pop("object"))

        share = KnowledgeShare.from_dict(d.pop("share"))

        knowledge = Knowledge.from_dict(d.pop("knowledge"))

        version = KnowledgeVersion.from_dict(d.pop("version"))

        received_knowledge_content = cls(
            object_=object_,
            share=share,
            knowledge=knowledge,
            version=version,
        )

        received_knowledge_content.additional_properties = d
        return received_knowledge_content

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
