from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.workspace_close_confirmation import WorkspaceCloseConfirmation

T = TypeVar("T", bound="WorkspaceClose")


@_attrs_define
class WorkspaceClose:
    """
    Attributes:
        confirmation (WorkspaceCloseConfirmation):
        workspace_id (UUID):
        expected_name (str):
    """

    confirmation: WorkspaceCloseConfirmation
    workspace_id: UUID
    expected_name: str

    def to_dict(self) -> dict[str, Any]:
        confirmation = self.confirmation.value

        workspace_id = str(self.workspace_id)

        expected_name = self.expected_name

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "confirmation": confirmation,
                "workspace_id": workspace_id,
                "expected_name": expected_name,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        confirmation = WorkspaceCloseConfirmation(d.pop("confirmation"))

        workspace_id = UUID(d.pop("workspace_id"))

        expected_name = d.pop("expected_name")

        workspace_close = cls(
            confirmation=confirmation,
            workspace_id=workspace_id,
            expected_name=expected_name,
        )

        return workspace_close
