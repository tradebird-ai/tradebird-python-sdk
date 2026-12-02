from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="WorkspaceSellingOpportunityQuery")


@_attrs_define
class WorkspaceSellingOpportunityQuery:
    """
    Attributes:
        limit (int | Unset):  Default: 50.
        cursor (UUID | Unset):
        query (str | Unset):
        needs_response (bool | Unset):
        buyer_tenant_id (UUID | Unset):
    """

    limit: int | Unset = 50
    cursor: UUID | Unset = UNSET
    query: str | Unset = UNSET
    needs_response: bool | Unset = UNSET
    buyer_tenant_id: UUID | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        limit = self.limit

        cursor: str | Unset = UNSET
        if not isinstance(self.cursor, Unset):
            cursor = str(self.cursor)

        query = self.query

        needs_response = self.needs_response

        buyer_tenant_id: str | Unset = UNSET
        if not isinstance(self.buyer_tenant_id, Unset):
            buyer_tenant_id = str(self.buyer_tenant_id)

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if limit is not UNSET:
            field_dict["limit"] = limit
        if cursor is not UNSET:
            field_dict["cursor"] = cursor
        if query is not UNSET:
            field_dict["query"] = query
        if needs_response is not UNSET:
            field_dict["needs_response"] = needs_response
        if buyer_tenant_id is not UNSET:
            field_dict["buyer_tenant_id"] = buyer_tenant_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        limit = d.pop("limit", UNSET)

        _cursor = d.pop("cursor", UNSET)
        cursor: UUID | Unset
        if isinstance(_cursor, Unset):
            cursor = UNSET
        else:
            cursor = UUID(_cursor)

        query = d.pop("query", UNSET)

        needs_response = d.pop("needs_response", UNSET)

        _buyer_tenant_id = d.pop("buyer_tenant_id", UNSET)
        buyer_tenant_id: UUID | Unset
        if isinstance(_buyer_tenant_id, Unset):
            buyer_tenant_id = UNSET
        else:
            buyer_tenant_id = UUID(_buyer_tenant_id)

        workspace_selling_opportunity_query = cls(
            limit=limit,
            cursor=cursor,
            query=query,
            needs_response=needs_response,
            buyer_tenant_id=buyer_tenant_id,
        )

        return workspace_selling_opportunity_query
