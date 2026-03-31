# Librería de Agentes de Desarrollo

Colección de agentes IA especializados por rol para proyectos React + NestJS.
Cada agente conoce el stack, las convenciones y los principios de arquitectura del equipo.

---

## Instalación

```bash
pip install crewai
```

Si usas Claude como modelo:
```bash
pip install crewai anthropic
```

---

## Estructura

```
agents-library/
├── agents/
│   ├── frontend_developer.md   ← Definición legible del agente (referencia)
│   ├── frontend_developer.py   ← Implementación Python para CrewAI
│   └── ...                     ← Más agentes se agregarán aquí
├── config/
│   └── project_context.py      ← Contexto del proyecto (editar por proyecto)
├── crew.py                     ← Orquestación principal (se creará al final)
└── README.md
```

---

## Uso rápido

### 1. Configura el contexto del proyecto
Edita `config/project_context.py` con los datos de tu proyecto actual.

### 2. Usa un agente individualmente

```python
from agents.frontend_developer import create_frontend_developer
from crewai import Task, Crew
from config.project_context import get_context_summary

# Crear el agente
frontend_dev = create_frontend_developer()

# Crear una tarea
task = Task(
    description=f"""
    {get_context_summary()}

    TAREA:
    Crea el módulo 'products' con las siguientes características:
    - Listado de productos con paginación
    - El endpoint del backend es GET /products?page=1&limit=10
    - Cada producto tiene: id, name, price, imageUrl, stock
    - Debe mostrar un skeleton loader mientras carga
    """,
    expected_output="Código completo de la feature 'products' siguiendo la arquitectura establecida.",
    agent=frontend_dev,
)

# Ejecutar
crew = Crew(agents=[frontend_dev], tasks=[task])
result = crew.kickoff()
print(result)
```

---

## Agentes disponibles

| Agente | Archivo | Estado |
|--------|---------|--------|
| Frontend Developer | `agents/frontend_developer.py` | ✅ Listo |
| Backend Developer | `agents/backend_developer.py` | ✅ Listo |
| Arquitecto | `agents/architect.py` | ✅ Listo |
| QA Engineer | `agents/qa_engineer.py` | ✅ Listo |
| Security Reviewer | `agents/security_reviewer.py` | ✅ Listo |
| Orquestador | `agents/orchestrator.py` | ✅ Listo |

---

## Notas
- Los archivos `.md` en `agents/` son la **referencia humana** — léelos para entender qué hace cada agente.
- Los archivos `.py` son la **implementación** — úsalos en tu código.
- `config/project_context.py` cambia por proyecto. El resto de la librería se reutiliza siempre.
