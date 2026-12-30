#!/usr/bin/env python3
"""Entrada do motor de coleta: doctor, setup ou run <script.py> [argumentos].

Reaproveita o ambiente da skill `seo` (claude-seo) quando ele serve; senão usa um próprio,
fora da pasta da skill.
"""
import hashlib
import json
import os
import subprocess
import sys
from pathlib import Path

MOTOR = Path(__file__).resolve().parent.parent / "motor"


def pasta_dados():
    exigido = hashlib.sha256((MOTOR / "requirements.txt").read_bytes()).hexdigest()
    instalada = Path.home() / ".claude" / "skills" / "seo"
    try:
        estado = json.loads((instalada / "runtime-state.json").read_text(encoding="utf-8"))
        if (estado.get("requirements_sha256") == exigido
                and estado.get("python") == f"{sys.version_info.major}.{sys.version_info.minor}"):
            return instalada
    except (OSError, ValueError):
        pass
    if sys.platform == "win32":
        base = Path(os.environ.get("LOCALAPPDATA", Path.home() / "AppData" / "Local"))
    else:
        base = Path(os.environ.get("XDG_DATA_HOME", Path.home() / ".local" / "share"))
    return base / "retailhub-seo"


def main():
    env = os.environ.copy()
    env.setdefault("CLAUDE_SEO_DATA_DIR", str(pasta_dados()))
    codigo = subprocess.run([sys.executable, str(MOTOR / "scripts" / "runtime.py"), *sys.argv[1:]],
                            env=env).returncode
    if codigo == 3 and sys.argv[1:2] == ["run"]:
        print(f'Motor não preparado. Com o sim do usuário: python "{Path(__file__).resolve()}" setup',
              file=sys.stderr)
    return codigo


if __name__ == "__main__":
    sys.exit(main())
