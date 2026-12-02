from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.work_tool_activity_status import WorkToolActivityStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.work_build_handoff import WorkBuildHandoff
    from ..models.work_command_reference import WorkCommandReference
    from ..models.work_setup_handoff import WorkSetupHandoff


T = TypeVar("T", bound="WorkToolActivity")


@_attrs_define
class WorkToolActivity:
    """Safe tool progress with bounded outcome metadata, never raw arguments, provider results or credentials. It reports
    execution state, not authority.

        Attributes:
            id (str):
            name (str):
            status (WorkToolActivityStatus):
            delegated_work_id (UUID | Unset): Exact child work created by this delegation call. Reference only; reading its
                progress, files or commands requires current work authorization.
            command (WorkCommandReference | Unset): Reference to an existing authorized work command receipt. Does not grant
                access.
            title (str | Unset): Plain-text purpose of this call in the conversation language. Model-authored presentation
                only; never execution instructions, evidence of success or approval.
            setup (WorkSetupHandoff | Unset):
            build (WorkBuildHandoff | Unset): Private continuation into agent building. This is a proposed handoff, not
                evidence that a build started or authority to publish.
            result_count (int | Unset): Number of items in this successful discovery result page, not a total.
            action_key (str | Unset): Recognized connector action key for a localized activity label. Never arbitrary input
                text.
    """

    id: str
    name: str
    status: WorkToolActivityStatus
    delegated_work_id: UUID | Unset = UNSET
    command: WorkCommandReference | Unset = UNSET
    title: str | Unset = UNSET
    setup: WorkSetupHandoff | Unset = UNSET
    build: WorkBuildHandoff | Unset = UNSET
    result_count: int | Unset = UNSET
    action_key: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        status = self.status.value

        delegated_work_id: str | Unset = UNSET
        if not isinstance(self.delegated_work_id, Unset):
            delegated_work_id = str(self.delegated_work_id)

        command: dict[str, Any] | Unset = UNSET
        if not isinstance(self.command, Unset):
            command = self.command.to_dict()

        title = self.title

        setup: dict[str, Any] | Unset = UNSET
        if not isinstance(self.setup, Unset):
            setup = self.setup.to_dict()

        build: dict[str, Any] | Unset = UNSET
        if not isinstance(self.build, Unset):
            build = self.build.to_dict()

        result_count = self.result_count

        action_key = self.action_key

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "name": name,
                "status": status,
            }
        )
        if delegated_work_id is not UNSET:
            field_dict["delegated_work_id"] = delegated_work_id
        if command is not UNSET:
            field_dict["command"] = command
        if title is not UNSET:
            field_dict["title"] = title
        if setup is not UNSET:
            field_dict["setup"] = setup
        if build is not UNSET:
            field_dict["build"] = build
        if result_count is not UNSET:
            field_dict["result_count"] = result_count
        if action_key is not UNSET:
            field_dict["action_key"] = action_key

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.work_build_handoff import WorkBuildHandoff  # noqa: PLC0415
        from ..models.work_command_reference import WorkCommandReference  # noqa: PLC0415
        from ..models.work_setup_handoff import WorkSetupHandoff  # noqa: PLC0415

        d = dict(src_dict)
        id = d.pop("id")

        name = d.pop("name")

        status = WorkToolActivityStatus(d.pop("status"))

        _delegated_work_id = d.pop("delegated_work_id", UNSET)
        delegated_work_id: UUID | Unset
        if isinstance(_delegated_work_id, Unset):
            delegated_work_id = UNSET
        else:
            delegated_work_id = UUID(_delegated_work_id)

        _command = d.pop("command", UNSET)
        command: WorkCommandReference | Unset
        if isinstance(_command, Unset):
            command = UNSET
        else:
            command = WorkCommandReference.from_dict(_command)

        title = d.pop("title", UNSET)

        _setup = d.pop("setup", UNSET)
        setup: WorkSetupHandoff | Unset
        if isinstance(_setup, Unset):
            setup = UNSET
        else:
            setup = WorkSetupHandoff.from_dict(_setup)

        _build = d.pop("build", UNSET)
        build: WorkBuildHandoff | Unset
        if isinstance(_build, Unset):
            build = UNSET
        else:
            build = WorkBuildHandoff.from_dict(_build)

        result_count = d.pop("result_count", UNSET)

        action_key = d.pop("action_key", UNSET)

        work_tool_activity = cls(
            id=id,
            name=name,
            status=status,
            delegated_work_id=delegated_work_id,
            command=command,
            title=title,
            setup=setup,
            build=build,
            result_count=result_count,
            action_key=action_key,
        )

        return work_tool_activity
