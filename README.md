# Computassic-Videos

Repositorio independiente para la producción de **videos largos de YouTube (16:9)** de divulgación profunda en **ciencias de la computación y matemáticas**, animados con **Manim Community Edition** y gestionados con **`uv`**.

> Este proyecto es completamente independiente de `Computassic-Shorts` (enfocado en Shorts verticales 9:16).

## Estructura del repositorio

```text
Computassic-Videos/
├── AGENTS.md                  # Reglas principales portables para asistentes IA
├── .agents/
│   ├── rules/                 # Reglas modulares (estilo visual y convenciones Manim)
│   └── skills/                # Flujos reutilizables (new-episode, build-scene, update-status)
├── docs/
│   ├── STYLE_GUIDE.md         # Identidad visual 16:9 inspirada en 3Blue1Brown
│   ├── DECISIONS.md           # Registro de decisiones técnicas y artísticas
│   └── EPISODES_INDEX.md      # Índice y estado global de episodios
├── core/
│   ├── constants.py           # Lienzo 16:9, paleta 3b1b, tipografía, tiempos
│   ├── helpers.py             # Helpers para Text, MathTex, Code, cámara y layout
│   └── components/            # Componentes reutilizables (grafos, árboles, matrices...)
├── episodes/
│   └── ep00_template/         # Plantilla base para duplicar en cada episodio nuevo
├── scripts/
│   ├── render.sh              # Script de render para Linux / WSL2 / Docker (LF)
│   └── render.ps1             # Script de render para Windows PowerShell (CRLF)
├── manim.cfg                  # Configuración base 16:9 (1920x1080, 60 fps, #000000)
├── pyproject.toml             # Python >=3.10,<3.15 y manim>=0.18
├── .gitattributes             # Normalización LF/CRLF
├── .gitignore                 # Exclusión de entornos y archivos locales
├── LICENSE                    # PolyForm Noncommercial License 1.0.0 (código)
└── LICENSE-CONTENT            # CC BY-NC-ND 4.0 (libretos, docs, assets y videos)
```

## Requisitos e instalación

El proyecto requiere Python `>=3.10,<3.15` (se evita Python 3.15 en Windows porque `pyglm` aún no publica *wheels* `cp315`).

### Opción recomendada: WSL2 (Ubuntu) / Linux

En equipos Windows con **Smart App Control** activo (`os error 4551`), el entorno principal de renderizado es **WSL2 (Ubuntu)** con:

- `ffmpeg`
- `pdflatex` y `dvisvgm` (LaTeX para `MathTex`)
- `fonts-cmu` (fuentes `CMU Serif` y `CMU Typewriter Text`)
- `uv` (`~/.local/bin/uv`) y Python 3.13

Sincronización inicial (usando `.venv-wsl` para no mezclar entornos con Windows):

```bash
cd /mnt/c/Users/Joel/Documents/Proyectos+/Computassic-Videos
export UV_PROJECT_ENVIRONMENT=.venv-wsl
uv sync
```

### Windows (sin Smart App Control)

```powershell
uv sync
```

## Uso: renderizado

### Linux / WSL2

```bash
export UV_PROJECT_ENVIRONMENT=.venv-wsl

# Preview rápido (480p / 15 fps) -> output/preview/<Clase>.mp4
./scripts/render.sh episodes/ep00_template/scenes/demo_16x9.py Demo16x9

# Preview medio (720p / 30 fps)
./scripts/render.sh episodes/ep00_template/scenes/demo_16x9.py Demo16x9 --medium

# Producción (1080p / 60 fps) -> output/production/<Clase>.mp4
./scripts/render.sh episodes/ep00_template/scenes/demo_16x9.py Demo16x9 --production
```

### Windows PowerShell

```powershell
# Preview rápido (480p / 15 fps) -> output/preview/<Clase>.mp4
.\scripts\render.ps1 -SceneFile episodes/ep00_template/scenes/demo_16x9.py -SceneName Demo16x9

# Producción (1080p / 60 fps) -> output/production/<Clase>.mp4
.\scripts\render.ps1 -SceneFile episodes/ep00_template/scenes/demo_16x9.py -SceneName Demo16x9 -Production
```

Los archivos intermedios y caché de Manim se guardan en `output/_manim/` (ignorado por Git).

## Flujo de trabajo con asistente IA

Toda la memoria del proyecto vive en Markdown plano dentro del repositorio (`AGENTS.md`, `docs/`, `episodes/<ep>/`), sin depender del historial de chat:

1. Al iniciar sesión: leer `AGENTS.md`, `docs/DECISIONS.md`, `docs/EPISODES_INDEX.md` y el `STATUS.md` del episodio activo.
2. El autor escribe el libreto en `episodes/<ep>/brief.md`.
3. El asistente construye `storyboard.md`, componentes en `core/components/` y escenas en `episodes/<ep>/scenes/`.
4. Al cerrar sesión: actualizar `STATUS.md`, `DECISIONS.md` (si aplica) y `EPISODES_INDEX.md`.

## Licencias

- **Código fuente** (`core/`, `scripts/`, `episodes/*/scenes/`): [PolyForm Noncommercial License 1.0.0](LICENSE) — uso educativo/no comercial permitido; uso comercial reservado exclusivamente al autor.
- **Contenido creativo** (`brief.md`, `docs/`, `assets/`, videos): [CC BY-NC-ND 4.0](LICENSE-CONTENT) — atribución, no comercial, sin obras derivadas.
