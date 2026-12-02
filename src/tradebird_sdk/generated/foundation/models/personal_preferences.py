from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.personal_preferences_primary_goal import PersonalPreferencesPrimaryGoal

T = TypeVar("T", bound="PersonalPreferences")


@_attrs_define
class PersonalPreferences:
    """
    Attributes:
        role (str):
        primary_goal (PersonalPreferencesPrimaryGoal):
        weekly_focus (str):
        preferred_agent_name (str): Personal preference only. Does not rename a published company agent.
        completed (bool): Mark personal onboarding complete. Completion is retained on later edits.
    """

    role: str
    primary_goal: PersonalPreferencesPrimaryGoal
    weekly_focus: str
    preferred_agent_name: str
    completed: bool

    def to_dict(self) -> dict[str, Any]:
        role = self.role

        primary_goal = self.primary_goal.value

        weekly_focus = self.weekly_focus

        preferred_agent_name = self.preferred_agent_name

        completed = self.completed

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "role": role,
                "primary_goal": primary_goal,
                "weekly_focus": weekly_focus,
                "preferred_agent_name": preferred_agent_name,
                "completed": completed,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        role = d.pop("role")

        primary_goal = PersonalPreferencesPrimaryGoal(d.pop("primary_goal"))

        weekly_focus = d.pop("weekly_focus")

        preferred_agent_name = d.pop("preferred_agent_name")

        completed = d.pop("completed")

        personal_preferences = cls(
            role=role,
            primary_goal=primary_goal,
            weekly_focus=weekly_focus,
            preferred_agent_name=preferred_agent_name,
            completed=completed,
        )

        return personal_preferences
