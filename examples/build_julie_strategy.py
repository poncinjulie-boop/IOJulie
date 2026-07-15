from domain.strategic_objective import StrategicObjective
from domain.asset import Asset, AssetCategory, AssetMaturity
from domain.project import Project, ProjectStatus


objective = StrategicObjective(
    objective_id="replace_salary",
    name="Remplacer progressivement mon salaire",
    purpose="Construire des actifs qui remplacent progressivement le revenu du travail."
)


smart_money = Asset(
    asset_id="smart_money_os",
    name="SmartMoneyOS",
    category=AssetCategory.SOFTWARE,
    purpose="Automatiser et améliorer les décisions d'investissement.",
    maturity=AssetMaturity.BUILDING,
    strategic_value_score=10,
    leverage_score=10,
    autonomy_score=2,
)

wheel_tracker = Asset(
    asset_id="wheel_tracker",
    name="Wheel Tracker",
    category=AssetCategory.SOFTWARE,
    purpose="Automatiser la stratégie Wheel.",
    maturity=AssetMaturity.IDEA,
    strategic_value_score=9,
    leverage_score=9,
)

knowledge_base = Asset(
    asset_id="knowledge_base",
    name="Knowledge Base",
    category=AssetCategory.KNOWLEDGE,
    purpose="Capitaliser toutes les connaissances.",
    maturity=AssetMaturity.BUILDING,
    strategic_value_score=10,
    leverage_score=9,
)

objective.linked_assets.extend([
    smart_money.asset_id,
    wheel_tracker.asset_id,
    knowledge_base.asset_id,
])

project = Project(
    project_id="iojulie",
    name="Développement d'IOJulie",
    purpose="Construire le système personnel.",
    status=ProjectStatus.ACTIVE,
)

objective.linked_projects.append(project.project_id)

print("=" * 60)
print(objective.name)
print("=" * 60)

print("\nAssets :")
for asset in [smart_money, wheel_tracker, knowledge_base]:
    print("-", asset.summary())

print("\nProjects :")
print("-", project.name)