from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.work_reference import WorkReference


T = TypeVar("T", bound="ExecutionReference")


@_attrs_define
class ExecutionReference:
    """
    Attributes:
        work (WorkReference): Pinned work identity. An artifact exists only for custom-code agents.
        attempt_id (UUID):
        generation (int):
        runner_id (UUID):
    """

    work: WorkReference
    attempt_id: UUID
    generation: int
    runner_id: UUID

    def to_dict(self) -> dict[str, Any]:
        work = self.work.to_dict()

        attempt_id = str(self.attempt_id)

        generation = self.generation

        runner_id = str(self.runner_id)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "work": work,
                "attempt_id": attempt_id,
                "generation": generation,
                "runner_id": runner_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.work_reference import WorkReference  # noqa: PLC0415

        d = dict(src_dict)
        work = WorkReference.from_dict(d.pop("work"))

        attempt_id = UUID(d.pop("attempt_id"))

        generation = d.pop("generation")

        runner_id = UUID(d.pop("runner_id"))

        execution_reference = cls(
            work=work,
            attempt_id=attempt_id,
            generation=generation,
            runner_id=runner_id,
        )

        return execution_reference
