from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.source_maintenance_mode import SourceMaintenanceMode
from ..models.source_maintenance_state import SourceMaintenanceState
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.source_selection import SourceSelection


T = TypeVar("T", bound="SourceMaintenance")


@_attrs_define
class SourceMaintenance:
    """
    Attributes:
        source_id (UUID):
        selection (SourceSelection): Kind-specific validation is enforced by the source driver. Website is a single
            public URL; connected locations are stable provider item IDs, never authenticated arbitrary URLs.
        mode (SourceMaintenanceMode):
        state (SourceMaintenanceState):
        revision (int):
        failure_code (str):
        last_checked_at (datetime.datetime | Unset):
        last_updated_at (datetime.datetime | Unset):
        next_check_at (datetime.datetime | Unset):
    """

    source_id: UUID
    selection: SourceSelection
    mode: SourceMaintenanceMode
    state: SourceMaintenanceState
    revision: int
    failure_code: str
    last_checked_at: datetime.datetime | Unset = UNSET
    last_updated_at: datetime.datetime | Unset = UNSET
    next_check_at: datetime.datetime | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        source_id = str(self.source_id)

        selection = self.selection.to_dict()

        mode = self.mode.value

        state = self.state.value

        revision = self.revision

        failure_code = self.failure_code

        last_checked_at: str | Unset = UNSET
        if not isinstance(self.last_checked_at, Unset):
            last_checked_at = self.last_checked_at.isoformat()

        last_updated_at: str | Unset = UNSET
        if not isinstance(self.last_updated_at, Unset):
            last_updated_at = self.last_updated_at.isoformat()

        next_check_at: str | Unset = UNSET
        if not isinstance(self.next_check_at, Unset):
            next_check_at = self.next_check_at.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "source_id": source_id,
                "selection": selection,
                "mode": mode,
                "state": state,
                "revision": revision,
                "failure_code": failure_code,
            }
        )
        if last_checked_at is not UNSET:
            field_dict["last_checked_at"] = last_checked_at
        if last_updated_at is not UNSET:
            field_dict["last_updated_at"] = last_updated_at
        if next_check_at is not UNSET:
            field_dict["next_check_at"] = next_check_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.source_selection import SourceSelection  # noqa: PLC0415

        d = dict(src_dict)
        source_id = UUID(d.pop("source_id"))

        selection = SourceSelection.from_dict(d.pop("selection"))

        mode = SourceMaintenanceMode(d.pop("mode"))

        state = SourceMaintenanceState(d.pop("state"))

        revision = d.pop("revision")

        failure_code = d.pop("failure_code")

        _last_checked_at = d.pop("last_checked_at", UNSET)
        last_checked_at: datetime.datetime | Unset
        if isinstance(_last_checked_at, Unset):
            last_checked_at = UNSET
        else:
            last_checked_at = datetime.datetime.fromisoformat(_last_checked_at)

        _last_updated_at = d.pop("last_updated_at", UNSET)
        last_updated_at: datetime.datetime | Unset
        if isinstance(_last_updated_at, Unset):
            last_updated_at = UNSET
        else:
            last_updated_at = datetime.datetime.fromisoformat(_last_updated_at)

        _next_check_at = d.pop("next_check_at", UNSET)
        next_check_at: datetime.datetime | Unset
        if isinstance(_next_check_at, Unset):
            next_check_at = UNSET
        else:
            next_check_at = datetime.datetime.fromisoformat(_next_check_at)

        source_maintenance = cls(
            source_id=source_id,
            selection=selection,
            mode=mode,
            state=state,
            revision=revision,
            failure_code=failure_code,
            last_checked_at=last_checked_at,
            last_updated_at=last_updated_at,
            next_check_at=next_check_at,
        )

        return source_maintenance
