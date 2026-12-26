# Regla: Convenciones de Código en Manim

## Compatibilidad de API

- Usa **Manim Community Edition** moderno (`manim>=0.18`, compatible con `0.19+` / `0.22+`).
- **Prohibido usar APIs obsoletas:** `ShowCreation`, `TextMobject`, `TexMobject`, `GraphScene`, `CONFIG = {...}`.
- Para bloques de código usa `create_code_window()` de `core/helpers.py`, que detecta automáticamente la API de `Code` instalada en Manim.

## Estructura de cada archivo de escena

1. **Bootstrap de `sys.path`** al inicio de cada archivo de escena para poder importar `core` sin importar desde qué carpeta se invoque Manim:
   ```python
   import sys
   from pathlib import Path

   REPO_ROOT = Path(__file__).resolve().parents[3]
   if str(REPO_ROOT) not in sys.path:
       sys.path.insert(0, str(REPO_ROOT))
   ```
2. Importar colores, tipografía, márgenes y tiempos desde `core.constants`.
3. Importar helpers (`make_text`, `make_math`, `create_code_window`, `make_panel`, etc.) desde `core.helpers`.
4. Si un elemento visual (grafo, árbol, matriz, arreglo, celda de memoria, autómata, etc.) es útil para más de una escena o episodio, **extráelo a `core/components/`**.
5. Usa `Scene` para escenas estáticas o `MovingCameraScene` cuando haya zoom/paneo narrativo.
6. Nombra las clases en `PascalCase` descriptivo y regístralas en `episodes/<ep>/storyboard.md`.

## Renderizado y archivos

- Finales de línea: `*.py` y `*.sh` siempre en `LF`; `*.ps1` siempre en `CRLF`.
- Nunca escribas salidas de video dentro de `episodes/`; todo render va a `output/preview/` o `output/production/` mediante `scripts/render.sh` o `scripts/render.ps1`.
- Verifica siempre primero con preview rápido antes de lanzar un render `--production`.
