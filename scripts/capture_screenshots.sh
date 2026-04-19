#!/bin/zsh
set -e

PROJECT_DIR="/Users/Greg/Library/CloudStorage/OneDrive-Personnel/_DEV TEST/Tests/Calculatrice"
PYTHON_BIN="$PROJECT_DIR/.venv/bin/python"
OUT_DIR="$PROJECT_DIR/docs/images"

mkdir -p "$OUT_DIR"

cleanup_pid() {
  local app_pid="$1"
  if [[ -n "$app_pid" ]] && kill -0 "$app_pid" >/dev/null 2>&1; then
    kill "$app_pid" >/dev/null 2>&1 || true
  fi
}

get_window_bounds() {
  local app_pid="$1"
  local bounds=""

  for _ in {1..40}; do
    bounds=$(osascript - "$app_pid" <<'APPLESCRIPT' 2>/dev/null || true
on run argv
  set targetPid to item 1 of argv
  tell application "System Events"
    set targetProcess to first process whose unix id is (targetPid as integer)
    tell targetProcess
      set frontmost to true
      if (count of windows) is 0 then
        return ""
      end if
      tell window 1
        set {xPos, yPos} to position
        set {wSize, hSize} to size
      end tell
    end tell
  end tell

  return (xPos as integer as text) & "," & (yPos as integer as text) & "," & (wSize as integer as text) & "," & (hSize as integer as text)
end run
APPLESCRIPT
)

    bounds="$(echo "$bounds" | tr -d '[:space:]')"
    if [[ "$bounds" =~ ^[0-9]+,[0-9]+,[0-9]+,[0-9]+$ ]]; then
      echo "$bounds"
      return 0
    fi
    sleep 0.2
  done

  return 1
}

capture_with_window_bounds() {
  local app_pid="$1"
  local output_file="$2"
  local label="$3"

  local bounds
  if bounds="$(get_window_bounds "$app_pid")"; then
    if screencapture -x -R"$bounds" "$output_file"; then
      return 0
    fi
  fi

  echo "INFO: capture fenetre indisponible pour $label, fallback plein ecran."
  screencapture -x "$output_file"
}

capture_main() {
  "$PYTHON_BIN" "$PROJECT_DIR/Calculatrice.py" >/tmp/calc_capture_main.log 2>&1 &
  local app_pid=$!
  sleep 1.0

  if ! capture_with_window_bounds "$app_pid" "$OUT_DIR/capture-calculatrice.png" "interface principale"; then
    cleanup_pid "$app_pid"
    echo "ECHEC: capture principale impossible."
    echo "Autorisez Accessibility + Screen Recording pour votre terminal/VS Code dans macOS Settings > Privacy & Security."
    exit 1
  fi

  cleanup_pid "$app_pid"
}

capture_about() {
  CALC_AUTO_ABOUT=1 "$PYTHON_BIN" "$PROJECT_DIR/Calculatrice.py" >/tmp/calc_capture_about.log 2>&1 &
  local app_pid=$!
  sleep 1.4

  if ! capture_with_window_bounds "$app_pid" "$OUT_DIR/capture-about.png" "fenetre About"; then
    cleanup_pid "$app_pid"
    echo "ECHEC: capture About impossible."
    echo "Autorisez Accessibility + Screen Recording pour votre terminal/VS Code dans macOS Settings > Privacy & Security."
    exit 1
  fi

  cleanup_pid "$app_pid"
}

capture_main
capture_about

echo "Captures mises a jour:"
echo "- $OUT_DIR/capture-calculatrice.png"
echo "- $OUT_DIR/capture-about.png"
