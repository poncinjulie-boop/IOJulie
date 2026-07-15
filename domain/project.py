from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum


class ProjectStatus(str, Enum):
    PLANNED = "planned"
    ACTIVE = "active"
    PAUSED = "paused"
    COMPLETED = "completed"
    ARCHIVED = "archived"


@dataclass(slots=True)
class Project:
    project_id: str
    name: str
    purpose: str

    status: ProjectStatus = ProjectStatus.PLANNED
    progress: float = 0.0

    linked_objective: str = ""
    linked_assets: list[str] = field(default_factory=list)

    def __post_init__(self):

        if not self.project_id.strip():
            raise ValueError("project_id obligatoire")

        if not self.name.strip():
            raise ValueError("name obligatoire")

        if not self.purpose.strip():
            raise ValueError("purpose obligatoire")

        if not 0 <= self.progress <= 100:
            raise ValueError("progress doit être entre 0 et 100")

    @property
    def is_active(self):
        return self.status == ProjectStatus.ACTIVE

    @property
    def is_completed(self):
        return self.progress >= 100