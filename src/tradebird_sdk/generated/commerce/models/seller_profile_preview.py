from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.seller_profile_preview_object import SellerProfilePreviewObject
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.published_seller_profile_snapshot import PublishedSellerProfileSnapshot
    from ..models.seller_profile_change_summary import SellerProfileChangeSummary
    from ..models.seller_profile_task import SellerProfileTask


T = TypeVar("T", bound="SellerProfilePreview")


@_attrs_define
class SellerProfilePreview:
    """
    Attributes:
        object_ (SellerProfilePreviewObject):
        snapshot (PublishedSellerProfileSnapshot):
        change_summary (SellerProfileChangeSummary):
        can_publish (bool):
        publish_requirements (list[SellerProfileTask]):
        draft_revision (str):
        publish_blockers (list[str] | Unset):
    """

    object_: SellerProfilePreviewObject
    snapshot: PublishedSellerProfileSnapshot
    change_summary: SellerProfileChangeSummary
    can_publish: bool
    publish_requirements: list[SellerProfileTask]
    draft_revision: str
    publish_blockers: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.value

        snapshot = self.snapshot.to_dict()

        change_summary = self.change_summary.to_dict()

        can_publish = self.can_publish

        publish_requirements = []
        for publish_requirements_item_data in self.publish_requirements:
            publish_requirements_item = publish_requirements_item_data.to_dict()
            publish_requirements.append(publish_requirements_item)

        draft_revision = self.draft_revision

        publish_blockers: list[str] | Unset = UNSET
        if not isinstance(self.publish_blockers, Unset):
            publish_blockers = self.publish_blockers

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "snapshot": snapshot,
                "change_summary": change_summary,
                "can_publish": can_publish,
                "publish_requirements": publish_requirements,
                "draft_revision": draft_revision,
            }
        )
        if publish_blockers is not UNSET:
            field_dict["publish_blockers"] = publish_blockers

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.published_seller_profile_snapshot import (
            PublishedSellerProfileSnapshot,  # noqa: PLC0415
        )
        from ..models.seller_profile_change_summary import (
            SellerProfileChangeSummary,  # noqa: PLC0415
        )
        from ..models.seller_profile_task import SellerProfileTask  # noqa: PLC0415

        d = dict(src_dict)
        object_ = SellerProfilePreviewObject(d.pop("object"))

        snapshot = PublishedSellerProfileSnapshot.from_dict(d.pop("snapshot"))

        change_summary = SellerProfileChangeSummary.from_dict(d.pop("change_summary"))

        can_publish = d.pop("can_publish")

        publish_requirements = []
        _publish_requirements = d.pop("publish_requirements")
        for publish_requirements_item_data in _publish_requirements:
            publish_requirements_item = SellerProfileTask.from_dict(publish_requirements_item_data)

            publish_requirements.append(publish_requirements_item)

        draft_revision = d.pop("draft_revision")

        publish_blockers = cast(list[str], d.pop("publish_blockers", UNSET))

        seller_profile_preview = cls(
            object_=object_,
            snapshot=snapshot,
            change_summary=change_summary,
            can_publish=can_publish,
            publish_requirements=publish_requirements,
            draft_revision=draft_revision,
            publish_blockers=publish_blockers,
        )

        seller_profile_preview.additional_properties = d
        return seller_profile_preview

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
