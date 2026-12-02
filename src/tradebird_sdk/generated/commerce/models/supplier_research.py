from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.supplier_research_status import SupplierResearchStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.published_seller_profile_snapshot import PublishedSellerProfileSnapshot
    from ..models.supplier_research_progress import SupplierResearchProgress


T = TypeVar("T", bound="SupplierResearch")


@_attrs_define
class SupplierResearch:
    """
    Attributes:
        id (UUID):
        status (SupplierResearchStatus):
        base_revision (str):
        draft_url (str):
        failure_code (str | Unset):
        preview (PublishedSellerProfileSnapshot | Unset):
        progress (SupplierResearchProgress | Unset):
    """

    id: UUID
    status: SupplierResearchStatus
    base_revision: str
    draft_url: str
    failure_code: str | Unset = UNSET
    preview: PublishedSellerProfileSnapshot | Unset = UNSET
    progress: SupplierResearchProgress | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        status = self.status.value

        base_revision = self.base_revision

        draft_url = self.draft_url

        failure_code = self.failure_code

        preview: dict[str, Any] | Unset = UNSET
        if not isinstance(self.preview, Unset):
            preview = self.preview.to_dict()

        progress: dict[str, Any] | Unset = UNSET
        if not isinstance(self.progress, Unset):
            progress = self.progress.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "status": status,
                "base_revision": base_revision,
                "draft_url": draft_url,
            }
        )
        if failure_code is not UNSET:
            field_dict["failure_code"] = failure_code
        if preview is not UNSET:
            field_dict["preview"] = preview
        if progress is not UNSET:
            field_dict["progress"] = progress

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.published_seller_profile_snapshot import (
            PublishedSellerProfileSnapshot,  # noqa: PLC0415
        )
        from ..models.supplier_research_progress import SupplierResearchProgress  # noqa: PLC0415

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        status = SupplierResearchStatus(d.pop("status"))

        base_revision = d.pop("base_revision")

        draft_url = d.pop("draft_url")

        failure_code = d.pop("failure_code", UNSET)

        _preview = d.pop("preview", UNSET)
        preview: PublishedSellerProfileSnapshot | Unset
        if isinstance(_preview, Unset):
            preview = UNSET
        else:
            preview = PublishedSellerProfileSnapshot.from_dict(_preview)

        _progress = d.pop("progress", UNSET)
        progress: SupplierResearchProgress | Unset
        if isinstance(_progress, Unset):
            progress = UNSET
        else:
            progress = SupplierResearchProgress.from_dict(_progress)

        supplier_research = cls(
            id=id,
            status=status,
            base_revision=base_revision,
            draft_url=draft_url,
            failure_code=failure_code,
            preview=preview,
            progress=progress,
        )

        return supplier_research
