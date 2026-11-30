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

### Con tu agente

Copiar este texto en el agente y cambiar la última línea por las skills que se quieran.

```text
Instala skills del repositorio https://github.com/MoonTurtlee/turtle-skills en este agente:
1. Clona el repositorio en ~/turtle-skills, o actualízalo con git pull si ya existe.
2. Enlaza cada skill pedida en tu carpeta de skills con ln -sfn: ~/.claude/skills en Claude Code, ~/.agents/skills en Codex y ~/.gemini/config/skills en Antigravity.
3. Lee el README de cada skill y revisa sus requisitos. Pregúntame antes de instalar algo que necesite sudo.
4. Comprueba que cada skill aparezca entre tus skills disponibles.
Skills que quiero: todas
```

### A mano

Clonar el repositorio.

```bash
git clone https://github.com/MoonTurtlee/turtle-skills.git ~/turtle-skills
```

Enlazar todas las skills en la carpeta del agente.

**Claude Code**

```bash
mkdir -p ~/.claude/skills && ln -sfn ~/turtle-skills/skills/* ~/.claude/skills/
```

**Codex**

```bash
mkdir -p ~/.agents/skills && ln -sfn ~/turtle-skills/skills/* ~/.agents/skills/
```

**Antigravity**

```bash
mkdir -p ~/.gemini/config/skills && ln -sfn ~/turtle-skills/skills/* ~/.gemini/config/skills/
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
