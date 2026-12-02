from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="NetworkRequestCancel")


@_attrs_define
class NetworkRequestCancel:
    """
    Attributes:
        company_slug (str):
        id (UUID):
        request_key (UUID):
        context_token (str | Unset): Use only for anonymous continuation. Keep private; never put in URLs or supplier
            output.
    """

    company_slug: str
    id: UUID
    request_key: UUID
    context_token: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        company_slug = self.company_slug

        id = str(self.id)

        request_key = str(self.request_key)

        context_token = self.context_token

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "company_slug": company_slug,
                "id": id,
                "request_key": request_key,
            }
        )
        if context_token is not UNSET:
            field_dict["context_token"] = context_token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        company_slug = d.pop("company_slug")

        id = UUID(d.pop("id"))

        request_key = UUID(d.pop("request_key"))

        context_token = d.pop("context_token", UNSET)

        network_request_cancel = cls(
            company_slug=company_slug,
            id=id,
            request_key=request_key,
            context_token=context_token,
        )

        return network_request_cancel
