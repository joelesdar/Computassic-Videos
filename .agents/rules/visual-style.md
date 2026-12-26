# Regla: Estilo Visual 16:9 (Inspirado en 3Blue1Brown)

Consulta siempre `docs/STYLE_GUIDE.md` para la especificación completa.

## Principios

1. **Claridad conceptual sobre adorno:** cada elemento en pantalla debe ayudar a explicar una idea, una intuición o una demostración.
2. **Lienzo 16:9 amplio:** `1920x1080` (`frame_width = 14.222`, `frame_height = 8.0`, fondo `#000000`). Aprovecha el espacio horizontal para comparaciones lado a lado, código + visualización, o demostraciones progresivas.
3. **Flexibilidad artística:** a diferencia de los Shorts verticales, se permite movimiento de cámara (`MovingCameraScene`), múltiples escenas por episodio, composiciones más ricas y colores adicionales justificados (siempre documentándolos en `docs/STYLE_GUIDE.md`).

## Tipografía y paleta

- Texto narrativo / etiquetas (`use_latex=False`): `CMU Serif` (`MAIN_FONT`).
- Código / pseudocódigo / valores de memoria: `CMU Typewriter Text` (`CODE_FONT`).
- Matemáticas / símbolos formales: `MathTex` / `use_latex=True` (Computer Modern nativo).
- Usa siempre las constantes de `core/constants.py` (`BG_COLOR`, `TEXT_PRIMARY`, `TEXT_MUTED`, `BLUE_PRIMARY`, `TEAL_SUPPORT`, `GREEN_OK`, `GOLD_ACCENT`, `YELLOW_FOCUS`, `RED_ALERT`, `PURPLE_ABSTRACT`, `CODE_BG_COLOR`, `BORDER_COLOR`).

## Jerarquía y legibilidad

- Respeta márgenes de seguridad (`SAFE_MARGIN_X`, `SAFE_MARGIN_Y`) para evitar recortes.
- Atenúa elementos que ya no son el foco (`TEXT_MUTED` u opacidad `0.25–0.45`) antes de introducir un nuevo concepto.
- Mantén pausas (`wait`) coherentes con el ritmo de un video largo explicativo.
