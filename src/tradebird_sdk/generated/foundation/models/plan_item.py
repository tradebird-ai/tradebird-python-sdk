from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.plan_item_kind import PlanItemKind
from ..models.plan_item_status import PlanItemStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.plan_item_metadata import PlanItemMetadata


T = TypeVar("T", bound="PlanItem")


@_attrs_define
class PlanItem:
    """
    Attributes:
        item_key (str): Stable item key within the Plan.
        kind (PlanItemKind): Simple display kind for a Plan item.
        title (str): Short user-visible task title.
        status (PlanItemStatus): Current status of the Plan item.
        detail (str | Unset): Optional short progress detail.
        metadata (PlanItemMetadata | Unset): Optional machine-readable context for future UI affordances.
    """

    item_key: str
    kind: PlanItemKind
    title: str
    status: PlanItemStatus
    detail: str | Unset = UNSET
    metadata: PlanItemMetadata | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        item_key = self.item_key

        kind = self.kind.value

        title = self.title

        status = self.status.value

        detail = self.detail

        metadata: dict[str, Any] | Unset = UNSET
        if not isinstance(self.metadata, Unset):
            metadata = self.metadata.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "item_key": item_key,
                "kind": kind,
                "title": title,
                "status": status,
            }
        )
        if detail is not UNSET:
            field_dict["detail"] = detail
        if metadata is not UNSET:
            field_dict["metadata"] = metadata

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.plan_item_metadata import PlanItemMetadata  # noqa: PLC0415

        d = dict(src_dict)
        item_key = d.pop("item_key")

        kind = PlanItemKind(d.pop("kind"))

        title = d.pop("title")

        status = PlanItemStatus(d.pop("status"))

        detail = d.pop("detail", UNSET)

        _metadata = d.pop("metadata", UNSET)
        metadata: PlanItemMetadata | Unset
        if isinstance(_metadata, Unset):
            metadata = UNSET
        else:
            metadata = PlanItemMetadata.from_dict(_metadata)

        plan_item = cls(
            item_key=item_key,
            kind=kind,
            title=title,
            status=status,
            detail=detail,
            metadata=metadata,
        )

        plan_item.additional_properties = d
        return plan_item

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
