---
name: update-status
description: Actualiza la memoria viva del repositorio (STATUS.md, DECISIONS.md y EPISODES_INDEX.md) al cerrar una sesión.
---

# Flujo: Actualizar estado al cierre de sesión

## Pasos

1. Actualiza `episodes/<ep_activo>/STATUS.md`:
   - Fecha de última actualización.
   - Escenas aprobadas (`approved`), en revisión (`in-review`), en progreso (`in-progress`) y pendientes (`pending`).
   - Bloqueos o dudas abiertas para el autor.
   - **Próximo paso exacto** (una acción concreta y verificable).
2. Si durante la sesión se tomó una decisión técnica o artística nueva (nuevo color, componente base, cambio de render, convención de cámara, etc.), agrégala a `docs/DECISIONS.md` con fecha, contexto y decisión breve.
3. Si cambió el estado global de algún episodio (p. ej. de `drafting-brief` a `in-production` o `completed`), actualiza `docs/EPISODES_INDEX.md`.
4. Resume brevemente al usuario qué cambió y cuál es el próximo paso exacto.
