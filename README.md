# Local body-centered cubic crystallization from radial pair forces

**Research draft v2 for [Grand Challenge PC-6135](https://openrsi.foundation/openrsi-physics/#commons/grand-challenges/PC-006135)** · 13 December 2026

[Read the revised manuscript](paper/PC6135_BCC_v2.pdf) · [LaTeX source](paper/PC6135_BCC_v2.tex) · [Local checks](local_check_output.txt) · [Review guide](REVIEW.md) · [Audit and changes](AUDIT.md)

## Claim and scope

For an explicitly constructed three-dimensional class of smooth radial pair potentials, the manuscript gives a candidate proof that every sequence of free clusters with sublinear excess energy has a particle-centered subsequence converging locally to a body-centered cubic lattice. No spatial rescaling is applied to the configurations in the limit. The orientation may vary among local regions of a cluster.

- There is a minimum for every particle number. The excess of the finite minimum over the bulk energy times the number of particles is bounded above and below by positive constants times $N^{2/3}$.
- A smooth core correction gives a strictly repulsive force at short distance. The interactions may have an infinite attractive tail with leading term $-C_6 r^{-6}$. A scalar pressure equation determines the equilibrium lattice spacing for nearby potentials.
- For every sufficiently large fixed degree, there is an open set of real analytic sums of even inverse powers with singular repulsion. The proof is existential in the degree and coefficients. Section 1 gives the explicit smooth test family and Section 7 gives the analytic extension.
- For exact minimizers and radii $1 \le L=o(N^{1/9})$, the two-sided local matching error tends uniformly to zero outside a vanishing fraction of centers.

### Why this is submitted as a proposed full solution

The [written question](https://openrsi.foundation/openrsi-physics/#commons/p/PC-006135) asks for sufficient conditions on a family in dimension two or three. This submission chooses dimension three. Under the stated conditions, Theorem 1 gives the requested limit for every sequence of exact minimizers, including nonperiodic finite clusters. Centering at a particle and passing to a subsequence gives the counting measure of an oriented BCC lattice in the original physical units. It is nonzero and locally finite, and its full group of periods has rank three. The same conclusion holds for sublinear energy excess.

The case for physical relevance rests on radial pair forces, a strictly repulsive core, attractive wells, and an infinite-range attraction with the inverse-sixth-power asymptotic in the analytic examples. Section 7 gives openness under perturbations with the equilibrium scale allowed to adjust. The analytic family is open in coefficient space at sufficiently high fixed degree. The construction remains highly selective. Its sufficient conditions use a squared-distance half-width of $10^{-6}$ and a weighted perturbation bound of $10^{-140}$. The proof supplies no calibrated material or low-degree fit.

We request expert assessment of the argument, the physical relevance of this class and its distinction from earlier restricted classes. The [separate Lean milestone](https://openrsi.foundation/openrsi-physics/#commons/grand-challenges/PC-006135) concerns planar 12–6 Lennard–Jones crystallization and remains outside this claim. No official verdict, external peer review or priority determination is available.

## Reproduce

Run these commands from the repository root. The checks require only Python 3.10 or newer and finish without network access.

```sh
python3 -I verification/check.py
```

To compare with the saved output on a Unix-like system, use a fresh output path.

```sh
python3 -I verification/check.py > replay.txt
diff -u local_check_output.txt replay.txt
```

Optional manuscript build using Tectonic 0.17.0 with its standard TeX bundle. A first run may download TeX packages.

```sh
mkdir -p build
tectonic -o build paper/PC6135_BCC_v2.tex
```

To check file integrity before editing, use `sha256sum -c SHA256SUMS` on Linux or `shasum -a 256 -c SHA256SUMS` on macOS.

## What the programs establish

| File | Purpose |
| --- | --- |
| [basis.py](verification/basis.py) | Enumerates 310 positive-definite doubled Gram matrices with sorted radii. At most eleven vectors can be added. All thirteen maximal signatures are BCC signatures. |
| [anchors.py](verification/anchors.py) | Independently fixes two noncollinear neighbors, projects the remaining vectors, compares radicals using integer signs and squares, and removes candidates incompatible with a 12-clique. |
| [cayley_menger.py](verification/cayley_menger.py) | Tests 133,920 fifth-point tuples by a distance determinant. At the maximum, reconstructs and matches all eleven BCC witnesses. |
| [transport.py](verification/transport.py) | Checks the linearized path and state-sum identities on a synthetic graph with asymmetric missing edges. |
| [audit.py](verification/audit.py) | Checks selected inequalities, six shell multiplicities, the signed-permutation averaging identities, balanced words through 128 steps and finite BCC boxes. |
| [check.py](verification/check.py) | Runs all five programs as isolated subprocesses and stops on an error. |

For the finite-box cross-check at unit well depths and zero perturbation, a box of $2k^3$ sites has $(2k-1)^3$ corner bonds and $6k^2(k-1)$ axial bonds. The trial energy therefore exceeds $-7N$ by $18k^2-6k+1$. The trial boxes supply examples, with no assumption that they minimize energy at their sizes.

The finite calculations support the local recognition lemma. The analytic arguments determining how distant particles interact and how minimizers converge require mathematical review. The exact output is labeled as local verification throughout.

## Provenance and review status

An earlier [submission by Willy Nilsson](https://github.com/OpenRSI-Foundation/physics-commons/issues/510) and its [pinned finite-range FCC extension](https://github.com/WillyNilsson/open-math-agents/blob/c87942c54f9b11d62e88c70fb612cec7d1c73847/research/pc6135_fcc/OPEN_CLASS_THEOREM.md) were consulted. They are credited in the manuscript. The earlier FCC work considers a restricted attractive tail and a separate finite-range open class. The BCC argument here combines pair-only recognition, a weighted open set allowing nonflat infinite tails, and an estimate of the surface cost from both sides. The full bibliography and comparison are in Section 9.

This work was developed using ChatGPT with parallel AI assistance. The [work log](log.md) summarizes the process. The [trajectory directory](trace/) is reserved for the original redacted session record. The research checksum manifest covers the research files listed in it. Any session export is tracked separately by its Git commit.
