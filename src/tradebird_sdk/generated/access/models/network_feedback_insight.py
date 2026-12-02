from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.network_feedback_insight_authorship import NetworkFeedbackInsightAuthorship
from ..models.network_feedback_insight_outcome import NetworkFeedbackInsightOutcome
from ..models.network_feedback_insight_provenance import NetworkFeedbackInsightProvenance
from ..types import UNSET, Unset

T = TypeVar("T", bound="NetworkFeedbackInsight")


@_attrs_define
class NetworkFeedbackInsight:
    """
    Attributes:
        id (UUID):
        authorship (NetworkFeedbackInsightAuthorship):
        provenance (NetworkFeedbackInsightProvenance):
        text (str):
        updated_at (datetime.datetime):
        outcome (NetworkFeedbackInsightOutcome | Unset):
    """

    id: UUID
    authorship: NetworkFeedbackInsightAuthorship
    provenance: NetworkFeedbackInsightProvenance
    text: str
    updated_at: datetime.datetime
    outcome: NetworkFeedbackInsightOutcome | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        authorship = self.authorship.value

        provenance = self.provenance.value

        text = self.text

        updated_at = self.updated_at.isoformat()

        outcome: str | Unset = UNSET
        if not isinstance(self.outcome, Unset):
            outcome = self.outcome.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "authorship": authorship,
                "provenance": provenance,
                "text": text,
                "updated_at": updated_at,
            }
        )
        if outcome is not UNSET:
            field_dict["outcome"] = outcome

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        authorship = NetworkFeedbackInsightAuthorship(d.pop("authorship"))

        provenance = NetworkFeedbackInsightProvenance(d.pop("provenance"))

        text = d.pop("text")

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        _outcome = d.pop("outcome", UNSET)
        outcome: NetworkFeedbackInsightOutcome | Unset
        if isinstance(_outcome, Unset):
            outcome = UNSET
        else:
            outcome = NetworkFeedbackInsightOutcome(_outcome)

        network_feedback_insight = cls(
            id=id,
            authorship=authorship,
            provenance=provenance,
            text=text,
            updated_at=updated_at,
            outcome=outcome,
        )

        return network_feedback_insight
