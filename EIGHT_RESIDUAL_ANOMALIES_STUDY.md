# Forensic study of the eight residual r²SCAN anomaly pairs in the 80,806-recipe solid-state synthesis dataset

**Study date:** 15 December 2026  
**Dataset:** Lee, S., Cruse, K., Baibakova, V., Ceder, G., Jain, A. “Text-mined dataset of solid-state syntheses with impurity phases using Large Language Model.” *Scientific Data* **12**, 1969 (2025). DOI `10.1038/s41597-025-06222-y`. Figshare record `10.6084/m9.figshare.30423274` (v1).  
**Scope:** forensic resolution of the 8 target→byproduct pairs that remained above the 0.05 eV/atom pure-r²SCAN gap cutoff in the 180-record re-audit. No new DFT calculation and no wet-lab synthesis were performed.  
**Public repository:** https://github.com/DavidAtanoff/materials-synthesis-stability-audit

---

## 1. Executive summary

The eight residual pairs are **not eight independent kinetic mysteries**. When each pair is traced to its original synthesis paper, experimental phase diagram, and the exact Materials Project (MP) structure used for the hull energy, every case resolves into a combination of four known effects:

1. **MP polymorph / r²SCAN hull errors on experimentally stable phases.** Six byproducts (Mn₂B, Cr₂B, AlCr₂, CoSb, Co₅Si₃-type Cr₅Si₃, Co₂Ti) are equilibrium phases in their binary/ternary systems, yet MP’s pure r²SCAN places them 0.050–0.105 eV/atom above the hull. In several cases MP either stores a non-experimental polymorph as the ground state (Mn₂B tI12 only; CrB tetragonal instead of Cmcm; CrSi₂ tetragonal C11b instead of hexagonal C40) or retains an old GGA hull that the r²SCAN functional destabilizes (AlCr₂, CoSb, Co₂Ti, Cr₂B).
2. **A genuine high-temperature phase.** MnB₂ is a textbook high-temperature Mn–B phase (only synthesized above ~1100 °C at ambient pressure; MP 0 K r²SCAN already puts it +0.069 eV/atom above the hull). Its appearance in a 1750 K HPHT Mn₃B₄ synthesis is expected, and a short 20 min hold explains why it remains.
3. **A high-pressure phase mis-compared to an ambient 0 K hull.** The Mg₂Si→Mg₉Si₅ record comes from a laser-heated diamond-anvil/large-volume-press study; Mg₉Si₅ is produced by decomposition of Mg₂Si under pressure and is unstable back to Mg₂Si + Si above 530 K at 1 atm. The extraction dropped the pressure context.
4. **Extraction linking a low-temperature intermediate to a high-temperature condition.** The Cr₂AlC record’s `Cr₂Al + carbon` impurity is reported in the 1100–1300 °C pressureless-sintering intermediate stage; the paper obtains phase-pure Cr₂AlC at 1400 °C. The extraction collapsed the temperature series into a single record with 1250/1400 °C conditions.

No pair requires a new, unknown physical mechanism. In particular, **volatility/stoichiometric loss (C) is not the primary cause of any of the eight residual discrepancies**, although deliberate excess Mn in the MnB paper and excess Al in the Cr₂AlC paper are part of the sample chemistry. Kinetic trapping/intermediate (B) is a real secondary driver in four cases (CrSi₂ ball milling, TiCoSb microwave synthesis, CoTi SHS, and Mn₃B₄ HPHT short hold) but does not by itself explain the r²SCAN gap above 0.05 eV/atom.

### Classification table (primary + secondary)

The table keeps the requested four classes and expands **A** into two sub-mechanisms so that genuinely finite-T phases are not confused with 0 K DFT/method errors:

- **A1** — finite-temperature (phonon/entropic) stabilization of a high-temperature phase; 0 K DFT artifact.
- **A2** — 0 K DFT/functional or MP-polymorph/hull error on a phase that is experimentally stable at ambient or synthesis conditions.
- **B** — kinetic trapping / fast-diffusion or incomplete-reaction intermediate.
- **C** — volatility / stoichiometric drift (including deliberate excess/compensation).
- **D** — literature text-mining / extraction/context artifact.

| # | Target → byproduct | MP IDs (target / byproduct) | r²SCAN gap (eV/atom) | Primary class | Secondary drivers | One-line physical verdict | Confidence |
|---|---|---|---:|---|---|---|---|
| 1 | MnB → Mn₂B | mp-8365 / mp-20318 | 0.0985 | **A2** | C (deliberate +3 wt% Mn), D (excess omitted) | Experimental Mn₂B is stable; MP has only the tI12 polymorph and omits the oF48 ground state (−0.41 eV/atom lower in the literature). The <3 wt% Mn₂B impurity is driven by the Mn-rich charge used to compensate Mn evaporation. | High |
| 2 | Mg₂Si → Mg₉Si₅ | mp-1367 / mp-542854 | 0.0684 | **D** | A-type high-P phase boundary (not entropy) | High-pressure laser-heated DAC/large-volume-press study; Mg₉Si₅ is stabilized above ~3 GPa and ~970 K and reverts to Mg₂Si + Si above 530 K at 1 atm. Extraction omitted pressure. | High |
| 3 | CrB → Cr₂B | mp-1080664 / mp-15809 | 0.0672 | **A2** | D/B (Cr₂B is a 700–800 °C transient; record uses 850 °C) | Cr₂B (Fddd, oF48) is an equilibrium Cr–B phase; MP r²SCAN places both Cr₂B entries ~0.067 above hull while GGA puts them on the hull. The paper reports high-purity CrB at 850 °C; Cr₂B is seen at 700–800 °C. | High (DFT); medium (exact 850 °C phase purity) |
| 4 | Cr₂AlC → Cr₂Al + C | mp-9956 / mp-1699 | 0.0600 | **D** | A2 (AlCr₂ stable; r²SCAN +0.105 vs GGA 0), B (intermediate) | Paper’s 1100–1300 °C PLS products contain Cr₂Al + carbon; at 1400 °C the product is pure Cr₂AlC. Extraction merged the low-T intermediates with the 1250/1400 °C conditions. | High |
| 5 | TiCoSb → CoSb | mp-5967 / mp-2644 | 0.0597 | **A2** | B (1-min microwave incomplete reaction/local Ti deficiency), D (condition conflation) | CoSb (NiAs-type) is a stable Co–Sb compound; r²SCAN +0.060 above hull vs GGA 0. The microwave sample contains ~10 mol% CoSb in Ti-deficient segregated regions; the arc-melted/annealed sample is single phase. | High |
| 6 | CrSi₂ → Cr₅Si₃ + Cr | mp-8937 / mp-7506 | 0.0547 | **B** | A2 (MP uses tetragonal C11b CrSi₂; experimental C40 target reduces gap to 0.0334), D (100 h CrSi₂ step missing) | After 100 h HEBM the nominal CrSi₂ powder is 65.1% CrSi₂ + 27.2% Cr₅Si₃ + 7.7% Cr. Cr₅Si₃ is an equilibrium Cr–Si phase; incomplete mechanical alloying traps the intermediate. Using experimental C40 CrSi₂ as target lowers the gap below 0.05. | High |
| 7 | Mn₃B₄ → MnB₂ | mp-10118 / mp-585 | 0.0512 | **A1** | B (20 min short hold leaves MnB₂ intermediate), D (pressure/T omitted) | MnB₂ is a high-temperature Mn–B phase (only synthesized >1100 °C at 1 atm); Mn₃B₄ was made by HPHT at 5 GPa, 1750 K, 20 min from Mn:B = 1:2. MnB₂ is the expected high-T intermediate; short hold leaves it unconverted. | High |
| 8 | CoTi → Co₂Ti + Ti | mp-823 / mp-695 | 0.0505 | **A2** | B (incomplete SHS: Co-rich Co₂Ti + Ti-rich residual), D (combustion T not extracted) | Co₂Ti C15/C36 are stable Co–Ti Laves phases; both MP r²SCAN entries are +0.051–0.052 above hull while GGA is +0.003–0.006. Co₂Ti + residual Ti arise from incomplete SHS conversion despite 200 °C preheating. | High (DFT); medium (extraction link) |

**Primary-class totals:** A1 = 1, A2 = 4, B = 1, D = 2, C = 0.  
**Any involvement (primary or secondary):** A = 7 (MnB, CrB, Cr₂AlC, TiCoSb, CrSi₂, Mn₃B₄, CoTi), B = 6 (CrB, Cr₂AlC, TiCoSb, CrSi₂, Mn₃B₄, CoTi), C = 2 (MnB excess Mn; Cr₂AlC excess Al as compensation), D = 8 (all records have at least one extraction/context limitation, though for several it is minor).

---

## 2. Data, methods, and an important provenance correction

### 2.1 Source records and live MP queries

The eight records are IDs **8240, 4054, 12577, 7746, 12677, 10086, 13737, 10216** in `data/raw/SS_rxns_80806.json.gz`. For every target/byproduct MP ID we queried live OPTIMADE (`https://optimade.materialsproject.org/v1/structures`, field `_mp_stability`) on 15 December 2026, and we retrieved the structure to check its space group and polymorph with pymatgen/spglib. We also checked all MP entries with the same reduced formula to see whether a lower-energy experimental polymorph was omitted.

### 2.2 The embedded dataset values are MP mixed `gga_gga+u_r2scan`, not pure GGA

The stored dataset hull values have been described as “legacy GGA/GGA+U.” A checked random sample of **50 mapped MP phases** shows that the stored `mp_eabovehull` field matches:

