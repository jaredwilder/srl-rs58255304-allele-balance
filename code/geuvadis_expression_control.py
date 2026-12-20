"""Expression gate, positive control and final count for the GEUVADIS addendum.

Reads count3.py results from the server archive brought home when the count was stopped:
  receipts/server-final/doubt-srl/res/          question-lock cohort (muscle and heart RNA-seq)
  receipts/server-final/doubt-srl-geuv/res/     GEUVADIS addendum cohort (lymphoblastoid RNA-seq)
Only full-depth runs count (15,000,000 reads, or the run's whole ENA read count when smaller).

Prints, per cohort, how many runs carry any SRL exon-2 read, the median and total, and the
addendum's expression gate from the lock (amendment_1): median exon-2 reads per donor >= 10.
For GEUVADIS it also prints tract-spanning allele reads by the donor's 1000 Genomes genotype,
and how many heterozygous donors reach the lock's 10-allele-read bar.

Run from the vault root:  python code/geuvadis_expression_control.py > receipts/geuvadis/expression-control.txt
"""
from __future__ import annotations

import statistics
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REC = ROOT / "receipts"
SERVER = REC / "server-final"
GATE_MIN_MEDIAN = 10
HET_MIN_ALLELE_READS = 10
FULL_DEPTH_READS = 15_000_000
TOTAL_GEUVADIS_RUNS = 667


def expected_depth() -> dict[str, int]:
    """Per-run full depth for GEUVADIS: min(15M, ENA read count), from the run list."""
    out = {}
    for line in (SERVER / "doubt-srl-geuv" / "geuv.list").read_text(encoding="utf-8").splitlines():
        parts = line.split()
        if len(parts) >= 5:
            out[parts[1]] = int(parts[4])
    return out


def read_results(folder: Path, depth: dict[str, int] | None = None) -> list[dict[str, str]]:
    rows = []
    for path in sorted(folder.glob("*.tsv")):
        lines = path.read_text(encoding="utf-8").splitlines()
        if len(lines) < 2:
            continue
        row = dict(zip(lines[0].split("\t"), lines[1].split("\t")))
        need = depth.get(row["run"], FULL_DEPTH_READS) if depth else FULL_DEPTH_READS
        if int(row["reads"]) >= need:
            rows.append(row)
    return rows


def summarise(label: str, rows: list[dict[str, str]]) -> list[int]:
    exon2 = [int(r["exon2_reads"]) for r in rows]
    with_reads = sum(1 for v in exon2 if v > 0)
    print(f"{label}: runs={len(exon2)} runs_with_any_exon2_read={with_reads} "
          f"median_exon2={statistics.median(exon2) if exon2 else 'NA'} total_exon2={sum(exon2)}")
    return exon2


def allele_reads(row: dict[str, str]) -> int:
    return sum(int(row[k]) for k in ("n3", "n4", "n5", "n_other"))


def main() -> None:
    srp = read_results(SERVER / "doubt-srl" / "res")
    geu = read_results(SERVER / "doubt-srl-geuv" / "res", expected_depth())
    print("SRL exon-2 expression control and GEUVADIS final count (count3.py, full-depth results only)")
    print(f"gate (GEUVADIS lock, amendment_1): median exon-2 reads per donor >= {GATE_MIN_MEDIAN}")
    print()
    summarise("positive control: question-lock cohort (muscle/heart RNA-seq)", srp)
    geu_vals = summarise("GEUVADIS addendum cohort (lymphoblastoid RNA-seq)", geu)
    short = len(list((SERVER / "doubt-srl-geuv" / "res-short").glob("*.tsv"))) + \
        len(list((SERVER / "doubt-srl-geuv" / "res-short-cap1100").glob("*.tsv")))
    print(f"GEUVADIS runs: {len(geu)} counted at full depth, {short} short (not counted), "
          f"{TOTAL_GEUVADIS_RUNS - len(geu) - short} not reached when the count was stopped, of {TOTAL_GEUVADIS_RUNS}")
    print()

    classes = {}
    for line in (REC / "geuvadis-donor-genotypes.tsv").read_text(encoding="utf-8").splitlines()[1:]:
        donor, cls = line.split("\t")[:2]
        classes[donor] = cls
    by_class: dict[str, list[int]] = {}
    for row in geu:
        by_class.setdefault(classes.get(row["sample"], "no_record"), []).append(allele_reads(row))
    print("tract-spanning allele reads by 1000 Genomes genotype (counted GEUVADIS donors):")
    for cls in sorted(by_class):
        vals = by_class[cls]
        print(f"  {cls}: donors={len(vals)} total_allele_reads={sum(vals)}")
    het_ok = sum(1 for v in by_class.get("het", []) if v >= HET_MIN_ALLELE_READS)
    print(f"heterozygous donors with >= {HET_MIN_ALLELE_READS} allele reads: {het_ok} (lock needs 40)")
    print()
    if not geu_vals:
        print("GEUVADIS gate: NO RESULTS")
        return
    median = statistics.median(geu_vals)
    verdict = "PASS" if median >= GATE_MIN_MEDIAN else "FAIL -> NOT TESTABLE (lock expression_gate.if_failed)"
    print(f"GEUVADIS expression gate on {len(geu_vals)} counted donors: median={median} -> {verdict}")


if __name__ == "__main__":
    main()
