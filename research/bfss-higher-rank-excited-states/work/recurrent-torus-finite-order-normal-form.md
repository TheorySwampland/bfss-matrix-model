# Recurrent torus finite-order normal form

Date: 2026-10-16. Batch: 052. Status: an actual scalar normal form to every prescribed finite degree in the $(a,b)$ factor, with the complete $(s,c)$ coupling retained exactly; pending independent review. The unit [ENTRY](../ENTRY.md) was reread fully. Inputs are the [complete quartic operator](weighted-quartic-core-operator.md), [exact reflection symmetry](active-spin-one-quartic.md#full-scalar-gradient), and [cubic normal form and center decomposition](recurrent-torus-cubic-normal-form.md). No previous certificate, Floquet computation, or unchanged estimate is rerun.

## Result

For every fixed integer $N\ge3$, a real equivariant canonical transformation acting only in the $(a,b)$ phase-space factor gives

$$
H_{ab,N}
=p_1+Q_2+\sum_{j=3}^N
\left(P_{j,0}+P_{j,\mathrm{mix}}\right)+R_{N+1}.
\tag{1}
$$

Here $P_{j,0}$ is independent of every unstable and stable variable, each monomial of $P_{j,\mathrm{mix}}$ contains at least one unstable factor and at least one stable factor, and $R_{N+1}$ vanishes to order $N+1$ in all $(a,b)$ variables transverse to the torus saturation. Every mixed monomial is retained, regardless of resonance or the numbers of its stable and unstable factors.

The complete scalar Hamiltonian simultaneously retains the exact form

$$
\boxed{\quad
H_N=H_{ab,N}+H_{sc}
+\sum_{r,s}S_rS_s V_{rs,N}(\vartheta,w),
\qquad S=(s,c).
\quad}
\tag{2}
$$

No $(s,c)$ normal form is performed. The coefficient functions in (2) are smooth functions of the transformed $(a,b)$ phase variables, not a truncated series. In particular, no higher power of $S$ is created in the mixed coupling.

The normal form has a radius and derivative bounds depending on $N$. No uniform growth bound in $N$, convergence of a formal series, or single infinite-order transformation is claimed. This distinction is necessary when subsequently choosing an order that grows with a semiclassical parameter.

## Exact product structure

The accepted time-reflection symmetry of the full scalar quartic is

$$
V_4(s,c,a,b)=V_4(s,c,-a,-b).
$$

Quartic homogeneity then permits only degrees zero, two, and four in $(a,b)$. Consequently

$$
V_4=V_{ab,4}(a,b)+V_{sc,4}(s,c)
+\sum_{r,s}S_rS_s V_{rs}(a,b),
\tag{3}
$$

where $V_{rs}$ is homogeneous quadratic in the configuration variables $(a,b)$. The kinetic tensor has the corresponding block decomposition. Including momenta therefore gives

$$
H=H_{ab}(a,b,p_a,p_b)
+H_{sc}(s,c,p_s,p_c)
+\sum_{r,s}S_rS_s V_{rs}(a,b).
\tag{4}
$$

This excludes both $S^3(a,b)$ and $S(a,b)^3$ terms exactly. It uses the actual periodic-cell reflection symmetry, not a presumed parity of individual coefficients.

Use the equivariant torus tube entirely in the $(a,b)$ symplectic factor and keep the ambient Cartesian $(s,c,p_s,p_c)$ coordinates unchanged. The same choice is made for every subsequent canonical transformation. A map $\Psi$ in the $(a,b)$ factor then transforms (4) exactly into

$$
H_{ab}\circ\Psi+H_{sc}
+\sum_{r,s}S_rS_s(V_{rs}\circ\Psi).
\tag{5}
$$

Although the last coefficients can acquire momentum dependence, their dependence on $S$ remains precisely quadratic. Keeping Cartesian $S$ coordinates is compatible with the full symmetry: the $(a,b)$ map is equivariant and its extension by the identity commutes with the simultaneous physical action. No color-frame cotangent correction in the $S$ factor is needed for this construction.

## Actual hyperbolic and center decomposition

Use all actual off-unit-circle spectral subspaces of the periodic unused-spatial variational equation. Write their dual unstable and stable coordinates as $U,S_h$, respectively; the notation $S_h$ here distinguishes the stable coordinate from the configuration vector $S=(s,c)$ in (2). Let $Z$ denote the entire remaining $(a,b)$ transverse center, including longitudinal actions. Thus

$$
w=(U,S_h,Z).
\tag{6}
$$

The center includes every unit-circle Jordan block. It does not include the unclassified $(s,c)$ dynamics, which remains in the separate factor (4).

The preceding cubic normal-form argument proves the properties needed here:

* There is an $\eta>0$ such that backward unstable evolution and forward stable evolution decay at least exponentially with rate $\eta$, up to uniform constants.
* The unused center is polynomially bounded by its finite periodic Jordan decomposition.
* The occupied center is polynomially bounded: its four out-of-plane harmonic pairs, two elliptic radial pairs, and two phase/action pairs exhaust the occupied eight-pair system.
* Each fixed number of base derivatives obeys the same type of bound, with a possibly larger polynomial power.

These facts require no separation among different nonzero hyperbolic rates and no nonresonance among center frequencies. Uniformity is over base phase, the compact symmetry saturation, finite identifications, and a compact nonzero amplitude interval for the actual Hamiltonian.

The first-order transverse flow preserves the three subbundles in (6). Denote it, together with its base motion, by $\Phi_t$. A polynomial in $w$ remains a polynomial of the same degree under this flow. Longitudinal actions are fixed to first order, and their possible linear forcing of center variables is included in $\Phi_t$.

## Homogeneous splitting at every degree

For a homogeneous polynomial $P_j$ of degree $j$ in $w$, split it uniquely according to the presence of its unstable and stable factors:

$$
P_j=P_{j,0}+P_{j,\mathrm{mix}}+P_{j,u}+P_{j,s}.
\tag{7}
$$

The four terms have the following meanings:

| Term | Monomial condition |
|---|---|
| $P_{j,0}$ | No $U$ or $S_h$ factor |
| $P_{j,\mathrm{mix}}$ | At least one $U$ and at least one $S_h$ factor |
| $P_{j,u}$ | At least one $U$ and no $S_h$ factor |
| $P_{j,s}$ | At least one $S_h$ and no $U$ factor |

Any number of center factors is allowed. In particular, “mixed” does not mean equal stable and unstable degree. The mixed part is the homogeneous piece of the product of the two polynomial ideals generated by $U$ and $S_h$.

The splitting is intrinsic to the invariant stable, unstable, and center bundles. Orthogonal frame changes, the unused spatial stabilizer, and inherited finite identifications preserve it. At higher degrees the stabilizer can allow tensors absent at degree three; (7) makes no restriction on those tensors and treats them by the same presence-of-factor rule.

Let $\mathcal L$ be the degree-preserving homological operator induced by the tangential Hamiltonian and the complete quadratic $(a,b)$ dynamics. Equivalently,

$$
\mathcal L P=\left.\frac d{dt}P\circ\Phi_t\right|_{t=0}.
$$

For every fixed $j$, define

$$
\boxed{\quad
G_j=
\int_0^\infty P_{j,u}\circ\Phi_{-t}\,dt
-\int_0^\infty P_{j,s}\circ\Phi_t\,dt.
\quad}
\tag{8}
$$

The first integrand has at least one exponentially contracting unstable factor under backward evolution; the second has at least one exponentially contracting stable factor under forward evolution. All their other factors are of the same contracting type or belong to the polynomially bounded center. For each finite base-derivative order $q$, the integrands therefore obey a bound of the form

$$
C_{j,q}e^{-\eta t}(1+t)^{M_{j,q}}|w|^j.
\tag{9}
$$

Consequently $G_j$ is a smooth real homogeneous polynomial, with all finite base derivatives, and

$$
\mathcal L G_j=P_{j,u}+P_{j,s}.
\tag{10}
$$

The definition is equivariant because it uses the actual invariant flow and invariant bundle projections. No scalar denominator, center-frequency division, or formal nonresonance assumption occurs. The bounds in (9) are allowed to deteriorate with $j$.

## Finite canonical induction

Fix $N$ in advance. In the initial adapted product tube, let $\mathcal I$ be the ideal of functions vanishing at the zero section $w=0$. Degrees below refer to transverse Taylor order in this ideal, with base variables assigned degree zero and longitudinal actions degree one.

Suppose that degrees below $j$, where $3\le j\le N$, have already been normalized:

$$
H_{ab}^{(j-1)}
=p_1+Q_2
+\sum_{k=3}^{j-1}(P_{k,0}+P_{k,\mathrm{mix}})
+P_j+O(\mathcal I^{j+1}).
\tag{11}
$$

Take the actual degree-$j$ Taylor coefficient $P_j$ of this Hamiltonian and construct $G_j$ by (7)–(8). Cut $G_j$ off only outside a fixed small tube, and use the sign of its time-one Hamiltonian map that subtracts $\mathcal L G_j$ from degree $j$.

The degree bookkeeping is finite and triangular. A normal Poisson bracket of degrees $k,j$ has degree at least $k+j-2$. A base/action bracket has degree at least $k+j-1$. The bracket with $p_1+Q_2$ has degree-$j$ part $\mathcal L G_j$; all other parts have degree at least $j+1$. Hence:

* Brackets of $G_j$ with any previously retained term of degree $k\ge3$ start at degree $j+1$.
* A second bracket with $G_j$ after its degree-$j$ homological contribution starts at degree $2j-2\ge j+1$.
* The constant, linear, and quadratic jets are unchanged.

These statements are equally valid in a compatible bundle connection: the degree-preserving part is the intrinsic linearized flow, while curvature and higher base/action contributions have higher transverse order. They can also be checked in local canonical charts, where the displayed bracket degree bounds are literal.

It follows that the new degree-$j$ coefficient is exactly

$$
P_{j,0}+P_{j,\mathrm{mix}}.
\tag{12}
$$

Proceeding successively through $j=N$ proves (1). Each map fixes the zero section and its first derivative. Shrinking the common tube finitely many times gives a genuine smooth canonical transformation $\Psi_N$, not only a formal jet. It is a composition of finitely many real Hamiltonian flows.

For each fixed finite collection of derivative orders, there are a radius $r_N>0$ and constants $C_{N,q,\alpha}$ such that

$$
\left|\partial_\vartheta^q\partial_w^\alpha R_{N+1}\right|
\le C_{N,q,\alpha}|w|^{N+1-|\alpha|},
\qquad |\alpha|\le N+1,\quad |w|<r_N.
\tag{13}
$$

All generators act in the $(a,b)$ factor, so (5) proves the exact full formula (2) at every induction step. Brackets with the retained $S$-dependent coupling are not inserted into the $(a,b)$ homological equation. They are included exactly by composing its coefficient functions with $\Psi_N$.

## Hyperbolic derivative of the unnormalized coupling

The exact coupling in (2) has an additional useful structural bound. At a point of the torus saturation, the stabilizer $\operatorname{Spin}(5)$ acts trivially on each component of $S=(s,c)$ and by copies of its nontrivial vector representation on $U,S_h$. Therefore an equivariant coefficient multiplying $S_rS_s$ has no first derivative in a hyperbolic direction at the zero section:

$$
\partial_U V_{rs,N}(\vartheta,0)
=\partial_{S_h}V_{rs,N}(\vartheta,0)=0.
\tag{14}
$$

This also follows initially from the absence of a scalar invariant containing exactly one unused spatial vector. Every map in the induction is equivariant and fixes the zero section and its first derivative, so the property persists. A first-order spectral classification of the $(s,c)$ block is not involved.

Taylor's theorem on the fixed $N$ tube yields

$$
\left|\partial_{U,S_h}V_{rs,N}(\vartheta,w)\right|
\le C_N|w|.
$$

In particular the complete unnormalized coupling satisfies

$$
\boxed{\quad
\left|\partial_{U,S_h}
\sum_{r,s}S_rS_s V_{rs,N}(\vartheta,w)\right|
\le C_N |S|^2|w|.
\quad}
\tag{15}
$$

The same estimate holds after any fixed finite number of base derivatives, with an $N$-dependent constant. This preserves the actual coupling rather than asserting that its resonances can be removed. It supplies the factor $\rho_{ab}|S|^2$ on a tube $|w|\le\rho_{ab}$ that is needed in a separate quantum commutator estimate.

## Covariance and finite-order scope

The generators are real scalar functions constructed from the actual flow and invariant bundle splitting. Compact symmetries and inherited finite identifications commute with their construction. The normal form therefore preserves the full stabilizer covariance and the existing action and metaplectic holonomies. Nothing requires replacing a coefficient-bundle section by a scalar function with trivial boundary conditions.

Quantizing a fixed $\Psi_N$ is a fixed finite-order transfer. The complete Clifford term must be transported with it; no matrix eigenspace is selected. Because the map acts only on the $(a,b)$ factor, it does not remove the original $s$-dependent Clifford term. Bounds for the transformed matrix symbol and the finite transfer error depend on $N$, just as the scalar bounds do.

The theorem is quantified separately for each fixed $N$. It permits a later slow diagonal choice only after the quantum error, cutoff, and radius requirements have been listed and met at each stage. It does not give uniform symbolic estimates for arbitrary $N=N(h)$, an infinite canonical map, or a fixed-radius spectral gap.

All 45 variables remain in (2). The $(a,b)$ pure hyperbolic terms have been removed to the prescribed degree, every mixed stable/unstable monomial has been retained, and the entire $(s,c)$ Hamiltonian and its exact quadratic coupling remain present. The associated quantum residual or collar alternative requires the separate bounded-observable argument.
