from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.seller_profile_publication_object import SellerProfilePublicationObject
from ..models.seller_profile_publication_snapshot_kind import SellerProfilePublicationSnapshotKind
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.published_seller_profile_snapshot import PublishedSellerProfileSnapshot


T = TypeVar("T", bound="SellerProfilePublication")


@_attrs_define
class SellerProfilePublication:
    """
    Attributes:
        object_ (SellerProfilePublicationObject):
        id (UUID):
        tenant_id (UUID):
        schema_version (int):
        snapshot_kind (SellerProfilePublicationSnapshotKind):
        snapshot_hash (str):
        snapshot (PublishedSellerProfileSnapshot):
        published_at (datetime.datetime):
        created_at (datetime.datetime):
        marketplace_company_id (None | Unset | UUID):
        public_url (None | str | Unset):
    """

    object_: SellerProfilePublicationObject
    id: UUID
    tenant_id: UUID
    schema_version: int
    snapshot_kind: SellerProfilePublicationSnapshotKind
    snapshot_hash: str
    snapshot: PublishedSellerProfileSnapshot
    published_at: datetime.datetime
    created_at: datetime.datetime
    marketplace_company_id: None | Unset | UUID = UNSET
    public_url: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.value

        id = str(self.id)

        tenant_id = str(self.tenant_id)

        schema_version = self.schema_version

        snapshot_kind = self.snapshot_kind.value

        snapshot_hash = self.snapshot_hash

        snapshot = self.snapshot.to_dict()

        published_at = self.published_at.isoformat()

        created_at = self.created_at.isoformat()

        marketplace_company_id: None | str | Unset
        if isinstance(self.marketplace_company_id, Unset):
            marketplace_company_id = UNSET
        elif isinstance(self.marketplace_company_id, UUID):
            marketplace_company_id = str(self.marketplace_company_id)
        else:
            marketplace_company_id = self.marketplace_company_id

        public_url: None | str | Unset
        if isinstance(self.public_url, Unset):
            public_url = UNSET
        else:
            public_url = self.public_url

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "id": id,
                "tenant_id": tenant_id,
                "schema_version": schema_version,
                "snapshot_kind": snapshot_kind,
                "snapshot_hash": snapshot_hash,
                "snapshot": snapshot,
                "published_at": published_at,
                "created_at": created_at,
            }
        )
        if marketplace_company_id is not UNSET:
            field_dict["marketplace_company_id"] = marketplace_company_id
        if public_url is not UNSET:
            field_dict["public_url"] = public_url

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.published_seller_profile_snapshot import (
            PublishedSellerProfileSnapshot,  # noqa: PLC0415
        )

        d = dict(src_dict)
        object_ = SellerProfilePublicationObject(d.pop("object"))

        id = UUID(d.pop("id"))

        tenant_id = UUID(d.pop("tenant_id"))

        schema_version = d.pop("schema_version")

        snapshot_kind = SellerProfilePublicationSnapshotKind(d.pop("snapshot_kind"))

        snapshot_hash = d.pop("snapshot_hash")

        snapshot = PublishedSellerProfileSnapshot.from_dict(d.pop("snapshot"))

        published_at = datetime.datetime.fromisoformat(d.pop("published_at"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        def _parse_marketplace_company_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                marketplace_company_id_type_0 = UUID(data)

                return marketplace_company_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        marketplace_company_id = _parse_marketplace_company_id(
            d.pop("marketplace_company_id", UNSET)
        )

        def _parse_public_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        public_url = _parse_public_url(d.pop("public_url", UNSET))

        seller_profile_publication = cls(
            object_=object_,
            id=id,
            tenant_id=tenant_id,
            schema_version=schema_version,
            snapshot_kind=snapshot_kind,
            snapshot_hash=snapshot_hash,
            snapshot=snapshot,
            published_at=published_at,
            created_at=created_at,
            marketplace_company_id=marketplace_company_id,
            public_url=public_url,
        )

        seller_profile_publication.additional_properties = d
        return seller_profile_publication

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
