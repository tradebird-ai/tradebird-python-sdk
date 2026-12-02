from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.work_diagnostic_input_kind import WorkDiagnosticInputKind
from ..models.work_diagnostic_input_outcome import WorkDiagnosticInputOutcome
from ..models.work_diagnostic_input_phase import WorkDiagnosticInputPhase
from ..types import UNSET, Unset

T = TypeVar("T", bound="WorkDiagnosticInput")


@_attrs_define
class WorkDiagnosticInput:
    """
    Attributes:
        event_id (UUID):
        correlation_id (UUID):
        kind (WorkDiagnosticInputKind):
        phase (WorkDiagnosticInputPhase):
        name (str):
        provider (str | Unset):
        outcome (WorkDiagnosticInputOutcome | Unset):
        duration_ms (int | Unset):
        input_tokens (int | Unset):
        output_tokens (int | Unset):
        operation_id (UUID | Unset):
    """

    event_id: UUID
    correlation_id: UUID
    kind: WorkDiagnosticInputKind
    phase: WorkDiagnosticInputPhase
    name: str
    provider: str | Unset = UNSET
    outcome: WorkDiagnosticInputOutcome | Unset = UNSET
    duration_ms: int | Unset = UNSET
    input_tokens: int | Unset = UNSET
    output_tokens: int | Unset = UNSET
    operation_id: UUID | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        event_id = str(self.event_id)

        correlation_id = str(self.correlation_id)

        kind = self.kind.value

        phase = self.phase.value

        name = self.name

        provider = self.provider

        outcome: str | Unset = UNSET
        if not isinstance(self.outcome, Unset):
            outcome = self.outcome.value

        duration_ms = self.duration_ms

        input_tokens = self.input_tokens

        output_tokens = self.output_tokens

        operation_id: str | Unset = UNSET
        if not isinstance(self.operation_id, Unset):
            operation_id = str(self.operation_id)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "event_id": event_id,
                "correlation_id": correlation_id,
                "kind": kind,
                "phase": phase,
                "name": name,
            }
        )
        if provider is not UNSET:
            field_dict["provider"] = provider
        if outcome is not UNSET:
            field_dict["outcome"] = outcome
        if duration_ms is not UNSET:
            field_dict["duration_ms"] = duration_ms
        if input_tokens is not UNSET:
            field_dict["input_tokens"] = input_tokens
        if output_tokens is not UNSET:
            field_dict["output_tokens"] = output_tokens
        if operation_id is not UNSET:
            field_dict["operation_id"] = operation_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        event_id = UUID(d.pop("event_id"))

        correlation_id = UUID(d.pop("correlation_id"))

        kind = WorkDiagnosticInputKind(d.pop("kind"))

        phase = WorkDiagnosticInputPhase(d.pop("phase"))

        name = d.pop("name")

        provider = d.pop("provider", UNSET)

        _outcome = d.pop("outcome", UNSET)
        outcome: WorkDiagnosticInputOutcome | Unset
        if isinstance(_outcome, Unset):
            outcome = UNSET
        else:
            outcome = WorkDiagnosticInputOutcome(_outcome)

        duration_ms = d.pop("duration_ms", UNSET)

        input_tokens = d.pop("input_tokens", UNSET)

        output_tokens = d.pop("output_tokens", UNSET)

        _operation_id = d.pop("operation_id", UNSET)
        operation_id: UUID | Unset
        if isinstance(_operation_id, Unset):
            operation_id = UNSET
        else:
            operation_id = UUID(_operation_id)

        work_diagnostic_input = cls(
            event_id=event_id,
            correlation_id=correlation_id,
            kind=kind,
            phase=phase,
            name=name,
            provider=provider,
            outcome=outcome,
            duration_ms=duration_ms,
            input_tokens=input_tokens,
            output_tokens=output_tokens,
            operation_id=operation_id,
        )

        return work_diagnostic_input
