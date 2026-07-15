from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(slots=True)
class StrategicObjective:
    objective_id: str
    name: str
    purpose: str

    progress: float = 0.0

    linked_assets: list[str] = field(default_factory=list)
    linked_projects: list[str] = field(default_factory=list)

    def __post_init__(self):
        if not self.objective_id.strip():
            raise ValueError("objective_id obligatoire")

        if not self.name.strip():
            raise ValueError("name obligatoire")

        if not self.purpose.strip():
            raise ValueError("purpose obligatoire")

        if not 0 <= self.progress <= 100:
            raise ValueError("progress doit être entre 0 et 100")

    @property
    def is_completed(self):
        return self.progress >= 100