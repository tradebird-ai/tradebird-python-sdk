from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.network_access import NetworkAccess


T = TypeVar("T", bound="NetworkTool")


@_attrs_define
class NetworkTool:
    """Publicly advertised company capability bound to an inspected typed operation. Schemas and effects come from the
    verified code entry, not caller-supplied metadata.

        Attributes:
            key (str):
            title (str):
            description (str):
            operation (str):
            access (NetworkAccess): Per-item buyer requirements in addition to current resource permissions. Qualified
                access requires a rule. Approved access requires an exact human grant and may also require a qualification rule.
                Caller claims never supply authority.
    """

    key: str
    title: str
    description: str
    operation: str
    access: NetworkAccess

    def to_dict(self) -> dict[str, Any]:
        key = self.key

        title = self.title

        description = self.description

        operation = self.operation

        access = self.access.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "key": key,
                "title": title,
                "description": description,
                "operation": operation,
                "access": access,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.network_access import NetworkAccess  # noqa: PLC0415

        d = dict(src_dict)
        key = d.pop("key")

        title = d.pop("title")

        description = d.pop("description")

        operation = d.pop("operation")

        access = NetworkAccess.from_dict(d.pop("access"))

        network_tool = cls(
            key=key,
            title=title,
            description=description,
            operation=operation,
            access=access,
        )

        return network_tool
