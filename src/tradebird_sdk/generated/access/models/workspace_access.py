from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.api_key_role import APIKeyRole
from ..models.external_scope import ExternalScope
from ..models.workspace_access_actor_kind import WorkspaceAccessActorKind
from ..types import UNSET, Unset

T = TypeVar("T", bound="WorkspaceAccess")


@_attrs_define
class WorkspaceAccess:
    """
    Attributes:
        actor_kind (WorkspaceAccessActorKind):
        actor_id (UUID):
        tenant_id (UUID):
        company_name (str):
        scopes (list[ExternalScope]):
        can_manage_integrations (bool):
        effective_role (APIKeyRole | Unset):
    """

    actor_kind: WorkspaceAccessActorKind
    actor_id: UUID
    tenant_id: UUID
    company_name: str
    scopes: list[ExternalScope]
    can_manage_integrations: bool
    effective_role: APIKeyRole | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        actor_kind = self.actor_kind.value

        actor_id = str(self.actor_id)

        tenant_id = str(self.tenant_id)

        company_name = self.company_name

        scopes = []
        for scopes_item_data in self.scopes:
            scopes_item = scopes_item_data.value
            scopes.append(scopes_item)

        can_manage_integrations = self.can_manage_integrations

        effective_role: str | Unset = UNSET
        if not isinstance(self.effective_role, Unset):
            effective_role = self.effective_role.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "actor_kind": actor_kind,
                "actor_id": actor_id,
                "tenant_id": tenant_id,
                "company_name": company_name,
                "scopes": scopes,
                "can_manage_integrations": can_manage_integrations,
            }
        )
        if effective_role is not UNSET:
            field_dict["effective_role"] = effective_role

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        actor_kind = WorkspaceAccessActorKind(d.pop("actor_kind"))

        actor_id = UUID(d.pop("actor_id"))

        tenant_id = UUID(d.pop("tenant_id"))

        company_name = d.pop("company_name")

        scopes = []
        _scopes = d.pop("scopes")
        for scopes_item_data in _scopes:
            scopes_item = ExternalScope(scopes_item_data)

            scopes.append(scopes_item)

        can_manage_integrations = d.pop("can_manage_integrations")

        _effective_role = d.pop("effective_role", UNSET)
        effective_role: APIKeyRole | Unset
        if isinstance(_effective_role, Unset):
            effective_role = UNSET
        else:
            effective_role = APIKeyRole(_effective_role)

        workspace_access = cls(
            actor_kind=actor_kind,
            actor_id=actor_id,
            tenant_id=tenant_id,
            company_name=company_name,
            scopes=scopes,
            can_manage_integrations=can_manage_integrations,
            effective_role=effective_role,
        )

        return workspace_access
