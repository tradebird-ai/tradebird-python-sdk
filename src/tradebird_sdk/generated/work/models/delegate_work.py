from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.create_agent_run_input import CreateAgentRunInput
    from ..models.work_continuation import WorkContinuation


T = TypeVar("T", bound="DelegateWork")


@_attrs_define
class DelegateWork:
    """
    Attributes:
        input_ (CreateAgentRunInput):
        continuation (WorkContinuation):
    """

    input_: CreateAgentRunInput
    continuation: WorkContinuation

    def to_dict(self) -> dict[str, Any]:
        input_ = self.input_.to_dict()

        continuation = self.continuation.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "input": input_,
                "continuation": continuation,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.create_agent_run_input import CreateAgentRunInput  # noqa: PLC0415
        from ..models.work_continuation import WorkContinuation  # noqa: PLC0415

        d = dict(src_dict)
        input_ = CreateAgentRunInput.from_dict(d.pop("input"))

        continuation = WorkContinuation.from_dict(d.pop("continuation"))

        delegate_work = cls(
            input_=input_,
            continuation=continuation,
        )

        return delegate_work
