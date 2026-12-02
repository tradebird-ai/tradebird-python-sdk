from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.model_usage_environment import ModelUsageEnvironment

if TYPE_CHECKING:
    from ..models.model_usage_category import ModelUsageCategory


T = TypeVar("T", bound="ModelUsage")


@_attrs_define
class ModelUsage:
    """
    Attributes:
        categories (list[ModelUsageCategory]): Settled allowance usage for the displayed period. Sandbox callers see
            sandbox totals only. Legacy unattributed usage is other. These are internal cost units, not retail credit
            prices.
        customer_key_cost_usd_micros (int): Estimated external-provider cost in this origin tenant since
            customer_key_since; not deducted from company allowance.
        customer_key_since (datetime.datetime):
        environment (ModelUsageEnvironment):
        funded (bool): Whether the workspace has a currently active allowance period. Expired period totals remain
            readable.
        limit_usd_micros (int | None):
        used_usd_micros (int):
        reserved_usd_micros (int):
        period_start (datetime.datetime | None):
        period_end (datetime.datetime | None):
    """

    categories: list[ModelUsageCategory]
    customer_key_cost_usd_micros: int
    customer_key_since: datetime.datetime
    environment: ModelUsageEnvironment
    funded: bool
    limit_usd_micros: int | None
    used_usd_micros: int
    reserved_usd_micros: int
    period_start: datetime.datetime | None
    period_end: datetime.datetime | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        categories = []
        for categories_item_data in self.categories:
            categories_item = categories_item_data.to_dict()
            categories.append(categories_item)

        customer_key_cost_usd_micros = self.customer_key_cost_usd_micros

        customer_key_since = self.customer_key_since.isoformat()

        environment = self.environment.value

        funded = self.funded

        limit_usd_micros: int | None
        limit_usd_micros = self.limit_usd_micros

        used_usd_micros = self.used_usd_micros

        reserved_usd_micros = self.reserved_usd_micros

        period_start: None | str
        if isinstance(self.period_start, datetime.datetime):
            period_start = self.period_start.isoformat()
        else:
            period_start = self.period_start

        period_end: None | str
        if isinstance(self.period_end, datetime.datetime):
            period_end = self.period_end.isoformat()
        else:
            period_end = self.period_end

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "categories": categories,
                "customer_key_cost_usd_micros": customer_key_cost_usd_micros,
                "customer_key_since": customer_key_since,
                "environment": environment,
                "funded": funded,
                "limit_usd_micros": limit_usd_micros,
                "used_usd_micros": used_usd_micros,
                "reserved_usd_micros": reserved_usd_micros,
                "period_start": period_start,
                "period_end": period_end,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.model_usage_category import ModelUsageCategory  # noqa: PLC0415

        d = dict(src_dict)
        categories = []
        _categories = d.pop("categories")
        for categories_item_data in _categories:
            categories_item = ModelUsageCategory.from_dict(categories_item_data)

            categories.append(categories_item)

        customer_key_cost_usd_micros = d.pop("customer_key_cost_usd_micros")

        customer_key_since = datetime.datetime.fromisoformat(d.pop("customer_key_since"))

        environment = ModelUsageEnvironment(d.pop("environment"))

        funded = d.pop("funded")

        def _parse_limit_usd_micros(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        limit_usd_micros = _parse_limit_usd_micros(d.pop("limit_usd_micros"))

        used_usd_micros = d.pop("used_usd_micros")

        reserved_usd_micros = d.pop("reserved_usd_micros")

        def _parse_period_start(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                period_start_type_0 = datetime.datetime.fromisoformat(data)

                return period_start_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        period_start = _parse_period_start(d.pop("period_start"))

        def _parse_period_end(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                period_end_type_0 = datetime.datetime.fromisoformat(data)

                return period_end_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        period_end = _parse_period_end(d.pop("period_end"))

        model_usage = cls(
            categories=categories,
            customer_key_cost_usd_micros=customer_key_cost_usd_micros,
            customer_key_since=customer_key_since,
            environment=environment,
            funded=funded,
            limit_usd_micros=limit_usd_micros,
            used_usd_micros=used_usd_micros,
            reserved_usd_micros=reserved_usd_micros,
            period_start=period_start,
            period_end=period_end,
        )

        model_usage.additional_properties = d
        return model_usage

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
