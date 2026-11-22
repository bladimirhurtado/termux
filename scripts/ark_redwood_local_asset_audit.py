#!/usr/bin/env python3
"""Audita assets Redwood ya extraídos; solo lectura, sin tocar PAK ni originales."""
from __future__ import annotations
import hashlib, json, os, re
from pathlib import Path

ARK = Path(os.environ.get("ARK_ROOT", Path.home() / "ark")).expanduser()
LAB = ARK / "ARK_MAP_LAB"
INVENTORY = ARK / "01_INVENTARIO/original/pakchunk1-Android_lista.txt"
PATTERNS = {
    "foliage": re.compile(r"foliage|instanced|hierarchicalinstanced|perinstance", re.I),
    "landscape": re.compile(r"landscape|terrain|heightmap", re.I),
    "vegetation": re.compile(r"redwood|redwoods|tree|forest|vegetation|fern|grass|bush|shrub", re.I),
    "level_or_map": re.compile(r"theisland|island.*(persistent|level)|persistentlevel|sublevel|\.umap$", re.I),
    "mesh": re.compile(r"staticmesh|static_mesh|\\bsm_", re.I),
}

def sha256(path):
    h=hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda:f.read(1024*1024), b""): h.update(block)
    return h.hexdigest()

def main():
    report={"tool":"ARK Redwood local asset audit","mode":"read_only","ark_root":str(ARK),
            "scan_root":str(LAB),"scan_root_exists":LAB.is_dir(),"inventory_exists":INVENTORY.is_file(),
            "extracted_assets":[],"inventory_candidates":[],"counts":{},"errors":[],
            "safety":["No se extrae del PAK.","No se escriben ni modifican assets originales.","El spawner de fauna no se interpreta como foliage."]}
    if not LAB.is_dir():
        report["errors"].append({"stage":"scan","error":"ARK_MAP_LAB_not_found"})
    else:
        for p in sorted(LAB.rglob("*")):
            if not p.is_file() or p.suffix.lower() not in {".uasset",".umap"}: continue
            rel=p.relative_to(LAB).as_posix()
            cats=[name for name,rx in PATTERNS.items() if rx.search(rel)]
            if not cats: continue
            # Spawner is retained as context but never treated as foliage.
            if "Spawners/" in rel or "/Spawners/" in rel:
                cats=[c for c in cats if c not in {"foliage","landscape"}]
            row={"path":str(p),"relative_path":rel,"bytes":p.stat().st_size,
                 "sha256":sha256(p),"categories":cats,
                 "uexp_exists":p.with_suffix(".uexp").is_file(),
                 "ubulk_exists":p.with_suffix(".ubulk").is_file()}
            report["extracted_assets"].append(row)
        report["counts"]["extracted_assets"]=len(report["extracted_assets"])
    if INVENTORY.is_file():
        for n,line in enumerate(INVENTORY.read_text(encoding="utf-8",errors="replace").splitlines(),1):
            if not line.strip().lower().endswith((".uasset",".umap")): continue
            cats=[name for name,rx in PATTERNS.items() if rx.search(line)]
            if cats: report["inventory_candidates"].append({"line":n,"pak_path":line.strip(),"categories":cats})
        report["counts"]["inventory_candidates"]=len(report["inventory_candidates"])
    print(json.dumps(report,ensure_ascii=False,indent=2))
    return 0 if report["scan_root_exists"] else 2

if __name__=="__main__": raise SystemExit(main())
