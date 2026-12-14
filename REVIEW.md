# Guide to checking the argument

The easiest independent check is to set the perturbation to zero. Sections 1–3 and 6 then give a self-contained finite-range theorem with a small integer enumeration. The infinite-range argument in Sections 4–5 is the main part to scrutinize. Section 7 extends it to an open set and Section 8 gives a quantitative consequence.

## 1. Why fourteen neighbors force the BCC geometry

The first two squared radii are 3 and 4. A pair of neighbors is at squared distance at most $4(4+h)$, below the penalty threshold. Its squared separation must lie near 3, 4, 8, 11, 12 or 16. Rounding the resulting doubled Gram matrix changes any minor of order at most four by at most 0.288. This first step is essential to apply an integer calculation to continuous, perturbed data.

The basis certificate bounds the number of independent choices for each additional vector, even if those additional vectors are mutually incompatible. At the upper bound all eleven available slots are already realized by the BCC reference environment. Therefore no alternative maximal environment is lost by omitting pair checks among the eleven candidates.

The second certificate checks compatibility directly. For fixed noncollinear anchors, the projected coordinates and the sign of the height determine a point. Twelve more points would be a clique of size twelve. Repeatedly deleting vertices with fewer than eleven remaining neighbors preserves every such clique. At most twelve vertices survive. Each anchor type leaving twelve has a BCC realization, so that realization occupies every surviving vertex. The rank-one case is excluded separately by separation of the rounded directions.

The third certificate uses five-point Cayley–Menger determinants to check the same bound from squared distances. Only necessity of determinant zero is needed. The reference BCC stars exhaust the surviving possibilities at the maximum.

## 2. Where the long-range comparison can fail

- **Chart consistency.** Only regular sites in a convex tube are used. The covering argument prevents holes. Transitions on overlapping balls agree around every triple. The chart equals the discrete label at a particle because the weight radius 1.45 is smaller than the separation bound 1.6.
- **Choice of tube.** A scale-$R$ ball test could charge one defect to order $R^6$ pairs. Its inverse-sixth-power cost would then be bounded by a constant at each dyadic scale, which need not sum. Width $R^{3/4}$ gives the smaller count $O(R^{11/2})$. The remaining dyadic series has ratio $2^{-1/2}$.
- **Coverage of physical pairs.** A successful ordered pair yields a lattice label for each initial frame. The balanced path reaches the intended physical endpoint by the averaged drift estimate and injectivity. The deterministic path prevents a counted pair from using the same initial state and word as another endpoint.
- **Unassigned paths.** Completing the transitions produces artificial paths. No physical atom is postulated at their endpoints. Nonpositivity of the perturbation, a Taylor bound for small linear increments and a separate bound for large increments justify assigning zero energy to each unused path.
- **First variation.** At each word position the preceding permutations carry the collection of starting states onto itself. This allows averaging over all frames at that position, even though completions of the partial maps may be arbitrary. Signed permutations cancel the skew contribution. The remaining scalar multiple of the total pressure vanishes. The quadratic errors sum by comparison with the convergent series of inverse squares.

## 3. Limits, topology and relevance

The lower bound controls both deletions and local strain. A sequence with $o(N)$ excess may contain exceptional particles. Packing is applied to the retained set. The argument chooses centers far from deleted particles before extracting a locally finite limit. This prevents clustered outliers from spoiling convergence.

The open neighborhood concerns smooth potentials of finite weighted norm with their spacing adjusted. The correction in Section 7 separates repulsiveness of the force near zero from a lower bound on the core energy. For singular inverse-power models the needed approximation is restricted to radii at least 1.5, with a separate lower bound through 1.65. The high positive power in the polynomial construction controls the core and vanishes in the exterior approximation limit. This does not supply a feasible low-degree parametrization.

Section 8 uses [Theorem 2 of Friesecke, Müller and James](https://www.numdam.org/item/10.1016/S1631-073X%2802%2902133-7.pdf) on an interior cube. The scale-independent estimate gives a single approximate rotation. Averaging the remaining displacement over balls converts the gradient estimate into a position estimate uniform in the radius. This step only strengthens the local result.

**Judgment for reviewers.** The family is engineered for two neighbor shells, with squared-distance width $10^{-6}$ and a sufficient weighted perturbation norm of $10^{-140}$. The case for physical interest rests on isotropic pair interactions, singular repulsion, an inverse-sixth-power attraction and stability under small coefficient variations. The result does not predict a particular material. Both scope and novelty should be evaluated separately from correctness.

