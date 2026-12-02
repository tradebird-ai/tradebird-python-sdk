from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.connection_action_configuration import ConnectionActionConfiguration
    from ..models.connection_action_options_request_previous import (
        ConnectionActionOptionsRequestPrevious,
    )


T = TypeVar("T", bound="ConnectionActionOptionsRequest")


@_attrs_define
class ConnectionActionOptionsRequest:
    """
    Attributes:
        action (ConnectionActionConfiguration):
        property_ (str):
        query (str):
        page (int):
        previous (ConnectionActionOptionsRequestPrevious | Unset):
    """

    action: ConnectionActionConfiguration
    property_: str
    query: str
    page: int
    previous: ConnectionActionOptionsRequestPrevious | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        action = self.action.to_dict()

        property_ = self.property_

        query = self.query

        page = self.page

        previous: dict[str, Any] | Unset = UNSET
        if not isinstance(self.previous, Unset):
            previous = self.previous.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "action": action,
                "property": property_,
                "query": query,
                "page": page,
            }
        )
        if previous is not UNSET:
            field_dict["previous"] = previous

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.connection_action_configuration import (
            ConnectionActionConfiguration,  # noqa: PLC0415
        )
        from ..models.connection_action_options_request_previous import (
            ConnectionActionOptionsRequestPrevious,  # noqa: PLC0415
        )

        d = dict(src_dict)
        action = ConnectionActionConfiguration.from_dict(d.pop("action"))

        property_ = d.pop("property")

        query = d.pop("query")

        page = d.pop("page")

        _previous = d.pop("previous", UNSET)
        previous: ConnectionActionOptionsRequestPrevious | Unset
        if isinstance(_previous, Unset):
            previous = UNSET
        else:
            previous = ConnectionActionOptionsRequestPrevious.from_dict(_previous)

        connection_action_options_request = cls(
            action=action,
            property_=property_,
            query=query,
            page=page,
            previous=previous,
        )

        return connection_action_options_request
