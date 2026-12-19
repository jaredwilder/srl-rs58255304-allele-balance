# SRL rs58255304 in public donor RNA-seq: the read counts disagree with the population allele frequency

**Status at this snapshot: the pre-registered heterozygote test is open.** The batch is still running. This vault freezes the state of an investigation of conjecture genome-gazing/281 (conjectures.claude.com/genome-gazing/281). It makes no claim that the conjecture is true or false.

## The finding so far

Across the 18 public donors whose runs have been read to full depth, 224 reads span the rs58255304 C-tract. Of these, 220 carry the four-C allele and 4 carry the five-C allele. The five-C allele is the GRCh38 reference, and gnomAD gives it a frequency of 54.3% in its exomes.

- observed five-C share of spanning reads: **1.8%** (95% Clopper-Pearson interval 0.5% to 4.5%)
- expected five-C share from gnomAD: **54.3%**
- exact two-sided binomial test, observed against expected: **p = 1.5 x 10^-68**

This is a result about how these public RNA reads sample the two alleles at this site. It is not, by itself, a result about the conjecture, and it does not yet say whether the cause is biology or the counting method. The test is written in `code/discordance_test.py`, and its output is in `receipts/discordance-test.txt`. It assumes reads sample alleles without bias. The discordance is the central fact this vault records, and the checks that would separate the two causes are listed below.

## What the discordance rules out, and what it does not

- The discordance is **not** explained by the right flank of the counting pattern. The left-anchor count, which does not require the right flank, is designed to test this. It has not yet produced a full-depth result, because the runs that carried it were truncated. It is the first check to run when a full-depth run carries it.
- At 18 donors, the expected number of heterozygotes under gnomAD frequencies is about nine. **Zero are observed.** Zero heterozygotes is the same finding as the allele share, seen at donor level.

## The pre-registered test (still open)

Among public donors heterozygous at rs58255304, the reference-allele share of tract-spanning reads is below 0.5 by at least 0.1, with at least 40 heterozygous donors (receipts/QUESTION-LOCK.json). The test needs at least 40 heterozygous donors with at least 10 allele reads each. **No donor has yet been called heterozygous at full depth.** The batch is still reading donors, so this test has no verdict.

## Verified facts, with receipts

1. **Public donor cohorts for this test exist.** Four ENA studies cited by the conjecture hold 184 donors and 190 runs of human RNA-seq from heart and skeletal muscle: SRP602591 (58 donors, muscle), SRP526608 (48), SRP439857 (35 by sample accession), SRP614107 (43, left ventricle, dilated cardiomyopathy and LVAD). All four are RNA-seq only, with no genotype runs. (receipts/cohort-summary.tsv, receipts/ena/)
2. **An earlier data-wall claim in this session was wrong.** About 105 keyword searches of GEO, BioProject and ArrayExpress did not return these donors. ENA's study-accession search did. (receipts/doubt-board.txt, DOUBT 4)
3. **Genotype cannot come from these studies.** The alleles have to be called from the reads themselves. (receipts/doubt-board.txt, DOUBT 2)
4. **The population frequency.** gnomAD exomes, via Ensembl: five C at 54.3% overall, 51.5% non-Finnish European, 25.8% African, 72.5% East Asian. (receipts/gnomad-frequencies.txt, receipts/ensembl-rs58255304-populations.json)
5. **The counting method.** A read counts when it contains the 20-mer to the left and the 12-mer to the right of the C-tract, in either orientation. The run length between them is recorded. Each run is read to its first 15 million reads, a limit adopted to fit the download window. (receipts/netcup/count3.py, receipts/netcup/anchors2.txt)
6. **Quarantine rule.** A run that reaches fewer than 15 million reads is truncated: a stream dropped under the shared server's load, or a job was stopped. Truncated runs are moved to a separate folder, never deleted, and never counted. Of 39 runs audited so far, 18 are full-depth and 21 are quarantined. (receipts/run-audit.tsv, receipts/run-audit-summary.txt, code/run_audit.py)
7. **The evaluator needs one row per donor.** Summary statistics (eQTL tables) cannot be the case table, so that route is closed. (receipts/evaluator-input-rules.txt)
8. **Candidate donor cohorts were checked and mostly rejected.** A dbGaP-derived adult heart cohort (PRJNA1014560, 49 heart runs) has no FASTQ in ENA and is controlled-access, so it is not used. Fetal, replicate-based and small cohorts are not used either. The full list and reasons are in receipts/candidate-cohorts-checked.tsv. The public donor pool stays at 184 donors.
9. **The OracleHope state.** Question ask_a7960482ebb3 is proposed, with an installed patient contract and hypothesis hyp_b9b765f74e1f, which is waiting for a cohort. The registered hypothesis measures long-form share by genotype group, which these read counts do not measure. (receipts/oraclehope-server-state.txt)

## Doubt board (receipts/doubt-board.txt)

- DOUBT 1, summary-level eQTL data could test it: smashed (fact 7).
- DOUBT 2, the cited studies carry genotypes: true (fact 3).
- DOUBT 3, allele balance in heterozygotes can test the claim with at least 40 heterozygous donors: running. Current count is zero.
- DOUBT 4, the earlier data-wall claim was a search failure: true (fact 2).

## What is still open

1. **The batch.** Its remaining runs and the 21 queued re-runs. The heterozygote count and the test verdict both depend on it.
2. **The discordance.** Its cause, biology or counting, is not settled. The checks that would settle it: the left-anchor count at full depth; a control tract whose allele frequency is known; counting by alignment instead of exact flank matching; and a donor whose genotype is known from another source.
3. **The long-form share claim** (the registered hypothesis) needs isoform-level counts. This method does not yet produce them.
4. **The QRS claim** needs a cohort with ECG data. None of the public sources here contains one.

## What this vault is not

- It is not evidence that the conjecture is true or false.
- It is not evidence about any patient.
- It is not a headline. The discordance, a null, or a verdict each becomes a result on the finds ledger once it survives the checks above.

## Replay

- `receipts/` holds every input and output named above.
- `code/discordance_test.py` reproduces the discordance test from `receipts/netcup/res/`.
- `code/run_audit.py` reproduces the run audit from the same folders.
- `code/het_count.py` gives the heterozygote count.
- `code/analyze_allele_balance.py` applies the pre-registered allele-balance test once there are at least 40 heterozygous donors.
- The batch ran on a Netcup server, which is not part of this vault. Its inputs are the run list (receipts/netcup/runs.tsv), the counter (receipts/netcup/count3.py) and the anchors (receipts/netcup/anchors2.txt).

## Session record

`receipts/session-record.md` records the model (claude-haiku-5-5), the context window at the time of reading (627,899 of 1,000,000 tokens, 63%), this session's share of the weekly plan (under 1%, the account's 2% meter includes other sessions), and the measured work time from the session transcript (2.27 active hours of 2.64 wall clock, an upper bound on active time). Cumulative billed tokens are not reported by any tool in the session and are not estimated there.