- MP live **`gga_gga+u_r2scan` mixed compatibility** in **50/50 cases (100%)** within 10⁻⁶ eV/atom;
- pure **`gga_gga+u`** in **44/50 cases (88%)**;
- pure **`r2scan`** in **24/28 cases (85.7%)** where pure r²SCAN exists.

For the eight residual pairs the consequence is concrete: **seven of the eight stored/embedded byproduct hull values equal the live pure-r²SCAN value to machine precision** (table below). Only Mg₂Si→Mg₉Si₅ changes between the embedded value (0.040995, equal to GGA/mixed) and pure r²SCAN (0.068388). Thus:

- The **pure-r²SCAN gaps and the 172/180 resolution count are unchanged**.
- Statements about “legacy GGA vs r²SCAN” must be read carefully: for 7 of the 8 residuals there is **no change between the embedded value and pure r²SCAN**; those seven are already r²SCAN results in the stored data. The real change in the dataset’s stored values relative to pure GGA is largest for AlCr₂ (GGA 0 → embedded/r²SCAN 0.1048), Co₂Ti (GGA 0.0056 → 0.0505), CoSb (0 → 0.0597), Mn₂B (0 → 0.0985), and Cr₂B (0.0009 → 0.0672).
- **Table interpretation:** the table column **`legacy_gga_hull` is the embedded MP mixed-compatibility value** rather than pure GGA. This is a provenance correction, not a change to the eight gaps.

### 2.3 Why a 0 K hull can misrank an experimentally observed phase

At 0 K a phase with positive energy above the hull is predicted to decompose into the hull phases. A small gap (0.05–0.10 eV/atom) is much smaller than typical DFT functional/polymorph errors and is within the range that finite-temperature phonon or configurational entropy can shift (compare k_BT = 0.129 eV at 1500 K; an entropy difference of ~0.3–1 k_B/atom gives TΔS ≈ 0.04–0.13 eV/atom at 1500 K). Therefore, a residual above 0.05 eV/atom is a **screening flag**, not proof of metastability. The forensic task is to determine which side of that flag is wrong: the 0 K DFT/MP structure, the finite-T/P phase boundary, the synthesis kinetics, or the extracted record.

---

## 3. Pair 1 — MnB → Mn₂B (mp-8365 / mp-20318; r²SCAN gap 0.0985 eV/atom)

### 3.1 Record and synthesis parameters

| Item | Dataset record / paper |
|---|---|
| DOI | `10.1016/j.actamat.2016.05.005` (Fries, Gercsi, Ener, Skokov, Gutfleisch, *Acta Mater.* **113**, 213–220, 2016) |
| Target / byproduct | MnB (mp-8365, Pnma, FeB-type) / Mn₂B (mp-20318, I4/mcm, CuAl₂-type tI12) |
| Precursors | Commercial-purity Mn (99.99%), B (99%), plus Fe/Co for doped samples |
| Synthesis | Arc-melting on a water-cooled Cu plate, repeated three times; **+3 wt% Mn and +1 wt% B added** to compensate evaporation; annealing **1473 K for 2 h**, then **quenched** (record conditions); heating to 588 K used for magnetic measurement |
| Atmosphere / pressure | Arc furnace; annealing/measurement in inert/evacuated environment (not pressure-treated) |
| Reported impurity | Pure MnB room-temperature XRD: orthorhombic Pnma (a = 0.558, b = 0.298, c = 0.415 nm) plus a **small amount of Mn₂B (<3 wt%)** by Rietveld refinement, confirmed by BSE SEM and EDX |

The record’s precursor fields list only `Mn` and `B`; the **+3 wt% Mn and +1 wt% B excesses are not in `amounts_vars`**. This is important because the charge is deliberately Mn-rich.

### 3.2 Experimental phase diagram and polymorph status

- Mn₂B is an **equilibrium phase** in the Mn–B binary system. The Mn–B diagram contains Mn₂B, MnB, Mn₃B₄, MnB₂ and MnB₄; the Mn-rich side near MnB has a MnB + Mn₂B two-phase field and a liquid invariant L → MnB + Mn₂B (reported at ~1544 °C in CompuTherm’s assessment). A warm arc-melted button with net Mn excess therefore naturally contains MnB + Mn₂B; annealing at 1473 K does not remove the Mn-rich phase.
- Mn₂B is **polymorphic**. Niu et al. (*Phys. Chem. Chem. Phys.* **16**, 15866–15873, 2014, DOI `10.1039/C4CP01339E`) report that the experimental Mg₂Cu-type **oF48 (Fddd)** Mn₂B is the ground state and lies **0.41 eV/atom lower** than the Al₂Cu-type **tI12 (I4/mcm)** polymorph in their GGA calculations.
- MP contains **only one Mn₂B entry, mp-20318, the tI12 I4/mcm polymorph**, with GGA `E_hull = 0` but r²SCAN `E_hull = 0.09845 eV/atom`. The oF48 Fddd ground state is absent from the MP hull. Because the r²SCAN hull is built from the tI12 structure, it cannot represent the experimental oF48 phase at all; the 0.098 eV/atom gap is therefore first a **missing-polymorph artifact**, not evidence that Mn₂B is unstable.
- The target MnB polymorph is mp-8365 Pnma (FeB-type, the high-temperature β-MnB structure), which is the structure observed at room temperature after arc-melting/quenching in this paper. (Low-temperature α-MnB is Cmcm; its absence from the target comparison does not affect the Mn₂B gap materially.)

### 3.3 Hypothesis tests

- **H1 (high-T entropic stabilization).** Not the main explanation. Mn₂B is a stable phase already at ambient and at 1473 K; its MP omission is a polymorph/functional problem. High-T entropy can stabilize the tI12 vs oF48 polymorph in some temperature ranges, but a 0.41 eV/atom polymorph energy cannot be closed by vibrational entropy at 1473 K. The correct explanation is A2 (0 K DFT/polymorph artifact).
- **H2 (volatility / stoichiometric drift).** Relevant as a **sample-chemistry driver**: Mn has a significant vapor pressure at arc-melting temperatures (bp 2334 K), and the authors deliberately added **3 wt% Mn vs 1 wt% B**. The net Mn excess shifts the bulk composition into the MnB + Mn₂B field. This is not loss-driven drift during annealing; it is deliberate compensation for Mn evaporation, which leaves the charge Mn-rich. The dataset did not record these excesses.
- **H3 (kinetic trapping / first-phase nucleation).** Minor/not required. Arc-melting and quenching can retain a small amount of Mn₂B, but Mn₂B is the equilibrium phase for the Mn-rich bulk composition, so kinetics is not needed to explain its presence. The <3 wt% level is consistent with a near-stoichiometric MnB sample containing a small equilibrium Mn₂B fraction.
- **H4 (extraction audit).** The GPT-4o extraction correctly identifies `MnB` and `Mn₂B` from the paper, but it omits the **+3 wt% Mn / +1 wt% B** charge adjustment and does not flag that Mn₂B is <3 wt% and is reported for the pure MnB sample. The record is therefore chemically incomplete, though not a hallucination.

### 3.4 Verdict

**Primary: A2 (0 K DFT/MP-polymorph artifact). Secondary: C (deliberate Mn excess) and D (excess omitted from extraction). Confidence: high.**

The observed Mn₂B is a real, experimentally expected phase. The residual is caused by MP using only the higher-energy tI12 polymorph and by r²SCAN placing that polymorph 0.098 eV/atom above the hull, while the experimental oF48 ground state is missing. The synthesis result is consistent with the Mn–B phase diagram and the authors’ +3 wt% Mn charge compensation.

---

## 4. Pair 2 — Mg₂Si → Mg₉Si₅ (mp-1367 / mp-542854; r²SCAN gap 0.0684 eV/atom)

### 4.1 Record and synthesis parameters

| Item | Dataset record / paper |
|---|---|
| DOI | `10.1063/5.0044648` (Gaida et al., “Phase relations and thermoelasticity of magnesium silicide at high pressure and temperature,” *J. Chem. Phys.* **154**, 144701, 2021) |
| Target / byproduct | Mg₂Si (mp-1367, Fm-3m, antifluorite) / Mg₉Si₅ (mp-542854, P6₃/m model; experimental high-pressure phase reported as hexagonal P6₃) |
| Precursors | Mg (99.5%) and Si (99.999%) powders |
| Synthesis / measurement | Synchrotron XRD in laser-heated diamond-anvil cells and large-volume presses at high pressure and high temperature, plus temperature-dependent synchrotron XRD; record temperatures **773, 1000, 1273 K**; **pressure is absent from the extracted conditions** |
| Atmosphere / container | High-pressure anvil/press assembly (not an ambient furnace) |
| Reported phase relations | At 1 atm, antifluorite Mg₂Si is stable 133–723 K; Mg₉Si₅ transforms to Mg₂Si + Si above **530 K**. Heating Mg₂Si under pressure (above ~3 GPa and ~970 K) decomposes it to hexagonal Mg₉Si₅ plus minor Mg. |

### 4.2 Experimental phase diagram and structure status

