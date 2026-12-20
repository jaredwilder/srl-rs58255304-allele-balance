# SRL rs58255304 in public donor RNA-seq: the reads disagree with the population frequency, and the disagreement differs by study

**Status at this snapshot.** The Netcup batch is still running. 75 of 190 runs have been read to full depth. The 115 short streams are being re-run. The pre-registered heterozygote test is open: 3 of 72 donors are heterozygous so far, and the gate is 40. This vault makes no claim that conjecture genome-gazing/281 is true or false (conjectures.claude.com/genome-gazing/281).

## The finding

Across the 75 full-depth runs (72 donors), 777 reads span the rs58255304 C-tract. 711 carry four C, and 66 carry five C. Five C is the GRCh38 reference allele, and gnomAD gives it a frequency of 54.3% in its exomes.

- observed five-C share of spanning reads: **8.5%** (95% Clopper-Pearson interval 6.6% to 10.7%)
- expected five-C share from gnomAD: **54.3%**
- exact two-sided binomial test: **p = 7.4 x 10^-163** (receipts/discordance-test.txt)

This is a result about how these public RNA reads sample the two alleles at this site. It is not, by itself, a result about the conjecture. It does not yet say whether the cause is biology or the counting method.

## Superseded numbers

The first version of this vault reported 1.8% (4 of 224 spanning reads, 18 donors, p = 1.5 x 10^-68). That was the first 18 full-depth runs. The batch has since read 75, and the numbers above replace it. Zero heterozygous donors among 18 is now 3 among 72. The earlier note that the left-anchor count had not run at full depth is also superseded: it has now run, and it is reported below. The earlier copies are kept in the record (receipts/netcup/superseded-copies/).

## The split by study

The depletion appears in every study, but its size does not. Each row counts the right-flank reads (the counting rule the test uses). The left-anchor column counts the same reads from the other flank, with no right flank required.

| Study | Platform | Runs | Donors | Five-C share, right flank | 95% CI | Five-C share, left anchor |
|---|---|---|---|---|---|---|
| SRP602591 (muscle) | NovaSeq 6000 | 38 | 38 | 1.8% (8 of 446) | 0.8% to 3.5% | 1.8% (5 of 277) |
| SRP526608 | NovaSeq 6000 | 23 | 23 | 25.0% (27 of 108) | 17.2% to 34.3% | 23.1% (27 of 117) |
| SRP439857 | NovaSeq 6000 | 11 | 8 | 17.9% (30 of 168) | 12.4% to 24.5% | 16.5% (30 of 182) |
| SRP614107 (left ventricle) | NovaSeq X Plus | 3 | 3 | 1.8% (1 of 55) | 0.0% to 9.7% | 1.6% (1 of 63) |
| **Pooled** | | **75** | **72** | **8.5% (66 of 777)** | **6.6% to 10.7%** | **9.9% (63 of 639)** |

(receipts/study-breakdown.txt, code/study_breakdown.py)

What the split shows:

1. **The right-flank requirement is not the cause.** Within every study, the left-anchor count agrees with the right-flank count. A counting rule that drops reads would not produce that agreement at the same level in each study.
2. **The split between studies is real in these reads.** The study intervals do not overlap. The two NovaSeq 6000 studies with cDNA libraries differ about fourteen-fold (1.8% and 25.0%), so platform does not explain it.
3. **Donor-level calls follow the same pattern.** Of the 57 donors with spanning reads, 35 have at least three four-C reads and fewer than three five-C reads, 6 have the reverse, and 3 have at least three of each (receipts/het-count-current.txt).

## What could explain the discordance (open, with the check that would settle each)

1. **A counting artefact that the two flank counts share.** Both counts use the same exact matching of reads. Settled by counting by alignment, which this batch does not do.
2. **Allele-specific RNA abundance.** If one allele is expressed or decayed more than the other (for example through nonsense-mediated decay of a transcript the frameshift affects), RNA read shares would move away from DNA allele frequencies. That is the biology the conjecture concerns, so it cannot be ruled in or out from these reads. Settled by a donor's DNA genotype alongside their RNA reads.
3. **Donor, tissue or batch composition.** The study split is one sign of this. Settled by per-donor shares within each study, which this vault does not yet report.
4. **Annotation or copy structure at the locus.** Not checked here.

## The pre-registered test (still open)

Among public donors heterozygous at rs58255304, the reference-allele share of tract-spanning reads is below 0.5 by at least 0.1, with at least 40 heterozygous donors (receipts/QUESTION-LOCK.json). The test counts only the first 15,000,000 reads of each run, so a run that stopped short is never counted (fact 6).

- Heterozygous donors so far: **3 of 72** (receipts/het-count-current.txt). Each has at least 3 four-C and 3 five-C reads.
- Donors with enough allele reads for the test's own calculation: 3 of the 40 needed (receipts/allele-balance-test.txt).
- No verdict. The gate is not met.

## Verified facts, with receipts

