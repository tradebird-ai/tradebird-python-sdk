from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.coding_funding import CodingFunding
from ..models.coding_model import CodingModel
from ..models.submit_coding_request_workflow import SubmitCodingRequestWorkflow
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.coding_attachment import CodingAttachment
    from ..models.coding_reference import CodingReference


T = TypeVar("T", bound="SubmitCodingRequest")


@_attrs_define
class SubmitCodingRequest:
    """
    Attributes:
        prompt (str):
        editor_generation (int): Use zero to queue an ordinary message behind work in another conversation you own.
            Positive generations fence explicit editing operations.
        check_snapshot_id (UUID | Unset): Run the private sales checks against this exact saved version. The server
            limits the request to testing, with no edits, publication or handover delivery.
        workflow (SubmitCodingRequestWorkflow | Unset): Start a guided sales-agent preparation. Workspace writes,
            commands and executable builds wait for an explicit answer approving the proposed plan. Omission preserves the
            existing workflow.
        attachments (list[CodingAttachment] | Unset):
        model (CodingModel | Unset):
        references (list[CodingReference] | Unset):
        funding (CodingFunding | Unset):
    """

    prompt: str
    editor_generation: int
    check_snapshot_id: UUID | Unset = UNSET
    workflow: SubmitCodingRequestWorkflow | Unset = UNSET
    attachments: list[CodingAttachment] | Unset = UNSET
    model: CodingModel | Unset = UNSET
    references: list[CodingReference] | Unset = UNSET
    funding: CodingFunding | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        prompt = self.prompt

        editor_generation = self.editor_generation

        check_snapshot_id: str | Unset = UNSET
        if not isinstance(self.check_snapshot_id, Unset):
            check_snapshot_id = str(self.check_snapshot_id)

        workflow: str | Unset = UNSET
        if not isinstance(self.workflow, Unset):
            workflow = self.workflow.value

        attachments: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.attachments, Unset):
            attachments = []
            for attachments_item_data in self.attachments:
                attachments_item = attachments_item_data.to_dict()
                attachments.append(attachments_item)

        model: str | Unset = UNSET
        if not isinstance(self.model, Unset):
            model = self.model.value

        references: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.references, Unset):
            references = []
            for references_item_data in self.references:
                references_item = references_item_data.to_dict()
                references.append(references_item)

        funding: str | Unset = UNSET
        if not isinstance(self.funding, Unset):
            funding = self.funding.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "prompt": prompt,
                "editor_generation": editor_generation,
            }
        )
        if check_snapshot_id is not UNSET:
            field_dict["check_snapshot_id"] = check_snapshot_id
        if workflow is not UNSET:
            field_dict["workflow"] = workflow
        if attachments is not UNSET:
            field_dict["attachments"] = attachments
        if model is not UNSET:
            field_dict["model"] = model
        if references is not UNSET:
            field_dict["references"] = references
        if funding is not UNSET:
            field_dict["funding"] = funding

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.coding_attachment import CodingAttachment  # noqa: PLC0415
        from ..models.coding_reference import CodingReference  # noqa: PLC0415

        d = dict(src_dict)
        prompt = d.pop("prompt")

        editor_generation = d.pop("editor_generation")

        _check_snapshot_id = d.pop("check_snapshot_id", UNSET)
        check_snapshot_id: UUID | Unset
        if isinstance(_check_snapshot_id, Unset):
            check_snapshot_id = UNSET
        else:
            check_snapshot_id = UUID(_check_snapshot_id)

        _workflow = d.pop("workflow", UNSET)
        workflow: SubmitCodingRequestWorkflow | Unset
        if isinstance(_workflow, Unset):
            workflow = UNSET
        else:
            workflow = SubmitCodingRequestWorkflow(_workflow)

        _attachments = d.pop("attachments", UNSET)
        attachments: list[CodingAttachment] | Unset = UNSET
        if _attachments is not UNSET:
            attachments = []
            for attachments_item_data in _attachments:
                attachments_item = CodingAttachment.from_dict(attachments_item_data)

                attachments.append(attachments_item)

        _model = d.pop("model", UNSET)
        model: CodingModel | Unset
        if isinstance(_model, Unset):
            model = UNSET
        else:
            model = CodingModel(_model)

        _references = d.pop("references", UNSET)
        references: list[CodingReference] | Unset = UNSET
        if _references is not UNSET:
            references = []
            for references_item_data in _references:
                references_item = CodingReference.from_dict(references_item_data)

                references.append(references_item)

        _funding = d.pop("funding", UNSET)
        funding: CodingFunding | Unset
        if isinstance(_funding, Unset):
            funding = UNSET
        else:
            funding = CodingFunding(_funding)

        submit_coding_request = cls(
            prompt=prompt,
            editor_generation=editor_generation,
            check_snapshot_id=check_snapshot_id,
            workflow=workflow,
            attachments=attachments,
            model=model,
            references=references,
            funding=funding,
        )

        return submit_coding_request
