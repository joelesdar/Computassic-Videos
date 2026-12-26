---
name: new-episode
description: Duplica episodes/ep00_template/ para iniciar un nuevo episodio 16:9 y lo registra en docs/EPISODES_INDEX.md.
---

# Flujo: Crear un nuevo episodio

## Pasos

1. Confirma con el usuario el identificador (`epXX_slug_corto`) y el título provisional del episodio.
2. Verifica en `docs/EPISODES_INDEX.md` que el ID no exista.
3. Duplica `episodes/ep00_template/` a `episodes/epXX_slug_corto/`.
4. Actualiza en el nuevo episodio:
   - `brief.md`: título, ID y fecha.
   - `storyboard.md`: título e ID.
   - `STATUS.md`: estado inicial (`drafting-brief`), escena demo eliminada o marcada como referencia, y próximo paso exacto ("El autor completa `brief.md`").
5. Registra el nuevo episodio en `docs/EPISODES_INDEX.md` y márcalo como episodio activo si corresponde.
6. No crees escenas todavía hasta que el autor complete o confirme el `brief.md`.
