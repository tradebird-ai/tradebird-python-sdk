from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.work_input_request_status import WorkInputRequestStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.work_question import WorkQuestion
    from ..models.work_response import WorkResponse


T = TypeVar("T", bound="WorkInputRequest")


@_attrs_define
class WorkInputRequest:
    """
    Attributes:
        id (UUID):
        question (WorkQuestion):
        status (WorkInputRequestStatus):
        created_at (datetime.datetime):
        response (WorkResponse | Unset):
    """

    id: UUID
    question: WorkQuestion
    status: WorkInputRequestStatus
    created_at: datetime.datetime
    response: WorkResponse | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        question = self.question.to_dict()

        status = self.status.value

        created_at = self.created_at.isoformat()

        response: dict[str, Any] | Unset = UNSET
        if not isinstance(self.response, Unset):
            response = self.response.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "question": question,
                "status": status,
                "created_at": created_at,
            }
        )
        if response is not UNSET:
            field_dict["response"] = response

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.work_question import WorkQuestion  # noqa: PLC0415
        from ..models.work_response import WorkResponse  # noqa: PLC0415

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        question = WorkQuestion.from_dict(d.pop("question"))

        status = WorkInputRequestStatus(d.pop("status"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        _response = d.pop("response", UNSET)
        response: WorkResponse | Unset
        if isinstance(_response, Unset):
            response = UNSET
        else:
            response = WorkResponse.from_dict(_response)

        work_input_request = cls(
            id=id,
            question=question,
            status=status,
            created_at=created_at,
            response=response,
        )

        return work_input_request
