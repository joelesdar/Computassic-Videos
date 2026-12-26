---
name: build-scene
description: Diseña, implementa y renderiza en preview una escena de Manim a partir de brief.md y storyboard.md.
---

# Flujo: Construir y renderizar una escena

## Prerrequisitos

1. Haber leído `AGENTS.md`, `docs/DECISIONS.md`, `episodes/<ep>/STATUS.md`, `brief.md` y `storyboard.md`.
2. Tener clara la sección exacta del libreto y el objetivo visual de la escena.

## Pasos

1. Define la ubicación (`episodes/<ep>/scenes/<nombre>.py`) y la clase (`PascalCase`) y regístrala en `storyboard.md`.
2. Identifica si algún elemento merece convertirse en componente reutilizable en `core/components/` (grafos, árboles, matrices, memoria, etc.).
3. Implementa la escena respetando `.agents/rules/manim-conventions.md` y `.agents/rules/visual-style.md`:
   - Incluye el bootstrap de `sys.path`.
   - Usa `core.constants` y `core.helpers`.
   - Incluye pausas (`wait`) y transiciones limpias.
4. Renderiza un preview rápido en WSL2 (o Linux):
   ```bash
   export UV_PROJECT_ENVIRONMENT=.venv-wsl
   ./scripts/render.sh episodes/<ep>/scenes/<nombre>.py <Clase>
   ```
5. Si el render falla, corrige el error y vuelve a probar antes de reportar.
6. Actualiza `episodes/<ep>/STATUS.md` con el estado `in-review` (o `in-progress`) y el próximo paso exacto.
7. Solo renderiza con `--production` cuando el autor apruebe la escena.
