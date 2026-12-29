# Guía de Estilo Visual — Computassic-Videos (16:9)

Identidad visual para videos largos de YouTube inspirada en **3Blue1Brown**, diseñada para priorizar la intuición matemática y algorítmica con amplia flexibilidad artística.

## 1. Lienzo y formato

| Parámetro | Valor |
| --- | --- |
| Relación de aspecto | `16:9` |
| Resolución producción | `1920 × 1080` (`60 fps`) |
| Resolución preview medio | `1280 × 720` (`30 fps`) |
| Resolución preview rápido | `854 × 480` (`15 fps`) |
| Coordenadas Manim | `frame_width = 14.222`, `frame_height = 8.0` |
| Márgenes seguros | `x ∈ [-6.4, 6.4]`, `y ∈ [-3.4, 3.4]` |
| Fondo | `#000000` (negro puro) |

## 2. Tipografía

| Uso | Fuente / Herramienta | Constante |
| --- | --- | --- |
| Texto narrativo, títulos y etiquetas | `CMU Serif` (`Text` vía `make_text`) | `MAIN_FONT` |
| Código fuente, pseudocódigo, memoria | `CMU Typewriter Text` (`Text` / `Code`) | `CODE_FONT` |
| Ecuaciones, símbolos y notación formal | LaTeX / Computer Modern (`MathTex` / `Tex`) | `use_latex=True` |

> En Linux/WSL2 las fuentes provienen del paquete `fonts-cmu`.

## 3. Paleta base (3Blue1Brown / Manim)

| Rol semántico | Nombre Manim | Hex | Constante en `core/constants.py` |
| --- | --- | --- | --- |
| Fondo | `BLACK` | `#000000` | `BG_COLOR` |
| Texto principal | `WHITE` | `#FFFFFF` | `TEXT_PRIMARY` |
| Texto secundario / atenuado | `GREY_B` | `#BBBBBB` | `TEXT_MUTED` |
| Fondo de código / tarjetas | — | `#1C1C1C` | `CODE_BG_COLOR` |
| Bordes / guías sutiles | `GREY_D` | `#444444` | `BORDER_COLOR` |
| Protagonista / concepto principal | `BLUE_C` | `#58C4DD` | `BLUE_PRIMARY` |
| Variables / soporte geométrico | `TEAL_C` | `#5CD0B3` | `TEAL_SUPPORT` |
| Resultado correcto / confirmación | `GREEN_C` | `#83C167` | `GREEN_OK` |
| Énfasis cálido / segundo concepto | `GOLD_C` | `#F0AC5F` | `GOLD_ACCENT` |
| Destacado puntual / `Indicate` | `YELLOW_C` | `#FFFF00` | `YELLOW_FOCUS` |
| Error / contraejemplo / restricción | `RED_C` | `#FC6255` | `RED_ALERT` |
| Tercer concepto / abstracción | `PURPLE_C` | `#9A72AC` | `PURPLE_ABSTRACT` |

### Variaciones y extensiones

Se pueden usar las escalas `_A`–`_E` de Manim (`BLUE_A`..`BLUE_E`, `TEAL_A`..`TEAL_E`, etc.) cuando una escena tenga múltiples capas, ejes o niveles de profundidad. Si un episodio necesita colores adicionales (por ejemplo, para mapas de calor o visualizaciones espectrales), documéntalos en esta tabla o en `docs/DECISIONS.md`.

## 4. Ritmo y movimiento

- **Entrada de títulos y ecuaciones:** `Write` / `FadeIn` con `run_time` entre `0.8s` y `1.4s`.
- **Transformaciones matemáticas:** prioriza `TransformMatchingTex` o `ReplacementTransform` para conservar continuidad visual entre pasos.
- **Énfasis:** `Indicate`, `Circumscribe` o cambio temporal de color hacia `YELLOW_FOCUS`.
- **Pausas (`wait`):** deja respirar la idea después de cada transformación clave (`0.8s–2.0s` según complejidad).
- **Cámara dinámica:** en `MovingCameraScene`, haz paneos/zooms suaves (`self.camera.frame.animate...`) con `run_time >= 1.2s`.

## 5. Tema opcional: Plano de arquitectura (*Blueprint*)

Para portadas de sección o escenas con estética de plano técnico, reutiliza `core/components/blueprint.py` (`setup_blueprint_scene(self)`):

| Parámetro | Valor |
| --- | --- |
| Fondo degradado radial | `#0A6CF5` (centro) → `#023EC8` (bordes) |
| Marco exterior (margen 5% YouTube) | `12.80 × 7.20` (`1728 × 972 px`; `96 px` L/R, `54 px` T/B), `#6BD4FF`, `stroke_width = 4.0`, `opacity = 0.95` |
| Cuadrícula mayor (`16 × 9`) | Celdas de `0.80` (`108 × 108 px`), `#8BE0FF`, `stroke_width = 1.6`, `opacity = 0.48` |
| Cuadrícula menor (`4 × 4` por cuadro mayor) | Celdas de `0.20` (`27 × 27 px`, píxeles enteros sin *aliasing*), `#8BE0FF`, `stroke_width = 0.65`, `opacity = 0.22` |
| Texto recomendado | `TEXT_PRIMARY` (`#FFFFFF`) en Computer Modern (`use_latex=True`) o `CMU Serif` |
