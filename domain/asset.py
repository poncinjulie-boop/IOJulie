from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import Optional


class AssetCategory(str, Enum):
    FINANCIAL = "financial"
    REAL_ESTATE = "real_estate"
    SOFTWARE = "software"
    KNOWLEDGE = "knowledge"
    COMMERCIAL = "commercial"
    HEALTH = "health"
    SKILL = "skill"
    RELATIONSHIP = "relationship"
    REPUTATION = "reputation"
    OTHER = "other"


class AssetMaturity(str, Enum):
    IDEA = "idea"
    BUILDING = "building"
    OPERATIONAL = "operational"
    COMPOUNDING = "compounding"
    DECLINING = "declining"
    ARCHIVED = "archived"


@dataclass(slots=True)
class Asset:
    """
    Représente une ressource durable capable de produire ou de protéger
    de la valeur au-delà de l'effort ponctuel qui l'a créée.

    Les scores vont de 0 à 10.
    Ils représentent des estimations stratégiques, pas des mesures financières.
    """

    asset_id: str
    name: str
    category: AssetCategory
    purpose: str
    maturity: AssetMaturity

    # Valeur financière uniquement lorsqu'elle peut être raisonnablement mesurée.
    financial_value: Optional[float] = None
    currency: Optional[str] = None

    # Évaluations stratégiques, distinctes de la valeur financière.
    strategic_value_score: int = 0
    leverage_score: int = 0
    autonomy_score: int = 0
    resilience_score: int = 0

    # Coût récurrent nécessaire pour maintenir l'actif.
    maintenance_hours_per_month: float = 0.0
    maintenance_cost_per_month: float = 0.0

    # Risques et dépendances.
    risk_score: int = 0
    dependencies: list[str] = field(default_factory=list)

    # Relations avec le reste d'IOJulie.
    linked_objectives: list[str] = field(default_factory=list)
    linked_projects: list[str] = field(default_factory=list)

    # Estimations justifiables et révisables.
    evidence: list[str] = field(default_factory=list)
    assumptions: list[str] = field(default_factory=list)

    def __post_init__(self) -> None:
        self._validate_required_text()
        self._validate_scores()
        self._validate_financial_fields()
        self._validate_maintenance_fields()

    def _validate_required_text(self) -> None:
        required_fields = {
            "asset_id": self.asset_id,
            "name": self.name,
            "purpose": self.purpose,
        }

        for field_name, value in required_fields.items():
            if not value or not value.strip():
                raise ValueError(f"Le champ '{field_name}' est obligatoire.")

    def _validate_scores(self) -> None:
        scores = {
            "strategic_value_score": self.strategic_value_score,
            "leverage_score": self.leverage_score,
            "autonomy_score": self.autonomy_score,
            "resilience_score": self.resilience_score,
            "risk_score": self.risk_score,
        }

        for field_name, value in scores.items():
            if not 0 <= value <= 10:
                raise ValueError(
                    f"Le champ '{field_name}' doit être compris entre 0 et 10."
                )

    def _validate_financial_fields(self) -> None:
        if self.financial_value is not None and self.financial_value < 0:
            raise ValueError("La valeur financière ne peut pas être négative.")

        if self.financial_value is not None and not self.currency:
            raise ValueError(
                "Une devise est obligatoire lorsqu'une valeur financière est fournie."
            )

        if self.currency is not None:
            normalized_currency = self.currency.strip().upper()

            if len(normalized_currency) != 3:
                raise ValueError(
                    "La devise doit utiliser un code ISO de trois lettres, par exemple EUR."
                )

            self.currency = normalized_currency

    def _validate_maintenance_fields(self) -> None:
        if self.maintenance_hours_per_month < 0:
            raise ValueError(
                "Le temps mensuel de maintenance ne peut pas être négatif."
            )

        if self.maintenance_cost_per_month < 0:
            raise ValueError(
                "Le coût mensuel de maintenance ne peut pas être négatif."
            )

    @property
    def is_self_sustaining(self) -> bool:
        """
        Première définition prudente d'un actif relativement autonome.

        Elle pourra être affinée après usage réel.
        """
        return (
            self.maturity in {
                AssetMaturity.OPERATIONAL,
                AssetMaturity.COMPOUNDING,
            }
            and self.autonomy_score >= 7
            and self.maintenance_hours_per_month <= 2
        )

    @property
    def leverage_efficiency(self) -> float:
        """
        Indicateur exploratoire : effet de levier produit par heure mensuelle
        de maintenance.

        Ce n'est pas encore un critère décisionnel officiel.
        """
        denominator = max(self.maintenance_hours_per_month, 0.5)
        return round(self.leverage_score / denominator, 2)

    def summary(self) -> str:
        financial_text = "non mesurée"

        if self.financial_value is not None and self.currency:
            financial_text = f"{self.financial_value:,.2f} {self.currency}"

        return (
            f"{self.name} | catégorie={self.category.value} | "
            f"maturité={self.maturity.value} | "
            f"valeur financière={financial_text} | "
            f"levier={self.leverage_score}/10 | "
            f"autonomie={self.autonomy_score}/10"
        )