- The paper is a **high-pressure phase-relations study**, not an ambient-pressure synthesis recipe. The abstract states explicitly that Mg₉Si₅ transforms back to antifluorite Mg₂Si + Si above 530 K at atmospheric pressure. Therefore, at 0 GPa and 773–1273 K, Mg₉Si₅ is **not** an equilibrium phase; it is a high-pressure phase that can be quenched to ambient conditions.
- The decomposition `5 Mg₂Si → Mg₉Si₅ + Mg` (or written per formula unit) balances Mg: 10 Mg and 5 Si on the left = Mg₉Si₅ (9 Mg, 5 Si) + 1 Mg. Mg₉Si₅ is slightly Si-rich relative to Mg₂Si. The high-pressure phase is stabilized by denser packing; at 1 atm it reverts to Mg₂Si + Si.
- MP models Mg₉Si₅ as P6₃/m (mp-542854, 28-atom cell) with r²SCAN `E_hull = 0.06839 eV/atom` and GGA `E_hull = 0.04100 eV/atom`. MP has 21 other Mg₉Si₅ entries, mostly GGA-only high-energy hetotypes; none has pure r²SCAN. The experimental hexagonal high-pressure structure is close to, but not identical in symmetry with, the MP P6₃/m model; the small symmetry difference does not change the ambient-metastability conclusion.

### 4.3 Hypothesis tests

- **H1 (high-T entropic stabilization).** No. The relevant intensive variable is **pressure**, not temperature: Mg₉Si₅ is stabilized at high P; at 1 atm it decomposes above 530 K. A 0 K ambient hull is the wrong thermodynamic ensemble for these experiments. This is a phase-boundary artifact of the same conceptual family as A, but the physical control is pressure and the dataset failure is contextual (D).
- **H2 (volatility / stoichiometric drift).** Mg has a high vapor pressure and is volatile near 1273 K (bp 1363 K), and Mg₂Si can lose Mg in open systems. However, the decomposition observed here occurs inside a sealed high-pressure cell and yields Mg₉Si₅ + minor Mg, not a Mg-loss residue; the authors explicitly identify pressure-driven decomposition. The dataset conditions do not record pressure, so one cannot attribute the phase to open-system Mg evaporation. At ambient pressure Mg loss would tend toward Si, not stable Mg₉Si₅ (which itself decomposes to Mg₂Si + Si above 530 K). Volatility is therefore not the primary explanation.
- **H3 (kinetic trapping).** Mg₉Si₅ is observed during heating under pressure after Mg₂Si decomposition; some high-P phase may be retained on quench. But the appearance at 773–1273 K is thermodynamic under pressure (above ~3 GPa, ~970 K), not a diffusion-limited first-phase effect. Kinetics is not required.
- **H4 (extraction audit).** The strongest explanation. GPT-4o extracted target Mg₂Si, byproduct Mg₉Si₅ + Mg, precursors Mg + Si, and temperatures 773/1000/1273 K, but **dropped the high-pressure condition and the distinction between ambient and high-P experiments**. It also created a second record (ID 4055, Mg₉Si₅ → MgO + Si) from the same paper, showing the paper covers multiple phases/conditions. The record should be tagged as high-pressure, not furnace synthesis.

### 4.4 Verdict

**Primary: D (extraction/context artifact — pressure omitted); underlying physics is a high-pressure phase boundary, not high-T entropy. Confidence: high.**

The Mg₂Si→Mg₉Si₅ pair is not an anomaly in a real ambient solid-state reaction: it is a high-pressure decomposition product from a DAC/large-volume-press study, and the paper itself states that Mg₉Si₅ reverts to Mg₂Si + Si above 530 K at atmospheric pressure. The ambient 0 K r²SCAN comparison (0.068 eV/atom above hull) is qualitatively consistent with Mg₉Si₅ being metastable at 1 atm, and does not contradict the high-P synthesis.

---

## 5. Pair 3 — CrB → Cr₂B (mp-1080664 / mp-15809; r²SCAN gap 0.0672 eV/atom)

### 5.1 Record and synthesis parameters

| Item | Dataset record / paper |
|---|---|
| DOI | `10.1016/j.ceramint.2021.08.059` (“Molten salt synthesis of orthorhombic CrB and Cr₂AlB₂ ceramics,” *Ceram. Int.* **47**, 31772–31779, 2021) |
| Target / byproduct | CrB (mp-1080664, I4₁/amd in MP) / Cr₂B (mp-15809, I4/mcm; also mp-569424, Fddd) |
| Precursors | Cr and B powders (Cr:B = 1:1.05 in the target CrB recipe) mixed with (Na,K)Cl molten salt |
| Synthesis | Cr + B in (Na,K)Cl, **850 °C for 2 h**; washed/cleaned/dried. Second target Cr₂AlB₂ uses the CrB product + Al at 900 °C for 2 h. |
| Atmosphere / container | Covered crucible in air? (paper uses molten salt; record env blank); no high pressure |
| Reported phases | Temperature series in (Na,K)Cl for 2 h: at **700 °C** CrB main + **unreacted Cr + small Cr₂B**; at **800 °C** CrB main, Cr₂B and Cr decrease; at **850 °C** the paper reports **high-purity and fine CrB** powder. The abstract states high-purity CrB is obtained at 850 °C. |

### 5.2 Experimental phase diagram and structure status

- Cr₂B is an **equilibrium binary Cr–B phase** (Cr-rich end of the Cr–B system). The assessed Cr–B diagram (Liao & Spear 1986, reproduced in later thermodynamic assessments) lists Cr₂B as Fddd (oF48, Mg₂Cu-type), with a Cr-rich eutectic L → α-Cr + Cr₂B at 1902 K, peritectic relations involving Cr₅B₃/CrB at higher T, and congruent CrB melting at ~2373 K. Cr₂B is therefore not a metastable phase at 0 K.
- Solid-state synthesis from Cr + amorphous B (J-STAGE, *J. Chem. Soc. Jpn.* 1992, 1320) shows **Cr₂B formation begins at 600 °C** in B-rich mixtures (B/Cr = 1.04 and 2.15), and CrB is obtained as a mixture with Cr₂B/Cr₅B₃ over 600–1500 °C unless the B ratio and temperature are tuned; with B/Cr = 1.04, CrB has the strongest CrB/Cr₅B₃ X-ray intensities above 1400 °C. This is consistent with Cr₂B being the first/low-temperature Cr boride that converts toward CrB as B availability and temperature increase.
- MP contains two Cr₂B entries:
  - **mp-15809** (used by the record): I4/mcm (tI12), r²SCAN `E_hull = 0.06717`, GGA `E_hull = 0.00090`.
  - **mp-569424**: Fddd (oF48, the experimental Cr₂B structure), r²SCAN `E_hull = 0.06765`, GGA `E_hull = 0.0`.
  Both are experimentally plausible/stable and GGA places them on/near the hull, whereas **r²SCAN shifts both ~0.067 eV/atom above the hull**. This is a clean functional error on an experimentally stable phase (A2), not a missing-polymorph issue for Cr₂B.
- The target CrB MP entry is also a polymorph issue: **mp-1080664 is tetragonal I4₁/amd**, while experimental CrB is orthorhombic Cmcm (oC8, CrB-type). MP’s other CrB entry, **mp-260 (Cmcm)**, has r²SCAN `E_hull = 0.01010` and GGA `0.00929`. Using experimental Cmcm CrB instead of mp-1080664 would reduce the byproduct-minus-target gap from 0.0672 to ~0.057 eV/atom, still above 0.05 but with a ~0.010 eV/atom contribution from the target-polymorph mismatch.

### 5.3 Hypothesis tests

- **H1 (high-T entropy).** No. Cr₂B is an equilibrium phase at 0 K, not entropy-stabilized. The residual is a 0 K r²SCAN error; using GGA both Cr₂B structures are on the hull, and experiment confirms Cr₂B stability. High-T entropy could favor CrB at high T, but it cannot explain why a stable Cr₂B is 0.067 eV/atom above a 0 K hull.
- **H2 (volatility / stoichiometric drift).** B and Cr have low vapor pressures at 850 °C; molten salt is a closed, flux-mediated reaction. The Cr:B = 1:1.05 charge is slightly B-rich relative to CrB (1:1), which should favor CrB over Cr₂B if complete. Any residual Cr₂B is therefore due to incomplete conversion/low-temperature intermediate, not loss of B.
- **H3 (kinetic trapping / intermediate).** The paper’s temperature series directly shows Cr₂B as a **low-temperature transient/intermediate at 700–800 °C** that decreases with increasing temperature; at 850 °C the product is reported high-purity CrB. The mechanism proposed in the paper is dissolution of Cr to Cr²⁺/Cr³⁺, disproportionation of Cr²⁺ to atomic Cr on B, and reaction of Cr with B to CrB. In this picture, Cr₂B is the local Cr-rich first product at lower T, and excess B converts it to CrB at 850 °C. This explains why Cr₂B appears in the paper at all, but it does **not** explain the r²SCAN residual because Cr₂B is thermodynamically stable in reality.
- **H4 (extraction audit).** The record combines **850 °C** conditions (from the optimal CrB recipe) with the impurity **Cr₂B**, which the paper reports in the **700–800 °C** temperature-series discussion. It is therefore likely an extraction/context mismatch (D): if the 850 °C product is indeed phase-pure CrB, Cr₂B should not be listed for that condition; if trace Cr₂B remains at 850 °C, it is still a kinetic/intermediate issue rather than an equilibrium one. The GPT-4o extract also pulls the second target Cr₂AlB₂/Al₂O₃ record from the same paper.

### 5.4 Verdict

**Primary: A2 (r²SCAN error on experimentally stable Cr₂B, with an added ~0.010 eV/atom target CrB polymorph mismatch). Secondary: D/B (Cr₂B is a 700–800 °C transient; the record attaches it to the 850 °C high-purity CrB condition). Confidence: high for the DFT explanation; medium for the exact Cr₂B content at 850 °C.**

