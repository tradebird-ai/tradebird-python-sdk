from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.marketplace_article_relationship_kind import MarketplaceArticleRelationshipKind

T = TypeVar("T", bound="MarketplaceArticleRelationship")


@_attrs_define
class MarketplaceArticleRelationship:
    """
    Attributes:
        kind (MarketplaceArticleRelationshipKind):
        id (UUID):
        title (str):
        url (str):
        summary (None | str):
        reason (None | str):
    """

    kind: MarketplaceArticleRelationshipKind
    id: UUID
    title: str
    url: str
    summary: None | str
    reason: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        kind = self.kind.value

        id = str(self.id)

        title = self.title

        url = self.url

        summary: None | str
        summary = self.summary

        reason: None | str
        reason = self.reason

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "kind": kind,
                "id": id,
                "title": title,
                "url": url,
                "summary": summary,
                "reason": reason,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        kind = MarketplaceArticleRelationshipKind(d.pop("kind"))

        id = UUID(d.pop("id"))

        title = d.pop("title")

        url = d.pop("url")

        def _parse_summary(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        summary = _parse_summary(d.pop("summary"))

        def _parse_reason(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        reason = _parse_reason(d.pop("reason"))

        marketplace_article_relationship = cls(
            kind=kind,
            id=id,
            title=title,
            url=url,
            summary=summary,
            reason=reason,
        )

        marketplace_article_relationship.additional_properties = d
        return marketplace_article_relationship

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
