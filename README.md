# turtle-skills

Skills propias que utilizo en agentes de IA, como Claude Code, Codex y Antigravity. Una skill es una carpeta con instrucciones, plantillas y scripts que el agente lee cuando el pedido lo requiere, de modo que aprende a hacer una tarea completa con un resultado uniforme.

## Skills

| Skill | Qué hace |
|---|---|
| [`story-report`](skills/story-report) | Escribe un informe en PDF que se lee como un relato, con gráficos limpios y baja carga cognitiva |

Cada skill tiene su propio README con lo que hace, sus requisitos y ejemplos de uso.

## Instalación

Clonar el repositorio y enlazar cada skill en la carpeta que lee el agente. Con un enlace, las actualizaciones del repositorio llegan solas.

```bash
git clone https://github.com/MoonTurtlee/turtle-skills.git ~/turtle-skills
```

| Agente | Carpeta de skills |
|---|---|
| Claude Code | `~/.claude/skills/` |
| Codex y otros agentes compatibles | `~/.agents/skills/` |
| Antigravity (`agy`) | `~/.gemini/config/skills/` |

Para instalar una skill, enlazarla en la carpeta del agente que se use. Por ejemplo, en Claude Code:

```bash
mkdir -p ~/.claude/skills
ln -s ~/turtle-skills/skills/NOMBRE ~/.claude/skills/NOMBRE
```

Para instalar todas las skills del repositorio de una vez:

```bash
mkdir -p ~/.claude/skills
for skill in ~/turtle-skills/skills/*/; do ln -sfn "$skill" ~/.claude/skills/; done
```

En los otros agentes basta con cambiar `~/.claude/skills` por su carpeta. Antes de usar una skill, revisar sus requisitos en su README.

## Actualizar

```bash
git -C ~/turtle-skills pull
```

Los enlaces apuntan al repositorio, así que no hace falta reinstalar. Una skill nueva sí hay que enlazarla.

## Estructura

```text
turtle-skills/
└── skills/
    └── NOMBRE/
        ├── SKILL.md      Instrucciones que lee el agente
        ├── README.md     Descripción para personas
        └── …             Guías, plantillas, ejemplos y scripts propios de la skill
```
