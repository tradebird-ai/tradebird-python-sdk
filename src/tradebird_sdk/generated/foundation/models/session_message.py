from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.session_layer import SessionLayer
from ..models.session_message_actor_kind import SessionMessageActorKind
from ..models.session_message_external_email_delivery_status import (
    SessionMessageExternalEmailDeliveryStatus,
)
from ..models.session_message_object import SessionMessageObject
from ..models.session_message_type import SessionMessageType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.session_message_attachment import SessionMessageAttachment
    from ..models.session_message_metadata import SessionMessageMetadata


T = TypeVar("T", bound="SessionMessage")


@_attrs_define
class SessionMessage:
    """
    Attributes:
        object_ (SessionMessageObject):
        id (UUID):
        session_id (UUID):
        actor_kind (SessionMessageActorKind):
        layer (SessionLayer):
        message_type (SessionMessageType):
        content (str):
        metadata (SessionMessageMetadata):
        created_at (datetime.datetime):
        org_id (None | Unset | UUID):
        external_sender_name (None | str | Unset):
        external_email_original_content (str | Unset): Original plain-text email body when quoted history was removed
            from an external seller reply. Visible only with the shared message; never raw HTML.
        external_email_delivery_status (SessionMessageExternalEmailDeliveryStatus | Unset): Buyer-private delivery state
            for a message sent through the seller's external email route. Omitted for sellers and messages that did not use
            external email.
        user_id (None | Unset | UUID):
        attachments (list[SessionMessageAttachment] | Unset): Files attached to this session message and visible
            according to the message layer.
    """

    object_: SessionMessageObject
    id: UUID
    session_id: UUID
    actor_kind: SessionMessageActorKind
    layer: SessionLayer
    message_type: SessionMessageType
    content: str
    metadata: SessionMessageMetadata
    created_at: datetime.datetime
    org_id: None | Unset | UUID = UNSET
    external_sender_name: None | str | Unset = UNSET
    external_email_original_content: str | Unset = UNSET
    external_email_delivery_status: SessionMessageExternalEmailDeliveryStatus | Unset = UNSET
    user_id: None | Unset | UUID = UNSET
    attachments: list[SessionMessageAttachment] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.value

        id = str(self.id)

        session_id = str(self.session_id)

        actor_kind = self.actor_kind.value

        layer = self.layer.value

        message_type = self.message_type.value

        content = self.content

        metadata = self.metadata.to_dict()

        created_at = self.created_at.isoformat()

        org_id: None | str | Unset
        if isinstance(self.org_id, Unset):
            org_id = UNSET
        elif isinstance(self.org_id, UUID):
            org_id = str(self.org_id)
        else:
            org_id = self.org_id

        external_sender_name: None | str | Unset
        if isinstance(self.external_sender_name, Unset):
            external_sender_name = UNSET
        else:
            external_sender_name = self.external_sender_name

        external_email_original_content = self.external_email_original_content

        external_email_delivery_status: str | Unset = UNSET
        if not isinstance(self.external_email_delivery_status, Unset):
            external_email_delivery_status = self.external_email_delivery_status.value

        user_id: None | str | Unset
        if isinstance(self.user_id, Unset):
            user_id = UNSET
        elif isinstance(self.user_id, UUID):
            user_id = str(self.user_id)
        else:
            user_id = self.user_id

        attachments: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.attachments, Unset):
            attachments = []
            for attachments_item_data in self.attachments:
                attachments_item = attachments_item_data.to_dict()
                attachments.append(attachments_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "id": id,
                "session_id": session_id,
                "actor_kind": actor_kind,
                "layer": layer,
                "message_type": message_type,
                "content": content,
                "metadata": metadata,
                "created_at": created_at,
            }
        )
        if org_id is not UNSET:
            field_dict["org_id"] = org_id
        if external_sender_name is not UNSET:
            field_dict["external_sender_name"] = external_sender_name
        if external_email_original_content is not UNSET:
            field_dict["external_email_original_content"] = external_email_original_content
        if external_email_delivery_status is not UNSET:
            field_dict["external_email_delivery_status"] = external_email_delivery_status
        if user_id is not UNSET:
            field_dict["user_id"] = user_id
        if attachments is not UNSET:
            field_dict["attachments"] = attachments

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.session_message_attachment import SessionMessageAttachment  # noqa: PLC0415
        from ..models.session_message_metadata import SessionMessageMetadata  # noqa: PLC0415

        d = dict(src_dict)
        object_ = SessionMessageObject(d.pop("object"))

        id = UUID(d.pop("id"))

        session_id = UUID(d.pop("session_id"))

        actor_kind = SessionMessageActorKind(d.pop("actor_kind"))

        layer = SessionLayer(d.pop("layer"))

        message_type = SessionMessageType(d.pop("message_type"))

        content = d.pop("content")

        metadata = SessionMessageMetadata.from_dict(d.pop("metadata"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        def _parse_org_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                org_id_type_0 = UUID(data)

                return org_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        org_id = _parse_org_id(d.pop("org_id", UNSET))

        def _parse_external_sender_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        external_sender_name = _parse_external_sender_name(d.pop("external_sender_name", UNSET))

        external_email_original_content = d.pop("external_email_original_content", UNSET)

        _external_email_delivery_status = d.pop("external_email_delivery_status", UNSET)
        external_email_delivery_status: SessionMessageExternalEmailDeliveryStatus | Unset
        if isinstance(_external_email_delivery_status, Unset):
            external_email_delivery_status = UNSET
        else:
            external_email_delivery_status = SessionMessageExternalEmailDeliveryStatus(
                _external_email_delivery_status
            )

        def _parse_user_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                user_id_type_0 = UUID(data)

                return user_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        user_id = _parse_user_id(d.pop("user_id", UNSET))

        _attachments = d.pop("attachments", UNSET)
        attachments: list[SessionMessageAttachment] | Unset = UNSET
        if _attachments is not UNSET:
            attachments = []
            for attachments_item_data in _attachments:
                attachments_item = SessionMessageAttachment.from_dict(attachments_item_data)

                attachments.append(attachments_item)

        session_message = cls(
            object_=object_,
            id=id,
            session_id=session_id,
            actor_kind=actor_kind,
            layer=layer,
            message_type=message_type,
            content=content,
            metadata=metadata,
            created_at=created_at,
            org_id=org_id,
            external_sender_name=external_sender_name,
            external_email_original_content=external_email_original_content,
            external_email_delivery_status=external_email_delivery_status,
            user_id=user_id,
            attachments=attachments,
        )

        session_message.additional_properties = d
        return session_message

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
