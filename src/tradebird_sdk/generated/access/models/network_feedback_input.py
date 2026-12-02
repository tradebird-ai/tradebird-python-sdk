from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.network_feedback_input_kind import NetworkFeedbackInputKind
from ..models.network_feedback_input_outcome import NetworkFeedbackInputOutcome
from ..types import UNSET, Unset

T = TypeVar("T", bound="NetworkFeedbackInput")


@_attrs_define
class NetworkFeedbackInput:
    """
    Attributes:
        company_slug (str):
        kind (NetworkFeedbackInputKind):
        request_key (UUID):
        material_path (str | Unset):
        conversation_id (UUID | Unset):
        rating (int | Unset):
        outcome (NetworkFeedbackInputOutcome | Unset):
        explanation (str | Unset):
        supplier_insight (str | Unset): Optional insight deliberately shared with this company. Do not attach private
            buyer context, budgets, alternatives or documents.
        feedback_id (UUID | Unset):
        expected_revision (int | Unset):
        edit_token (str | Unset): Anonymous edit capability. Never a contact identity or authority to another target.
    """

    company_slug: str
    kind: NetworkFeedbackInputKind
    request_key: UUID
    material_path: str | Unset = UNSET
    conversation_id: UUID | Unset = UNSET
    rating: int | Unset = UNSET
    outcome: NetworkFeedbackInputOutcome | Unset = UNSET
    explanation: str | Unset = UNSET
    supplier_insight: str | Unset = UNSET
    feedback_id: UUID | Unset = UNSET
    expected_revision: int | Unset = UNSET
    edit_token: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        company_slug = self.company_slug

        kind = self.kind.value

        request_key = str(self.request_key)

        material_path = self.material_path

        conversation_id: str | Unset = UNSET
        if not isinstance(self.conversation_id, Unset):
            conversation_id = str(self.conversation_id)

        rating = self.rating

        outcome: str | Unset = UNSET
        if not isinstance(self.outcome, Unset):
            outcome = self.outcome.value

        explanation = self.explanation

        supplier_insight = self.supplier_insight

        feedback_id: str | Unset = UNSET
        if not isinstance(self.feedback_id, Unset):
            feedback_id = str(self.feedback_id)

        expected_revision = self.expected_revision

        edit_token = self.edit_token

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "company_slug": company_slug,
                "kind": kind,
                "request_key": request_key,
            }
        )
        if material_path is not UNSET:
            field_dict["material_path"] = material_path
        if conversation_id is not UNSET:
            field_dict["conversation_id"] = conversation_id
        if rating is not UNSET:
            field_dict["rating"] = rating
        if outcome is not UNSET:
            field_dict["outcome"] = outcome
        if explanation is not UNSET:
            field_dict["explanation"] = explanation
        if supplier_insight is not UNSET:
            field_dict["supplier_insight"] = supplier_insight
        if feedback_id is not UNSET:
            field_dict["feedback_id"] = feedback_id
        if expected_revision is not UNSET:
            field_dict["expected_revision"] = expected_revision
        if edit_token is not UNSET:
            field_dict["edit_token"] = edit_token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        company_slug = d.pop("company_slug")

        kind = NetworkFeedbackInputKind(d.pop("kind"))

        request_key = UUID(d.pop("request_key"))

        material_path = d.pop("material_path", UNSET)

        _conversation_id = d.pop("conversation_id", UNSET)
        conversation_id: UUID | Unset
        if isinstance(_conversation_id, Unset):
            conversation_id = UNSET
        else:
            conversation_id = UUID(_conversation_id)

        rating = d.pop("rating", UNSET)

        _outcome = d.pop("outcome", UNSET)
        outcome: NetworkFeedbackInputOutcome | Unset
        if isinstance(_outcome, Unset):
            outcome = UNSET
        else:
            outcome = NetworkFeedbackInputOutcome(_outcome)

        explanation = d.pop("explanation", UNSET)

        supplier_insight = d.pop("supplier_insight", UNSET)

        _feedback_id = d.pop("feedback_id", UNSET)
        feedback_id: UUID | Unset
        if isinstance(_feedback_id, Unset):
            feedback_id = UNSET
        else:
            feedback_id = UUID(_feedback_id)

        expected_revision = d.pop("expected_revision", UNSET)

        edit_token = d.pop("edit_token", UNSET)

        network_feedback_input = cls(
            company_slug=company_slug,
            kind=kind,
            request_key=request_key,
            material_path=material_path,
            conversation_id=conversation_id,
            rating=rating,
            outcome=outcome,
            explanation=explanation,
            supplier_insight=supplier_insight,
            feedback_id=feedback_id,
            expected_revision=expected_revision,
            edit_token=edit_token,
        )

        return network_feedback_input
