# Materials Synthesis Stability Audit

**r²SCAN re-audit of off-hull byproduct phases in 80,806 LLM-mined solid-state synthesis recipes**

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25263018.svg)](https://doi.org/10.5281/zenodo.25263018)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Python 3](https://img.shields.io/badge/python-3-blue.svg)](https://www.python.org/)

**Archived release (v1.0.0):** Zenodo DOI [10.5281/zenodo.25263018](https://doi.org/10.5281/zenodo.25263018)

## Overview

This repository audits the thermodynamic out-of-equilibrium (off-hull) impurity claim in the 2025 Scientific Data dataset:

> Lee, S., Cruse, K., Baibakova, V., Ceder, G., Jain, A. “Text-mined dataset of solid-state syntheses with impurity phases using Large Language Model.” *Scientific Data* **12**, 1969 (2025). DOI: [10.1038/s41597-025-06222-y](https://doi.org/10.1038/s41597-025-06222-y). Dataset: [10.6084/m9.figshare.30423274](https://doi.org/10.6084/m9.figshare.30423274) (v1). Upstream repo: [slee-lab/solid-state-recipes-with-impurity](https://github.com/slee-lab/solid-state-recipes-with-impurity).

The dataset contains **80,806** solid-state synthesis recipes. After exact-duplicate removal, **80,441** unique recipes remain, of which **18,808 (23.4%)** report impurity phases. The original paper maps reactions to Materials Project (MP) energies above hull (`E_hull`) and reports that about **15%** of reactions contain an impurity with a higher `E_hull` than the target. That observation has been treated as a thermodynamic paradox.

This audit rechecks the paradox against current MP OPTIMADE **pure r²SCAN** energies. No new DFT calculation was run. A second, forensic stage traces each surviving residual to its source synthesis paper, experimental phase diagram, and MP structure.

> **Bottom line:** Of the **180** off-hull records with complete pure-r²SCAN coverage, **172 resolve to ≤ 0.05 eV/atom** (11 of them flip negative, meaning the byproduct is more stable than the target). The remaining **8** are fully explained by missing or higher-energy MP ground states, r²SCAN hull errors on experimentally stable phases, a genuine high-temperature phase, a high-pressure study, or incomplete-reaction and extraction context. **No unexplained kinetic traps remain.** The 15% paradox is predominantly a scheme, phase-boundary, polymorphism, and context artifact — not evidence that 15% of solid-state reactions make thermodynamically forbidden products.

## Key results

| Outcome under current MP pure r²SCAN | Records |
|---|---:|
| Fully covered off-hull records | **180** |
| r²SCAN gap ≤ 0.05 eV/atom | **172** |
| — 0 to 0.05 eV/atom | 161 |
| — negative (byproduct more stable than target) | 11 |
| r²SCAN gap > 0.05 eV/atom | **8** |
| Embedded gap > 0.05 eV/atom before r²SCAN re-check | 16 |
| — resolved to ≤ 0.05 eV/atom under pure r²SCAN | 9 |
| — remain > 0.05 eV/atom under pure r²SCAN | 7 |
| — embedded gap ≤ 0.05 that rises above 0.05 under pure r²SCAN | 1 (`Mg2Si → Mg9Si5`) |

The gap is defined as `min_i E_hull(byproduct_i) − E_hull(target)` in eV/atom. A positive gap means the byproduct is less stable than the target. The 0.05 eV/atom value is a **screening cutoff**, not a sharp physical phase boundary.

### Audit funnel

- **80,806** raw recipes → **80,441** unique recipes → **18,808** unique impure recipes.
- **4,831** impure records have mapped MP target and byproduct hull values.
- **659** records have all mapped byproducts less stable than the target under the dataset's embedded hull values (minimum gap > 0.001 eV/atom).
- **656** of those records are in the re-audit table (3 target MP IDs were absent from the MP cache).
- **180 of 656** have complete pure-r²SCAN coverage for the target and all mapped byproducts; **476** do not.
- Among the 656 re-audit records, **122** have embedded gap > 0.05 eV/atom and **42** have embedded gap > 0.10 eV/atom.

The full 180-record table is in [`data/audit_results_180.csv`](data/audit_results_180.csv). Summary counts and definitions are in [`data/legacy_off_hull_summary.csv`](data/legacy_off_hull_summary.csv).

## Provenance of the embedded hull values

The original dataset stores `mp_eabovehull`. These values are sometimes called “legacy GGA/GGA+U,” but a checked random sample of **50 mapped MP phases** shows that the stored field actually matches:

| Live MP scheme | Matches | Rate |
|---|---:|---:|
| `gga_gga+u_r2scan` (mixed compatibility) | 50 / 50 | 100% |
| pure `gga_gga+u` | 44 / 50 | 88% |
| pure `r2scan` (where available) | 24 / 28 | 85.7% |

This is a provenance correction. For **7 of the 8 residuals**, the embedded byproduct hull value already equals live pure r²SCAN. Only `Mg2Si → Mg9Si5` changes between the embedded value (0.040995 eV/atom) and pure r²SCAN (0.068388 eV/atom). The pure-r²SCAN gaps and the **172 / 180** resolution count are unchanged. For continuity, the CSV column is still named `legacy_gga_hull`; read it as the embedded MP mixed-compatibility value.

## The 8 residual anomalies — forensic classification

All eight residuals were traced to their source papers and experimental phase diagrams. The complete 456-line report is [`EIGHT_RESIDUAL_ANOMALIES_STUDY.md`](EIGHT_RESIDUAL_ANOMALIES_STUDY.md). The machine-readable classification is in [`data/forensic_classification_8.csv`](data/forensic_classification_8.csv).

| Target → byproduct | MP IDs (target / byproduct) | r²SCAN gap (eV/atom) | Primary class | Explanation | Confidence |
|---|---|---:|---|---|---|
| MnB → Mn2B | mp-8365 / mp-20318 | 0.098453 | **A2** | Experimental Mn2B is stable. MP stores only the tI12 polymorph and omits the lower-energy oF48 ground state. A deliberate +3 wt% Mn excess explains the <3 wt% Mn2B. | High |
| Mg2Si → Mg9Si5 | mp-1367 / mp-542854 | 0.068388 | **D** | High-pressure DAC / large-volume-press study above ~3 GPa and ~970 K. Mg9Si5 reverts to Mg2Si + Si above 530 K at 1 atm. Extraction omitted pressure. | High |
| CrB → Cr2B | mp-1080664 / mp-15809 | 0.067170 | **A2** | Cr2B (Fddd) is an equilibrium Cr–B phase. r²SCAN places both Cr2B entries ~0.067 eV/atom above hull while GGA places them on the hull. Cr2B is a 700–800 °C transient; the 850 °C product is reported high-purity CrB. | High (DFT); medium (850 °C purity) |
| Cr2AlC → Cr2Al + C | mp-9956 / mp-1699 | 0.060024 | **D** | Cr2Al + carbon appear in the 1100–1300 °C pressureless-sintering intermediate stage; the paper obtains pure Cr2AlC at 1400 °C. Extraction merged low-temperature intermediates with the 1250/1400 °C conditions. Stable AlCr2 is also +0.105 eV/atom under r²SCAN vs 0 under GGA (A2). | High |
| TiCoSb → CoSb | mp-5967 / mp-2644 | 0.059709 | **A2** | NiAs-type CoSb is stable; r²SCAN gives +0.060 vs GGA 0. The 1-min microwave sample contains ~10 mol% CoSb in Ti-deficient regions; the arc-melted and 8-day annealed sample is single phase (B). | High |
| CrSi2 → Cr5Si3 + Cr | mp-8937 / mp-7506 | 0.054737 | **B** | Incomplete 100 h high-energy ball milling: 65.1% CrSi2, 27.2% Cr5Si3, 7.7% Cr. MP also uses tetragonal C11b instead of experimental C40 CrSi2; using C40 reduces the gap from 0.0547 to 0.0334 eV/atom (A2). | High |
| Mn3B4 → MnB2 | mp-10118 / mp-585 | 0.051156 | **A1** | MnB2 is a high-temperature Mn–B phase (synthesized above ~1100 °C at 1 atm). HPHT synthesis at 5 GPa, 1750 K, 20 min from Mn:B = 1:2 leaves MnB2 intermediate; pressure and temperature were omitted by extraction. | High (mechanism); medium (label) |
| CoTi → Co2Ti + Ti | mp-823 / mp-695 | 0.050516 | **A2** | Stable C15/C36 Co2Ti are +0.051–0.052 eV/atom above hull under r²SCAN vs GGA +0.003–0.006. Co2Ti + Ti arise from incomplete self-propagating high-temperature synthesis conversion and segregation (B). | High (DFT); medium (extraction) |

### Class legend

- **A1** — finite-temperature stabilization of a genuine high-temperature phase (0 K DFT artifact).
- **A2** — 0 K DFT/functional or MP-polymorph/hull error on an experimentally stable phase.
- **B** — kinetic trapping / incomplete-reaction intermediate.
- **C** — volatility / stoichiometric drift.
- **D** — literature text-mining / extraction or context artifact.

**Primary-class totals:** A1 = 1, A2 = 4, B = 1, C = 0, D = 2.  
**All secondary drivers:** A = 7, B = 6, C = 2, D = 8. No pair has volatility/stoichiometric loss as its primary cause. Deliberate Mn excess in MnB and 15% excess Al in Cr2AlC are secondary chemistry/mitigation factors.

### Why the 15% paradox is resolved

A positive 0 K `E_hull` for a byproduct is a **screening flag**, not proof that the phase is physically impossible. A gap of 0.05–0.10 eV/atom is comparable to known DFT functional and polymorph errors and to finite-temperature entropy terms at synthesis temperatures. The covered re-audit shows:

1. **Most of the flagged gap disappears under pure r²SCAN** — 172 of 180 records fall to ≤ 0.05 eV/atom, including 11 where the byproduct becomes more stable than the target.
2. **The eight surviving cases are not unexplained kinetic mysteries.** They reduce to four known effects: MP polymorph/functional errors on stable phases (5 primary A1/A2 cases), kinetic incomplete reaction in one ball-milled sample (CrSi2), and two extraction/context artifacts where high pressure or a low-temperature intermediate was separated from its experimental condition.
3. **Coverage must be stated honestly.** This reclassification covers the 180 records with complete pure-r²SCAN data, not all 18,808 impure recipes. Of the 656 off-hull re-audit records, 476 have incomplete pure-r²SCAN coverage.

## Repository layout

```text
.
├── README.md
├── EIGHT_RESIDUAL_ANOMALIES_STUDY.md
├── CITATION.cff
├── LICENSE
├── .gitignore
├── run_audit.py
├── requirements.txt
└── data
    ├── audit_results_180.csv
    ├── forensic_classification_8.csv
    └── legacy_off_hull_summary.csv
```

### Data files

| File | Rows | Description |
|---|---:|---|
| `data/audit_results_180.csv` | 180 | Fully r²SCAN-covered off-hull records. Columns: `recipe_doi`, `target`, `byproduct`, `mp_id`, `legacy_gga_hull`, `r2scan_hull`, `delta`, `status`. Residual records are sorted first. |
| `data/forensic_classification_8.csv` | 8 | One row per residual pair: primary class, subclass, secondary mechanisms, confidence, source DOI, and one-line verdict. |
| `data/legacy_off_hull_summary.csv` | 21 | Audit funnel, threshold counts, and provenance-check counts with a basis note for each metric. |

For rows with multiple byproducts, `mp_id` lists the target first, then each byproduct in the same order as the `byproduct` field. The gap columns use the minimum gap among the mapped byproducts (the least-stable byproduct closest to the target).

### Audit script

`run_audit.py` is a compact 40-line verifier. It checks the packaged 180-record table offline in under one second. With `--live`, it re-queries MP OPTIMADE in five batches and verifies all 180 gaps against live pure-r²SCAN values.

```bash
git clone https://github.com/DavidAtanoff/materials-synthesis-stability-audit.git
cd materials-synthesis-stability-audit
python -m pip install -r requirements.txt

python run_audit.py          # offline check of the packaged table
python run_audit.py --live   # live MP OPTIMADE re-query (179 unique MP IDs)
```

Expected offline output:

```text
records=180  <=0.05=172  >0.05=8  negative=11
residual >0.05 eV/atom:
... eight rows ...
OK
```

Live mode ends with:

```text
live MP OPTIMADE recheck passed: 179 MP IDs, 180 records, max abs diff 5.0e-07 eV/atom
OK
```

## Method summary

1. **Source data.** Used the Figshare v1 file (MD5 `2cca759682be4689e7d0d3d882d12909`, identical to the GitHub copy) and the audit mapping tables. Of the 4,831 impure records with mapped MP target and byproduct hull values, 659 had all mapped byproducts less stable than the target under the embedded hull (minimum gap > 0.001 eV/atom). Three target MP IDs were not returned by the MP cache, leaving 656 records in the re-audit table.
2. **Live MP query.** Queried the MP OPTIMADE endpoint `https://optimade.materialsproject.org/v1/structures` for all 10,515 mapped MP IDs. 10,435 were returned. Pure `r2scan` values exist for 5,433 of 10,435 phases (52.1%).
3. **Gap calculation.** For each record with complete pure-r²SCAN coverage for the target and all mapped byproducts, compute `min_i E_hull_r2scan(byproduct_i) − E_hull_r2scan(target)`. The embedded gap uses the same formula with the stored dataset hull values.
4. **Screening cutoff.** Flag records above 0.05 eV/atom for follow-up. Then test each residual against experimental phase diagrams, polymorph structures, synthesis parameters, volatility, kinetics, and extracted text.

The forensic report is self-contained except for record IDs that refer to the external Figshare dataset. It includes per-pair synthesis conditions (temperature, time, precursors, atmosphere), experimental phase status, explicit tests of high-temperature entropy, volatility, kinetic trapping, and extraction error, plus 20 references. Where full texts were paywalled, the report identifies the limitation and bases its verdict on abstracts, accessible sections, and secondary phase-diagram assessments.

## Important correction: `Li4P2S6` is not one of the eight

`Li4P2S6` (reduced formula `Li2PS3`, MP ID `mp-38200`) has no pure-r²SCAN stability entry in MP OPTIMADE. It appears as a byproduct in 10 records of the 656-record re-audit table (8 × `Li7P3S11`, 1 × `Li10GeP2S12`, 1 × `Li6PS5Cl`), but none can be classified under pure r²SCAN. It remains an **unresolved legacy-GGA family**, not one of the eight r²SCAN residuals.

## Limitations

- r²SCAN values are static 0 K MP entries. They do not resolve finite-temperature free energies, configurational entropy, kinetics, or off-stoichiometry. The forensic report supplies phase-diagram and kinetic context for the eight residuals.
- Only 180 of 656 off-hull re-audit records have complete pure-r²SCAN coverage. About 70% of the re-audit table is not reclassified here.
- A pure r²SCAN hull can omit competing phases or polymorphs that lack r²SCAN calculations (for example, oF48 Mn2B is absent; experimental C40 CrSi2 is present but lies 0.021 eV/atom above the tetragonal MP ground state).
- The stored dataset hull values match MP mixed `gga_gga+u_r2scan` compatibility in the 50-phase provenance check, not pure GGA despite the legacy column name.
- The 0.05 eV/atom threshold is a screening choice; gaps near the threshold are not sharp physical boundaries (CoTi → Co2Ti is 0.0505; Mn3B4 → MnB2 is 0.0512).
- Text-mined impurity labels and formula/MP mappings can contain errors (for example, Cr2AlC low-temperature intermediates merged with the 1400 °C product; Mg2Si and Mn3B4 lack pressure; CrSi2 lacks the 100 h milling condition).
- No experimental synthesis or new DFT calculation was performed.

## Citation

If you use this audit, please cite the archived release and the original dataset paper:

> Atanoff, D. (2026). *Materials Synthesis Stability Audit: r2SCAN re-audit of solid-state synthesis byproduct anomalies* (Version 1.0.0) [Computer software]. Zenodo. https://doi.org/10.5281/zenodo.25263018
>
> Lee, S., Cruse, K., Baibakova, V., Ceder, G., Jain, A. “Text-mined dataset of solid-state syntheses with impurity phases using Large Language Model.” *Scientific Data* **12**, 1969 (2025). DOI: `10.1038/s41597-025-06222-y`.

Machine-readable metadata is in [`CITATION.cff`](CITATION.cff).

## License

This repository is released under the [MIT License](LICENSE).
