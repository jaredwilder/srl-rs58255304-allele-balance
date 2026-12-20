"""Stream audit: every run in the batch, accounted for against its ENA read count.

For each run in receipts/netcup/runs.tsv:
  FULL-DEPTH      counted reads >= 15,000,000 (the locked cap). Counted in every total.
  SHORT-STREAM    counted reads < 15,000,000 although ENA lists more. The download stopped early
                  (the shared server dropped the stream). Not counted; kept as a receipt.
  COMPLETE-SMALL  counted reads == ENA read count and below the cap (a run that is small in full).
  NO-RESULT       no result file yet.
Writes receipts/stream-audit.tsv and prints the summary (captured to receipts/stream-audit-summary.txt).
"""
import csv
import glob
import os

HERE = os.path.dirname(os.path.abspath(__file__))
RECEIPTS = os.path.join(HERE, "..", "receipts")
NETCUP = os.path.join(RECEIPTS, "netcup")
OUT = os.path.join(RECEIPTS, "stream-audit.tsv")
CAP = 15000000


def load_ena():
    ena = {}
    for path in glob.glob(os.path.join(RECEIPTS, "ena", "filereport-*.tsv")):
        with open(path, encoding="utf-8") as f:
            for r in csv.DictReader(f, delimiter="\t"):
                ena[r["run_accession"]] = int(r["read_count"])
    return ena


def load_results():
    found = {}
    for folder in ("res", "res-truncated"):
        for path in glob.glob(os.path.join(NETCUP, folder, "*.tsv")):
            with open(path, encoding="utf-8") as f:
                for r in csv.DictReader(f, delimiter="\t"):
                    found.setdefault(r["run"], (folder, r))
    return found


def main():
    ena = load_ena()
    found = load_results()
    rows = []
    with open(os.path.join(NETCUP, "runs.tsv"), encoding="utf-8") as f:
        for line in f:
            if not line.strip():
                continue
            study, run, sample, _url = line.rstrip("\n").split("\t")
            listed = ena.get(run)
            if run not in found:
                status, counted = "NO-RESULT", ""
            else:
                folder, r = found[run]
                counted = int(r["reads"])
                if counted >= CAP:
                    status = "FULL-DEPTH"
                elif listed is not None and counted == listed:
                    status = "COMPLETE-SMALL"
                else:
                    status = "SHORT-STREAM"
            rows.append([status, study, run, sample, listed if listed is not None else "",
                         counted, found[run][0] if run in found else ""])
    with open(OUT, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, delimiter="\t")
        w.writerow(["status", "study", "run", "sample", "ena_read_count", "counted_reads", "folder"])
        w.writerows(rows)

    total = len(rows)
    print("runs in batch: %d" % total)
    for s in ("FULL-DEPTH", "COMPLETE-SMALL", "SHORT-STREAM", "NO-RESULT"):
        print("%-15s %d" % (s, sum(1 for r in rows if r[0] == s)))
    print("ENA read counts loaded for %d runs" % len(ena))
    short = [r for r in rows if r[0] == "SHORT-STREAM"]
    if short:
        listed_short = [int(r[4]) for r in short if r[4] != ""]
        print("SHORT-STREAM counted reads: min %d, max %d" % (min(int(r[5]) for r in short), max(int(r[5]) for r in short)))
        print("SHORT-STREAM ENA read counts: median %d" % sorted(listed_short)[len(listed_short) // 2])
    print("runs with 0 counted reads: %d" % sum(1 for r in rows if r[5] == 0))


if __name__ == "__main__":
    main()
