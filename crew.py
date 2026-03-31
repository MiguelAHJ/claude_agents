"""
crew.py — Punto de entrada principal de la librería de agentes.

Uso:
    python crew.py

O desde otro archivo:
    from crew import run_team
    result = run_team("Quiero construir el módulo de autenticación con JWT")
"""

from crewai import Crew, Task, Process
from agents.architect import create_architect
from agents.backend_developer import create_backend_developer
from agents.frontend_developer import create_frontend_developer
from agents.security_reviewer import create_security_reviewer
from agents.qa_engineer import create_qa_engineer
from agents.orchestrator import create_orchestrator
from config.project_context import get_context_summary


def build_crew() -> Crew:
    """
    Construye el equipo completo de agentes.
    El Orquestador lidera el proceso y delega a los demás.
    """

    # --- Instanciar agentes ---
    orchestrator     = create_orchestrator()
    architect        = create_architect()
    backend_dev      = create_backend_developer()
    frontend_dev     = create_frontend_developer()
    security         = create_security_reviewer()
    qa               = create_qa_engineer()

    return Crew(
        agents=[
            orchestrator,
            architect,
            backend_dev,
            frontend_dev,
            security,
            qa,
        ],
        # Process.hierarchical: el orquestador coordina a los demás automáticamente
        process=Process.hierarchical,
        manager_agent=orchestrator,
        verbose=True,
    )


def run_team(requirement: str) -> str:
    """
    Ejecuta el equipo completo con un requerimiento dado.

    Args:
        requirement: El requerimiento del desarrollador en lenguaje natural.

    Returns:
        str: El resultado consolidado del equipo.
    """

    crew = build_crew()

    task = Task(
        description=f"""
{get_context_summary()}

---

REQUERIMIENTO DEL DESARROLLADOR:
{requirement}
        """.strip(),
        expected_output=(
            "Un resultado consolidado que incluya: decisión arquitectónica (si aplica), "
            "código implementado para backend y/o frontend, revisión de seguridad con correcciones, "
            "y plan de pruebas con código de tests. Todo siguiendo la arquitectura y convenciones "
            "del proyecto."
        ),
        agent=None,  # El orquestador (manager_agent) asigna las subtareas automáticamente
    )

    result = crew.kickoff(inputs={"task": task.description})
    return str(result)


# ---------------------------------------------------------------
# USO DIRECTO: python crew.py
# ---------------------------------------------------------------
if __name__ == "__main__":
    print("=" * 60)
    print("  EQUIPO DE DESARROLLO — React + NestJS")
    print("=" * 60)
    print()
    print(get_context_summary())
    print()
    print("Escribe tu requerimiento (Enter dos veces para enviar):")
    print("-" * 60)

    lines = []
    while True:
        line = input()
        if line == "" and lines:
            break
        lines.append(line)

    requirement = "\n".join(lines)

    if not requirement.strip():
        print("No se ingresó ningún requerimiento. Saliendo.")
        exit(0)

    print()
    print("=" * 60)
    print("  Procesando con el equipo de agentes...")
    print("=" * 60)
    print()

    result = run_team(requirement)

    print()
    print("=" * 60)
    print("  RESULTADO FINAL")
    print("=" * 60)
    print(result)
