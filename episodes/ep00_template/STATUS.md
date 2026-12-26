# Estado — `ep00_template`

- **Última actualización:** 2026-12-26
- **Estado general:** `template`

## Escenas

### Aprobadas (`approved`)
- (ninguna)

### En revisión (`in-review`)
- (ninguna)

### En progreso (`in-progress`)
- (ninguna)

### Pendientes (`pending`)
- `Demo16x9` (`episodes/ep00_template/scenes/demo_16x9.py`) — pendiente de ejecutar primer render de prueba en WSL2.

## Bloqueos / Preguntas abiertas
- Ninguno.

## Próximo paso exacto
Ejecutar `export UV_PROJECT_ENVIRONMENT=.venv-wsl` y `uv sync` en WSL2, y luego correr `./scripts/render.sh episodes/ep00_template/scenes/demo_16x9.py Demo16x9` para validar LaTeX, `CMU Serif`, `CMU Typewriter Text` y la paleta 3Blue1Brown.
