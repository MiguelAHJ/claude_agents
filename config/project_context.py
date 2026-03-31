# ============================================================
# CONTEXTO DEL PROYECTO
# Edita este archivo para cada proyecto nuevo.
# Los agentes reciben este contexto al iniciar.
# ============================================================

PROJECT_CONTEXT = {

    # Nombre del sistema/proyecto
    "name": "MiProyecto",

    # Stack frontend
    "frontend": {
        "framework": "React 18",
        "language": "TypeScript",
        "styling": "Tailwind CSS + ShadCN",
        "animations": "Framer Motion",
        "server_state": "TanStack Query",
        "global_state": "Zustand",
        "forms": "React Hook Form + Yup",
        "router": "React Router",
    },

    # Stack backend
    "backend": {
        "framework": "NestJS",
        "language": "TypeScript",
        "database": "PostgreSQL",  # Cambia según el proyecto
        "orm": "TypeORM",          # Cambia según el proyecto
        "auth": "JWT",             # Cambia según el proyecto
    },

    # URL base del backend (por ambiente)
    "api": {
        "base_url_dev": "http://localhost:3000/api",
        "base_url_prod": "",       # Completar antes de producción
    },

    # Convenciones del proyecto
    "conventions": {
        "component_naming": "PascalCase",
        "file_naming": "PascalCase para componentes, camelCase para hooks y utils",
        "branch_naming": "feature/, fix/, chore/",
    },

    # Notas adicionales del proyecto (agrega lo que necesites)
    "notes": "",
}


def get_context_summary() -> str:
    """
    Devuelve un resumen del contexto del proyecto en texto plano.
    Útil para inyectarlo como contexto adicional en los agentes.
    """
    fe = PROJECT_CONTEXT["frontend"]
    be = PROJECT_CONTEXT["backend"]
    api = PROJECT_CONTEXT["api"]

    return f"""
PROYECTO: {PROJECT_CONTEXT['name']}

FRONTEND:
- Framework: {fe['framework']} + {fe['language']}
- Estilos: {fe['styling']}
- Animaciones: {fe['animations']}
- Estado servidor: {fe['server_state']}
- Estado global: {fe['global_state']}
- Formularios: {fe['forms']}
- Routing: {fe['router']}

BACKEND:
- Framework: {be['framework']} + {be['language']}
- Base de datos: {be['database']}
- ORM: {be['orm']}
- Autenticación: {be['auth']}

API BASE URL (dev): {api['base_url_dev']}

NOTAS: {PROJECT_CONTEXT['notes'] or 'Ninguna'}
""".strip()