The Cr–B phase diagram and the paper’s own temperature series show that Cr₂B is a real equilibrium/low-T intermediate boride. The >0.05 eV/atom residual is a functional/MP-structure artifact rather than a high-temperature entropy effect.

---

## 6. Pair 4 — Cr₂AlC → Cr₂Al + C (mp-9956 / mp-1699; r²SCAN gap 0.0600 eV/atom)

### 6.1 Record and synthesis parameters

| Item | Dataset record / paper |
|---|---|
| DOI | `10.1016/j.jeurceramsoc.2014.11.008` (Duan, Shen, Jia, Zhou, van der Zwaag, Sloof, *J. Eur. Ceram. Soc.* **35**, 1393–1400, 2015) |
| Target / byproduct | Cr₂AlC (mp-9956, P6₃/mmc) / Cr₂Al (mp-1699, I4/mmm, AlCr₂ C16) + carbon |
| Precursors | Cr (~100 µm, >99.2%), Al (~45 µm, >99.8%), graphite (~6 µm, >99.5%); molar **Cr:Al:C = 2:1.15:1** (15% excess Al) |
| Synthesis | Two-step: cold-press + **pressureless sintering (PLS) in argon at 1100, 1200, 1300, 1400 °C** (high-purity Cr₂AlC obtained at **1400 °C for 1 h**); crushed/milled PLS powder then densified by **spark plasma sintering (SPS)** (record includes 1250 °C and 1400 °C SPS-related conditions) |
| Atmosphere / container | Flowing argon for PLS; graphite die for SPS |
| Reported impurity | At 1100, 1200, 1300 °C PLS: XRD shows **carbon and intermetallic Cr₂Al** together with Cr₂AlC; amounts decrease with increasing temperature; at **1400 °C** pure Cr₂AlC is obtained. The paper’s stated key issues are incomplete solid-state reaction (intermediate phases) and inhomogeneous sintering/reaction of Al/Cr with the graphite mold. |

### 6.2 Experimental phase diagram and structure status

- **Cr₂Al = AlCr₂** is a stable binary Al–Cr intermetallic (tetragonal C16, I4/mmm; mp-1699 has the correct experimental structure). Al–Cr has a cascade of peritectic intermetallics (including Al₈Cr₅, Al₄Cr, AlCr₂); AlCr₂ is the Cr-rich compound and is stable at high temperature in equilibrium with bcc Cr. It is also a well-documented **intermediate phase in Cr₂AlC synthesis**: hot-pressing Cr–Al–C powder compacts shows Cr₅Al₈, Cr₂Al and Cr₇C₃ appearing sequentially, with Cr₂AlC becoming pure above ~1250 °C (Tian et al., *Mater. Sci. Eng. A* 2007 / earlier studies). With excess graphite and Al, carbon remains unreacted at lower temperature until it reacts with Cr–Al intermediates.
- MP:
  - Target **mp-9956 Cr₂AlC** is the correct P6₃/mmc MAX phase, but even MP r²SCAN puts it at `E_hull = 0.0448 eV/atom` (just below the 0.05 cutoff); GGA gives 0.0. So the target itself is slightly destabilized by r²SCAN.
  - Byproduct **mp-1699 AlCr₂** is the correct C16 I4/mmm structure: GGA `E_hull = 0.0`, but r²SCAN `E_hull = 0.10482 eV/atom` (formation energy changes from −0.123 to +0.035 eV/atom). This is a large r²SCAN error on an experimentally stable binary intermetallic.
  - The dataset’s embedded byproduct hull is 0.104824 (equal to r²SCAN) and embedded target hull is 0.0 (GGA), giving embedded gap 0.104824; the pure-r²SCAN gap is 0.104824 − 0.0448 = **0.060024 eV/atom**. The difference (delta = −0.0448) is entirely the r²SCAN destabilization of the Cr₂AlC target.

### 6.3 Hypothesis tests

- **H1 (high-T entropy).** Not the primary explanation. At 1400 °C the paper obtains pure Cr₂AlC; the Cr₂Al + C assemblage is a lower-temperature (1100–1300 °C) intermediate state that disappears as the reaction completes. High-temperature entropy could in principle stabilize Cr₂AlC relative to intermediate phases (and the 0.045 eV/atom r²SCAN metastability of Cr₂AlC is within finite-T range), but it does not make AlCr₂ a high-T-only phase: AlCr₂ is stable in the Al–Cr binary at 0 K (GGA on hull) and r²SCAN’s 0.105 eV/atom destabilization is a functional error.
- **H2 (volatility / stoichiometric drift).** The authors deliberately use **15% excess Al** (Cr:Al:C = 2:1.15:1) because Al melts at ~660 °C and can be lost/react with the graphite die. This is a volatility mitigation, not an open-system Al-loss that produces Cr₂Al + C. In fact, Al excess should suppress Al-poor Cr₂Al if it were available; the observed residual Cr₂Al + C at 1100–1300 °C is instead an incomplete reaction between Cr–Al intermetallic and graphite. At 1400 °C the excess Al and graphite are consumed into pure Cr₂AlC (or the excess Al evaporates/reacts with the die without leaving Cr₂Al in the XRD-pure product). Volatility is therefore not the cause of the reported residual pair.
- **H3 (kinetic trapping / intermediate).** Yes, at the lower-temperature PLS stage: Cr₂Al is the kinetic/thermodynamic intermediate that reacts slowly with graphite; 1 h at 1400 °C is needed to complete conversion. But the **final 1400 °C material is phase-pure**, so the kinetic intermediate only explains the 1100–1300 °C samples, not a persistent impurity in the optimized synthesis.
- **H4 (extraction audit).** The primary cause of this record. The paper explicitly states: “As can be seen in the diffractograms of the PLS Cr₂AlC at 1100, 1200 and 1300 °C … carbon and intermetallic Cr₂Al are present. The amount … decreases with increasing sintering temperature. By PLS … at 1400 °C pure Cr₂AlC phase is produced.” GPT-4o extracted `Cr₂Al + carbon` but the record’s condition objects contain only **1250 °C and 1400 °C** (SPS-related conditions), collapsing the temperature series and attaching the low-T impurity to the high-T/optimized product conditions. The impurity is real in the paper but belongs to the 1100–1300 °C intermediate stage.

### 6.4 Verdict

**Primary: D (extraction merged a low-temperature PLS intermediate with the high-temperature/optimized Cr₂AlC conditions). Secondary: A2 (r²SCAN error on stable AlCr₂; target Cr₂AlC itself 0.0448 eV/atom above the r²SCAN hull) and B (Cr₂Al + C is the incomplete-reaction intermediate at 1100–1300 °C). Confidence: high.**

The true 1400 °C synthesis is phase-pure Cr₂AlC, and excess Al is intentionally used to compensate Al volatility. The residual pair is an extraction artifact amplified by a large r²SCAN error on AlCr₂.

---

## 7. Pair 5 — TiCoSb → CoSb (mp-5967 / mp-2644; r²SCAN gap 0.0597 eV/atom)

### 7.1 Record and synthesis parameters

| Item | Dataset record / paper |
|---|---|
| DOI | `10.1021/cm3011343` (Birkel et al., “Rapid Microwave Preparation of Thermoelectric TiNiSn and TiCoSb Half-Heusler Compounds,” *Chem. Mater.* **24**, 2558–2565, 2012) |
| Target / byproduct | TiCoSb (mp-5967, F-43m, half-Heusler) / CoSb (mp-2644, P6₃/mmc, NiAs-type) |
| Precursors | Stoichiometric metal powders: Ti (99.7%), Co (99.9%), Sb (99.5%), handled in an Ar glovebox |
| Conventional (AM) route | Cold-pressed pellet, arc-melted once, wrapped in Ta foil, sealed in evacuated quartz, annealed **1173 K for 24 h + 1123 K for 8 days** |
| Microwave (MW) route | Cold-pressed bar (9 × 3 × 3 mm), sealed in **evacuated quartz tube**, surrounded by **3.6 g granular carbon susceptor** and alumina insulation, **700 W for 1 min**; purplish plasma then orange glow; cooled |
| Post-processing (both) | Crushed, ball-milled with acetone in WC for 10 min, **hot-pressed at 1173 K, 84 MPa, 60 min** |
| Reported impurity | AM TiCoSb: single phase by synchrotron XRD (very low-intensity CoSb peaks near detection limit). MW TiCoSb: **~10 mol% CoSb** metallic second phase, clear in synchrotron XRD and low-order XRD; EPMA X-ray maps show Ti-deficient segregated regions containing CoSb plus Co-rich and Ti-rich areas. CoSb lowers the MW sample’s Seebeck coefficient and zT. |

The paper also notes that TiCoSb decomposes above ~750 K; thermoelectric measurements were limited to ~680 K.

### 7.2 Experimental phase diagram and structure status

