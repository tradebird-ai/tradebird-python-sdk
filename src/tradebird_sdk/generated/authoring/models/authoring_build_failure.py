from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.authoring_build_failure_reason import AuthoringBuildFailureReason
from ..models.authoring_build_failure_stage import AuthoringBuildFailureStage
from ..types import UNSET, Unset

T = TypeVar("T", bound="AuthoringBuildFailure")


@_attrs_define
class AuthoringBuildFailure:
    """Bounded private build diagnostics, visible only through the authorized job status. Log output is untrusted project
    content.

        Attributes:
            stage (AuthoringBuildFailureStage):
            reason (AuthoringBuildFailureReason):
            log_tail (str):
            log_truncated (bool):
            exit_code (int | Unset):
    """

    stage: AuthoringBuildFailureStage
    reason: AuthoringBuildFailureReason
    log_tail: str
    log_truncated: bool
    exit_code: int | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        stage = self.stage.value

        reason = self.reason.value

        log_tail = self.log_tail

        log_truncated = self.log_truncated

        exit_code = self.exit_code

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "stage": stage,
                "reason": reason,
                "log_tail": log_tail,
                "log_truncated": log_truncated,
            }
        )
        if exit_code is not UNSET:
            field_dict["exit_code"] = exit_code

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        stage = AuthoringBuildFailureStage(d.pop("stage"))

        reason = AuthoringBuildFailureReason(d.pop("reason"))

        log_tail = d.pop("log_tail")

        log_truncated = d.pop("log_truncated")

        exit_code = d.pop("exit_code", UNSET)

        authoring_build_failure = cls(
            stage=stage,
            reason=reason,
            log_tail=log_tail,
            log_truncated=log_truncated,
            exit_code=exit_code,
        )

        return authoring_build_failure
