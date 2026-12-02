from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.seller_profile_draft_state import SellerProfileDraftState
from ..models.seller_profile_experience_state import SellerProfileExperienceState
from ..models.seller_profile_ownership_state import SellerProfileOwnershipState
from ..models.seller_profile_preparation_state import SellerProfilePreparationState
from ..models.seller_profile_public_state import SellerProfilePublicState
from ..models.seller_profile_selected_public_source import SellerProfileSelectedPublicSource
from ..models.seller_profile_workspace_object import SellerProfileWorkspaceObject
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.seller_attribute_value import SellerAttributeValue
    from ..models.seller_media_asset import SellerMediaAsset
    from ..models.seller_media_link import SellerMediaLink
    from ..models.seller_product_group import SellerProductGroup
    from ..models.seller_profile import SellerProfile
    from ..models.seller_profile_company_summary import SellerProfileCompanySummary
    from ..models.seller_profile_pending_claim import SellerProfilePendingClaim
    from ..models.seller_profile_publication import SellerProfilePublication
    from ..models.seller_profile_task import SellerProfileTask
    from ..models.seller_service import SellerService
    from ..models.seller_taxonomy_assignment import SellerTaxonomyAssignment
    from ..models.selling_product import SellingProduct
    from ..models.selling_product_variant import SellingProductVariant
    from ..models.unit import Unit


T = TypeVar("T", bound="SellerProfileWorkspace")


