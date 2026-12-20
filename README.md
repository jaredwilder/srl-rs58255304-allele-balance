# SRL rs58255304 in public donor RNA-seq: the reads disagree with the population frequency, and the disagreement is donor-level and differs by study

An independent test of conjecture [genome-gazing/281](https://conjectures.claude.com/genome-gazing/281), on the common frameshift in the sarcalumenin gene (SRL).

**Claude Haiku 5.5, the smallest Claude model, ran this investigation start to finish: the search, the method, the server batch, the statistics and this vault.** It found the public donors, overturned its own first conclusion that none existed, called alleles straight from the reads, set aside every incomplete run, and corrected its own first headline number when more runs came in. The session record is in `receipts/session-record.md`. The last step, stopping the GEUVADIS count at the operator's call, archiving both server batches home with hash checks, and this refresh, was run by Claude Opus 5.5.

**Where it stands.** 164 of 190 runs have been read to their first 15,000,000 reads (the full-depth cap). The Netcup re-run of the remaining runs has finished. The other 26 stopped short on the server and are not counted. The pre-registered heterozygote test has 15 of the 40 heterozygous donors it needs, so conjecture 281 has no verdict yet. A second, separately locked cohort (GEUVADIS, 464 lymphoblastoid donors with public genotypes, 205 of them heterozygous) was counted until the operator stopped it at 46 full-depth donors. Its result is clean: **SRL is not transcribed in lymphoblastoid cells.** All 46 donors, including 19 heterozygotes, give zero SRL exon-2 reads and zero allele reads, while the same counter finds SRL in 161 of 164 muscle and heart runs. By the lock's own rule the GEUVADIS addendum is NOT TESTABLE. The allele-balance test belongs in muscle or heart, which is where the question-lock cohort already is.

## Why it matters

If RNA reads under-report the reference allele at this site, every RNA-based study of this gene will be misread. The site is common: gnomAD puts the five-C reference allele at 54.3% of chromosomes.

## The finding

The five-C share of the reads that span the site differs by study. It is 1.6% and 6.9% in two studies and 14.5% to 15.0% in the other two (chi-square across studies: p = 2.2 x 10^-17, receipts/heterogeneity-and-donors.txt). The split holds with any single donor removed, and it is visible donor by donor (receipts/donor-table.tsv).

Pooled across 164 full-depth runs (159 donors), 173 of 1,969 spanning reads carry five C: **8.8%** (95% Clopper-Pearson interval 7.6% to 10.1%), against **54.3%** expected from gnomAD (exact two-sided binomial p = 4.6 x 10^-404, receipts/discordance-test.txt).

These counts measure how public RNA reads sample the two alleles at this site. Whether the cause is biology or counting is the open question, and the checks that settle it are listed below.

## Superseded numbers

The first version of this vault reported 1.8% (4 of 224 spanning reads, 18 donors, p = 1.5 x 10^-68), from the first 18 full-depth runs. The 75-run version reported 8.5% (66 of 777 spanning reads, 72 donors). The batch has since read 164 runs, and the numbers above replace both.

Zero heterozygous donors among 18 became 3 among 72, and now 15 among 159. The study shares moved as more runs came in. SRP526608 was 25.0% at 23 runs and is 15.0% at 40. SRP439857 was 17.9% and is 14.5%. SRP602591 was 1.8% and is 1.6%. SRP614107 was 1.8% at 3 runs and is 6.9% at 33. The split narrowed as the data grew, and it is still there (chi-square above). The earlier left-anchor pooled figure of 9.9% (63 of 639) is now 9.4% (182 of 1,928). Earlier copies of changed result files are kept in receipts/netcup/superseded-copies/.

## The split by study

The five-C share is not the same in every study. Each row counts the right-flank reads, which is the counting rule the test uses. The left-anchor column counts the same reads from the other flank, with no right flank required.

| Study | Platform | Runs | Donors | Five-C share, right flank | 95% CI | Five-C share, left anchor |
|---|---|---|---|---|---|---|
| SRP602591 (muscle) | NovaSeq 6000 | 56 | 56 | 1.6% (10 of 626) | 0.8% to 2.9% | 1.5% (7 of 465) |
| SRP526608 | NovaSeq 6000 | 40 | 40 | 15.0% (38 of 254) | 10.8% to 20.0% | 14.2% (39 of 275) |
| SRP439857 | NovaSeq 6000 | 35 | 30 | 14.5% (95 of 657) | 11.9% to 17.4% | 14.7% (102 of 695) |
| SRP614107 (left ventricle) | NovaSeq X Plus | 33 | 33 | 6.9% (30 of 432) | 4.7% to 9.8% | 6.9% (34 of 493) |
| **Pooled** | | **164** | **159** | **8.8% (173 of 1,969)** | **7.6% to 10.1%** | **9.4% (182 of 1,928)** |

(receipts/study-breakdown.txt, code/study_breakdown.py)

What the split shows, with the receipt for each:

1. **The right-flank requirement is not the cause.** Within every study, the left-anchor count agrees with the right-flank count to within one point, and the split between studies appears in both.
2. **The differences between studies are not chance.** Chi-square across the four studies: 80.7 on 3 degrees of freedom, p = 2.2 x 10^-17 (receipts/heterogeneity-and-donors.txt).
3. **Platform does not explain it.** The two NovaSeq 6000 studies with cDNA libraries, SRP602591 (1.6%) and SRP526608 (15.0%), differ about nine-fold.
4. **No single donor drives a study's share.** Removing any one donor leaves the study ranges separated: SRP526608 stays between 13.9% and 16.3%, and SRP602591 stays between 1.1% and 1.7%. The leave-one-donor ranges for all four studies are in receipts/heterogeneity-and-donors.txt.
5. **The pattern is donor-level, not only pooled.** In SRP526608, 24 of 33 donors with reads carry at least one five-C read, and the median donor is 100% five-C. In SRP602591, the median donor is 0% five-C, and 6 of 41 donors carry any five-C read (receipts/heterogeneity-and-donors.txt). The donor table is receipts/donor-table.tsv, one row per donor.

## Donor calls

Of the 159 donors, the calls are: 15 heterozygous (at least 3 four-C and at least 3 five-C reads), 80 with at least three four-C reads and fewer than three five-C reads, 12 with the reverse, 26 with low reads, and 26 with no spanning reads (receipts/het-count-current.txt, receipts/donor-table.tsv).

## What could explain the discordance (open, with the check that would settle each)

1. **A counting artefact that both flank counts share.** Both counts use the same exact matching of reads. Settled by counting by alignment, which this batch does not do.
2. **Allele-specific RNA abundance.** If one allele is expressed or decayed more than the other, for example through nonsense-mediated decay of a transcript the frameshift affects, RNA read shares would move away from DNA allele frequencies. That is the biology the conjecture concerns, so this cannot be ruled in or out from these reads. Settled by a donor's DNA genotype alongside their RNA reads.
3. **Donor or library composition by study.** The study split and the donor-level pattern (fact 5 above) are consistent with this. Settled by the donors' own sample metadata and library protocols, which this vault has not yet joined to the counts.
4. **Annotation or copy structure at the locus.** Not checked here.

## The pre-registered test (open: 15 of the 40 donors it needs)

Among public donors heterozygous at rs58255304, the reference-allele share of tract-spanning reads is below 0.5 by at least 0.1, with at least 40 heterozygous donors (receipts/QUESTION-LOCK.json). The test counts only the first 15,000,000 reads of each run, so a run that stopped short is never counted (fact 6).

- Heterozygous donors: **15 of 159** (receipts/het-count-current.txt).
- Donors with enough allele reads for the test's own calculation: **15 of the 40 needed** (receipts/allele-balance-test.txt).
- No verdict. The gate is not met.
- The 26 runs that stopped short are not counted. At the observed rate of 15 in 159 (9.4%), they would add about 2 or 3 heterozygous donors. Re-running them does not reach 40 by itself. Reaching 40 takes more donors from a tissue that transcribes SRL. GEUVADIS (below) showed that lymphoblastoid cells do not, so the next cohort is genotyped skeletal muscle or heart RNA-seq.

## Verified facts, with receipts

1. **Public donor cohorts for this test exist.** Four ENA studies cited by the conjecture hold 184 donors and 190 runs of human RNA-seq from heart and skeletal muscle: SRP602591 (58 donors, muscle), SRP526608 (48), SRP439857 (35 by sample accession), SRP614107 (43, left ventricle, dilated cardiomyopathy and LVAD). All four are RNA-seq only, with no genotype runs. (receipts/cohort-summary.tsv, receipts/ena/)
2. **An earlier data-wall claim in this session was wrong.** About 105 keyword searches of GEO, BioProject and ArrayExpress did not return these donors. ENA's study-accession search did. (receipts/doubt-board.txt, DOUBT 4)
3. **Genotype cannot come from these studies.** The alleles have to be called from the reads themselves. (receipts/doubt-board.txt, DOUBT 2)
4. **The population frequency.** gnomAD exomes, via Ensembl: five C at 54.3% overall, 51.5% non-Finnish European, 25.8% African, 72.5% East Asian. (receipts/gnomad-frequencies.txt, receipts/ensembl-rs58255304-populations.json)
5. **The counting method.** A read counts when it contains the 20-mer to the left and the 12-mer to the right of the C-tract, in either orientation. The run length between them is recorded. Each run is read to its first 15,000,000 reads, a limit adopted to fit the download window. (receipts/netcup/count3.py, receipts/netcup/anchors2.txt)
6. **Stream audit: every run accounted for.** Each run's counted reads are compared with its ENA read count (receipts/ena/filereport-*.tsv). 164 runs reached the cap. 26 stopped early: 9 returned no reads, and the rest returned up to about 13 million. Their ENA read counts have a median of 57 million, so they were cut short, not small. They are not counted anywhere. (receipts/stream-audit.tsv, receipts/stream-audit-summary.txt, code/stream_audit.py)
7. **Scripts count full-depth runs only.** The heterozygote and allele-balance scripts filter by read count, and every result receipt in this folder was produced by the current scripts.
8. **The evaluator needs one row per donor.** Summary statistics (eQTL tables) cannot be the case table, so that route is closed. (receipts/evaluator-input-rules.txt)
9. **Candidate donor cohorts were checked.** A dbGaP-derived adult heart cohort (PRJNA1014560, 49 heart runs) has no FASTQ in ENA and is controlled-access, so it is not used. Fetal, replicate-based and small cohorts are not used either. The full list and reasons are in receipts/candidate-cohorts-checked.tsv.
10. **The OracleHope state.** Question ask_a7960482ebb3 is proposed, with an installed patient contract and hypothesis hyp_b9b765f74e1f, which is waiting for a cohort. The registered hypothesis measures long-form share by genotype group, which these read counts do not measure. (receipts/oraclehope-server-state.txt)
11. **The receipts replay.** `code/replay_all.py` reruns every printed receipt from the frozen inputs. 8 of 8 match (see Replay below).
12. **The expression control.** The same exon-2 anchors read SRL in 161 of 164 full-depth muscle and heart runs (median 170.5 per run) and in 0 of 46 full-depth GEUVADIS lymphoblastoid runs, which also carry 0 allele reads across 19 heterozygous donors (receipts/geuvadis/expression-control.txt, code/geuvadis_expression_control.py).

## A second pre-registered cohort: GEUVADIS (locked, counted, NOT TESTABLE: SRL is silent in lymphoblastoid cells)

GEUVADIS (ENA PRJEB3366) holds 667 runs of paired-end RNA-seq from 464 lymphoblastoid cell lines, from 1000 Genomes individuals. Their genotypes at rs58255304 are read from the 1000 Genomes Phase 3 record: 205 are heterozygous, 100 are homozygous five-C, 142 are homozygous four-C, and 17 have no 1000 Genomes record (receipts/geuvadis-donor-genotypes.tsv). The 1000 Genomes Phase 3 record for rs58255304 lists the five-C allele at 50.2% of chromosomes (receipts/ensembl-rs58255304-populations.json), so heterozygotes can be called from genotype, not only from reads. The ENA record and its embargo history are in receipts/ena/geuvadis-PRJEB3366-study-record.tsv. The run list is the public ENA filereport for PRJEB3366, pinned by sha256 (c0de14fc694d79a6a6c2b79f8f7923fbfad429eeb5d045e1db102f93acfe8e11) in the lock. It is in the vault gzipped (receipts/ena/geuvadis-PRJEB3366-filereport.tsv.gz, because the guard caps plain tables at 500 rows), and its uncompressed bytes hash to that pin. The raw Ensembl genotype record the donor classes came from (3,009 genotypes) is receipts/ensembl-rs58255304-genotypes-raw.json.

The addendum is locked in receipts/GEUVADIS-ADDENDUM-LOCK.json (sha256 7e5414047f9a02e9f847e36e1f35013ab7b29a47e7f27debf76bd11266627de0), and it was locked before any GEUVADIS read was counted. It uses the same counting rule and the same pass line as the question lock, and it has its own 40-donor gate. It is judged on its own, its verdict is reported beside the question-lock result, and it is never pooled into it.

The lock's expression gate was amended before counting, as amendment_1 in the lock. The published RPKM table could not be retrieved, so the gate reads SRL exon-2 reads from the same reads: the median across donors must be at least 10 per donor, in the first 15,000,000 read-1 records of each run.

### The result

Counting ran on Netcup on 2026-12-20, reading the first 15,000,000 read-1 records of each run (the full set is 1.25 TB of FASTQ, and only that prefix is read). The operator stopped it after 46 donors were counted at full depth. Fourteen more runs stopped short of full depth and are not counted. The other 607 were not reached. (receipts/geuvadis/expression-control.txt)

| Cohort | Tissue | Full-depth runs | Runs with any SRL exon-2 read | Median exon-2 reads per run | Tract-spanning allele reads |
|---|---|---|---|---|---|
| Question lock (4 ENA studies) | skeletal muscle, heart | 164 | **161** | **170.5** | 1,969 |
| GEUVADIS | lymphoblastoid cell lines | 46 | **0** | **0** | **0** |

The 46 GEUVADIS donors include 19 heterozygotes, 10 homozygous five-C, 15 homozygous four-C, and 2 with no 1000 Genomes record. Every one of them has zero allele reads. The same counter, with the same anchors and the same depth, finds SRL in 98% of muscle and heart runs, so the zeros measure the cells, not the method. **SRL is not transcribed at a detectable level in lymphoblastoid cells.**

**The verdict the lock prescribes.** The expression gate (median of at least 10 exon-2 reads per counted donor) reads a median of 0 and fails. The lock's rule for that case is NOT TESTABLE, reported with the measured median and no verdict on the conjecture. Counting the other 607 runs could not have saved the gate: with 46 zeros already in hand, at least 334 of the remaining 621 runs would each have needed 10 or more exon-2 reads from a gene that gave none in 46.

**What this settles for the conjecture.** The allele-balance test needs a tissue that makes SRL transcripts. Blood-derived cell lines, the largest public resource with matched genotypes, cannot carry it. Muscle and heart can: that is where the question-lock cohort's 1,969 allele reads come from. A genotyped muscle or heart RNA cohort is the cohort that finishes this test.

**How it ran, in full.** The counter wrote its results to the question-lock folder while the wrapper looked in its own folder. The first 29 results were moved across byte for byte, never recounted, and the wrapper was fixed. Seven queue lines skipped during that fix and eight byte-capped short runs were queued again when the operator called the stop. Every script, list, log and result from both server batches is in receipts/server-final/: 486 files, each verified against the server by sha256 (receipts/server-final.sha256) before the server copies were deleted.

## Doubt board (receipts/doubt-board.txt)

- DOUBT 1, summary-level eQTL data could test it: smashed (fact 8).
- DOUBT 2, the cited studies carry genotypes: true (fact 3).
- DOUBT 3, allele balance in heterozygotes can test the claim with at least 40 heterozygous donors: running. Current count is 15 of the 40 needed.
- DOUBT 4, the earlier data-wall claim was a search failure: true (fact 2).
- DOUBT 5, the discordance is a counting artefact of the right-flank rule: smashed for that rule. The left-anchor count agrees within each study (the split table). Alignment-based counting is not yet run.
- DOUBT 6, the study split is a platform effect: smashed. Two NovaSeq 6000 cDNA studies differ about nine-fold.
- DOUBT 7, one donor or one study drives the pooled result: smashed. Leave-one-donor ranges stay separated (fact 4 of the split), and the chi-square across studies is p = 2.2 x 10^-17.
- DOUBT 8, the GEUVADIS cohort can reach the 40-donor gate in lymphoblastoid cells: smashed. 0 of 46 counted donors carry SRL exon-2 reads or allele reads, against 161 of 164 muscle and heart runs (fact 12). The expression gate fails and the addendum is NOT TESTABLE by the lock's rule.

## What comes next

1. **The batch.** The Netcup re-run is finished: 164 of 190 runs at full depth. The 26 short runs (9 with no reads at all) stay uncounted. At the observed heterozygote rate they add about 2 or 3 donors (see the test section).
2. **The discordance.** Its cause, biology or counting, is not settled. Settling checks: alignment-based counting; a donor's DNA genotype alongside their RNA reads from muscle or heart (GEUVADIS showed that lymphoblastoid cells carry no SRL reads); joining each donor's sample metadata to the counts.
3. **The long-form share claim** (the registered hypothesis) needs isoform-level counts. This method does not yet produce them.
4. **The QRS claim** needs a cohort with ECG data. None of the public sources here contains one.
5. **The GEUVADIS addendum is closed: NOT TESTABLE.** SRL is silent in lymphoblastoid cells (0 of 46 donors, median 0 exon-2 reads). The next cohort for the 40-donor test is genotyped RNA-seq from skeletal muscle or heart, the tissues where this counter already reads SRL in 161 of 164 runs.

## Replay

- `receipts/` holds every input and output named above.
- `code/replay_all.py` reruns every printed receipt from the frozen inputs and reports MATCH or DIFF for each. It restores any file a script writes, so replay never changes the committed receipts. Result at this snapshot: 8 of 8 MATCH.
- `code/geuvadis_expression_control.py` gives the expression control and the final GEUVADIS count (receipts/geuvadis/expression-control.txt), read from the server archive in receipts/server-final/.
- The binomial and exact-test helpers compute in log space. The earlier formula overflowed a float past about 1,000 reads. At the earlier 777-read sample, the new and old values agree to 4 x 10^-13 relative, and the 66-of-777 p-value still reads 7.43 x 10^-163.
- `code/stream_audit.py` gives the per-run accounting (receipts/stream-audit.tsv).
- `code/discordance_test.py` reproduces the discordance test from `receipts/netcup/res/`.
- `code/study_breakdown.py` reproduces the per-study split and the donor calls.
- `code/heterogeneity_and_donors.py` writes the donor table, the chi-square and the leave-one-donor ranges.
- `code/run_audit.py` reproduces the run audit (one row per run).
- `code/het_count.py` gives the heterozygote count, and `code/analyze_allele_balance.py` applies the pre-registered test once there are at least 40 heterozygous donors.
- The batch ran on a Netcup server, which is not part of this vault. Its inputs are the run list (receipts/netcup/runs.tsv), the counter (receipts/netcup/count3.py), the anchors (receipts/netcup/anchors2.txt), and the wrappers that ran it: receipts/netcup/one.sh, one2.sh, redo3.sh, one5.sh and redo6.sh, with their logs (redo3.log, redo6.log). The complete server state of both batches, every script, list, log and result (486 files, sha256-verified against the server before it was cleaned), is in receipts/server-final/doubt-srl/ and receipts/server-final/doubt-srl-geuv/, with the hash list in receipts/server-final.sha256.

## Session record

`receipts/session-record.md` records the model (claude-haiku-5-5), the context window at the time of reading (627,899 of 1,000,000 tokens, 63%), this session's share of the weekly plan (under 1%, the account's 2% meter includes other sessions), and the measured work time from the session transcript (2.27 active hours of 2.64 wall clock, an upper bound on active time). Cumulative billed tokens are not reported by any tool in the session and are not estimated there.