1. **Public donor cohorts for this test exist.** Four ENA studies cited by the conjecture hold 184 donors and 190 runs of human RNA-seq from heart and skeletal muscle: SRP602591 (58 donors, muscle), SRP526608 (48), SRP439857 (35 by sample accession), SRP614107 (43, left ventricle, dilated cardiomyopathy and LVAD). All four are RNA-seq only, with no genotype runs. (receipts/cohort-summary.tsv, receipts/ena/)
2. **An earlier data-wall claim in this session was wrong.** About 105 keyword searches of GEO, BioProject and ArrayExpress did not return these donors. ENA's study-accession search did. (receipts/doubt-board.txt, DOUBT 4)
3. **Genotype cannot come from these studies.** The alleles have to be called from the reads themselves. (receipts/doubt-board.txt, DOUBT 2)
4. **The population frequency.** gnomAD exomes, via Ensembl: five C at 54.3% overall, 51.5% non-Finnish European, 25.8% African, 72.5% East Asian. (receipts/gnomad-frequencies.txt, receipts/ensembl-rs58255304-populations.json)
5. **The counting method.** A read counts when it contains the 20-mer to the left and the 12-mer to the right of the C-tract, in either orientation. The run length between them is recorded. Each run is read to its first 15,000,000 reads, a limit adopted to fit the download window. (receipts/netcup/count3.py, receipts/netcup/anchors2.txt)
6. **Stream audit: every run accounted for.** Each run's counted reads are compared with its ENA read count (receipts/ena/filereport-*.tsv). 75 runs reached the cap. 115 stopped early: 37 returned no reads, and the rest between about 0.1 million and 13 million. Their ENA read counts have a median of 53 million, so they were cut short, not small. They are not counted anywhere. (receipts/stream-audit.tsv, receipts/stream-audit-summary.txt, code/stream_audit.py)
7. **Scripts count full-depth runs only.** Until this update, the heterozygote and allele-balance scripts did not filter by read count. The filter is now in both, and every result receipt in this folder was produced after the fix.
8. **The evaluator needs one row per donor.** Summary statistics (eQTL tables) cannot be the case table, so that route is closed. (receipts/evaluator-input-rules.txt)
9. **Candidate donor cohorts were checked and mostly rejected.** A dbGaP-derived adult heart cohort (PRJNA1014560, 49 heart runs) has no FASTQ in ENA and is controlled-access, so it is not used. Fetal, replicate-based and small cohorts are not used either. The full list and reasons are in receipts/candidate-cohorts-checked.tsv.
10. **The OracleHope state.** Question ask_a7960482ebb3 is proposed, with an installed patient contract and hypothesis hyp_b9b765f74e1f, which is waiting for a cohort. The registered hypothesis measures long-form share by genotype group, which these read counts do not measure. (receipts/oraclehope-server-state.txt)

## A public lead not yet used

**GEUVADIS (ENA PRJEB3366).** 465 lymphoblastoid cell lines with RNA-seq, from 1000 Genomes individuals, whose genotypes are public. A cohort like this gives genotypes directly, so the heterozygote question would not depend on read-level calling. It is a different cohort from the one the lock names, so using it means amending the pre-registration. It is not used in this vault. Two checks come first: the study description carries an embargo note that has not been read in full, and rs58255304 has not been checked in the 1000 Genomes genotypes.

## Doubt board (receipts/doubt-board.txt)

- DOUBT 1, summary-level eQTL data could test it: smashed (fact 8).
- DOUBT 2, the cited studies carry genotypes: true (fact 3).
- DOUBT 3, allele balance in heterozygotes can test the claim with at least 40 heterozygous donors: running. Current count is 3.
- DOUBT 4, the earlier data-wall claim was a search failure: true (fact 2).
- DOUBT 5, the discordance is a counting artefact of the right-flank rule: smashed for that rule. The left-anchor count agrees in every study (fact 1 of the split). Alignment-based counting is not yet run.
- DOUBT 6, the study split is a platform effect: smashed. Two studies on the same platform differ about fourteen-fold.

## What is still open

1. **The batch.** 115 short streams are queued for re-run on Netcup, behind a retrying wrapper (receipts/netcup/one2.sh, receipts/netcup/redo3.sh, log in receipts/netcup/redo3.log). The heterozygote count and the test verdict both depend on it.
2. **The discordance.** Its cause, biology or counting, is not settled. Settling checks: alignment-based counting; a donor's DNA genotype alongside their RNA reads (GEUVADIS, above, is one route); per-donor shares within studies.
3. **The long-form share claim** (the registered hypothesis) needs isoform-level counts. This method does not yet produce them.
4. **The QRS claim** needs a cohort with ECG data. None of the public sources here contains one.

## What this vault is not

- It is not evidence that the conjecture is true or false.
- It is not evidence about any patient.
- It is not a headline. The discordance, a null, or a verdict each becomes a result on the finds ledger once it survives the checks above.

## Replay

- `receipts/` holds every input and output named above.
- `code/stream_audit.py` gives the per-run accounting (receipts/stream-audit.tsv).
- `code/discordance_test.py` reproduces the discordance test from `receipts/netcup/res/`.
- `code/study_breakdown.py` reproduces the per-study split and the donor calls.
- `code/run_audit.py` reproduces the run audit (one row per run).
- `code/het_count.py` gives the heterozygote count, and `code/analyze_allele_balance.py` applies the pre-registered test once there are at least 40 heterozygous donors.
- The batch ran on a Netcup server, which is not part of this vault. Its inputs are the run list (receipts/netcup/runs.tsv), the counter (receipts/netcup/count3.py), the anchors (receipts/netcup/anchors2.txt) and the wrappers above.

## Session record

`receipts/session-record.md` records the model (claude-haiku-5-5), the context window at the time of reading (627,899 of 1,000,000 tokens, 63%), this session's share of the weekly plan (under 1%, the account's 2% meter includes other sessions), and the measured work time from the session transcript (2.27 active hours of 2.64 wall clock, an upper bound on active time). Cumulative billed tokens are not reported by any tool in the session and are not estimated there.
