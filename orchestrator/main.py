from pathlib import Path

import yaml


ROOT_DIR = Path(__file__).resolve().parent.parent
REGISTRY_FILE = ROOT_DIR / "registry" / "projects.yaml"


def load_projects() -> list[dict]:
    if not REGISTRY_FILE.exists():
        raise FileNotFoundError(
            f"Registre introuvable : {REGISTRY_FILE}"
        )

    with REGISTRY_FILE.open("r", encoding="utf-8") as file:
        data = yaml.safe_load(file) or {}

    projects = data.get("projects", [])

    if not isinstance(projects, list):
        raise ValueError(
            "Le champ 'projects' du registre doit être une liste."
        )

    return projects


def display_projects(projects: list[dict]) -> None:
    print("=" * 70)
    print("IOJulie Orchestrator")
    print("=" * 70)
    print(f"Projets détectés : {len(projects)}\n")

    for project in projects:
        print(f"Projet          : {project.get('name', 'Inconnu')}")
        print(f"Domaine         : {project.get('domain', 'Non défini')}")
        print(f"Statut          : {project.get('status', 'Non défini')}")
        print(f"Santé           : {project.get('health', 'Non définie')}")
        print(f"Priorité        : {project.get('priority', 'Non définie')}")
        print(f"Focus actuel    : {project.get('current_focus', 'Non défini')}")
        print(f"Prochaine action: {project.get('next_action', 'Non définie')}")
        print("-" * 70)


def main() -> None:
    try:
        projects = load_projects()
        display_projects(projects)
    except (FileNotFoundError, ValueError, yaml.YAMLError) as error:
        print(f"Erreur IOJulie : {error}")


if __name__ == "__main__":
    main()