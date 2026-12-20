"""Replay every receipt in this vault from the frozen inputs and report MATCH or DIFF per receipt.

Each script is run as shipped. Any file a script writes (stream-audit.tsv, run-audit.tsv,
donor-table.tsv) is snapshotted before the run and restored after it, so replay never changes
the committed receipts. Exit code 0 only when every receipt matches.
"""
import glob
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
VAULT = os.path.normpath(os.path.join(HERE, ".."))
RECEIPTS = os.path.join(VAULT, "receipts")
RES = os.path.join(RECEIPTS, "netcup", "res")
PY = sys.executable

WRITES = [os.path.join(RECEIPTS, n) for n in ("stream-audit.tsv", "run-audit.tsv", "donor-table.tsv")]


def read_bytes(path):
    with open(path, "rb") as f:
        return f.read()


def run_script(name, args=(), stdin_bytes=None):
    return subprocess.run([PY, os.path.join(HERE, name)] + list(args), input=stdin_bytes,
                          stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False).stdout


def main():
    snapshots = {p: read_bytes(p) for p in WRITES if os.path.exists(p)}
    results = []
    try:
        cases = [
            ("discordance-test.txt", run_script("discordance_test.py")),
            ("study-breakdown.txt", run_script("study_breakdown.py")),
            ("heterogeneity-and-donors.txt", run_script("heterogeneity_and_donors.py")),
            ("stream-audit-summary.txt", run_script("stream_audit.py")),
            ("run-audit-summary.txt", run_script("run_audit.py")),
            ("allele-balance-test.txt", run_script("analyze_allele_balance.py", [RES])),
        ]
        stdin = b"".join(read_bytes(p) for p in sorted(glob.glob(os.path.join(RES, "*.tsv"))))
        cases.append(("het-count-current.txt", run_script("het_count.py", stdin_bytes=stdin)))
        cases.append(("geuvadis/expression-control.txt", run_script("geuvadis_expression_control.py")))
        for name, produced in cases:
            path = os.path.join(RECEIPTS, name)
            same = os.path.exists(path) and read_bytes(path).replace(b"\r\n", b"\n") == produced.replace(b"\r\n", b"\n")
            results.append((name, same))
    finally:
        for p, data in snapshots.items():
            with open(p, "wb") as f:
                f.write(data)
    for name, same in results:
        print("%-34s %s" % (name, "MATCH" if same else "DIFF"))
    ok = all(same for _, same in results)
    print("RECEIPTS: %d/%d MATCH" % (sum(1 for _, s in results if s), len(results)))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
