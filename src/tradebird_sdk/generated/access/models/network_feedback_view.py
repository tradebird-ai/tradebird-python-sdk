from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.network_feedback_view_authorship import NetworkFeedbackViewAuthorship
from ..models.network_feedback_view_kind import NetworkFeedbackViewKind
from ..models.network_feedback_view_outcome import NetworkFeedbackViewOutcome
from ..models.network_feedback_view_provenance import NetworkFeedbackViewProvenance
from ..models.network_feedback_view_surface import NetworkFeedbackViewSurface
from ..types import UNSET, Unset

T = TypeVar("T", bound="NetworkFeedbackView")


@_attrs_define
class NetworkFeedbackView:
    """
    Attributes:
        id (UUID):
        revision (int):
        kind (NetworkFeedbackViewKind):
        provenance (NetworkFeedbackViewProvenance):
        authorship (NetworkFeedbackViewAuthorship):
        surface (NetworkFeedbackViewSurface):
        explanation (str):
        supplier_insight (str):
        updated_at (datetime.datetime):
        rating (int | Unset):
        outcome (NetworkFeedbackViewOutcome | Unset):
    """

    id: UUID
    revision: int
    kind: NetworkFeedbackViewKind
    provenance: NetworkFeedbackViewProvenance
    authorship: NetworkFeedbackViewAuthorship
    surface: NetworkFeedbackViewSurface
    explanation: str
    supplier_insight: str
    updated_at: datetime.datetime
    rating: int | Unset = UNSET
    outcome: NetworkFeedbackViewOutcome | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        revision = self.revision

        kind = self.kind.value

        provenance = self.provenance.value

        authorship = self.authorship.value

        surface = self.surface.value

        explanation = self.explanation

        supplier_insight = self.supplier_insight

        updated_at = self.updated_at.isoformat()

        rating = self.rating

        outcome: str | Unset = UNSET
        if not isinstance(self.outcome, Unset):
            outcome = self.outcome.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "revision": revision,
                "kind": kind,
                "provenance": provenance,
                "authorship": authorship,
                "surface": surface,
                "explanation": explanation,
                "supplier_insight": supplier_insight,
                "updated_at": updated_at,
            }
        )
        if rating is not UNSET:
            field_dict["rating"] = rating
        if outcome is not UNSET:
            field_dict["outcome"] = outcome

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        revision = d.pop("revision")

        kind = NetworkFeedbackViewKind(d.pop("kind"))

        provenance = NetworkFeedbackViewProvenance(d.pop("provenance"))

        authorship = NetworkFeedbackViewAuthorship(d.pop("authorship"))

        surface = NetworkFeedbackViewSurface(d.pop("surface"))

        explanation = d.pop("explanation")

        supplier_insight = d.pop("supplier_insight")

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        rating = d.pop("rating", UNSET)

        _outcome = d.pop("outcome", UNSET)
        outcome: NetworkFeedbackViewOutcome | Unset
        if isinstance(_outcome, Unset):
            outcome = UNSET
        else:
            outcome = NetworkFeedbackViewOutcome(_outcome)

        network_feedback_view = cls(
            id=id,
            revision=revision,
            kind=kind,
            provenance=provenance,
            authorship=authorship,
            surface=surface,
            explanation=explanation,
            supplier_insight=supplier_insight,
            updated_at=updated_at,
            rating=rating,
            outcome=outcome,
        )

        return network_feedback_view
