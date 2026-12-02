from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.webhook_event_schema_version import WebhookEventSchemaVersion
from ..models.webhook_event_type import WebhookEventType

if TYPE_CHECKING:
    from ..models.webhook_billing_data import WebhookBillingData
    from ..models.webhook_coding_request_data import WebhookCodingRequestData
    from ..models.webhook_event_resource import WebhookEventResource
    from ..models.webhook_help_data import WebhookHelpData
    from ..models.webhook_input_data import WebhookInputData
    from ..models.webhook_lifecycle_data import WebhookLifecycleData
    from ..models.webhook_mailbox_data import WebhookMailboxData
    from ..models.webhook_session_data import WebhookSessionData
    from ..models.webhook_test_data import WebhookTestData


T = TypeVar("T", bound="WebhookEvent")


@_attrs_define
class WebhookEvent:
    """
    Attributes:
        id (UUID):
        type_ (WebhookEventType):
        schema_version (WebhookEventSchemaVersion):
        occurred_at (datetime.datetime):
        tenant_id (UUID):
        resource (WebhookEventResource):
        data (WebhookBillingData | WebhookCodingRequestData | WebhookHelpData | WebhookInputData | WebhookLifecycleData
            | WebhookMailboxData | WebhookSessionData | WebhookTestData):
    """

    id: UUID
    type_: WebhookEventType
    schema_version: WebhookEventSchemaVersion
    occurred_at: datetime.datetime
    tenant_id: UUID
    resource: WebhookEventResource
    data: (
        WebhookBillingData
        | WebhookCodingRequestData
        | WebhookHelpData
        | WebhookInputData
        | WebhookLifecycleData
        | WebhookMailboxData
        | WebhookSessionData
        | WebhookTestData
    )

    def to_dict(self) -> dict[str, Any]:
        from ..models.webhook_billing_data import WebhookBillingData  # noqa: PLC0415
        from ..models.webhook_help_data import WebhookHelpData  # noqa: PLC0415
        from ..models.webhook_input_data import WebhookInputData  # noqa: PLC0415
        from ..models.webhook_lifecycle_data import WebhookLifecycleData  # noqa: PLC0415
        from ..models.webhook_mailbox_data import WebhookMailboxData  # noqa: PLC0415
        from ..models.webhook_session_data import WebhookSessionData  # noqa: PLC0415
        from ..models.webhook_test_data import WebhookTestData  # noqa: PLC0415

        id = str(self.id)

        type_ = self.type_.value

        schema_version = self.schema_version.value

        occurred_at = self.occurred_at.isoformat()

        tenant_id = str(self.tenant_id)

        resource = self.resource.to_dict()

        data: dict[str, Any]
        if isinstance(self.data, WebhookSessionData):
            data = self.data.to_dict()
        elif isinstance(self.data, WebhookInputData):
            data = self.data.to_dict()
        elif isinstance(self.data, WebhookHelpData):
            data = self.data.to_dict()
        elif isinstance(self.data, WebhookTestData):
            data = self.data.to_dict()
        elif isinstance(self.data, WebhookMailboxData):
            data = self.data.to_dict()
        elif isinstance(self.data, WebhookBillingData):
            data = self.data.to_dict()
        elif isinstance(self.data, WebhookLifecycleData):
            data = self.data.to_dict()
        else:
            data = self.data.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "type": type_,
                "schema_version": schema_version,
                "occurred_at": occurred_at,
                "tenant_id": tenant_id,
                "resource": resource,
                "data": data,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.webhook_billing_data import WebhookBillingData  # noqa: PLC0415
        from ..models.webhook_coding_request_data import WebhookCodingRequestData  # noqa: PLC0415
        from ..models.webhook_event_resource import WebhookEventResource  # noqa: PLC0415
        from ..models.webhook_help_data import WebhookHelpData  # noqa: PLC0415
        from ..models.webhook_input_data import WebhookInputData  # noqa: PLC0415
        from ..models.webhook_lifecycle_data import WebhookLifecycleData  # noqa: PLC0415
        from ..models.webhook_mailbox_data import WebhookMailboxData  # noqa: PLC0415
        from ..models.webhook_session_data import WebhookSessionData  # noqa: PLC0415
        from ..models.webhook_test_data import WebhookTestData  # noqa: PLC0415

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        type_ = WebhookEventType(d.pop("type"))

        schema_version = WebhookEventSchemaVersion(d.pop("schema_version"))

        occurred_at = datetime.datetime.fromisoformat(d.pop("occurred_at"))

        tenant_id = UUID(d.pop("tenant_id"))

        resource = WebhookEventResource.from_dict(d.pop("resource"))

        def _parse_data(
            data: object,
        ) -> (
            WebhookBillingData
            | WebhookCodingRequestData
            | WebhookHelpData
            | WebhookInputData
            | WebhookLifecycleData
            | WebhookMailboxData
            | WebhookSessionData
            | WebhookTestData
        ):
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                data_type_0 = WebhookSessionData.from_dict(data)

                return data_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                data_type_1 = WebhookInputData.from_dict(data)

                return data_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                data_type_2 = WebhookHelpData.from_dict(data)

                return data_type_2
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                data_type_3 = WebhookTestData.from_dict(data)

                return data_type_3
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                data_type_4 = WebhookMailboxData.from_dict(data)

                return data_type_4
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                data_type_5 = WebhookBillingData.from_dict(data)

                return data_type_5
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                data_type_6 = WebhookLifecycleData.from_dict(data)

                return data_type_6
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            data_type_7 = WebhookCodingRequestData.from_dict(data)

            return data_type_7

        data = _parse_data(d.pop("data"))

        webhook_event = cls(
            id=id,
            type_=type_,
            schema_version=schema_version,
            occurred_at=occurred_at,
            tenant_id=tenant_id,
            resource=resource,
            data=data,
        )

        return webhook_event
