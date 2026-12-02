from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.work_attempt_summary import WorkAttemptSummary
    from ..models.work_inspection_actions import WorkInspectionActions
    from ..models.work_inspection_usage import WorkInspectionUsage
    from ..models.work_origin import WorkOrigin
    from ..models.work_summary import WorkSummary


T = TypeVar("T", bound="WorkInspection")


@_attrs_define
class WorkInspection:
    """
    Attributes:
        summary (WorkSummary):
        actions (WorkInspectionActions):
        attempts (list[WorkAttemptSummary]):
        usage (list[WorkInspectionUsage]):
        request_text (str | Unset): Original plain-text request, disclosed only while current source and viewer
            authority permit it. Structured input arguments remain private to their existing surfaces.
        origin (WorkOrigin | Unset):
    """

    summary: WorkSummary
    actions: WorkInspectionActions
    attempts: list[WorkAttemptSummary]
    usage: list[WorkInspectionUsage]
    request_text: str | Unset = UNSET
    origin: WorkOrigin | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        summary = self.summary.to_dict()

        actions = self.actions.to_dict()

        attempts = []
        for attempts_item_data in self.attempts:
            attempts_item = attempts_item_data.to_dict()
            attempts.append(attempts_item)

        usage = []
        for usage_item_data in self.usage:
            usage_item = usage_item_data.to_dict()
            usage.append(usage_item)

        request_text = self.request_text

        origin: dict[str, Any] | Unset = UNSET
        if not isinstance(self.origin, Unset):
            origin = self.origin.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "summary": summary,
                "actions": actions,
                "attempts": attempts,
                "usage": usage,
            }
        )
        if request_text is not UNSET:
            field_dict["request_text"] = request_text
        if origin is not UNSET:
            field_dict["origin"] = origin

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.work_attempt_summary import WorkAttemptSummary  # noqa: PLC0415
        from ..models.work_inspection_actions import WorkInspectionActions  # noqa: PLC0415
        from ..models.work_inspection_usage import WorkInspectionUsage  # noqa: PLC0415
        from ..models.work_origin import WorkOrigin  # noqa: PLC0415
        from ..models.work_summary import WorkSummary  # noqa: PLC0415

        d = dict(src_dict)
        summary = WorkSummary.from_dict(d.pop("summary"))

        actions = WorkInspectionActions.from_dict(d.pop("actions"))

        attempts = []
        _attempts = d.pop("attempts")
        for attempts_item_data in _attempts:
            attempts_item = WorkAttemptSummary.from_dict(attempts_item_data)

            attempts.append(attempts_item)

        usage = []
        _usage = d.pop("usage")
        for usage_item_data in _usage:
            usage_item = WorkInspectionUsage.from_dict(usage_item_data)

            usage.append(usage_item)

        request_text = d.pop("request_text", UNSET)

        _origin = d.pop("origin", UNSET)
        origin: WorkOrigin | Unset
        if isinstance(_origin, Unset):
            origin = UNSET
        else:
            origin = WorkOrigin.from_dict(_origin)

        work_inspection = cls(
            summary=summary,
            actions=actions,
            attempts=attempts,
            usage=usage,
            request_text=request_text,
            origin=origin,
        )

        return work_inspection
