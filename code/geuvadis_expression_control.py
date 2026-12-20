"""Expression gate and positive control for the GEUVADIS addendum.

Reads the SRL exon-2 read count (column exon2_reads) from two folders of count3.py results:
  receipts/netcup/res/       the question-lock cohort (muscle and heart RNA-seq, full depth)
  receipts/geuvadis/res/     the GEUVADIS addendum cohort (lymphoblastoid RNA-seq, full depth)

It prints, per cohort, how many runs carry any SRL exon-2 read, the median and total, and the
addendum's expression gate from the lock (amendment_1): the median across donors of exon-2 reads
must be at least 10. One run per GEUVADIS donor, so the median is over counted runs.

Run from the vault root:  python code/geuvadis_expression_control.py > receipts/geuvadis/expression-control.txt
"""
from __future__ import annotations

import statistics
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GATE_MIN_MEDIAN = 10


FULL_DEPTH_READS = 15_000_000


def read_results(folder: Path) -> list[dict[str, str]]:
    """Full-depth rows only: a run counts only when it yielded the full 15,000,000 reads."""
    rows = []
    for path in sorted(folder.glob("*.tsv")):
        lines = path.read_text(encoding="utf-8").splitlines()
        if len(lines) < 2:
            continue
        header = lines[0].split("\t")
        values = lines[1].split("\t")
        row = dict(zip(header, values))
        if int(row["reads"]) >= FULL_DEPTH_READS:
            rows.append(row)
    return rows


def summarise(label: str, rows: list[dict[str, str]]) -> list[int]:
    exon2 = [int(r["exon2_reads"]) for r in rows]
    with_reads = sum(1 for v in exon2 if v > 0)
    print(f"{label}: runs={len(exon2)} runs_with_any_exon2_read={with_reads} "
          f"median_exon2={statistics.median(exon2) if exon2 else 'NA'} total_exon2={sum(exon2)}")
    return exon2


def main() -> None:
    srp = read_results(ROOT / "receipts" / "netcup" / "res")
    geu = read_results(ROOT / "receipts" / "geuvadis" / "res")
    print("SRL exon-2 expression control (counts from count3.py, full-depth results only)")
    print(f"gate (GEUVADIS lock, amendment_1): median exon-2 reads per donor >= {GATE_MIN_MEDIAN}")
    print()
    summarise("positive control: question-lock cohort (muscle/heart RNA-seq)", srp)
    geu_vals = summarise("GEUVADIS addendum cohort (lymphoblastoid RNA-seq), counted so far", geu)
    print()
    if not geu_vals:
        print("GEUVADIS gate: NO RESULTS YET")
        return
    median = statistics.median(geu_vals)
    verdict = "PASS" if median >= GATE_MIN_MEDIAN else "FAIL"
    print(f"GEUVADIS gate on {len(geu_vals)} counted runs: median={median} -> {verdict}")


if __name__ == "__main__":
    main()
