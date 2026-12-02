from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.network_feedback_group_authorship import NetworkFeedbackGroupAuthorship
from ..models.network_feedback_group_provenance import NetworkFeedbackGroupProvenance

T = TypeVar("T", bound="NetworkFeedbackGroup")


@_attrs_define
class NetworkFeedbackGroup:
    """
    Attributes:
        authorship (NetworkFeedbackGroupAuthorship):
        provenance (NetworkFeedbackGroupProvenance):
        assessments (int):
        ratings (int):
        average_rating (float): Unrated assessments are excluded. Zero when ratings is zero.
    """

    authorship: NetworkFeedbackGroupAuthorship
    provenance: NetworkFeedbackGroupProvenance
    assessments: int
    ratings: int
    average_rating: float

    def to_dict(self) -> dict[str, Any]:
        authorship = self.authorship.value

        provenance = self.provenance.value

        assessments = self.assessments

        ratings = self.ratings

        average_rating = self.average_rating

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "authorship": authorship,
                "provenance": provenance,
                "assessments": assessments,
                "ratings": ratings,
                "average_rating": average_rating,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        authorship = NetworkFeedbackGroupAuthorship(d.pop("authorship"))

        provenance = NetworkFeedbackGroupProvenance(d.pop("provenance"))

        assessments = d.pop("assessments")

        ratings = d.pop("ratings")

        average_rating = d.pop("average_rating")

        network_feedback_group = cls(
            authorship=authorship,
            provenance=provenance,
            assessments=assessments,
            ratings=ratings,
            average_rating=average_rating,
        )

        return network_feedback_group
