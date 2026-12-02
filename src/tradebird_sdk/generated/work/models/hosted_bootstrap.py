from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.hosted_bootstrap_accounts import HostedBootstrapAccounts
    from ..models.hosted_bootstrap_environment import HostedBootstrapEnvironment
    from ..models.runner_work_invocation import RunnerWorkInvocation
    from ..models.work_reconciliation import WorkReconciliation


T = TypeVar("T", bound="HostedBootstrap")


@_attrs_define
class HostedBootstrap:
    """
    Attributes:
        credential (str):
        expires_at (datetime.datetime):
        environment (HostedBootstrapEnvironment):
        accounts (HostedBootstrapAccounts):
        invocation (RunnerWorkInvocation | Unset):
        reconciliation (WorkReconciliation | Unset):
    """

    credential: str
    expires_at: datetime.datetime
    environment: HostedBootstrapEnvironment
    accounts: HostedBootstrapAccounts
    invocation: RunnerWorkInvocation | Unset = UNSET
    reconciliation: WorkReconciliation | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        credential = self.credential

        expires_at = self.expires_at.isoformat()

        environment = self.environment.to_dict()

        accounts = self.accounts.to_dict()

        invocation: dict[str, Any] | Unset = UNSET
        if not isinstance(self.invocation, Unset):
            invocation = self.invocation.to_dict()

        reconciliation: dict[str, Any] | Unset = UNSET
        if not isinstance(self.reconciliation, Unset):
            reconciliation = self.reconciliation.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "credential": credential,
                "expires_at": expires_at,
                "environment": environment,
                "accounts": accounts,
            }
        )
        if invocation is not UNSET:
            field_dict["invocation"] = invocation
        if reconciliation is not UNSET:
            field_dict["reconciliation"] = reconciliation

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.hosted_bootstrap_accounts import HostedBootstrapAccounts  # noqa: PLC0415
        from ..models.hosted_bootstrap_environment import (
            HostedBootstrapEnvironment,  # noqa: PLC0415
        )
        from ..models.runner_work_invocation import RunnerWorkInvocation  # noqa: PLC0415
        from ..models.work_reconciliation import WorkReconciliation  # noqa: PLC0415

        d = dict(src_dict)
        credential = d.pop("credential")

        expires_at = datetime.datetime.fromisoformat(d.pop("expires_at"))

        environment = HostedBootstrapEnvironment.from_dict(d.pop("environment"))

        accounts = HostedBootstrapAccounts.from_dict(d.pop("accounts"))

        _invocation = d.pop("invocation", UNSET)
        invocation: RunnerWorkInvocation | Unset
        if isinstance(_invocation, Unset):
            invocation = UNSET
        else:
            invocation = RunnerWorkInvocation.from_dict(_invocation)

        _reconciliation = d.pop("reconciliation", UNSET)
        reconciliation: WorkReconciliation | Unset
        if isinstance(_reconciliation, Unset):
            reconciliation = UNSET
        else:
            reconciliation = WorkReconciliation.from_dict(_reconciliation)

        hosted_bootstrap = cls(
            credential=credential,
            expires_at=expires_at,
            environment=environment,
            accounts=accounts,
            invocation=invocation,
            reconciliation=reconciliation,
        )

        return hosted_bootstrap
