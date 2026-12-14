# PC-6135 mathematical audit

**Assessment of v2.** Internal AI-assisted review found no counterexample or unresolved logical gap in the stated BCC theorem. The comparison of long-range energies in Sections 4–5 remains the highest-priority item for external review. The checks do not establish priority, formal correctness or the physical breadth of the class.

## Corrections affecting interpretation

**Core force.** The original bounded center has $U_*(r)=H-\tau(1+r^2)^{-3}$ near zero. Its derivative is $6\tau r(1+r^2)^{-4}>0$, so its radial force $-U_*'(r)$ is attractive there despite the high energy barrier. The energy theorem only used $U\ge H/2$ on the core and is unaffected. For an actual repulsive force the revised Section 7 adds $K(r)=\exp[-1/(1.4-r)]$ for $r<1.4$ and zero elsewhere. It is smooth on the domain. On $0<r\le1$ its derivative is below $-0.04$. In the scaled exterior $\lambda r\ge0.99(1.6)>1.4$, this term is identically zero. Thus it changes neither the pressure nor the exterior estimates. The separate singular inverse-power family already has repulsion near zero by the sign of its highest coefficient.

**Frame radius.** The previous local frame statement used radius 30 around an auxiliary center and then applied the estimate at a neighboring site. That neighbor can lie just outside radius 30. Version 2 proves the estimate for all full sites through radius 35, then compares a site within 30 to its corner neighbor. Every contributing star vertex is still inside radius 40, where the defect is measured.

**Scope of openness.** The first open set is relative to smooth functions of finite weighted norm. A fixed asymptotic coefficient at infinity need not exist throughout this neighborhood. The exact inverse-sixth-power asymptotic holds for the chosen examples and the separate open sets in coefficient space. The proof does not give a practical low degree or material parameters.

## Recomputed checks

| Step | Result and interpretation |
| --- | --- |
| Original package | Every listed SHA-256 digest matched. The original local check output was reproduced byte for byte before edits. |
| Rounded geometry | The doubled-Gram, two-anchor and Cayley–Menger approaches agree. There are 310 sorted nondegenerate tetrahedron signatures. The third program tests 133,920 five-point determinants. All 13 maximal lists equal the 11 remaining BCC sites. |
| Synthetic transport | 768 states, 188 nonzero lattice labels and two different permutation completions give 288,768 tests. For all 12,192 paths with no artificial edge, the first-order expression also matches the endpoint calculation. The aggregate scalar is 1,536 for this synthetic example. |
| Negative controls | In separate copies, reversing the cross product broke the endpoint derivative check. Resetting the state at every step broke the displacement check. Excluding squared radius 4 from the fifth-point candidates broke the maximum-count check. The released files contain none of these deliberately introduced errors. |
| Finite trial boxes | Direct counting for six sizes through 3,456 sites agrees with $18k^2-6k+1$ at unit well depths and zero tail. These are trial configurations, with no claim that they minimize energy. |

Run the five programs together using the command in the README. The transport graph deliberately has missing transitions. It is a test of exact algebra, not a numerical simulation of a regular physical tube.

## Independent estimates to inspect

1. **Discrete rounding.** Each doubled Gram entry changes by at most $3h$. The largest determinant error through order four is $24\cdot4\cdot10^3\cdot3h=0.288$. The vanishing assertion uses every order-four minor, including nonprincipal ones. Rank at most three then makes all higher principal minors vanish. Positive semidefiniteness follows from the principal-minor criterion.
2. **Coverage and transport.** The nine-step position error is less than $0.004$ and the covering radius plus that error is less than $1.13$. All nonempty intersections of the tube with the open balls are included, even for centers outside the tube. Convexity of the tube and the triple-overlap identities ensure path independence. The normalized drift bound is at most $0.0040000102$.
3. **Failed pairs.** Near a given defect, the pair count is bounded by $100(276)^3R^3w^3$. The far count is at most $4\cdot113\cdot10^{11}R^4w^2$. Since $w=R^{3/4}\le R$, both are bounded by a constant times $R^{11/2}$. Multiplication by $R^{-6}$ leaves a summable dyadic factor $2^{-j/2}$.
4. **First variation.** Completed transitions need to be bijections. Only genuine edge fields need cubic symmetry. A prefix permutation visits every starting state once, including dummy states, and their artificial-edge contributions vanish. The 48 frame assignments for each ordered pair require division by 96 for unordered energy. Taylor loss for assigned words is at most $(10^6+2^7\cdot10^5)\epsilon m^{-5}d(f,v)$. For unused words the two cases use nonpositivity of $W$ and its first two derivative bounds.
5. **Surface order.** The projection estimate implies a lower prefactor $[(4\pi/3)(0.8)^3]^{2/3}/(16\pi)\approx0.03308536$, above the stated $0.01$. The upper bound only needs the finite first lattice moment of the interaction.
6. **Growing balls.** The cube in Section 8 fits because $55\sqrt3<100$. [Friesecke, Müller and James, Theorem 2](https://www.numdam.org/item/10.1016/S1631-073X%2802%2902133-7.pdf) applies on cubes with the same constant under dilation. The discarded fraction is $O((L^3 N^{-1/3})^{1/2})$ and the stated distance error is $O((L^3 N^{-1/3})^{1/4})$. Both vanish when $L=o(N^{1/9})$.

## Scope and limitations of this audit

[Flatley and Theil](https://arxiv.org/pdf/1407.0692) already use a lattice-wide equilibrium equation and reflected paths in a two- and three-body FCC model. [Nilsson's PC-6135 submission](https://github.com/OpenRSI-Foundation/physics-commons/issues/510) discusses restricted attractive tails, and its [finite-range extension](https://github.com/WillyNilsson/open-math-agents/blob/c87942c54f9b11d62e88c70fb612cec7d1c73847/research/pc6135_fcc/OPEN_CLASS_THEOREM.md) uses variable spacing and a single pressure condition. The proposed contribution combines radial pair-only BCC recognition, a weighted open class allowing nonflat long-range tails and matching surface-order estimates. Novelty requires expert assessment.

**Scope note for the submission.** The proposed full-solution claim concerns [the written sufficient-condition question](https://openrsi.foundation/openrsi-physics/#commons/grand-challenges/PC-006135) in dimension three. It depends on the reviewers accepting the family as physically relevant and sufficiently distinct from earlier restricted classes. This internal audit leaves those questions open. The planar 12–6 Lennard–Jones Lean target is outside the theorem. No official verdict or peer review is available. The original redacted session record remains separate from this audit.