- **CoSb is a stable Co–Sb binary phase** with the NiAs-type structure (P6₃/mmc) and a homogeneity range on both sides of 1:1. The Co–Sb phase diagram reports a congruent melting point of Co₁±ₓSb at 47.0 ± 0.5 at.% Sb and **1493 ± 5 K** (Okamoto-type assessment; see also the Fe–Co–Sb phase-equilibrium literature, which lists B8 NiAs-type CoSb as a stable binary phase). MP mp-2644 is the correct NiAs-type P6₃/mmc structure: **GGA `E_hull = 0.0`, r²SCAN `E_hull = 0.05971 eV/atom`**. The r²SCAN functional makes a stable binary antimonide look unstable by ~0.060 eV/atom (A2).
- MP target mp-5967 TiCoSb is the correct F-43m half-Heusler structure (r²SCAN and GGA `E_hull = 0.0`).
- At high temperature TiCoSb can coexist with CoSb and other phases depending on composition; in the paper, CoSb is not an equilibrium decomposition product of stoichiometric TiCoSb at 1173 K (the AM sample is single phase), but a **local Ti-deficiency** phase from incomplete reaction.

### 7.3 Hypothesis tests

- **H1 (high-T entropy).** No. CoSb is a stable binary compound at 0 K; the r²SCAN residual is a functional error. High-T entropy does not explain why CoSb is 0.060 eV/atom above the 0 K r²SCAN hull. The ~10 mol% CoSb in the MW sample is a synthesis-phase-purity problem, not an entropy-stabilized phase.
- **H2 (volatility / stoichiometric drift).** Sb is relatively low-melting (904 K) and volatile at high temperature, so Sb loss is a plausible concern in TiCoSb synthesis, and later papers often add excess Sb for arc melting. However:
  1. the MW reaction is in a **sealed evacuated quartz tube** for only 1 min, limiting Sb escape;
  2. **CoSb is Ti-deficient relative to TiCoSb**, not Sb-rich; Sb loss from TiCoSb would tend to leave Ti–Co phases, not CoSb;
  3. EPMA shows **CoSb regions plus Co-rich and Ti-rich regions**, and the AM route with the same stoichiometry gives single-phase TiCoSb;
  4. the authors attribute the CoSb to Ti-deficient segregated regions in the rapidly heated MW sample.
  Volatility is therefore not the driver of CoSb formation.
- **H3 (kinetic trapping / incomplete reaction).** Yes, as the **physical origin of CoSb in the MW sample**. Microwave heating for 1 min (700 W, carbon susceptor) is extremely fast; Ti and Co must interdiffuse while Sb is molten/low-melting. Local Co–Sb and Ti-rich regions can form before the ternary half-Heusler homogenizes. Hot-pressing at 1173 K for 60 min improves but does not eliminate the ~10 mol% CoSb. The AM route (24 h + 8 days anneal) is single phase. Thus kinetic/incomplete mixing (B) explains why this particular sample has CoSb, while A2 explains why r²SCAN flags CoSb as above hull.
- **H4 (extraction audit).** The extraction captured `TiCoSb → CoSb` correctly in substance, but the condition object says “AM samples annealed 1 min/10 days,” conflating the MW duration (1 min) with the AM anneal (24 h + 8 days) and omitting the hot-pressing step. The impurity CoSb is real and reported, so this is a minor extraction/condition-attribution issue (D), not a hallucination.

### 7.4 Verdict

**Primary: A2 (r²SCAN functional error on experimentally stable CoSb). Secondary: B (1-min microwave incomplete reaction / local Ti-deficient CoSb + Ti-rich segregation). Minor: D (condition conflation in extraction). Confidence: high.**

The CoSb impurity is real in the microwave sample and is understood by the authors as a metallic Ti-deficient second phase; the r²SCAN >0.05 residual is because r²SCAN destabilizes a stable binary antimonide, not because CoSb is a hidden high-T phase or an Sb-volatility product.

---

## 8. Pair 6 — CrSi₂ → Cr₅Si₃ + Cr (mp-8937 / mp-7506; r²SCAN gap 0.0547 eV/atom)

### 8.1 Record and synthesis parameters

| Item | Dataset record / paper |
|---|---|
| DOI | `10.1016/j.jpowsour.2011.11.047` (Courtel et al., “Investigation of CrSi₂ and MoSi₂ as anode materials for lithium-ion batteries,” *J. Power Sources* **202**, 269–275, 2012) |
| Target / byproduct | CrSi₂ (mp-8937) / Cr₅Si₃ (mp-7506) + Cr |
| Precursors | Elemental Cr and Si, mixed in **Cr:Si = 1:2 atomic ratio**; Si powder 325 mesh, Cr <10 µm |
| Synthesis | High-energy ball milling (HEBM) in a WC vial with three WC balls (10.75 g each), powder/ball ratio 1/3.2, sealed under Ar; **100 h** needed for CrSi₂ formation (MoSi₂ reference takes 20 h) |
| Reported composition | After 100 h HEBM: **65.1% CrSi₂, 27.2% Cr₅Si₃, 7.7% Cr** by Rietveld; CrSi₂ crystallite size 9(3) nm, Cr₅Si₃ 9(4) nm. The paper notes a possible amorphous Si phase undetectable by XRD. The CrSi₂ phase first appears after **20 h** HEBM (with disappearance of Cr). |
| Dataset condition audit | The record conditions only show **MoSi₂ milled 20 h** and **cycling at 60 °C**; the **100 h CrSi₂ milling condition** is absent from the condition object. |

### 8.2 Experimental phase diagram and structure status

- The Cr–Si binary system has four stable intermetallic compounds: **Cr₃Si, Cr₅Si₃, CrSi and CrSi₂**. Recent phase-diagram assessments (e.g., *J. Phase Equilib. Diffus.* 2022, DOI `10.1007/s11669-022-00954-9`; Ioroi et al. 2024) confirm Cr₅Si₃ as a stable phase with a homogeneity range toward Si-rich compositions, congruent melting near 1690 °C, and no α/β transformation; CrSi₂ is the Si-rich stable phase.
- **Cr₅Si₃** experimentally is tetragonal D8m W₅Si₃-type (I4/mcm; mp-7506 is I4/mcm, 16-atom cell, the correct structure type). **CrSi₂** experimentally is hexagonal C40 (P6₄22, hP9; mp-11191, r²SCAN `E_hull = 0.02137`, GGA 0.01294); a second hexagonal entry mp-1222 (P6₂22) is close in energy (GGA 0.01295, no pure r²SCAN).
- MP’s **ground-state CrSi₂ is mp-8937, tetragonal I4/mmm (C11b/MoSi₂-type)**, not the experimental C40 hexagonal structure. This is a critical MP polymorph choice: r²SCAN and GGA both set tetragonal mp-8937 to `E_hull = 0`, while the experimental C40 mp-11191 is +0.0214 eV/atom above the hull under r²SCAN.
- MP mp-7506 Cr₅Si₃ has r²SCAN `E_hull = 0.05474 eV/atom`, GGA `E_hull = 0.04285 eV/atom`. Even GGA places it 0.043 eV/atom above hull, which is inconsistent with its experimental phase-diagram stability and points to a hull/polymorph problem in the MP Cr–Si system (not a kinetic property of Cr₅Si₃).
- **Using the experimental C40 CrSi₂ target instead of tetragonal mp-8937 reduces the byproduct-minus-target gap from 0.05474 to 0.05474 − 0.02137 = 0.03337 eV/atom**, below the 0.05 cutoff. The residual is therefore strongly sensitive to MP’s non-experimental tetragonal CrSi₂ ground state (A2 contribution).

### 8.3 Hypothesis tests

- **H1 (high-T entropy).** No. The synthesis is low-temperature mechanical alloying (HEBM, Ar-sealed vial), not a high-temperature furnace. Cr₅Si₃ is an equilibrium Cr–Si compound at 0 K, not a high-T entropy phase. The residual reflects MP’s tetragonal CrSi₂ polymorph and r²SCAN/GGA hull error on Cr₅Si₃.
- **H2 (volatility / stoichiometric drift).** No. Cr and Si have low vapor pressures at the modest local temperatures of ball milling, and the vials are sealed under Ar. The starting ratio is Cr:Si = 1:2, exactly CrSi₂; there is no volatile element. The residual Cr and Cr₅Si₃ are simply unreacted/non-stoichiometric intermediate, not vapor-loss products. (Amorphous Si may also coexist, as noted by the authors.)
- **H3 (kinetic trapping / fast-diffusion intermediate).** Yes, this is the **physical origin of the byproduct**. HEBM is a repeated cold-welding/fracture process, not an equilibrium furnace anneal; after 100 h the powder is still only 65.1% CrSi₂, with 27.2% Cr₅Si₃ and 7.7% Cr, and nanocrystalline Cr₅Si₃ (~9 nm). Cr₅Si₃ is the stable, lower-Si intermediate that persists because Si has not fully interdiffused to reach CrSi₂. In thin-film Cr–Si diffusion couples, the sequence is reported as CrSi₂ first (~450 °C) followed by Cr₅Si₃ (~550 °C) when both unreacted Cr and Si remain; in this ball-milled powder the overall composition is Si-rich, so the equilibrium end state is CrSi₂ (plus Si if excess), while kinetic limitation traps Cr₅Si₃ + residual Cr. Thus Cr₅Si₃ is not a first-phase nucleation product of a high-T diffusion couple here, but a kinetically retained intermediate from incomplete mechanical alloying. The paper itself notes that 100 h was needed (vs 20 h for MoSi₂), demonstrating slow reaction kinetics.
- **H4 (extraction audit).** The record omits the 100 h CrSi₂ HEBM condition and instead carries only the 20 h MoSi₂ condition and 60 °C cycling; the target/byproduct pair `CrSi₂ → Cr₅Si₃ + Cr` is extracted from the paper’s CrSi₂ section, while the condition object is contaminated by the MoSi₂/cycling text. This is a clear extraction/condition-attribution artifact (D). The impurity itself is real and quantitatively reported (65.1/27.2/7.7 wt%).

