from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.sandbox_status_status import SandboxStatusStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="SandboxStatus")


@_attrs_define
class SandboxStatus:
    """
    Attributes:
        company_id (UUID):
        sandbox_id (None | UUID):
        name (None | str):
        status (SandboxStatusStatus):
        cleanup_pending (bool | Unset):
    """

    company_id: UUID
    sandbox_id: None | UUID
    name: None | str
    status: SandboxStatusStatus
    cleanup_pending: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        company_id = str(self.company_id)

        sandbox_id: None | str
        if isinstance(self.sandbox_id, UUID):
            sandbox_id = str(self.sandbox_id)
        else:
            sandbox_id = self.sandbox_id

        name: None | str
        name = self.name

        status = self.status.value

        cleanup_pending = self.cleanup_pending

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "company_id": company_id,
                "sandbox_id": sandbox_id,
                "name": name,
                "status": status,
            }
        )
        if cleanup_pending is not UNSET:
            field_dict["cleanup_pending"] = cleanup_pending

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        company_id = UUID(d.pop("company_id"))

        def _parse_sandbox_id(data: object) -> None | UUID:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                sandbox_id_type_0 = UUID(data)

                return sandbox_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | UUID, data)

        sandbox_id = _parse_sandbox_id(d.pop("sandbox_id"))

        def _parse_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        name = _parse_name(d.pop("name"))

        status = SandboxStatusStatus(d.pop("status"))

        cleanup_pending = d.pop("cleanup_pending", UNSET)

        sandbox_status = cls(
            company_id=company_id,
            sandbox_id=sandbox_id,
            name=name,
            status=status,
            cleanup_pending=cleanup_pending,
        )

        sandbox_status.additional_properties = d
        return sandbox_status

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
