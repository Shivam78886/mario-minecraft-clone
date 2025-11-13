#!/usr/bin/env bash
# Run helper: activate venv if present and run main.py
if [ -f ".venv/bin/activate" ]; then
  # shellcheck disable=SC1091
  source .venv/bin/activate
fi

python main.py