### 8.4 Verdict

**Primary: B (kinetic trapping / incomplete mechanical alloying; 27.2% Cr₅Si₃ + 7.7% Cr after 100 h). Secondary: A2 (MP uses tetragonal C11b CrSi₂ instead of experimental C40; using C40 reduces the gap to 0.0334 eV/atom, and MP’s Cr₅Si₃ hull energy is inconsistent with its experimental stability) and D (100 h CrSi₂ condition missing; record conditions come from MoSi₂/cycling). Confidence: high.**

This is the clearest genuine kinetic/intermediate case among the eight: the paper explicitly reports incomplete conversion after 100 h of ball milling. The r²SCAN gap is partly a separate MP polymorph artifact and does not by itself explain the 100 h result.

---

## 9. Pair 7 — Mn₃B₄ → MnB₂ (mp-10118 / mp-585; r²SCAN gap 0.0512 eV/atom)

### 9.1 Record and synthesis parameters

| Item | Dataset record / paper |
|---|---|
| DOI | `10.1039/C8CP05870A` (Ma, Bao, Tao, Xu, Feng, Zhao, Ge, Zhu, Cui, “Double-zigzag boron chain-enhanced Vickers hardness … Mn₃B₄,” *Phys. Chem. Chem. Phys.* **21**, 2697–2705, 2019) |
| Target / byproduct | Mn₃B₄ (mp-10118, Immm, D7b/Ta₃B₄-type) / MnB₂ (mp-585, P6/mmm, AlB₂-type) |
| Precursors | Mn and B powders, **molar ratio Mn:B = 1:2** (i.e., MnB₂ stoichiometry, B-rich relative to Mn₃B₄) |
| Synthesis | **HPHT**; dataset records soaking **20 min** and **quenching**, but **pressure and temperature are absent from the condition object**. A 2022 HPHT review table lists Mn₃B₄ at **5 GPa, 1750 K, 20 min, Mn:B = 1:2** (CCMA cubic anvil), consistent with the record’s 1:2 ratio and 20 min hold. |
| Reported impurity | GPT-4o extracted **MnB₂** as byproduct; the raw condition sentence in the record refers to “the diffraction lines of Mn₃B₄ and MnB” (which may be a tokenization of MnB₂; the paywalled paper’s exact phase list was not independently accessible). Either MnB or MnB₂ belongs to the Mn–B system; MnB₂ is the expected high-T intermediate at B/Mn = 2. |

### 9.2 Experimental phase diagram and structure status

- **MnB₂ (AlB₂-type, P6/mmm, hP3)** is a genuine **high-temperature phase** in the Mn–B system: Niu et al. (2014) state that “MnB₂ is a high-temperature phase which can only be synthesized above 1100 °C” at ambient pressure. First-principles lattice dynamics (RSC *J. Mater. Chem.* 2012, DOI `10.1039/C2JM31385E`) also shows the AlB₂-type MnB₂ is the high-T form; the ReB₂-type polymorph is only favored below ~1020 K at ambient pressure and pressure lowers that transition. The Mn–B phase diagram has MnB₂ stable at high T (with invariant relations involving Mn₃B₄, MnB₄, MnB and liquid).
- **HPHT synthesis from Mn + B at B/Mn = 2:** Meng et al. (*J. Appl. Phys.* **111**, 112616, 2012) treated Mn + amorphous B at 4.8–5.5 GPa, 1100–1350 °C, 10–285 min. At **B/Mn = 2**, **MnB₂ is the middle product and changes to Mn₃B₄ and boron with increasing holding time**. Thus a 20 min hold at 1750 K is expected to leave unconverted MnB₂ (and/or MnB) intermediate; longer holds increase Mn₃B₄ yield.
- MP:
  - MnB₂ mp-585 P6/mmm (AlB₂-type): r²SCAN `E_hull = 0.06920 eV/atom`, GGA `E_hull = 0.09273 eV/atom`. Both DFT schemes place it above the 0 K hull; it is stabilized by finite-temperature phonon entropy.
  - Mn₃B₄ mp-10118 Immm (D7b): r²SCAN `E_hull = 0.01804 eV/atom`, GGA `E_hull = 0.04287 eV/atom`. The target itself is metastable in both 0 K hulls, so the byproduct-minus-target gap is only 0.06920 − 0.01804 = **0.05116 eV/atom** (already marginal to the 0.05 cutoff). Both phases are HPHT/high-T phases; the 0 K ambient hull does not represent the 5 GPa, 1750 K synthesis.

### 9.3 Hypothesis tests

- **H1 (high-T thermodynamic phase boundary).** Strongly supported. MnB₂ is one of the textbook high-T Mn–B phases (only synthesized above ~1100 °C at ambient pressure; its AlB₂ structure is phonon-entropically stabilized at high T within quasi-harmonic calculations). At the HPHT synthesis temperature 1750 K, MnB₂ is in its stability region. The 0 K r²SCAN energy (+0.069 eV/atom above hull) is therefore not a valid stability criterion at 1750 K. This is the best example of **A1** among the eight.
- **H2 (volatility / stoichiometric drift).** The starting ratio Mn:B = 1:2 is deliberately **B-rich** relative to Mn₃B₄ (which is 1:1.333). In a closed HPHT capsule, this overall composition lies at MnB₂ stoichiometry; conversion to Mn₃B₄ must reject excess boron (Mn₃B₄ + B). The B excess is a stoichiometric design choice, not loss of a volatile element. Mn has low volatility in a sealed high-P cell. Thus H2 contributes the composition that favors MnB₂, but not via volatile loss.
- **H3 (kinetic trapping / incomplete reaction).** Strongly supported as the reason MnB₂ **remains** after 20 min. Meng et al. show that MnB₂ is the intermediate at B/Mn = 2 and converts to Mn₃B₄ + B with longer holding time; the 20 min hold in this synthesis is short (Meng used 10–285 min at 1100–1350 °C). The 20 min quench therefore traps unreacted MnB₂ (and possibly MnB) alongside Mn₃B₄. This is B as a secondary driver.
- **H4 (extraction audit).** Strong extraction/context failure: the record carries only “20 min” and “quenched,” with **no pressure and no temperature**; the 5 GPa/1750 K values appear only in an external review table. The record also says `Mn:B = 1:2` (correctly captured), which is the key stoichiometric clue. There is a phase-label uncertainty between MnB₂ (GPT-4o) and “MnB” in the raw condition sentence; both are Mn–B phases and do not change the high-T/HPHT/kinetic conclusion. This record should be flagged as HPHT and the missing P/T restored.

### 9.4 Verdict

**Primary: A1 (genuine high-temperature phase stabilization of MnB₂; 0 K DFT artifact). Secondary: B (short 20 min HPHT hold leaves MnB₂ intermediate) and D (pressure/temperature omitted from extraction; phase label uncertainty). Confidence: high for the high-T/HPHT/kinetic mechanism; medium for the exact byproduct label (MnB₂ vs MnB).**

This pair is not a mystery: MnB₂ is a high-temperature phase, the synthesis is at 1750 K and 5 GPa, and 20 min is demonstrably too short to complete conversion to Mn₃B₄ + B. The ambient 0 K r²SCAN gap is the wrong comparison for this experiment.

---

## 10. Pair 8 — CoTi → Co₂Ti + Ti (mp-823 / mp-695; r²SCAN gap 0.0505 eV/atom)

### 10.1 Record and synthesis parameters

| Item | Dataset record / paper |
|---|---|
| DOI | `10.1016/j.jallcom.2005.01.013` (Yeh & Yeh, “Preparation of CoTi intermetallics by self-propagating combustion synthesis,” *J. Alloys Compd.* **396**, 228–232, 2005) |
| Target / byproduct | CoTi (mp-823, Pm-3m, B2) / Co₂Ti (mp-695, Fd-3m, C15) + Ti |
| Precursors | Co and Ti powders at equiatomic stoichiometry; Co (−325 mesh) coarse powder and fine Co (2 µm) compared |
| Synthesis | **Self-propagating high-temperature synthesis (SHS)** of cold-pressed elemental powder compacts; **preheating 200 °C** in the record; combustion self-sustains even without preheating; two stages: flame-front propagation then bulk combustion |
| Atmosphere / pressure | Not high-pressure; reactive powder compact, inert/air? (record env blank); SHS in a combustion chamber |
| Reported phase conversion | Increasing green density, initial sample temperature, and using fine Co (2 µm) improve conversion to CoTi. The paper reports CoTi as the target B2 phase; the dataset extract lists Co₂Ti + Ti as byproducts (associated with incomplete combustion / unreacted constituents). The abstract gives an activation energy of 67.95 kJ/mol; the record’s only temperature is 200 °C preheating, not the combustion temperature. |

### 10.2 Experimental phase diagram and structure status

- The **Co–Ti** binary system has five intermetallic compounds: Co₃Ti, **α/β Co₂Ti (C15/C36 Laves polytypes)**, CoTi (B2), and CoTi₂. CoTi forms congruently from liquid at ~1500 °C; **Co₂Ti(c) C15 forms peritectically from L + CoTi at ~1236 °C; Co₂Ti(h) C36 forms peritectically from L + Co₂Ti(c) at ~1202 °C**; both C15 and C36 are experimentally stable polytypes (see Co–Ti phase-diagram assessments and the recent Co–Ti–W/Co–Ti re-investigations). Co₂Ti is therefore an **equilibrium phase** in the Co–Ti system, not a high-T-only or metastable phase.
- MP has two Co₂Ti entries:
  - **mp-695 C15 Fd-3m**: r²SCAN `E_hull = 0.05052 eV/atom`, GGA `E_hull = 0.00560`.
  - **mp-1191422 C36 P6₃/mmc**: r²SCAN `E_hull = 0.05172 eV/atom`, GGA `E_hull = 0.00318`.
  Both experimental polytypes are stable, both GGA hulls are near zero, and **r²SCAN raises both to ~0.051 eV/atom above hull**. This is a functional error on stable Laves phases (A2). The target CoTi mp-823 B2 has r²SCAN and GGA `E_hull = 0.0`.
