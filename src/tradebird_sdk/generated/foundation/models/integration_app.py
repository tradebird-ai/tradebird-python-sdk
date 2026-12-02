from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.integration_app_auth_type import IntegrationAppAuthType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.integration_credential_option import IntegrationCredentialOption


T = TypeVar("T", bound="IntegrationApp")


@_attrs_define
class IntegrationApp:
    """
    Attributes:
        id (str):
        name (str):
        auth_type (IntegrationAppAuthType):
        description (str | Unset):
        icon_url (str | Unset):
        credential_options (list[IntegrationCredentialOption] | Unset): Credential methods available for this app.
            Fields are included when requesting app details by connector ID.
        support_requested (bool | Unset): The workspace already requested this connector.
        supported_actions (list[str] | Unset): Reviewed action keys available in Tradebird. Account permissions and
            action approval still apply. Empty means account setup only.
    """

    id: str
    name: str
    auth_type: IntegrationAppAuthType
    description: str | Unset = UNSET
    icon_url: str | Unset = UNSET
    credential_options: list[IntegrationCredentialOption] | Unset = UNSET
    support_requested: bool | Unset = UNSET
    supported_actions: list[str] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        auth_type = self.auth_type.value

        description = self.description

        icon_url = self.icon_url

        credential_options: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.credential_options, Unset):
            credential_options = []
            for credential_options_item_data in self.credential_options:
                credential_options_item = credential_options_item_data.to_dict()
                credential_options.append(credential_options_item)

        support_requested = self.support_requested

        supported_actions: list[str] | Unset = UNSET
        if not isinstance(self.supported_actions, Unset):
            supported_actions = self.supported_actions

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "name": name,
                "auth_type": auth_type,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if icon_url is not UNSET:
            field_dict["icon_url"] = icon_url
        if credential_options is not UNSET:
            field_dict["credential_options"] = credential_options
        if support_requested is not UNSET:
            field_dict["support_requested"] = support_requested
        if supported_actions is not UNSET:
            field_dict["supported_actions"] = supported_actions

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.integration_credential_option import (
            IntegrationCredentialOption,  # noqa: PLC0415
        )

        d = dict(src_dict)
        id = d.pop("id")

        name = d.pop("name")

        auth_type = IntegrationAppAuthType(d.pop("auth_type"))

        description = d.pop("description", UNSET)

        icon_url = d.pop("icon_url", UNSET)

        _credential_options = d.pop("credential_options", UNSET)
        credential_options: list[IntegrationCredentialOption] | Unset = UNSET
        if _credential_options is not UNSET:
            credential_options = []
            for credential_options_item_data in _credential_options:
                credential_options_item = IntegrationCredentialOption.from_dict(
                    credential_options_item_data
                )

                credential_options.append(credential_options_item)

        support_requested = d.pop("support_requested", UNSET)

        supported_actions = cast(list[str], d.pop("supported_actions", UNSET))

        integration_app = cls(
            id=id,
            name=name,
            auth_type=auth_type,
            description=description,
            icon_url=icon_url,
            credential_options=credential_options,
            support_requested=support_requested,
            supported_actions=supported_actions,
        )

        return integration_app
