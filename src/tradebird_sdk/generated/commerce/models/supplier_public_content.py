from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.published_seller_profile_area import PublishedSellerProfileArea
    from ..models.published_seller_proof import PublishedSellerProof


T = TypeVar("T", bound="SupplierPublicContent")


@_attrs_define
class SupplierPublicContent:
    """
    Attributes:
        applications (list[str]):
        materials (list[str]):
        processes (list[str]):
        certifications (list[str]):
        service_areas (list[str]):
        specialties (list[str]):
        profile_areas (list[PublishedSellerProfileArea]):
        proof (list[PublishedSellerProof]):
    """

    applications: list[str]
    materials: list[str]
    processes: list[str]
    certifications: list[str]
    service_areas: list[str]
    specialties: list[str]
    profile_areas: list[PublishedSellerProfileArea]
    proof: list[PublishedSellerProof]

    def to_dict(self) -> dict[str, Any]:
        applications = self.applications

        materials = self.materials

        processes = self.processes

        certifications = self.certifications

        service_areas = self.service_areas

        specialties = self.specialties

        profile_areas = []
        for profile_areas_item_data in self.profile_areas:
            profile_areas_item = profile_areas_item_data.to_dict()
            profile_areas.append(profile_areas_item)

        proof = []
        for proof_item_data in self.proof:
            proof_item = proof_item_data.to_dict()
            proof.append(proof_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "applications": applications,
                "materials": materials,
                "processes": processes,
                "certifications": certifications,
                "service_areas": service_areas,
                "specialties": specialties,
                "profile_areas": profile_areas,
                "proof": proof,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.published_seller_profile_area import (
            PublishedSellerProfileArea,  # noqa: PLC0415
        )
        from ..models.published_seller_proof import PublishedSellerProof  # noqa: PLC0415

        d = dict(src_dict)
        applications = cast(list[str], d.pop("applications"))

        materials = cast(list[str], d.pop("materials"))

        processes = cast(list[str], d.pop("processes"))

        certifications = cast(list[str], d.pop("certifications"))

        service_areas = cast(list[str], d.pop("service_areas"))

        specialties = cast(list[str], d.pop("specialties"))

        profile_areas = []
        _profile_areas = d.pop("profile_areas")
        for profile_areas_item_data in _profile_areas:
            profile_areas_item = PublishedSellerProfileArea.from_dict(profile_areas_item_data)

            profile_areas.append(profile_areas_item)

        proof = []
        _proof = d.pop("proof")
        for proof_item_data in _proof:
            proof_item = PublishedSellerProof.from_dict(proof_item_data)

            proof.append(proof_item)

        supplier_public_content = cls(
            applications=applications,
            materials=materials,
            processes=processes,
            certifications=certifications,
            service_areas=service_areas,
            specialties=specialties,
            profile_areas=profile_areas,
            proof=proof,
        )

        return supplier_public_content