- The byproduct-minus-target r²SCAN gap is 0.05052 − 0 = **0.050516 eV/atom**, only 0.0005 eV/atom above the arbitrary 0.05 cutoff. The C36 polymorph would give 0.05172. Tiny changes in functional/hull treatment can move this pair across the cutoff.

### 10.3 Hypothesis tests

- **H1 (high-T entropy).** Not the cause of the residual. Co₂Ti C15/C36 are experimentally stable at 0 K (both are equilibrium intermetallics; GGA hull nearly zero), and r²SCAN’s ~0.05 eV/atom destabilization is a functional error. Finite-T entropy could affect the C15/C36 polytype balance at high T, but it does not turn a stable compound into an unstable one at 0 K; the r²SCAN gap is small enough that functional error and cutoff sensitivity dominate.
- **H2 (volatility / stoichiometric drift).** Co (bp 3200 K) and Ti (bp 3560 K) have very low vapor pressures at SHS temperatures; there is no volatile element whose loss could drive the composition to Co₂Ti + Ti. The starting charge is equiatomic (CoTi). Local Co-rich regions can form Co₂Ti, balanced by Ti-rich/unreacted Ti regions; that is **microscale compositional segregation**, not bulk evaporation. Volatility is not the mechanism.
- **H3 (kinetic trapping / incomplete SHS).** Yes, this is the physical origin of Co₂Ti + Ti in the product. SHS is a rapid, high-temperature, diffusion-limited combustion process; the paper explicitly shows conversion to CoTi improves with higher green density, higher preheat, and fine Co powder, and that the reaction has two stages (flame front + bulk combustion). At lower conversion, local Co-rich melt/regions react to Co₂Ti (the adjacent Co-rich equilibrium Laves phase) while Ti-rich areas remain as unreacted Ti. Co₂Ti is thus an equilibrium phase formed locally due to incomplete mixing, not a kinetically trapped metastable phase; the kinetic aspect is the incomplete conversion/segregation.
- **H4 (extraction audit).** The record captures only the 200 °C preheating condition and the equiatomic Co+Ti precursors; it omits the actual combustion temperature (measured/estimated in the paper) and any green-density/particle-size conditions that determine conversion. The GPT-4o impurity extraction `Co₂Ti + Ti` is consistent with incomplete SHS products, but we could not verify from the paywalled full text which exact preheat/compact condition produced the impurity sentence; the 200 °C record may correspond to an intermediate condition rather than the optimized product. This is a moderate extraction-condition limitation (D).

### 10.4 Verdict

**Primary: A2 (r²SCAN functional error on experimentally stable C15/C36 Co₂Ti; gap only 0.0505 eV/atom, at the cutoff). Secondary: B (incomplete SHS / local Co-rich Co₂Ti + Ti-rich unreacted regions) and D (combustion temperature and compact conditions not extracted). Confidence: high for the DFT/phase-diagram explanation; medium for the exact extraction-to-condition link.**

Co₂Ti is a real equilibrium Co–Ti phase, not an entropy-stabilized curiosity. Its appearance alongside Ti in an SHS product is a conversion/segregation effect, and the r²SCAN residual is a marginal functional error that sits just above the 0.05 cutoff.

---

## 11. Cross-cutting synthesis: what the eight pairs actually teach us

### 11.1 The residual cutoff is dominated by MP structure/hull artifacts, not by exotic physics

Six of the eight byproducts are experimentally stable compounds that r²SCAN/MP misplaces above 0.05 eV/atom: Mn₂B, Cr₂B, AlCr₂, CoSb, Cr₅Si₃, and Co₂Ti. For several, the live GGA hull places them at 0 or near 0 (AlCr₂ 0.0, CoSb 0.0, Cr₂B 0.0009, Co₂Ti C15 0.0056, Mn₂B 0.0), while pure r²SCAN shifts them to 0.050–0.105 eV/atom. That is a systematic r²SCAN functional sensitivity for these compound classes (borides, antimonides, Laves phases, Al–Cr intermetallics), not evidence of finite-T stabilization.

Three MP polymorph choices are quantitatively important:

| Phase | MP structure used in record | Experimental structure | Energy offset in MP r²SCAN | Effect |
|---|---|---|---|---|
| Mn₂B | mp-20318 I4/mcm (tI12) | oF48 Fddd ground state; tI12 also reported | Literature: oF48 is **0.41 eV/atom lower** than tI12 (GGA, Niu 2014) | MP omits the ground state; r²SCAN gap 0.0985 is not meaningful for the real phase. |
| CrB (target) | mp-1080664 I4₁/amd | Cmcm (oC8) mp-260 | mp-260 is +0.0101 eV/atom above MP hull | Adds ~0.010 to the CrB→Cr₂B gap; Cr₂B itself remains +0.067. |
| CrSi₂ (target) | mp-8937 I4/mmm (C11b) | C40 P6₄22 mp-11191 | mp-11191 is +0.0214 eV/atom above MP hull | Using C40 target lowers CrSi₂→Cr₅Si₃ gap from 0.0547 to **0.0334 eV/atom**. |

### 11.2 The two truly finite-T/P records are Mn₃B₄→MnB₂ and Mg₂Si→Mg₉Si₅

- **MnB₂** is a genuine high-temperature phase (stable above ~1100 °C at 1 atm; phonon-entropy stabilized). Its 0 K r²SCAN `E_hull` = 0.0692 eV/atom is expected; at 1750 K and 5 GPa it is in its stability regime. The 0 K hull is simply the wrong thermodynamic comparison.
- **Mg₉Si₅** is a high-pressure phase formed by Mg₂Si decomposition above ~3 GPa/~970 K and reverting above 530 K at 1 atm. The issue is missing pressure metadata in the extraction, not high-T entropy.

### 11.3 Kinetics and composition explain why the byproducts are present in the samples

- **CrSi₂ → Cr₅Si₃ + Cr:** incomplete 100 h HEBM; 27.2% Cr₅Si₃ + 7.7% Cr remain with 65.1% CrSi₂. Cr₅Si₃ is a stable intermediate, kinetically retained.
- **TiCoSb → CoSb:** 1-min microwave synthesis leaves ~10 mol% CoSb in Ti-deficient segregated regions; the arc-melted/8-day annealed sample is single phase.
- **CoTi → Co₂Ti + Ti:** SHS conversion is incomplete at lower green density/preheat/coarse Co, leaving local Co-rich Co₂Ti and Ti-rich residual regions.
- **Mn₃B₄ → MnB₂:** starting ratio Mn:B = 1:2 (MnB₂ stoichiometry), 20 min HPHT hold; Meng et al. show MnB₂ is the intermediate that converts to Mn₃B₄ + B with longer holding time.
- **Cr₂AlC → Cr₂Al + C:** Cr₂Al + C is the 1100–1300 °C PLS intermediate; 1400 °C gives pure Cr₂AlC.
- **CrB → Cr₂B:** Cr₂B is the 700–800 °C transient; the 850 °C product is reported high-purity CrB.

### 11.4 Volatility is a real chemistry constraint but not the primary anomaly driver

- **MnB:** the authors add +3 wt% Mn and +1 wt% B; net Mn excess favors Mn₂B. This is deliberate evaporation compensation, and the impurity is only <3 wt%. It should be recorded as a stoichiometric modifier, not treated as a mysterious kinetic phase.
- **Cr₂AlC:** the authors use 15% excess Al; the 1400 °C product is pure Cr₂AlC. Al excess is a mitigation, not the cause of the 1100–1300 °C Cr₂Al + C intermediate.
- **Mg₂Si:** Mg is volatile, but the paper’s decomposition is pressure-driven in a sealed high-P cell; at 1 atm Mg₉Si₅ is unstable above 530 K. Mg loss is not required and is opposite to the Mg₉Si₅ + Mg high-P decomposition balance.
- **TiCoSb:** Sb is volatile, but the microwave synthesis is in a sealed evacuated quartz tube for 1 min, and CoSb is Ti-deficient (not Sb-rich), with EPMA showing Ti-rich regions as well. Sb loss does not explain CoSb.
- **CoTi, CrSi₂, CrB, Mn₃B₄:** no volatile-element loss mechanism is needed; Co/Ti and Cr/Si have low vapor pressures, and boride/carbide syntheses use excess B or sealed/high-P conditions.

### 11.5 Extraction audit summary