@_attrs_define
class SellerProfileWorkspace:
    """
    Attributes:
        object_ (SellerProfileWorkspaceObject):
        product_groups (list[SellerProductGroup]):
        products (list[SellingProduct]):
        product_variants (list[SellingProductVariant]):
        services (list[SellerService]):
        units (list[Unit]):
        media_assets (list[SellerMediaAsset]):
        media_links (list[SellerMediaLink]):
        taxonomy_assignments (list[SellerTaxonomyAssignment]):
        attributes (list[SellerAttributeValue]):
        can_publish (bool):
        publish_blockers (list[str]):
        ownership_state (SellerProfileOwnershipState):
        preparation_state (SellerProfilePreparationState):
        public_state (SellerProfilePublicState):
        selected_public_source (SellerProfileSelectedPublicSource):
        draft_state (SellerProfileDraftState):
        experience_state (SellerProfileExperienceState):
        publish_requirements (list[SellerProfileTask]):
        improvement_tasks (list[SellerProfileTask]):
        draft_revision (str):
        accepted_publication_id (UUID | Unset): Present on publication responses and exact-review retries. Identifies
            the accepted publication even if the current draft or public profile has since changed. Retrying the same
            reviewed revision never publishes a later draft.
        profile (SellerProfile | Unset):
        company (SellerProfileCompanySummary | Unset):
        pending_claim (SellerProfilePendingClaim | Unset):
        latest_publication (SellerProfilePublication | Unset):
        public_url (None | str | Unset):
    """

    object_: SellerProfileWorkspaceObject
    product_groups: list[SellerProductGroup]
    products: list[SellingProduct]
    product_variants: list[SellingProductVariant]
    services: list[SellerService]
    units: list[Unit]
    media_assets: list[SellerMediaAsset]
    media_links: list[SellerMediaLink]
    taxonomy_assignments: list[SellerTaxonomyAssignment]
    attributes: list[SellerAttributeValue]
    can_publish: bool
    publish_blockers: list[str]
    ownership_state: SellerProfileOwnershipState
    preparation_state: SellerProfilePreparationState
    public_state: SellerProfilePublicState
    selected_public_source: SellerProfileSelectedPublicSource
    draft_state: SellerProfileDraftState
    experience_state: SellerProfileExperienceState
    publish_requirements: list[SellerProfileTask]
    improvement_tasks: list[SellerProfileTask]
    draft_revision: str
    accepted_publication_id: UUID | Unset = UNSET
    profile: SellerProfile | Unset = UNSET
    company: SellerProfileCompanySummary | Unset = UNSET
    pending_claim: SellerProfilePendingClaim | Unset = UNSET
    latest_publication: SellerProfilePublication | Unset = UNSET
    public_url: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.value

        product_groups = []
        for product_groups_item_data in self.product_groups:
            product_groups_item = product_groups_item_data.to_dict()
            product_groups.append(product_groups_item)

        products = []
        for products_item_data in self.products:
            products_item = products_item_data.to_dict()
            products.append(products_item)

        product_variants = []
        for product_variants_item_data in self.product_variants:
            product_variants_item = product_variants_item_data.to_dict()
            product_variants.append(product_variants_item)

        services = []
        for services_item_data in self.services:
            services_item = services_item_data.to_dict()
            services.append(services_item)

        units = []
        for units_item_data in self.units:
            units_item = units_item_data.to_dict()
            units.append(units_item)

        media_assets = []
        for media_assets_item_data in self.media_assets:
            media_assets_item = media_assets_item_data.to_dict()
            media_assets.append(media_assets_item)

        media_links = []
        for media_links_item_data in self.media_links:
            media_links_item = media_links_item_data.to_dict()
            media_links.append(media_links_item)

        taxonomy_assignments = []
        for taxonomy_assignments_item_data in self.taxonomy_assignments:
            taxonomy_assignments_item = taxonomy_assignments_item_data.to_dict()
            taxonomy_assignments.append(taxonomy_assignments_item)

        attributes = []
        for attributes_item_data in self.attributes:
            attributes_item = attributes_item_data.to_dict()
            attributes.append(attributes_item)

        can_publish = self.can_publish

        publish_blockers = self.publish_blockers

        ownership_state = self.ownership_state.value

        preparation_state = self.preparation_state.value

        public_state = self.public_state.value

        selected_public_source = self.selected_public_source.value

        draft_state = self.draft_state.value

        experience_state = self.experience_state.value

        publish_requirements = []
        for publish_requirements_item_data in self.publish_requirements:
            publish_requirements_item = publish_requirements_item_data.to_dict()
            publish_requirements.append(publish_requirements_item)

        improvement_tasks = []
        for improvement_tasks_item_data in self.improvement_tasks:
            improvement_tasks_item = improvement_tasks_item_data.to_dict()
            improvement_tasks.append(improvement_tasks_item)

        draft_revision = self.draft_revision

        accepted_publication_id: str | Unset = UNSET
        if not isinstance(self.accepted_publication_id, Unset):
            accepted_publication_id = str(self.accepted_publication_id)

        profile: dict[str, Any] | Unset = UNSET
        if not isinstance(self.profile, Unset):
            profile = self.profile.to_dict()

        company: dict[str, Any] | Unset = UNSET
        if not isinstance(self.company, Unset):
            company = self.company.to_dict()

        pending_claim: dict[str, Any] | Unset = UNSET
        if not isinstance(self.pending_claim, Unset):
            pending_claim = self.pending_claim.to_dict()

        latest_publication: dict[str, Any] | Unset = UNSET
        if not isinstance(self.latest_publication, Unset):
            latest_publication = self.latest_publication.to_dict()

        public_url: None | str | Unset
        if isinstance(self.public_url, Unset):
            public_url = UNSET
        else:
            public_url = self.public_url

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "product_groups": product_groups,
                "products": products,
                "product_variants": product_variants,
                "services": services,
                "units": units,
                "media_assets": media_assets,
                "media_links": media_links,
                "taxonomy_assignments": taxonomy_assignments,
                "attributes": attributes,
                "can_publish": can_publish,
                "publish_blockers": publish_blockers,
                "ownership_state": ownership_state,
                "preparation_state": preparation_state,
                "public_state": public_state,
                "selected_public_source": selected_public_source,
                "draft_state": draft_state,
                "experience_state": experience_state,
                "publish_requirements": publish_requirements,
                "improvement_tasks": improvement_tasks,
                "draft_revision": draft_revision,
            }
        )
        if accepted_publication_id is not UNSET:
            field_dict["accepted_publication_id"] = accepted_publication_id
        if profile is not UNSET:
            field_dict["profile"] = profile
        if company is not UNSET:
            field_dict["company"] = company
        if pending_claim is not UNSET:
            field_dict["pending_claim"] = pending_claim
        if latest_publication is not UNSET:
            field_dict["latest_publication"] = latest_publication
        if public_url is not UNSET:
            field_dict["public_url"] = public_url

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.seller_attribute_value import SellerAttributeValue  # noqa: PLC0415
        from ..models.seller_media_asset import SellerMediaAsset  # noqa: PLC0415
        from ..models.seller_media_link import SellerMediaLink  # noqa: PLC0415
        from ..models.seller_product_group import SellerProductGroup  # noqa: PLC0415
        from ..models.seller_profile import SellerProfile  # noqa: PLC0415
        from ..models.seller_profile_company_summary import (
            SellerProfileCompanySummary,  # noqa: PLC0415
        )
        from ..models.seller_profile_pending_claim import SellerProfilePendingClaim  # noqa: PLC0415
        from ..models.seller_profile_publication import SellerProfilePublication  # noqa: PLC0415
        from ..models.seller_profile_task import SellerProfileTask  # noqa: PLC0415
        from ..models.seller_service import SellerService  # noqa: PLC0415
        from ..models.seller_taxonomy_assignment import SellerTaxonomyAssignment  # noqa: PLC0415
        from ..models.selling_product import SellingProduct  # noqa: PLC0415
        from ..models.selling_product_variant import SellingProductVariant  # noqa: PLC0415
        from ..models.unit import Unit  # noqa: PLC0415

        d = dict(src_dict)
        object_ = SellerProfileWorkspaceObject(d.pop("object"))

        product_groups = []
        _product_groups = d.pop("product_groups")
        for product_groups_item_data in _product_groups:
            product_groups_item = SellerProductGroup.from_dict(product_groups_item_data)

            product_groups.append(product_groups_item)

        products = []
        _products = d.pop("products")
        for products_item_data in _products:
            products_item = SellingProduct.from_dict(products_item_data)

            products.append(products_item)

        product_variants = []
        _product_variants = d.pop("product_variants")
        for product_variants_item_data in _product_variants:
            product_variants_item = SellingProductVariant.from_dict(product_variants_item_data)

            product_variants.append(product_variants_item)

        services = []
        _services = d.pop("services")
        for services_item_data in _services:
            services_item = SellerService.from_dict(services_item_data)

            services.append(services_item)

        units = []
        _units = d.pop("units")
        for units_item_data in _units:
            units_item = Unit.from_dict(units_item_data)

            units.append(units_item)

        media_assets = []
        _media_assets = d.pop("media_assets")
        for media_assets_item_data in _media_assets:
            media_assets_item = SellerMediaAsset.from_dict(media_assets_item_data)

            media_assets.append(media_assets_item)

        media_links = []
        _media_links = d.pop("media_links")
        for media_links_item_data in _media_links:
            media_links_item = SellerMediaLink.from_dict(media_links_item_data)

            media_links.append(media_links_item)

        taxonomy_assignments = []
        _taxonomy_assignments = d.pop("taxonomy_assignments")
        for taxonomy_assignments_item_data in _taxonomy_assignments:
            taxonomy_assignments_item = SellerTaxonomyAssignment.from_dict(
                taxonomy_assignments_item_data
            )

            taxonomy_assignments.append(taxonomy_assignments_item)

        attributes = []
        _attributes = d.pop("attributes")
        for attributes_item_data in _attributes:
            attributes_item = SellerAttributeValue.from_dict(attributes_item_data)

            attributes.append(attributes_item)

        can_publish = d.pop("can_publish")

        publish_blockers = cast(list[str], d.pop("publish_blockers"))

        ownership_state = SellerProfileOwnershipState(d.pop("ownership_state"))

        preparation_state = SellerProfilePreparationState(d.pop("preparation_state"))

        public_state = SellerProfilePublicState(d.pop("public_state"))

        selected_public_source = SellerProfileSelectedPublicSource(d.pop("selected_public_source"))

        draft_state = SellerProfileDraftState(d.pop("draft_state"))

        experience_state = SellerProfileExperienceState(d.pop("experience_state"))

        publish_requirements = []
        _publish_requirements = d.pop("publish_requirements")
        for publish_requirements_item_data in _publish_requirements:
            publish_requirements_item = SellerProfileTask.from_dict(publish_requirements_item_data)

            publish_requirements.append(publish_requirements_item)

        improvement_tasks = []
        _improvement_tasks = d.pop("improvement_tasks")
        for improvement_tasks_item_data in _improvement_tasks:
            improvement_tasks_item = SellerProfileTask.from_dict(improvement_tasks_item_data)

            improvement_tasks.append(improvement_tasks_item)

        draft_revision = d.pop("draft_revision")

        _accepted_publication_id = d.pop("accepted_publication_id", UNSET)
        accepted_publication_id: UUID | Unset
        if isinstance(_accepted_publication_id, Unset):
            accepted_publication_id = UNSET
        else:
            accepted_publication_id = UUID(_accepted_publication_id)

        _profile = d.pop("profile", UNSET)
        profile: SellerProfile | Unset
        if isinstance(_profile, Unset):
            profile = UNSET
        else:
            profile = SellerProfile.from_dict(_profile)

        _company = d.pop("company", UNSET)
        company: SellerProfileCompanySummary | Unset
        if isinstance(_company, Unset):
            company = UNSET
        else:
            company = SellerProfileCompanySummary.from_dict(_company)

        _pending_claim = d.pop("pending_claim", UNSET)
        pending_claim: SellerProfilePendingClaim | Unset
        if isinstance(_pending_claim, Unset):
            pending_claim = UNSET
        else:
            pending_claim = SellerProfilePendingClaim.from_dict(_pending_claim)

        _latest_publication = d.pop("latest_publication", UNSET)
        latest_publication: SellerProfilePublication | Unset
        if isinstance(_latest_publication, Unset):
            latest_publication = UNSET
        else:
            latest_publication = SellerProfilePublication.from_dict(_latest_publication)

        def _parse_public_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        public_url = _parse_public_url(d.pop("public_url", UNSET))

        seller_profile_workspace = cls(
            object_=object_,
            product_groups=product_groups,
            products=products,
            product_variants=product_variants,
            services=services,
            units=units,
            media_assets=media_assets,
            media_links=media_links,
            taxonomy_assignments=taxonomy_assignments,
            attributes=attributes,
            can_publish=can_publish,
            publish_blockers=publish_blockers,
            ownership_state=ownership_state,
            preparation_state=preparation_state,
            public_state=public_state,
            selected_public_source=selected_public_source,
            draft_state=draft_state,
            experience_state=experience_state,
            publish_requirements=publish_requirements,
            improvement_tasks=improvement_tasks,
            draft_revision=draft_revision,
            accepted_publication_id=accepted_publication_id,
            profile=profile,
            company=company,
            pending_claim=pending_claim,
            latest_publication=latest_publication,
            public_url=public_url,
        )

        seller_profile_workspace.additional_properties = d
        return seller_profile_workspace

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
