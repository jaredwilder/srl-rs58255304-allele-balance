"""Read-level allele-share test: observed five-C share of tract-spanning reads vs the gnomAD frequency.

Input: per-run TSVs in receipts/netcup/res (full-depth runs only: reads >= 15,000,000).
Null: each spanning read carries the five-C allele with probability p0 = gnomAD ALL frequency (0.5428).
Reports the observed share, the exact two-sided binomial p-value and the Clopper-Pearson 95% interval.
This assumes reads sample alleles without bias. A rejection means the read counts and the population
frequency disagree. That disagreement is the open question (counting artefact or biology); it is not an
answer about the conjecture.
"""
import csv
import glob
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.join(HERE, "..", "receipts", "netcup", "res")
P0 = 0.5428  # gnomAD exomes, ALL, five-C allele (receipts/gnomad-frequencies.txt)


def binom_pmf(k, n, p):
    # Log space: math.comb(n, k) overflows a float once n passes about 1,030 reads.
    if p <= 0.0:
        return 1.0 if k == 0 else 0.0
    if p >= 1.0:
        return 1.0 if k == n else 0.0
    log_pmf = (math.lgamma(n + 1) - math.lgamma(k + 1) - math.lgamma(n - k + 1)
               + k * math.log(p) + (n - k) * math.log1p(-p))
    return math.exp(log_pmf)


def log_binom_pmf(k, n, p):
    return (math.lgamma(n + 1) - math.lgamma(k + 1) - math.lgamma(n - k + 1)
            + k * math.log(p) + (n - k) * math.log1p(-p))


def exact_two_sided_log10(k, n, p):
    """log10 of the exact two-sided binomial p-value: the sum of probabilities no larger than the
    observed outcome's, computed in log space so a far-tail p-value does not underflow to 0."""
    lpk = log_binom_pmf(k, n, p)
    logs = [log_binom_pmf(i, n, p) for i in range(n + 1)]
    kept = [li for li in logs if li <= lpk + 1e-9]
    top = max(kept)
    ln_total = top + math.log(sum(math.exp(li - top) for li in kept))
    return min(0.0, ln_total / math.log(10))


def format_p(log10_p):
    """Scientific text from log10 p, safe for any depth (e.g. 7.430e-163 or 1.2e-400)."""
    e = math.floor(log10_p)
    return "%.3fe%d" % (10 ** (log10_p - e), e)


def clopper_pearson(k, n, alpha=0.05):
    """Exact 95% interval for a binomial proportion, found by bisection on the binomial tails."""
    def tail_ge(p):
        return sum(binom_pmf(i, n, p) for i in range(k, n + 1))

    def tail_le(p):
        return sum(binom_pmf(i, n, p) for i in range(0, k + 1))

    if k == 0:
        lower = 0.0
    else:
        a, b = 0.0, 1.0
        for _ in range(100):
            m = (a + b) / 2
            if tail_ge(m) < alpha / 2:
                a = m
            else:
                b = m
        lower = (a + b) / 2
    if k == n:
        upper = 1.0
    else:
        a, b = 0.0, 1.0
        for _ in range(100):
            m = (a + b) / 2
            if tail_le(m) > alpha / 2:
                a = m
            else:
                b = m
        upper = (a + b) / 2
    return lower, upper


def main():
    rows = []
    for path in sorted(glob.glob(os.path.join(RES, "*.tsv"))):
        with open(path) as f:
            rows += list(csv.DictReader(f, delimiter="\t"))
    full = [r for r in rows if int(r["reads"]) >= 15000000]
    n4 = sum(int(r["n4"]) for r in full)
    n5 = sum(int(r["n5"]) for r in full)
    n3 = sum(int(r["n3"]) for r in full)
    n = n4 + n5 + n3
    print("full-depth runs: %d" % len(full))
    print("tract-spanning reads: 4C=%d 5C=%d 3C=%d total=%d" % (n4, n5, n3, n))
    if n == 0:
        print("no spanning reads")
        return
    print("observed five-C share: %.4f" % (n5 / n))
    lo, hi = clopper_pearson(n5, n)
    print("95%% Clopper-Pearson interval: %.4f to %.4f" % (lo, hi))
    print("gnomAD ALL five-C frequency: %.4f" % P0)
    print("exact two-sided binomial p-value vs gnomAD: %s" % format_p(exact_two_sided_log10(n5, n, P0)))


if __name__ == "__main__":
    main()
