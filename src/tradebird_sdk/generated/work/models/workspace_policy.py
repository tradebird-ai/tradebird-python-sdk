from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.package_repository import PackageRepository


T = TypeVar("T", bound="WorkspacePolicy")


@_attrs_define
class WorkspacePolicy:
    """
    Attributes:
        managed_execution (bool):
        public_research (bool):
        central_storage (bool):
        package_installation (bool):
        capacity (int):
        package_repository (PackageRepository | Unset):
    """

    managed_execution: bool
    public_research: bool
    central_storage: bool
    package_installation: bool
    capacity: int
    package_repository: PackageRepository | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        managed_execution = self.managed_execution

        public_research = self.public_research

        central_storage = self.central_storage

        package_installation = self.package_installation

        capacity = self.capacity

        package_repository: dict[str, Any] | Unset = UNSET
        if not isinstance(self.package_repository, Unset):
            package_repository = self.package_repository.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "managed_execution": managed_execution,
                "public_research": public_research,
                "central_storage": central_storage,
                "package_installation": package_installation,
                "capacity": capacity,
            }
        )
        if package_repository is not UNSET:
            field_dict["package_repository"] = package_repository

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.package_repository import PackageRepository  # noqa: PLC0415

        d = dict(src_dict)
        managed_execution = d.pop("managed_execution")

        public_research = d.pop("public_research")

        central_storage = d.pop("central_storage")

        package_installation = d.pop("package_installation")

        capacity = d.pop("capacity")

        _package_repository = d.pop("package_repository", UNSET)
        package_repository: PackageRepository | Unset
        if isinstance(_package_repository, Unset):
            package_repository = UNSET
        else:
            package_repository = PackageRepository.from_dict(_package_repository)

        workspace_policy = cls(
            managed_execution=managed_execution,
            public_research=public_research,
            central_storage=central_storage,
            package_installation=package_installation,
            capacity=capacity,
            package_repository=package_repository,
        )

        return workspace_policy
