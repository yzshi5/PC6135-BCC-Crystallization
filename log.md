# Research and reproduction log

13 December 2026 · Times below are approximate UTC intervals. This is a retrospective research summary. The original interactive session export is a separate record.

| Time | Activity and outcome |
| --- | --- |
| 22:37–22:41 | Checked the official problem catalogue and highlighted Grand Challenges. Selected PC-6135. Compared the broad written question with the narrower planar Lean milestone. The public task-package request returned an authentication requirement. Checked the existing public submission in issue 510 and its later finite-range FCC extension. |
| 22:40–22:46 | Investigated the BCC environment with two inner radii. Two separate integer programs gave the fourteen-neighbor maximum and rigidity at equality. Reviewed related literature on finite clusters, fixed-density crystallization and inverse design. |
| 22:46–22:55 | Wrote and checked the finite-range defect estimate and the long-range comparison. A count using whole balls gave no summable dyadic bound at exponent six. The thin-tube argument and averaging over cubic frames addressed the count and the first-order term. Drafted the openness argument. Repeatedly built and inspected the manuscript. |
| 22:55–23:01 | Used a rational tail depending on squared distance to obtain the analytic inverse-power extension. Added the projection argument for a matching lower bound on the surface cost. Checked the cube version of geometric rigidity against the primary source and used it for growing balls. Separate AI review passes examined the estimates and the pressure normalization. |
| 23:01–23:04 | Ran both enumeration programs and the supplementary audit. Verified the live Grand Challenge page, rendered the manuscript, and checked references and PDF links. Assembled instructions, a review guide and a private draft issue. |

## Selected public inputs

- [Organizers' challenge statement and checker scope](https://openrsi.foundation/openrsi-physics/#commons/grand-challenges/PC-006135)
- [Physics Commons catalogue](https://openrsi.foundation/openrsi-physics/data/commons_founding.json), entry PC-006135
- [Rules and submission instructions](https://github.com/OpenRSI-Foundation/openrsi-physics/blob/main/join.txt)
- [Prior FCC submission and review history](https://github.com/OpenRSI-Foundation/physics-commons/issues/510)
- [Pinned FCC extension](https://github.com/WillyNilsson/open-math-agents/blob/c87942c54f9b11d62e88c70fb612cec7d1c73847/research/pc6135_fcc/OPEN_CLASS_THEOREM.md)
- [Rigidity theorem on cubes](https://www.numdam.org/item/10.1016/S1631-073X%2802%2902133-7.pdf), Theorem 2. Other research references appear with links in Section 9 of the manuscript.

## Local commands

The following are equivalent commands for the packaged files. The scripts use integer and rational arithmetic. No random seeds, external datasets or accelerator are needed.

```sh
python3 -I verification/basis.py
python3 -I verification/anchors.py
python3 -I verification/cayley_menger.py
python3 -I verification/transport.py
python3 -I verification/audit.py
python3 -I verification/check.py > local_check_output.txt
mkdir -p build
tectonic -o build --keep-logs paper/PC6135_BCC_v2.tex
```

The development environment used Python 3.12.16, Tectonic 0.17.0, and PDF rendering and text extraction for layout checks. The output file records the combined local run.

## Results and limitations

The basis enumeration retained 310 positive-definite choices, with 13 attaining the maximum of 11 additional vectors. The two-anchor test retained at most 12 additional vectors and identified all equality types. The audit checked shell counts, selected constants, 8,384 one-coordinate word cases, all 64 pairs of corner directions under 48 frames, and trial boxes up to 3,456 sites. For the largest box the zero-tail excess above bulk was 2,521 at unit well depths.

These computations cover finite parts of the argument. The long-range comparison, topology of the potential class, limiting measure and growing-ball estimate rely on written proofs. No Lean solution was produced or run. The research run ended before public submission.



## Second review, 14 December 2026 UTC

The original archive was unpacked, its SHA-256 manifest verified, and its Python checks replayed with exact output agreement before revisions. Additional AI-assisted review covered the geometry, long-range expansion, compactness, source attributions and topology of the perturbation classes. The updated manuscript addresses the core-force sign, extends the radius stated for the frame estimate, and expands the counting and pressure explanations. See [AUDIT.md](AUDIT.md) for the detailed changes.

A third integer verifier gave 310 tetrahedron signatures, 133,920 tests for a fifth point, and all thirteen maximal BCC cases. An exact synthetic transport test covered 288,768 start/word/completion cases, including 12,192 paths using only physical graph edges. These tests are included in the combined local output. The original solution and this review were AI-assisted. This log cannot replace the original redacted session history.
