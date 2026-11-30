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

| Skill | Vista previa |
|:--|:-:|
| **[story-report](skills/story-report)**<br><br>Escribe un informe en PDF que se lee como un relato, con gráficos limpios y baja carga cognitiva. | <a href="skills/story-report"><img src="skills/story-report/assets/ejemplo/vista_previa.png" width="420" alt="Páginas de un informe hecho con story-report"></a> |

## Instalación

<details>
<summary><kbd> ✨ Prompt de instalación </kbd></summary>
<br>

Pegar en el agente. En `Skill:` va el nombre de la skill, o `todas`.

```text
Instala desde https://github.com/MoonTurtlee/turtle-skills la skill indicada,
siguiendo el README del repositorio y el de la skill.
Skill: todas
```

</details>

<details>
<summary><kbd> 🛠️ Instalación manual </kbd></summary>
<br>

**1.** Clonar el repositorio.

```bash
git clone https://github.com/MoonTurtlee/turtle-skills.git ~/turtle-skills
```

**2.** Enlazar las skills en la carpeta del agente.

<table>
<tr><td><b>Claude Code</b></td></tr>
<tr><td>

```bash
mkdir -p ~/.claude/skills && ln -sfn ~/turtle-skills/skills/* ~/.claude/skills/
```

</td></tr>
<tr><td><b>Codex</b></td></tr>
<tr><td>

```bash
mkdir -p ~/.agents/skills && ln -sfn ~/turtle-skills/skills/* ~/.agents/skills/
```

</td></tr>
<tr><td><b>Antigravity</b></td></tr>
<tr><td>

```bash
mkdir -p ~/.gemini/config/skills && ln -sfn ~/turtle-skills/skills/* ~/.gemini/config/skills/
```

</td></tr>
</table>

</details>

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
