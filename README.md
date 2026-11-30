<div align="center">

# turtle-skills

*Skills propias para agentes de IA*

[![Claude Code](https://img.shields.io/badge/Claude_Code-compatible-d97757?style=flat-square)](https://claude.com/claude-code)
[![Codex](https://img.shields.io/badge/Codex-compatible-412991?style=flat-square)](https://openai.com/codex)
[![Antigravity](https://img.shields.io/badge/Antigravity-compatible-4285f4?style=flat-square)](https://antigravity.google)

[Skills](#skills) • [Instalación](#instalación) • [Actualizar](#actualizar) • [Estructura](#estructura)

</div>

Skills propias que utilizo en agentes de IA, como Claude Code, Codex y Antigravity. Una skill es una carpeta con instrucciones, plantillas y scripts que el agente lee cuando el pedido lo requiere, de modo que aprende a hacer una tarea completa con un resultado uniforme.

## Skills

| Skill | Qué hace |
|---|---|
| [`story-report`](skills/story-report) | Escribe un informe en PDF que se lee como un relato, con gráficos limpios y baja carga cognitiva |

## Instalación

| Agente | Carpeta de skills |
|---|---|
| Claude Code | `~/.claude/skills` |
| Codex y otros agentes compatibles | `~/.agents/skills` |
| Antigravity (`agy`) | `~/.gemini/config/skills` |

```bash
git clone https://github.com/MoonTurtlee/turtle-skills.git ~/turtle-skills

DESTINO=~/.claude/skills   # carpeta del agente, según la tabla
mkdir -p $DESTINO

# una skill
ln -s ~/turtle-skills/skills/NOMBRE $DESTINO/NOMBRE

# todas las skills
for skill in ~/turtle-skills/skills/*/; do ln -sfn "$skill" $DESTINO/; done
```

## Actualizar

```bash
git -C ~/turtle-skills pull
```

## Estructura

```text
turtle-skills/
└── skills/
    └── NOMBRE/
        ├── SKILL.md      Instrucciones que lee el agente
        ├── README.md     Descripción, requisitos y uso
        └── …             Guías, plantillas, ejemplos y scripts
```
