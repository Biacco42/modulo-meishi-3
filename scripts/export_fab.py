#!/usr/bin/env python3
"""Export the Gerber and drill files for ordering the bare PCB from Elecrow.

Usage: python3 scripts/export_fab.py [--project DIR] [--out DIR] [--zip-name NAME]

Defaults: the KiCad project in modulo-meishi-3/, output to fab/modulo-meishi-3-gerber.zip.
Runs DRC first (with the project's exclusions) and stops without exporting if it
reports an error, an unconnected item or a difference from the schematic.
Warnings are listed but do not stop the export.

Gerbers: RS-274X, mm, Protel extensions, no X2 attributes, silkscreen clipped by
the solder mask openings. Drill: Excellon, mm, separate PTH and NPTH files.
Set KICAD_CLI if kicad-cli is not on PATH or in the default macOS location.
"""

import argparse
import json
import os
import shutil
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NAME = "modulo-meishi-3"
LAYERS = "F.Cu,B.Cu,F.Mask,B.Mask,F.SilkS,B.SilkS,Edge.Cuts"  # all THT, hand soldered: no paste


def find_kicad_cli():
    for cand in (os.environ.get("KICAD_CLI"), shutil.which("kicad-cli"),
                 "/Applications/KiCad/KiCad.app/Contents/MacOS/kicad-cli"):
        if cand and Path(cand).exists():
            return cand
    sys.exit("kicad-cli not found; set KICAD_CLI")


def kicad(cli, *args):
    r = subprocess.run([cli, *args], capture_output=True, text=True)
    if r.returncode:
        err = "\n".join(l for l in (r.stderr + r.stdout).splitlines() if not l.startswith("Fontconfig"))
        sys.exit(f"kicad-cli {args[0]} {args[1]} failed:\n{err}")


def run_drc(cli, pcb):
    with tempfile.TemporaryDirectory() as tmp:
        report = Path(tmp) / "drc.json"
        kicad(cli, "pcb", "drc", "--format", "json", "--severity-all", "--schematic-parity",
              "-o", str(report), str(pcb))
        data = json.loads(report.read_text())
    items = [(kind, v) for kind in ("violations", "unconnected_items", "schematic_parity")
             for v in data.get(kind, []) if not v.get("excluded")]
    blocking = [(k, v) for k, v in items if k != "violations" or v.get("severity") == "error"]
    for kind, v in items:
        print(f"DRC {kind} {v.get('severity')}: {v.get('description')}")
    print(f"DRC: {len(blocking)} blocking, {len(items) - len(blocking)} warnings")
    return not blocking


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--project", type=Path, default=ROOT / NAME, help="KiCad project folder")
    ap.add_argument("--out", type=Path, default=ROOT / "fab", help="output folder")
    ap.add_argument("--zip-name", default=f"{NAME}-gerber.zip")
    args = ap.parse_args()

    cli = find_kicad_cli()
    pcb = args.project.resolve() / f"{NAME}.kicad_pcb"
    if not pcb.exists():
        sys.exit(f"{pcb} not found")
    if not run_drc(cli, pcb):
        sys.exit("DRC failed: nothing exported")

    with tempfile.TemporaryDirectory() as tmp:
        out = Path(tmp)
        kicad(cli, "pcb", "export", "gerbers", "--layers", LAYERS, "--subtract-soldermask",
              "--no-x2", "--use-drill-file-origin", "--check-zones", "-o", f"{out}/", str(pcb))
        for job in out.glob("*.gbrjob"):
            job.unlink()
        kicad(cli, "pcb", "export", "drill", "--format", "excellon", "--excellon-units", "mm",
              "--excellon-zeros-format", "decimal", "--excellon-oval-format", "route",
              "--excellon-separate-th", "--drill-origin", "plot", "-o", f"{out}/", str(pcb))
        files = sorted(out.iterdir())
        args.out.mkdir(parents=True, exist_ok=True)
        dest = args.out / args.zip_name
        with zipfile.ZipFile(dest, "w", zipfile.ZIP_DEFLATED) as z:
            for f in files:
                z.write(f, f.name)

    print(f"wrote {dest}")
    for f in files:
        print(f"  {f.name}")


if __name__ == "__main__":
    main()
