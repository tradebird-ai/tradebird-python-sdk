from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.teaching_proposal_status import TeachingProposalStatus

if TYPE_CHECKING:
    from ..models.teaching_change import TeachingChange


T = TypeVar("T", bound="TeachingProposal")


@_attrs_define
class TeachingProposal:
    """
    Attributes:
        id (UUID):
        change (TeachingChange):
        base_edit_token (UUID):
        status (TeachingProposalStatus):
    """

    id: UUID
    change: TeachingChange
    base_edit_token: UUID
    status: TeachingProposalStatus

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        change = self.change.to_dict()

        base_edit_token = str(self.base_edit_token)

        status = self.status.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "change": change,
                "base_edit_token": base_edit_token,
                "status": status,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.teaching_change import TeachingChange  # noqa: PLC0415

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        change = TeachingChange.from_dict(d.pop("change"))

        base_edit_token = UUID(d.pop("base_edit_token"))

        status = TeachingProposalStatus(d.pop("status"))

        teaching_proposal = cls(
            id=id,
            change=change,
            base_edit_token=base_edit_token,
            status=status,
        )

        return teaching_proposal
