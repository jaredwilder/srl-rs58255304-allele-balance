# SRL rs58255304: what public donor data can test, and what it has shown so far

**Status: open.** This vault freezes a working investigation of conjecture genome-gazing/281 (conjectures.claude.com/genome-gazing/281). It does not say the conjecture is true or false. The test that would decide it is pre-registered and has not yet produced a verdict.

## The claim under test

The conjecture says a common human frameshift at SRL (rs58255304, an extra G on the reverse strand, five C on the forward strand in GRCh38) reduces the long form of sarcalumenin in heart and skeletal muscle. It reports 58 heterozygotes in which the reference allele gives 0.39 times the long-form exon reads (CI 0.35-0.44), and a QRS shortening of 0.21 ms per reference copy. Those heterozygotes are the conjecture's own data. They are not in any public archive we could find.

Pre-registered test (receipts/QUESTION-LOCK.json): among public donors heterozygous at rs58255304, the reference-allele share of tract-spanning reads is below 0.5 by at least 0.1, with at least 40 heterozygous donors. Population statistics and the disputed haplotype are in receipts/gnomad-frequencies.txt.

## Verified facts, with receipts

1. **Public donor cohorts exist for this test.** Four ENA studies cited by the conjecture hold 184 donors and 190 runs of human RNA-seq from heart and skeletal muscle: SRP602591 (58 donors, muscle), SRP526608 (48), SRP439857 (35 by sample accession), SRP614107 (43, left ventricle, dilated cardiomyopathy and LVAD). All are RNA-seq only, with no genotype runs. (receipts/cohort-summary.tsv, receipts/ena/)

2. **The data wall stated earlier in this session was wrong.** About 105 keyword searches of GEO, BioProject and ArrayExpress did not return these donors. ENA's study-accession search did. The keyword search was the failure, not the archive. (receipts/doubt-board.txt, DOUBT 4)

3. **Genotype cannot come from these studies.** The reads themselves must be used to call alleles. (receipts/doubt-board.txt, DOUBT 2)

4. **The reference allele is common in population data.** gnomAD exomes (via Ensembl): five C at 54.3% overall, 51.5% in non-Finnish European, 25.8% in African, 72.5% in East Asian. A random sample should be about half heterozygous. (receipts/gnomad-frequencies.txt, receipts/ensembl-rs58255304-populations.json)

5. **The counting method.** A read is counted when it contains the left 20-mer and the right 12-mer flanking the C-tract, in either orientation, and the length of the run between them is recorded. The batch reads the first 15 million reads of each run (about a quarter of each file), a power limit adopted to fit the download window. (receipts/netcup/count3.py, receipts/netcup/anchors2.txt)

6. **The counts so far do not match expectation.** Across the first 15 completed runs (13 at full depth), four-C reads outnumber five-C reads by about 55 to 1 (165 against 3 in the first tally). Under the population frequency in point 4, the two should be close to even. This gap is unexplained. It is either a counting artefact, a read-level bias, or a property of these donors. The next test separates the first two: a left-anchor-only count that does not require the right flank. (receipts/all-runs.tsv, receipts/netcup/res/)

7. **Six runs were truncated** (1.2 to 9 million reads, not 15 million) when a stream dropped or a job was stopped. They were moved to a separate folder, not deleted, and queued for re-run. Truncated runs are excluded from every count in this vault.

8. **The loop's evaluator needs one row per donor.** Summary statistics (eQTL tables) cannot be the case table, so that route is closed. (receipts/evaluator-input-rules.txt)

9. **The OracleHope state.** Question ask_a7960482ebb3 is proposed, with an installed patient contract and hypothesis hyp_b9b765f74e1f, which is waiting for a cohort. The registered hypothesis measures long-form share by genotype group, which the read counts above do not yet measure. (receipts/oraclehope-server-state.txt)

## What is still open

- **The allele-balance test** needs at least 40 heterozygous donors with at least 10 allele reads. The batch is still running; no heterozygous donor has yet been called on a full-depth run. The heterozygote watch reports when it reaches 40.
- **The discordance in point 6** has to be explained or resolved before any count is interpreted.
- **The long-form share claim** (the registered hypothesis) needs isoform-level counts, which this method does not yet produce.
- **The QRS claim** needs a cohort with ECG data, which none of the public sources here contain.

## What this vault is not

- It is not evidence that the conjecture is true or false.
- It is not evidence about any patient.
- It is not a headline result. A null, an artefact, or a verdict would each be a result if it survives the checks above, and each would be filed on the finds ledger when it does.

## Replay

- `receipts/` holds every input and output named above.
- `code/analyze_allele_balance.py` reads the per-run TSVs and applies the pre-registered test.
- `code/het_count.py` gives the running heterozygote count.
- The batch itself ran on a Netcup server, which is not part of this vault. Its inputs are the run list (receipts/netcup/runs.tsv), the counter (receipts/netcup/count3.py), and the anchors (receipts/netcup/anchors2.txt).
