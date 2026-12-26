#!/usr/bin/env bash
set -euo pipefail

# Render helper for Linux / WSL2 / Docker (LF line endings required).
# Usage:
#   ./scripts/render.sh <scene_file.py> <SceneClass> [--medium | --production]

if [[ $# -lt 2 ]]; then
  echo "Usage: $0 <scene_file.py> <SceneClass> [--medium | --production]" >&2
  exit 1
fi

SCENE_FILE="$1"
SCENE_NAME="$2"
PROFILE="${3:-preview}"

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "${SCRIPT_DIR}/.." && pwd)"
cd "${REPO_ROOT}"

# Keep WSL2 virtual environment isolated when running on a Windows-mounted folder
if [[ -z "${UV_PROJECT_ENVIRONMENT:-}" ]]; then
  export UV_PROJECT_ENVIRONMENT=".venv-wsl"
fi

if [[ ! -f "${SCENE_FILE}" ]]; then
  echo "Error: scene file not found: ${SCENE_FILE}" >&2
  exit 1
fi

MODULE_NAME="$(basename "${SCENE_FILE}" .py)"

case "${PROFILE}" in
  --production|production)
    QUALITY_FLAGS=(-qh --fps 60 -r 1920,1080)
    QUALITY_DIR="1080p60"
    OUT_DIR="output/production"
    ;;
  --medium|medium)
    QUALITY_FLAGS=(-qm --fps 30 -r 1280,720)
    QUALITY_DIR="720p30"
    OUT_DIR="output/preview"
    ;;
  --preview|preview|"")
    QUALITY_FLAGS=(-ql --fps 15 -r 854,480)
    QUALITY_DIR="480p15"
    OUT_DIR="output/preview"
    ;;
  *)
    echo "Error: unknown profile '${PROFILE}'. Use --medium or --production." >&2
    exit 1
    ;;
esac

mkdir -p "${OUT_DIR}" "output/_manim"

echo "Rendering ${SCENE_NAME} from ${SCENE_FILE} (${PROFILE})..."
uv run manim render \
  --config_file "${REPO_ROOT}/manim.cfg" \
  --media_dir "${REPO_ROOT}/output/_manim" \
  "${QUALITY_FLAGS[@]}" \
  "${SCENE_FILE}" \
  "${SCENE_NAME}"

SRC_MP4="${REPO_ROOT}/output/_manim/videos/${MODULE_NAME}/${QUALITY_DIR}/${SCENE_NAME}.mp4"
DEST_MP4="${REPO_ROOT}/${OUT_DIR}/${SCENE_NAME}.mp4"

if [[ -f "${SRC_MP4}" ]]; then
  cp -f "${SRC_MP4}" "${DEST_MP4}"
  echo "Saved: ${DEST_MP4}"
else
  FOUND_MP4="$(find "${REPO_ROOT}/output/_manim/videos/${MODULE_NAME}" -name "${SCENE_NAME}.mp4" -type f -printf '%T@ %p\n' | sort -nr | head -n 1 | cut -d' ' -f2-)"
  if [[ -n "${FOUND_MP4}" && -f "${FOUND_MP4}" ]]; then
    cp -f "${FOUND_MP4}" "${DEST_MP4}"
    echo "Saved: ${DEST_MP4}"
  else
    echo "Warning: render finished, but could not locate ${SCENE_NAME}.mp4 inside output/_manim/" >&2
    exit 1
  fi
fi
