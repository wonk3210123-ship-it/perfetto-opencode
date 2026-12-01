#!/usr/bin/env python3
"""Instalador ligero de la skill oficial de Perfetto para OpenCode.

Descarga SOLO la carpeta de la skill (no todo el repo de Perfetto) desde la
rama `ai-agents` de google/perfetto y la deja en el directorio global de
skills de OpenCode: ~/.config/opencode/skills/perfetto

Uso:
    python install.py                # instala en ~/.config/opencode/skills
    python install.py --target RUTA  # instala en otra carpeta
    python install.py --ref main     # usa otra rama/ref

La skill incluye bin/trace_processor, un wrapper que descarga el binario
nativo en el primer uso (~16 MB, cacheado en ~/.local/share/perfetto).
"""

import argparse
import json
import os
import shutil
import sys
import urllib.request

REPO = "google/perfetto"
DEFAULT_REF = "ai-agents"
SKILL = "perfetto"


def fetch(url: str) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": "perfetto-opencode-installer"})
    with urllib.request.urlopen(req) as resp:
        return resp.read()


def install(ref: str, target_root: str) -> str:
    base = f"https://raw.githubusercontent.com/{REPO}/{ref}/plugins/perfetto/skills"
    skills_dir = os.path.join(target_root, "skills")
    skill_dir = os.path.join(skills_dir, SKILL)
    bin_dir = os.path.join(target_root, "bin")

    print(f"Leyendo catálogo: {base}/index.json")
    index = json.loads(fetch(f"{base}/index.json").decode("utf-8"))
    entry = next((e for e in index.get("skills", []) if e.get("name") == SKILL), None)
    if not entry:
        raise SystemExit(f"error: el catálogo no contiene la skill '{SKILL}'")

    files = entry["files"]
    print(f"Descargando {len(files)} archivos de la skill '{SKILL}'...")
    for rel in files:
        url = f"{base}/{SKILL}/{rel}"
        dest = os.path.join(skill_dir, rel.replace("/", os.sep))
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        with open(dest, "wb") as fh:
            fh.write(fetch(url))
        print(f"  ok  {rel}")

    # Copia de conveniencia del wrapper en <target>/bin (para el PATH).
    os.makedirs(bin_dir, exist_ok=True)
    src_wrapper = os.path.join(skill_dir, "bin", "trace_processor")
    dst_wrapper = os.path.join(bin_dir, "trace_processor")
    shutil.copyfile(src_wrapper, dst_wrapper)

    # index.json: OpenCode descubre carpetas locales igual, pero lo mantenemos
    # por compatibilidad con el instalador oficial.
    idx_path = os.path.join(skills_dir, "index.json")
    entries = []
    if os.path.isfile(idx_path):
        try:
            with open(idx_path, encoding="utf-8") as fh:
                entries = list(json.load(fh).get("skills", []))
        except (OSError, ValueError):
            entries = []
    entries = [e for e in entries if e.get("name") != SKILL]
    entries.append({"name": SKILL, "files": sorted(files)})
    entries.sort(key=lambda e: e.get("name", ""))
    with open(idx_path, "w", encoding="utf-8") as fh:
        json.dump({"skills": entries}, fh, indent=2)
        fh.write("\n")

    print()
    print(f"Instalado en: {skill_dir}")
    print(f"Wrapper:      {dst_wrapper}")
    print()
    print("Para usarlo ahora mismo (descarga el binario nativo la 1a vez):")
    print(f'  python "{dst_wrapper}" --version')
    return skill_dir


def main() -> int:
    default_target = os.path.join(os.path.expanduser("~"), ".config", "opencode")
    ap = argparse.ArgumentParser(description="Instala la skill de Perfetto en OpenCode.")
    ap.add_argument("--target", default=default_target, help="Carpeta de OpenCode (default: ~/.config/opencode)")
    ap.add_argument("--ref", default=DEFAULT_REF, help="Rama/ref de google/perfetto (default: ai-agents)")
    args = ap.parse_args()
    install(args.ref, os.path.abspath(os.path.expanduser(args.target)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
