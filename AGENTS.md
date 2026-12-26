# AGENTS.md — Computassic-Videos

Repositorio independiente para producir **videos largos de YouTube (16:9)** de divulgación profunda en **ciencias de la computación y matemáticas** usando **Manim Community Edition** y **`uv`**.

> Este archivo es el punto de entrada estándar y portable para cualquier asistente de IA (Antigravity u otras plataformas). Toda la memoria del proyecto vive en Markdown plano dentro del repositorio.

## 1. División de roles

- **Autor (Joel):** narrativa, investigación conceptual, guiones/libretos (`episodes/<ep>/brief.md`), validación pedagógica y aprobación final de cada escena.
- **Asistente (IA):** exclusivamente animaciones en Manim, componentes visuales reutilizables en `core/components/`, renderizado, mantenimiento técnico del repo y actualización de la memoria viva en Markdown.

## 2. Protocolo obligatorio de sesión

### Al iniciar una sesión
1. Lee `AGENTS.md` (este archivo).
2. Lee `docs/DECISIONS.md` para no repetir debates técnicos ni artísticos.
3. Lee `docs/EPISODES_INDEX.md` para identificar el episodio activo.
4. Lee `episodes/<ep_activo>/STATUS.md` y, si vas a editar una escena, `brief.md` y `storyboard.md` de ese episodio.

### Al cerrar una sesión
1. Actualiza `episodes/<ep_activo>/STATUS.md` (escenas aprobadas, en progreso, pendientes y **próximo paso exacto**).
2. Si se tomó una decisión técnica o artística nueva, regístrala en `docs/DECISIONS.md` con fecha y motivo breve.
3. Si cambió el estado global del episodio, actualiza `docs/EPISODES_INDEX.md`.

## 3. Reglas modulares y flujos

- **Reglas (`rules`):**
  - `.agents/rules/visual-style.md` — Identidad visual 16:9 inspirada en 3Blue1Brown, tipografía y paleta.
  - `.agents/rules/manim-conventions.md` — Convenciones de código Manim, API moderna, cámara y renderizado.
- **Flujos reutilizables (`skills`):**
  - `.agents/skills/new-episode/SKILL.md` — Crear un nuevo episodio a partir de `episodes/ep00_template/`.
  - `.agents/skills/build-scene/SKILL.md` — Construir, revisar y renderizar una escena desde `brief.md` y `storyboard.md`.
  - `.agents/skills/update-status/SKILL.md` — Cerrar sesión actualizando `STATUS.md`, `DECISIONS.md` y `EPISODES_INDEX.md`.

## 4. Entorno y renderizado

- **Lienzo:** 16:9 (`1920x1080`, `60 fps`, `frame_width=14.222`, `frame_height=8.0`, fondo `#000000`).
- **Python:** `requires-python = ">=3.10,<3.15"` (no usar 3.15 en Windows por falta de wheels de `pyglm`).
- **Entorno principal:** WSL2 (Ubuntu) con `ffmpeg`, `pdflatex`, `dvisvgm`, `fonts-cmu` y `uv` (por Smart App Control en Windows).
- **Aislamiento de venv en WSL2 sobre carpeta Windows:** usar `export UV_PROJECT_ENVIRONMENT=.venv-wsl` antes de `uv sync` / `uv run`.
- **Scripts de render:**
  - Linux / WSL2 / Docker: `scripts/render.sh` (siempre `LF`).
  - Windows PowerShell: `scripts/render.ps1` (siempre `CRLF`).
- **No versionar entornos ni configuraciones locales:** `.venv`, `.venv-wsl`, `.python-version`, `uv.toml`, `output/`, `media/`, `manim.local.cfg`, etc. están en `.gitignore`.

## 5. Independencia y licencias

- Este repositorio es **totalmente independiente** de `Computassic-Shorts` (no modificar ni referenciar código de ese repo).
- **Código** (`core/`, `scripts/`, `episodes/*/scenes/`): `PolyForm Noncommercial License 1.0.0` (ver `LICENSE`).
- **Contenido creativo** (`brief.md`, `docs/`, `assets/`, videos renderizados): `CC BY-NC-ND 4.0` (ver `LICENSE-CONTENT`).
