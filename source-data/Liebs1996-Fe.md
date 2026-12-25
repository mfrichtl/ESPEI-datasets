# Liebs & Fähnle (1996) — static magnetic states of disordered Fe

[Phys. Rev. B 53, 14012–14015](https://doi.org/10.1103/PhysRevB.53.14012),
`Liebs1996Fe`, Crossref and supplied PDF agree. SHA-256
`ea3191c678054956080eb21d8d287f8fe3e24771b853c0c9c38a13aee8269eb7`.
PDF page + 14011 = print. [CSV](Liebs1996-Fe.csv) joins by basename
and one-based row to `datasets/1-unary/Fe/evaluated/*-Liebs1996-*.json`.
19 disabled files, 42 table/text values and 210 graphical entries.

## Calculation scope

PDF 1–3: LSDA LMTO in atomic spheres; 5–10 spin starts per case, including
random orientations, magnitudes and directions self-consistent. Periodic
disordered models use static pair-potential relaxation [9]. Disorder increases
from 16(1) to 16(2) to 32 atoms. The latter approximates a 2000-atom
structural reference to about 2.5 average neighbor distances. Twelve neighbors
is the FCC analogy, not a measured shell integral. `LIQUID` indexes disordered
solid references only, `FCC_A1` crystalline controls. No reported temperature
or pressure (0 K and 101325 Pa placeholders), no thermal populations,
zero-point correction or common BCC reference supplied. No direct ESPEI
likelihood. Do not equate static energy differences to Cp, crystallization
heat, exchange constants, Curie temperatures or liquid excitation energies.

Table I is authoritative for the sampled states. FM = ferromagnetic,
AF = antiferromagnetic, NC90 = successive AF (001) planes rotated by
90° along [001]. Statistical means disordered spin orientations, not a
thermal average. Preserve local magnitudes and printed ± separately;
no distribution convention or standard error assumed. Gaps are relative
to the lowest state(s) **found for that cell at that density**. No precision
for equivalences given. The 32-atom 4…44 meV/atom entry is a range for
additional statistical states. No invented zero gaps. At 7.4 g/cm³ the
16(1) FM label is explicitly conjecture (PDF 2); 32 at 8.4 is blank.
Statistical starts at high density could instead converge to smeared states
or fail. The 16(2) 62 meV/atom gap supersedes rounded prose (~60).

At 7.4 the statistical penalty drops from 64 to 20 meV/atom between
16(2) and 32. At 7.9 the latter has both statistical (1.8±0.4 μB)
and FM (2.2±0.3 μB) lowest states. [Long](Long1998-Fe.md) [23] assigns
295 K to the former without support here. The expected 7.6 g/cm³ cited
by [Bhadeshia](Bhadeshia2024-Fe.md) is not a computed optimum; [18] is
a separate exchange calculation at that density. PDF 4 attributes 7.39,
8.21 and 9.19 to Krey [5]; the ~0.5 g/cm³ sequence shift for Lorenz [6]
is not a calibration. [Lorenz & Hafner](Lorenz1995-Fe-Zr.md) show the
qualitative trend, but their Fig. 5 net averages are not Table I local
magnitudes. No evidence here fixes the magnetic entropy factor.

## Graphical audit

`pdftoppm -scale-to 3316 -f 2 -l 3 -png`, 2563×3316 pages, top-left pixels.
Fig. 1: selected visible centers at about 23 px intervals (nearest trace
within 7 px, dark pixels below 120, manual FM knee, omit guides and
ambiguous crossings). Calibration `[x0,dx,a,y0,dy]` gives density
a+(x−x0)/dx in g/cm³ and ordinate (y0−y)/dy. Moment: 461,458,7,955.5,220;
energy: 459.5,458,7,1039,21966.666667. Several pixels of scan uncertainty;
energy zero unspecified. Preserve caption labels, not a silent swap.

Linear readback at 7.4/7.9/8.4 and 13605.7 meV/Ry gives FCC gaps about
18/44/15 meV per atom vs 18/44/16 tabulated. **Upper panel conflict**:
dashed AF reads 2.20/1.95/1.53 μB, dash-dotted NC90 1.77/1.43/1.09,
whereas Table I gives NC90 2.3/2.0/1.6 and AF absent/1.5/1.2.
Apparent reversal, not enough to relabel. Hold graphical assignments.

Fig. 2: read 5° centers through 180°, x≈492+14.06×bin number starting
at 1. Top edge from majority dark pixels (<160) across central nine
pixels; baseline for empty bins, manually inspect clipped last bin.
Round (baseline−y)/14.9 with baselines 2579 and 2914. Smeared 90 and
statistical heights sum to 86 and 164; axis normalization unspecified.
Neither panel identifies a unique density or cell. Not independent of Table I.

## Leads (PDF 4)

[Fe checklist](future-sources/Fe.md): [1–4] alloy and layered evidence;
[2] OpenAlex identifies Y–Fe despite Fe–Zr context. [5–6] competing
tight-binding parameterizations. [7–12] methods, earlier Fe/Co/Ni cells
and Mn₃Sn application ([12] IOP DOI 10.1088/0953-8984/1/43/016).
[13–15] FCC states and dynamics; [16,17] private communications, no
verifiable data. [18] Fe and Co exchange; [19] FCC frustration model.
Other DOI metadata checked via Crossref, not primary ingestion.
