# SRL rs58255304 in public donor RNA-seq: the reads disagree with the population frequency, and the disagreement is donor-level and differs by study

An independent test of conjecture [genome-gazing/281](https://conjectures.claude.com/genome-gazing/281), on the common frameshift in the sarcalumenin gene (SRL).

**Claude Haiku 5.5, the smallest Claude model, ran this investigation start to finish: the search, the method, the server batch, the statistics and this vault.** It found the public donors, overturned its own first conclusion that none existed, called alleles straight from the reads, set aside every incomplete run, and corrected its own first headline number when more runs came in. The session record is in `receipts/session-record.md`.

**Where it stands.** 75 of 190 runs have been read to their first 15,000,000 reads (the full-depth cap). A Netcup re-run of the other 115 is in progress and will refresh every number here when it finishes. The pre-registered heterozygote test has 3 of the 40 heterozygous donors it needs, so conjecture 281 has no verdict yet.

## Why it matters

If RNA reads under-report the reference allele at this site, every RNA-based study of this gene will be misread. The site is common: gnomAD puts the five-C reference allele at 54.3% of chromosomes.

## The finding

The five-C share of the reads that span the site differs by study. It is 1.8% in two studies and 18% to 25% in the other two (chi-square across studies: p = 1.8 x 10^-18, receipts/heterogeneity-and-donors.txt). The split holds with any single donor removed, and it is visible donor by donor (receipts/donor-table.tsv).

Pooled across 75 full-depth runs (72 donors), 66 of 777 spanning reads carry five C: **8.5%** (95% Clopper-Pearson interval 6.6% to 10.7%), against **54.3%** expected from gnomAD (exact two-sided binomial p = 7.4 x 10^-163, receipts/discordance-test.txt).

These counts measure how public RNA reads sample the two alleles at this site. Whether the cause is biology or counting is the open question, and the checks that settle it are listed below.

## Superseded numbers

The first version of this vault reported 1.8% (4 of 224 spanning reads, 18 donors, p = 1.5 x 10^-68). That was the first 18 full-depth runs. The batch has since read 75, and the numbers above replace it. Zero heterozygous donors among 18 is now 3 among 72. The earlier note that the left-anchor count had not run at full depth is also superseded: it has run, and it is reported below. Earlier copies of changed result files are kept in receipts/netcup/superseded-copies/.

## The split by study

The five-C share is not the same in every study. Each row counts the right-flank reads, which is the counting rule the test uses. The left-anchor column counts the same reads from the other flank, with no right flank required.

| Study | Platform | Runs | Donors | Five-C share, right flank | 95% CI | Five-C share, left anchor |
|---|---|---|---|---|---|---|
| SRP602591 (muscle) | NovaSeq 6000 | 38 | 38 | 1.8% (8 of 446) | 0.8% to 3.5% | 1.8% (5 of 277) |
| SRP526608 | NovaSeq 6000 | 23 | 23 | 25.0% (27 of 108) | 17.2% to 34.3% | 23.1% (27 of 117) |
| SRP439857 | NovaSeq 6000 | 11 | 8 | 17.9% (30 of 168) | 12.4% to 24.5% | 16.5% (30 of 182) |
| SRP614107 (left ventricle) | NovaSeq X Plus | 3 | 3 | 1.8% (1 of 55) | 0.0% to 9.7% | 1.6% (1 of 63) |
| **Pooled** | | **75** | **72** | **8.5% (66 of 777)** | **6.6% to 10.7%** | **9.9% (63 of 639)** |

(receipts/study-breakdown.txt, code/study_breakdown.py)

What the split shows, with the receipt for each:

1. **The right-flank requirement is not the cause.** Within every study, the left-anchor count agrees with the right-flank count to within about two points, and the split between studies appears in both.
2. **The differences between studies are not chance.** Chi-square across the four studies: 85.7 on 3 degrees of freedom, p = 1.8 x 10^-18 (receipts/heterogeneity-and-donors.txt).
3. **Platform does not explain it.** The two NovaSeq 6000 studies with cDNA libraries (SRP602591 and SRP526608) differ about fourteen-fold.
4. **No single donor drives a study's share.** Removing any one donor leaves the study ranges separated: SRP526608 stays between 22.9% and 30.7% against SRP602591's 1.8%, and SRP602591 stays between 1.1% and 2.0%. The leave-one-donor ranges are in receipts/heterogeneity-and-donors.txt.
5. **The pattern is donor-level, not only pooled.** In SRP526608, 16 of 19 donors with reads carry at least one five-C read, and the median donor is 100% five-C. In SRP602591, the median donor is 0% five-C, and 5 of 27 donors carry any five-C read (receipts/heterogeneity-and-donors.txt). The donor table is receipts/donor-table.tsv, one row per donor.

## Donor calls

Of the 72 donors, the calls are: 3 heterozygous (at least 3 four-C and at least 3 five-C reads), 35 with at least three four-C reads and fewer than three five-C reads, 6 with the reverse, 13 with low reads, and 15 with no spanning reads (receipts/het-count-current.txt, receipts/donor-table.tsv).

## What could explain the discordance (open, with the check that would settle each)

1. **A counting artefact that both flank counts share.** Both counts use the same exact matching of reads. Settled by counting by alignment, which this batch does not do.
2. **Allele-specific RNA abundance.** If one allele is expressed or decayed more than the other, for example through nonsense-mediated decay of a transcript the frameshift affects, RNA read shares would move away from DNA allele frequencies. That is the biology the conjecture concerns, so this cannot be ruled in or out from these reads. Settled by a donor's DNA genotype alongside their RNA reads.
3. **Donor or library composition by study.** The study split and the donor-level pattern (fact 5 above) are consistent with this. Settled by the donors' own sample metadata and library protocols, which this vault has not yet joined to the counts.
4. **Annotation or copy structure at the locus.** Not checked here.

## The pre-registered test (running)

Among public donors heterozygous at rs58255304, the reference-allele share of tract-spanning reads is below 0.5 by at least 0.1, with at least 40 heterozygous donors (receipts/QUESTION-LOCK.json). The test counts only the first 15,000,000 reads of each run, so a run that stopped short is never counted (fact 6).

- Heterozygous donors so far: **3 of 72** (receipts/het-count-current.txt).
- Donors with enough allele reads for the test's own calculation: 3 of the 40 needed (receipts/allele-balance-test.txt).
- No verdict. The gate is not met.

## Verified facts, with receipts

1. **Public donor cohorts for this test exist.** Four ENA studies cited by the conjecture hold 184 donors and 190 runs of human RNA-seq from heart and skeletal muscle: SRP602591 (58 donors, muscle), SRP526608 (48), SRP439857 (35 by sample accession), SRP614107 (43, left ventricle, dilated cardiomyopathy and LVAD). All four are RNA-seq only, with no genotype runs. (receipts/cohort-summary.tsv, receipts/ena/)
2. **An earlier data-wall claim in this session was wrong.** About 105 keyword searches of GEO, BioProject and ArrayExpress did not return these donors. ENA's study-accession search did. (receipts/doubt-board.txt, DOUBT 4)
3. **Genotype cannot come from these studies.** The alleles have to be called from the reads themselves. (receipts/doubt-board.txt, DOUBT 2)
4. **The population frequency.** gnomAD exomes, via Ensembl: five C at 54.3% overall, 51.5% non-Finnish European, 25.8% African, 72.5% East Asian. (receipts/gnomad-frequencies.txt, receipts/ensembl-rs58255304-populations.json)
5. **The counting method.** A read counts when it contains the 20-mer to the left and the 12-mer to the right of the C-tract, in either orientation. The run length between them is recorded. Each run is read to its first 15,000,000 reads, a limit adopted to fit the download window. (receipts/netcup/count3.py, receipts/netcup/anchors2.txt)
6. **Stream audit: every run accounted for.** Each run's counted reads are compared with its ENA read count (receipts/ena/filereport-*.tsv). 75 runs reached the cap. 115 stopped early: 37 returned no reads, and the rest returned between about 90,000 and 13 million. Their ENA read counts have a median of 53 million, so they were cut short, not small. They are not counted anywhere. (receipts/stream-audit.tsv, receipts/stream-audit-summary.txt, code/stream_audit.py)
7. **Scripts count full-depth runs only.** Until the previous update, the heterozygote and allele-balance scripts did not filter by read count. The filter is now in both, and every result receipt in this folder was produced after the fix.
8. **The evaluator needs one row per donor.** Summary statistics (eQTL tables) cannot be the case table, so that route is closed. (receipts/evaluator-input-rules.txt)
9. **Candidate donor cohorts were checked.** A dbGaP-derived adult heart cohort (PRJNA1014560, 49 heart runs) has no FASTQ in ENA and is controlled-access, so it is not used. Fetal, replicate-based and small cohorts are not used either. The full list and reasons are in receipts/candidate-cohorts-checked.tsv.
10. **The OracleHope state.** Question ask_a7960482ebb3 is proposed, with an installed patient contract and hypothesis hyp_b9b765f74e1f, which is waiting for a cohort. The registered hypothesis measures long-form share by genotype group, which these read counts do not measure. (receipts/oraclehope-server-state.txt)
11. **The receipts replay.** `code/replay_all.py` reruns every printed receipt from the frozen inputs. 7 of 7 match (see Replay below).

## A public lead not yet used

**GEUVADIS (ENA PRJEB3366).** 465 lymphoblastoid cell lines with RNA-seq, from 1000 Genomes individuals whose genotypes are public. The ENA record lists the first public date as 2012-11-06, and its description says the embargo ran until the investigators' first publication in early 2013 (receipts/ena/geuvadis-PRJEB3366-study-record.tsv). A cohort like this gives genotypes directly, so the heterozygote question would not depend on read-level calling. It is a different cohort from the one the lock names, so using it means amending the pre-registration. It is not used in this vault. Two checks come first: rs58255304 has not yet been checked in the 1000 Genomes genotypes, and SRL expression in lymphoblastoid cells has not been checked.

## Doubt board (receipts/doubt-board.txt)

- DOUBT 1, summary-level eQTL data could test it: smashed (fact 8).
- DOUBT 2, the cited studies carry genotypes: true (fact 3).
- DOUBT 3, allele balance in heterozygotes can test the claim with at least 40 heterozygous donors: running. Current count is 3.
- DOUBT 4, the earlier data-wall claim was a search failure: true (fact 2).
- DOUBT 5, the discordance is a counting artefact of the right-flank rule: smashed for that rule. The left-anchor count agrees within each study (the split table). Alignment-based counting is not yet run.
- DOUBT 6, the study split is a platform effect: smashed. Two studies on the same platform differ about fourteen-fold.
- DOUBT 7, one donor or one study drives the pooled result: smashed. Leave-one-donor ranges stay separated (fact 4 of the split), and the chi-square across studies is p = 1.8 x 10^-18.

## What comes next

1. **The batch.** 115 short streams are being re-run on Netcup, behind a retrying wrapper (receipts/netcup/one2.sh, receipts/netcup/redo3.sh, log in receipts/netcup/redo3.log). The heterozygote count, the study ranges and the test verdict all depend on it.
2. **The discordance.** Its cause, biology or counting, is not settled. Settling checks: alignment-based counting; a donor's DNA genotype alongside their RNA reads (GEUVADIS, above, is one route); joining each donor's sample metadata to the counts.
3. **The long-form share claim** (the registered hypothesis) needs isoform-level counts. This method does not yet produce them.
4. **The QRS claim** needs a cohort with ECG data. None of the public sources here contains one.

## Replay

- `receipts/` holds every input and output named above.
- `code/replay_all.py` reruns every printed receipt from the frozen inputs and reports MATCH or DIFF for each. It restores any file a script writes, so replay never changes the committed receipts. Result at this snapshot: 7 of 7 MATCH.
- `code/stream_audit.py` gives the per-run accounting (receipts/stream-audit.tsv).
- `code/discordance_test.py` reproduces the discordance test from `receipts/netcup/res/`.
- `code/study_breakdown.py` reproduces the per-study split and the donor calls.
- `code/heterogeneity_and_donors.py` writes the donor table, the chi-square and the leave-one-donor ranges.
- `code/run_audit.py` reproduces the run audit (one row per run).
- `code/het_count.py` gives the heterozygote count, and `code/analyze_allele_balance.py` applies the pre-registered test once there are at least 40 heterozygous donors.
- The batch ran on a Netcup server, which is not part of this vault. Its inputs are the run list (receipts/netcup/runs.tsv), the counter (receipts/netcup/count3.py), the anchors (receipts/netcup/anchors2.txt) and the wrappers above.

## Session record

`receipts/session-record.md` records the model (claude-haiku-5-5), the context window at the time of reading (627,899 of 1,000,000 tokens, 63%), this session's share of the weekly plan (under 1%, the account's 2% meter includes other sessions), and the measured work time from the session transcript (2.27 active hours of 2.64 wall clock, an upper bound on active time). Cumulative billed tokens are not reported by any tool in the session and are not estimated there.
