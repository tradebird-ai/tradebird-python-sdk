from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.approval_action import ApprovalAction
from ..models.approval_action_family import ApprovalActionFamily
from ..models.approval_request_object import ApprovalRequestObject
from ..models.approval_requested_by_kind import ApprovalRequestedByKind
from ..models.approval_status import ApprovalStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.approval_request_preview_payload import ApprovalRequestPreviewPayload


T = TypeVar("T", bound="ApprovalRequest")


@_attrs_define
class ApprovalRequest:
    """
    Attributes:
        object_ (ApprovalRequestObject):
        id (UUID):
        requested_by_kind (ApprovalRequestedByKind):
        approval_action (ApprovalAction):
        action_family (ApprovalActionFamily):
        status (ApprovalStatus):
        preview_payload (ApprovalRequestPreviewPayload):
        created_at (datetime.datetime):
        updated_at (datetime.datetime):
        workspace_id (UUID | Unset): Select this workspace before opening the review path.
        review_path (str | Unset): Relative signed-in app path for the existing human review page.
        preview_available (bool | Unset): False when only the viewer's own or assigned request metadata is available. A
            private preview is omitted after source authority is withdrawn.
        requested_by_key_id (UUID | Unset): Actual company key that prepared a system-origin request. Never a human
            identity.
        requested_by_key_name (str | Unset): Current label of that company integration.
        assigned_to_user_id (UUID | Unset): Only this currently authorized person can approve a company-origin request.
        requested_by_user_id (None | Unset | UUID):
        approved_by_user_id (None | Unset | UUID):
        approved_at (datetime.datetime | None | Unset):
        rejected_by_user_id (None | Unset | UUID):
        rejected_at (datetime.datetime | None | Unset):
        rejection_reason (None | str | Unset):
        cancelled_by_user_id (None | Unset | UUID):
        cancelled_at (datetime.datetime | None | Unset):
        cancellation_reason (None | str | Unset):
        expired_at (datetime.datetime | None | Unset):
    """

    object_: ApprovalRequestObject
    id: UUID
    requested_by_kind: ApprovalRequestedByKind
    approval_action: ApprovalAction
    action_family: ApprovalActionFamily
    status: ApprovalStatus
    preview_payload: ApprovalRequestPreviewPayload
    created_at: datetime.datetime
    updated_at: datetime.datetime
    workspace_id: UUID | Unset = UNSET
    review_path: str | Unset = UNSET
    preview_available: bool | Unset = UNSET
    requested_by_key_id: UUID | Unset = UNSET
    requested_by_key_name: str | Unset = UNSET
    assigned_to_user_id: UUID | Unset = UNSET
    requested_by_user_id: None | Unset | UUID = UNSET
    approved_by_user_id: None | Unset | UUID = UNSET
    approved_at: datetime.datetime | None | Unset = UNSET
    rejected_by_user_id: None | Unset | UUID = UNSET
    rejected_at: datetime.datetime | None | Unset = UNSET
    rejection_reason: None | str | Unset = UNSET
    cancelled_by_user_id: None | Unset | UUID = UNSET
    cancelled_at: datetime.datetime | None | Unset = UNSET
    cancellation_reason: None | str | Unset = UNSET
    expired_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.value

        id = str(self.id)

        requested_by_kind = self.requested_by_kind.value

        approval_action = self.approval_action.value

        action_family = self.action_family.value

        status = self.status.value

        preview_payload = self.preview_payload.to_dict()

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        workspace_id: str | Unset = UNSET
        if not isinstance(self.workspace_id, Unset):
            workspace_id = str(self.workspace_id)

        review_path = self.review_path

        preview_available = self.preview_available

        requested_by_key_id: str | Unset = UNSET
        if not isinstance(self.requested_by_key_id, Unset):
            requested_by_key_id = str(self.requested_by_key_id)

        requested_by_key_name = self.requested_by_key_name

        assigned_to_user_id: str | Unset = UNSET
        if not isinstance(self.assigned_to_user_id, Unset):
            assigned_to_user_id = str(self.assigned_to_user_id)

        requested_by_user_id: None | str | Unset
        if isinstance(self.requested_by_user_id, Unset):
            requested_by_user_id = UNSET
        elif isinstance(self.requested_by_user_id, UUID):
            requested_by_user_id = str(self.requested_by_user_id)
        else:
            requested_by_user_id = self.requested_by_user_id

        approved_by_user_id: None | str | Unset
        if isinstance(self.approved_by_user_id, Unset):
            approved_by_user_id = UNSET
        elif isinstance(self.approved_by_user_id, UUID):
            approved_by_user_id = str(self.approved_by_user_id)
        else:
            approved_by_user_id = self.approved_by_user_id

        approved_at: None | str | Unset
        if isinstance(self.approved_at, Unset):
            approved_at = UNSET
        elif isinstance(self.approved_at, datetime.datetime):
            approved_at = self.approved_at.isoformat()
        else:
            approved_at = self.approved_at

        rejected_by_user_id: None | str | Unset
        if isinstance(self.rejected_by_user_id, Unset):
            rejected_by_user_id = UNSET
        elif isinstance(self.rejected_by_user_id, UUID):
            rejected_by_user_id = str(self.rejected_by_user_id)
        else:
            rejected_by_user_id = self.rejected_by_user_id

        rejected_at: None | str | Unset
        if isinstance(self.rejected_at, Unset):
            rejected_at = UNSET
        elif isinstance(self.rejected_at, datetime.datetime):
            rejected_at = self.rejected_at.isoformat()
        else:
            rejected_at = self.rejected_at

        rejection_reason: None | str | Unset
        if isinstance(self.rejection_reason, Unset):
            rejection_reason = UNSET
        else:
            rejection_reason = self.rejection_reason

        cancelled_by_user_id: None | str | Unset
        if isinstance(self.cancelled_by_user_id, Unset):
            cancelled_by_user_id = UNSET
        elif isinstance(self.cancelled_by_user_id, UUID):
            cancelled_by_user_id = str(self.cancelled_by_user_id)
        else:
            cancelled_by_user_id = self.cancelled_by_user_id

        cancelled_at: None | str | Unset
        if isinstance(self.cancelled_at, Unset):
            cancelled_at = UNSET
        elif isinstance(self.cancelled_at, datetime.datetime):
            cancelled_at = self.cancelled_at.isoformat()
        else:
            cancelled_at = self.cancelled_at

        cancellation_reason: None | str | Unset
        if isinstance(self.cancellation_reason, Unset):
            cancellation_reason = UNSET
        else:
            cancellation_reason = self.cancellation_reason

        expired_at: None | str | Unset
        if isinstance(self.expired_at, Unset):
            expired_at = UNSET
        elif isinstance(self.expired_at, datetime.datetime):
            expired_at = self.expired_at.isoformat()
        else:
            expired_at = self.expired_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "id": id,
                "requested_by_kind": requested_by_kind,
                "approval_action": approval_action,
                "action_family": action_family,
                "status": status,
                "preview_payload": preview_payload,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )
        if workspace_id is not UNSET:
            field_dict["workspace_id"] = workspace_id
        if review_path is not UNSET:
            field_dict["review_path"] = review_path
        if preview_available is not UNSET:
            field_dict["preview_available"] = preview_available
        if requested_by_key_id is not UNSET:
            field_dict["requested_by_key_id"] = requested_by_key_id
        if requested_by_key_name is not UNSET:
            field_dict["requested_by_key_name"] = requested_by_key_name
        if assigned_to_user_id is not UNSET:
            field_dict["assigned_to_user_id"] = assigned_to_user_id
        if requested_by_user_id is not UNSET:
            field_dict["requested_by_user_id"] = requested_by_user_id
        if approved_by_user_id is not UNSET:
            field_dict["approved_by_user_id"] = approved_by_user_id
        if approved_at is not UNSET:
            field_dict["approved_at"] = approved_at
        if rejected_by_user_id is not UNSET:
            field_dict["rejected_by_user_id"] = rejected_by_user_id
        if rejected_at is not UNSET:
            field_dict["rejected_at"] = rejected_at
        if rejection_reason is not UNSET:
            field_dict["rejection_reason"] = rejection_reason
        if cancelled_by_user_id is not UNSET:
            field_dict["cancelled_by_user_id"] = cancelled_by_user_id
        if cancelled_at is not UNSET:
            field_dict["cancelled_at"] = cancelled_at
        if cancellation_reason is not UNSET:
            field_dict["cancellation_reason"] = cancellation_reason
        if expired_at is not UNSET:
            field_dict["expired_at"] = expired_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.approval_request_preview_payload import (
            ApprovalRequestPreviewPayload,  # noqa: PLC0415
        )

        d = dict(src_dict)
        object_ = ApprovalRequestObject(d.pop("object"))

        id = UUID(d.pop("id"))

        requested_by_kind = ApprovalRequestedByKind(d.pop("requested_by_kind"))

        approval_action = ApprovalAction(d.pop("approval_action"))

        action_family = ApprovalActionFamily(d.pop("action_family"))

        status = ApprovalStatus(d.pop("status"))

        preview_payload = ApprovalRequestPreviewPayload.from_dict(d.pop("preview_payload"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        _workspace_id = d.pop("workspace_id", UNSET)
        workspace_id: UUID | Unset
        if isinstance(_workspace_id, Unset):
            workspace_id = UNSET
        else:
            workspace_id = UUID(_workspace_id)

        review_path = d.pop("review_path", UNSET)

        preview_available = d.pop("preview_available", UNSET)

        _requested_by_key_id = d.pop("requested_by_key_id", UNSET)
        requested_by_key_id: UUID | Unset
        if isinstance(_requested_by_key_id, Unset):
            requested_by_key_id = UNSET
        else:
            requested_by_key_id = UUID(_requested_by_key_id)

        requested_by_key_name = d.pop("requested_by_key_name", UNSET)

        _assigned_to_user_id = d.pop("assigned_to_user_id", UNSET)
        assigned_to_user_id: UUID | Unset
        if isinstance(_assigned_to_user_id, Unset):
            assigned_to_user_id = UNSET
        else:
            assigned_to_user_id = UUID(_assigned_to_user_id)

        def _parse_requested_by_user_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                requested_by_user_id_type_0 = UUID(data)

                return requested_by_user_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        requested_by_user_id = _parse_requested_by_user_id(d.pop("requested_by_user_id", UNSET))

        def _parse_approved_by_user_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                approved_by_user_id_type_0 = UUID(data)

                return approved_by_user_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        approved_by_user_id = _parse_approved_by_user_id(d.pop("approved_by_user_id", UNSET))

        def _parse_approved_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                approved_at_type_0 = datetime.datetime.fromisoformat(data)

                return approved_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        approved_at = _parse_approved_at(d.pop("approved_at", UNSET))

        def _parse_rejected_by_user_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                rejected_by_user_id_type_0 = UUID(data)

                return rejected_by_user_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        rejected_by_user_id = _parse_rejected_by_user_id(d.pop("rejected_by_user_id", UNSET))

        def _parse_rejected_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                rejected_at_type_0 = datetime.datetime.fromisoformat(data)

                return rejected_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        rejected_at = _parse_rejected_at(d.pop("rejected_at", UNSET))

        def _parse_rejection_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        rejection_reason = _parse_rejection_reason(d.pop("rejection_reason", UNSET))

        def _parse_cancelled_by_user_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                cancelled_by_user_id_type_0 = UUID(data)

                return cancelled_by_user_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        cancelled_by_user_id = _parse_cancelled_by_user_id(d.pop("cancelled_by_user_id", UNSET))

        def _parse_cancelled_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                cancelled_at_type_0 = datetime.datetime.fromisoformat(data)

                return cancelled_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        cancelled_at = _parse_cancelled_at(d.pop("cancelled_at", UNSET))

        def _parse_cancellation_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cancellation_reason = _parse_cancellation_reason(d.pop("cancellation_reason", UNSET))

        def _parse_expired_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                expired_at_type_0 = datetime.datetime.fromisoformat(data)

                return expired_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        expired_at = _parse_expired_at(d.pop("expired_at", UNSET))

        approval_request = cls(
            object_=object_,
            id=id,
            requested_by_kind=requested_by_kind,
            approval_action=approval_action,
            action_family=action_family,
            status=status,
            preview_payload=preview_payload,
            created_at=created_at,
            updated_at=updated_at,
            workspace_id=workspace_id,
            review_path=review_path,
            preview_available=preview_available,
            requested_by_key_id=requested_by_key_id,
            requested_by_key_name=requested_by_key_name,
            assigned_to_user_id=assigned_to_user_id,
            requested_by_user_id=requested_by_user_id,
            approved_by_user_id=approved_by_user_id,
            approved_at=approved_at,
            rejected_by_user_id=rejected_by_user_id,
            rejected_at=rejected_at,
            rejection_reason=rejection_reason,
            cancelled_by_user_id=cancelled_by_user_id,
            cancelled_at=cancelled_at,
            cancellation_reason=cancellation_reason,
            expired_at=expired_at,
        )

        approval_request.additional_properties = d
        return approval_request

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
