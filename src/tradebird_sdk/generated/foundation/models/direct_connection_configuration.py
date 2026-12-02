from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.direct_connection_configuration_configuration import (
        DirectConnectionConfigurationConfiguration,
    )


T = TypeVar("T", bound="DirectConnectionConfiguration")


@_attrs_define
class DirectConnectionConfiguration:
    """
    Attributes:
        connector (str):
        account_id (str): Customer-asserted account identity, not provider-verified.
        account_name (str):
        capabilities (list[str]):
        configuration (DirectConnectionConfigurationConfiguration): Nonsecret configuration only; never place
            credentials here.
        secret_fields (list[str]):
    """

    connector: str
    account_id: str
    account_name: str
    capabilities: list[str]
    configuration: DirectConnectionConfigurationConfiguration
    secret_fields: list[str]

    def to_dict(self) -> dict[str, Any]:
        connector = self.connector

        account_id = self.account_id

        account_name = self.account_name

        capabilities = self.capabilities

        configuration = self.configuration.to_dict()

        secret_fields = self.secret_fields

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "connector": connector,
                "account_id": account_id,
                "account_name": account_name,
                "capabilities": capabilities,
                "configuration": configuration,
                "secret_fields": secret_fields,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.direct_connection_configuration_configuration import (
            DirectConnectionConfigurationConfiguration,  # noqa: PLC0415
        )

        d = dict(src_dict)
        connector = d.pop("connector")

        account_id = d.pop("account_id")

        account_name = d.pop("account_name")

        capabilities = cast(list[str], d.pop("capabilities"))

        configuration = DirectConnectionConfigurationConfiguration.from_dict(d.pop("configuration"))

        secret_fields = cast(list[str], d.pop("secret_fields"))

        direct_connection_configuration = cls(
            connector=connector,
            account_id=account_id,
            account_name=account_name,
            capabilities=capabilities,
            configuration=configuration,
            secret_fields=secret_fields,
        )

        return direct_connection_configuration
