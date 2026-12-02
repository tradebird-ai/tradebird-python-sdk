from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.work_diagnostic_input import WorkDiagnosticInput


T = TypeVar("T", bound="WorkDiagnostic")


@_attrs_define
class WorkDiagnostic:
    """
    Attributes:
        id (UUID):
        attempt_id (UUID):
        received_at (datetime.datetime):
        expires_at (datetime.datetime):
        observation (WorkDiagnosticInput):
    """

    id: UUID
    attempt_id: UUID
    received_at: datetime.datetime
    expires_at: datetime.datetime
    observation: WorkDiagnosticInput

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        attempt_id = str(self.attempt_id)

        received_at = self.received_at.isoformat()

        expires_at = self.expires_at.isoformat()

        observation = self.observation.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "attempt_id": attempt_id,
                "received_at": received_at,
                "expires_at": expires_at,
                "observation": observation,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.work_diagnostic_input import WorkDiagnosticInput  # noqa: PLC0415

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        attempt_id = UUID(d.pop("attempt_id"))

        received_at = datetime.datetime.fromisoformat(d.pop("received_at"))

        expires_at = datetime.datetime.fromisoformat(d.pop("expires_at"))

        observation = WorkDiagnosticInput.from_dict(d.pop("observation"))

        work_diagnostic = cls(
            id=id,
            attempt_id=attempt_id,
            received_at=received_at,
            expires_at=expires_at,
            observation=observation,
        )

        return work_diagnostic
