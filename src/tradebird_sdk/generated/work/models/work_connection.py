from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

T = TypeVar("T", bound="WorkConnection")


@_attrs_define
class WorkConnection:
    """
    Attributes:
        requirement (str):
        connection_id (UUID):
        account_id (str):
        account_name (str):
    """

    requirement: str
    connection_id: UUID
    account_id: str
    account_name: str

    def to_dict(self) -> dict[str, Any]:
        requirement = self.requirement

        connection_id = str(self.connection_id)

        account_id = self.account_id

        account_name = self.account_name

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "requirement": requirement,
                "connection_id": connection_id,
                "account_id": account_id,
                "account_name": account_name,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        requirement = d.pop("requirement")

        connection_id = UUID(d.pop("connection_id"))

        account_id = d.pop("account_id")

        account_name = d.pop("account_name")

        work_connection = cls(
            requirement=requirement,
            connection_id=connection_id,
            account_id=account_id,
            account_name=account_name,
        )

        return work_connection