| # | Extraction/record issue | Severity |
|---|---|---|
| 1 MnB | Omits +3 wt% Mn / +1 wt% B charge excess; Mn₂B is <3 wt% in pure MnB sample | Moderate (chemistry missing; impurity real) |
| 2 Mg₂Si | Omits pressure entirely; turns a high-pressure DAC/large-volume-press phase-relations paper into an ambient furnace recipe | High (context lost) |
| 3 CrB | Attaches Cr₂B (reported at 700–800 °C) to the 850 °C high-purity condition; also extracts Cr₂AlB₂/Al₂O₃ from same paper | High (condition/phase mismatch) |
| 4 Cr₂AlC | Merges PLS 1100–1300 °C Cr₂Al + C impurity with 1250/1400 °C SPS conditions; 1400 °C product is pure | High (condition mismatch) |
| 5 TiCoSb | Condition says AM annealed 1 min/10 days; conflates MW 1 min with AM 8-day anneal; omits hot-press | Moderate (impurity real; condition garbled) |
| 6 CrSi₂ | Omits 100 h CrSi₂ HEBM condition; record conditions show MoSi₂ 20 h and 60 °C cycling | High (condition mismatch) |
| 7 Mn₃B₄ | Omits P (5 GPa) and T (1750 K); says Mn:B = 1:2 and 20 min only; phase label MnB₂ vs “MnB” ambiguity | High (P/T context lost) |
| 8 CoTi | Only preheating 200 °C captured; combustion temperature/green density/particle size omitted | Moderate–high (condition incomplete) |

These are text-mining limitations of the kind the original dataset paper already acknowledges for impurity labels, but for the eight residuals they are decisive: fixing the condition/context metadata alone removes or reframes several anomalies.

---

## 12. Recommendations for database and dataset curation

1. **Do not claim “eight proven kinetic traps.”** The defensible statement is: “After r²SCAN re-auditing, 8 of 180 fully-covered records remain above the 0.05 eV/atom screening gap; a forensic study traces all 8 to MP polymorph/hull errors, finite-T/P phase boundaries, kinetic incomplete reactions, and extraction/context omissions (table in `EIGHT_RESIDUAL_ANOMALIES_STUDY.md`).”
2. **State the provenance correction.** Stored `mp_eabovehull` values match MP’s mixed `gga_gga+u_r2scan` compatibility (50/50 random check), not pure GGA; 7 of the 8 embedded byproduct hull values already equal live pure r²SCAN. The dataset paper describes the 15% claim using legacy GGA/GGA+U values.
3. **Concrete MP and dataset fixes:**
   - add/relax the oF48 Fddd Mn₂B ground state (or note the tI12-only MP entry);
   - use experimental Cmcm CrB (mp-260) and C40 P6₄22 CrSi₂ (mp-11191) as the reference structures;
   - re-check r²SCAN functional behavior for AlCr₂, CoSb, Co₂Ti (C15/C36), Cr₂B (Fddd), Cr₅Si₃;
   - add pressure to the dataset schema and tag HPHT/DAC records (Mg₂Si/Mg₉Si₅, Mn₃B₄/MnB₂);
   - retain the temperature and excess-amount modifiers in records (Cr₂AlC PLS series, MnB +3 wt% Mn, CoTi SHS combustion T).
4. **Reuse and verification:** the 180-record table, 8-row forensic classification CSV, and 40-line verifier in this repository reproduce the 180-record table and live r²SCAN gaps; the funnel counts in `data/legacy_off_hull_summary.csv` document the source pipeline and are not recomputed by the verifier. Corrections to mappings or MP IDs are welcome through repository issues.

---

## 13. References and sources (accessed 15 December 2026)

1. Lee, S., Cruse, K., Baibakova, V., Ceder, G., Jain, A. *Sci. Data* **12**, 1969 (2025), DOI `10.1038/s41597-025-06222-y`; dataset Figshare `10.6084/m9.figshare.30423274`.
2. Fries, M., Gercsi, Z., Ener, S., Skokov, K. P., Gutfleisch, O. *Acta Mater.* **113**, 213–220 (2016), DOI `10.1016/j.actamat.2016.05.005` (MnB sample preparation, +3 wt% Mn/+1 wt% B, <3 wt% Mn₂B).
3. Niu, H., Chen, X.-Q., Ren, W., Zhu, Q., Oganov, A. R., Li, D., Li, Y. *Phys. Chem. Chem. Phys.* **16**, 15866–15873 (2014), DOI `10.1039/C4CP01339E` (Mn₂B oF48 vs tI12, 0.41 eV/atom; MnB₂ high-T above 1100 °C; Mn–B phase diagram).
4. Gaida, N. A. et al. “Phase relations and thermoelasticity of magnesium silicide at high pressure and temperature,” *J. Chem. Phys.* **154**, 144701 (2021), DOI `10.1063/5.0044648` (Mg₂Si/Mg₉Si₅ high-P decomposition, ambient stability limits).
5. “Molten salt synthesis of orthorhombic CrB and Cr₂AlB₂ ceramics,” *Ceram. Int.* **47**, 31772–31779 (2021), DOI `10.1016/j.ceramint.2021.08.059` (CrB 850 °C; Cr₂B at 700–800 °C; mechanism).
6. Liao, P. K., Spear, K. E. Cr–B phase diagram assessment (cited in Fe–Cr–B thermodynamic analysis, `https://d-nb.info/1354493311/34`): Cr₂B Fddd, eutectic L → Cr + Cr₂B at 1902 K, CrB congruent 2373 K.
7. “Preparation of Chromium Borides by Solid State Reaction Between Chromium and Amorphous Boron,” *J. Chem. Soc. Jpn.* 1992(11), 1320 (`https://www.jstage.jst.go.jp/article/nikkashi1972/1992/11/1992_11_1320/_article/-char/en`): Cr₂B starts at 600 °C in B-rich mixtures.
8. Duan, X., Shen, L., Jia, D., Zhou, Y., van der Zwaag, S., Sloof, W. G. *J. Eur. Ceram. Soc.* **35**, 1393–1400 (2015), DOI `10.1016/j.jeurceramsoc.2014.11.008` (Cr₂AlC PLS 1100–1400 °C; Cr₂Al + C at 1100–1300 °C; pure at 1400 °C; Cr:Al:C = 2:1.15:1).
9. Tian, W.-B. et al. “Phase formation sequence of Cr₂AlC ceramics starting from Cr–Al–C powders,” *Mater. Sci. Eng. A* (2007), ScienceDirect `https://www.sciencedirect.com/science/article/pii/S0921509306017837` (Cr₅Al₈, Cr₂Al, Cr₇C₃ intermediates; pure Cr₂AlC above 1250 °C).
10. Birkel, C. S. et al. *Chem. Mater.* **24**, 2558–2565 (2012), DOI `10.1021/cm3011343` (microwave 700 W 1 min, evacuated quartz/carbon susceptor; hot-press 1173 K 60 min; MW TiCoSb ~10 mol% CoSb; AM single phase; EPMA CoSb/Ti-rich/Co-rich regions).
11. Okamoto Co–Sb phase diagram assessment / “The Co–Sb phase diagram and some properties of NiAs-type Co₁±ₓSb,” *J. Less-Common Met.* (1990), ScienceDirect PII `002250889090370Y` (CoSb stable, congruent melting 1493 ± 5 K at 47.0 ± 0.5 at.% Sb).
12. Courtel, F. M. et al. *J. Power Sources* **202**, 269–275 (2012), DOI `10.1016/j.jpowsour.2011.11.047` (HEBM Cr:Si = 1:2; 100 h; 65.1% CrSi₂ / 27.2% Cr₅Si₃ / 7.7% Cr).
13. Cr–Si phase diagram: “Melting Point of Pure Cr and Phase Equilibria in the Cr–Si Binary System,” *J. Phase Equilib. Diffus.* (2022), DOI `10.1007/s11669-022-00954-9`; Ioroi et al. thermodynamic assessment (2024, NIMS MDR); thin-film Cr–Si sequence (CrSi₂ ~450 °C, Cr₅Si₃ ~550 °C), IAEA INIS record.
14. Ma, S. et al. *Phys. Chem. Chem. Phys.* **21**, 2697–2705 (2019), DOI `10.1039/C8CP05870A` (HPHT D7b Mn₃B₄).
15. 2022 HPHT review, *J. Synth. Cryst.* **51**(5) (`https://www.researching.cn/ArticlePdf/m00096/2022/51/5/2022-05-0881.pdf`), Table 1: Mn₃B₄ at 5 GPa, 1750 K, 20 min, Mn:B = 1:2.
16. Meng, X., Bao, K., Zhu, P., Cui, T. “Manganese borides synthesized at high pressure and high temperature,” *J. Appl. Phys.* **111**, 112616 (2012): MnB₂ middle product at B/Mn = 2 converts to Mn₃B₄ + B with longer hold.
17. Xu, C. et al. “How to get superhard MnB₂: a first-principles study,” *J. Mater. Chem.* (2012), DOI `10.1039/C2JM31385E` (AlB₂-type MnB₂ high-T form; phonon free energy).
18. Yeh, C. L., Yeh, C. C. *J. Alloys Compd.* **396**, 228–232 (2005), DOI `10.1016/j.jallcom.2005.01.013` (CoTi SHS, 200 °C preheating, conversion improved by green density/preheat/fine Co, Eₐ = 67.95 kJ/mol).
19. Co–Ti phase diagram: CoTi congruent ~1500 °C; Co₂Ti(c) C15 peritectic ~1236 °C; Co₂Ti(h) C36 peritectic ~1202 °C (phase-equilibrium literature, e.g., Frontiers in Materials 2022, DOI `10.3389/fmats.2022.880143`; recent Co–Ti Laves polytype studies).
20. Materials Project OPTIMADE `_mp_stability` endpoint `https://optimade.materialsproject.org/v1/structures`, queried 15 December 2026; `gga_gga+u`, `gga_gga+u_r2scan`, and `r2scan` energy_above_hull and structures.
