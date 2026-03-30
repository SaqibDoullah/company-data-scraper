from __future__ import annotations
import csv, json
from pathlib import Path

from config import OUTPUT_DIR, CSV_NAME, JSON_NAME

def normalize(value: str) -> str:
    return " ".join(value.split()).strip()

def validate(record, required):
    for field in required:
        if field not in record or record[field] is None:
            return False
        if isinstance(record[field], str) and not record[field].strip():
            return False
    return True

def dedupe(records, keys):
    seen, out = set(), []
    for r in records:
        sig = tuple(r.get(k) for k in keys)
        if sig in seen:
            continue
        seen.add(sig)
        out.append(r)
    return out

def export_csv(records):
    outdir = Path(OUTPUT_DIR); outdir.mkdir(exist_ok=True)
    path = outdir / CSV_NAME
    if not records:
        path.write_text("", encoding="utf-8"); return path
    with path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(records[0].keys()))
        writer.writeheader(); writer.writerows(records)
    return path

def export_json(records):
    outdir = Path(OUTPUT_DIR); outdir.mkdir(exist_ok=True)
    path = outdir / JSON_NAME
    path.write_text(json.dumps(records, indent=2), encoding="utf-8")
    return path
