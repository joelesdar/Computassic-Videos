# Registro de Decisiones (DECISIONS.md)

Registro breve y cronológico de decisiones técnicas y artísticas para evitar repetir debates. Agregar nuevas entradas al final.

| Fecha | Área | Decisión | Motivo |
| --- | --- | --- | --- |
| 2026-12-26 | Arquitectura | Repositorio independiente de `Computassic-Shorts` | Videos largos 16:9 requieren mayor libertad artística, cámara dinámica y componentes reutilizables propios. |
| 2026-12-26 | Memoria | Toda la memoria vive en Markdown plano (`AGENTS.md`, `docs/`, `episodes/<ep>/`) | Evitar pérdida de contexto local en Antigravity y facilitar portabilidad futura a otra plataforma. |
| 2026-12-26 | Entorno | Render principal en WSL2 (Ubuntu) usando `export UV_PROJECT_ENVIRONMENT=.venv-wsl` | Windows tiene Smart App Control (`os error 4551`) bloqueando `.venv\Scripts\python.exe` y `.pyd` sin firma. |
| 2026-12-26 | Python | `requires-python = ">=3.10,<3.15"` en `pyproject.toml` | `pyglm==2.8.3` aún no tiene *wheels* `cp315` en Windows; Python 3.13/3.14 instala binarios precompilados sin C++ Build Tools. |
| 2026-12-26 | Lienzo | `16:9`, `1920x1080`, `60 fps`, `frame_width=14.222`, `frame_height=8.0`, fondo `#000000` | Estándar de YouTube horizontal con estética inspirada en 3Blue1Brown. |
| 2026-12-26 | Tipografía | `CMU Serif` (texto), `CMU Typewriter Text` (código), LaTeX / Computer Modern (`MathTex`) | Coherencia visual académica estilo 3b1b y soporte nativo en `fonts-cmu` (WSL2). |
| 2026-12-26 | Licencias | Código bajo `PolyForm Noncommercial 1.0.0`; contenido bajo `CC BY-NC-ND 4.0` | Permitir uso educativo/no comercial reservando al autor todos los derechos comerciales. |
| 2026-12-26 | Line endings | `.gitattributes` fuerza `LF` en `*.sh` y `*.py`, y `CRLF` en `*.ps1` | Evitar fallos al ejecutar `scripts/render.sh` en WSL2/Linux tras editar desde Windows. |
| 2026-12-28 | Tema Blueprint | Preset reutilizable en `core/components/blueprint.py` con margen 5% (`16×9` mayor, `4×4` menor) | Alinear la malla exactamente a píxeles enteros en `1920×1080` (`108×108 px` y `27×27 px`) sin *moiré* y reutilizarlo entre episodios. |
