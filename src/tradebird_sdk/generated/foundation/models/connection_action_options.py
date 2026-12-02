from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.connection_action_options_context_type_0 import (
        ConnectionActionOptionsContextType0,
    )


T = TypeVar("T", bound="ConnectionActionOptions")


@_attrs_define
class ConnectionActionOptions:
    """
    Attributes:
        options (list[Any]):
        context (ConnectionActionOptionsContextType0 | None):
    """

    options: list[Any]
    context: ConnectionActionOptionsContextType0 | None

    def to_dict(self) -> dict[str, Any]:
        from ..models.connection_action_options_context_type_0 import (
            ConnectionActionOptionsContextType0,  # noqa: PLC0415
        )

        options = self.options

        context: dict[str, Any] | None
        if isinstance(self.context, ConnectionActionOptionsContextType0):
            context = self.context.to_dict()
        else:
            context = self.context

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "options": options,
                "context": context,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.connection_action_options_context_type_0 import (
            ConnectionActionOptionsContextType0,  # noqa: PLC0415
        )

        d = dict(src_dict)
        options = cast(list[Any], d.pop("options"))

        def _parse_context(data: object) -> ConnectionActionOptionsContextType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                context_type_0 = ConnectionActionOptionsContextType0.from_dict(data)

                return context_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ConnectionActionOptionsContextType0 | None, data)

        context = _parse_context(d.pop("context"))

        connection_action_options = cls(
            options=options,
            context=context,
        )

        return connection_action_options
