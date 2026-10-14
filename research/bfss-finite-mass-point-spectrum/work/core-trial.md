# A 450-dimensional physical ground-state trial

Status: an explicit finite-dimensional family of physical Dirichlet trial vectors, with its exact common Rayleigh quotient and a sufficient truncated-moment criterion for energy $O(1/N)$ at the natural radius. The criterion has not been established for the actual rank-dependent ground-state measure. No uniform ground-state moment or tail estimate is assumed. Written 2026-10-12. The derivation has not received a separate independent review.

The later [actual ground anisotropy bound](ground-anisotropy-bound.md) supplies a quantitative local lower bound from compact quadrupole response moments. With additional local probability-ratio bounds, it would give relative anisotropy of order $N^{-1}$ at natural radius, weaker than the sufficient $N^{-1/3}$ scale below. It does not control the weighted boundary cost. A separate [radial Clifford trial](radial-clifford-trial.md) now protects its norm independently of spatial Gram anisotropy; its remaining sufficient input is a truncated radial spinor derivative and cutoff estimate.

## Result

Let $\Omega_N$ be the accepted normalized BFSS zero state, and write

$$
\rho_N(X)=\|\Omega_N(X)\|^2,\qquad d\mu_N=\rho_N(X)\,dX,
\qquad r^2=\sum_{i=1}^9\operatorname{Tr}(X_i^2).
$$

The accepted threshold theorem makes $\Omega_N$ a Spin(9) singlet, so $\mu_N$ is rotation invariant. Define the real symmetric spatial Gram matrix and its traceless part by

$$
G_{ij}(X)=\operatorname{Tr}(X_iX_j),\qquad
A(X)=G(X)-\frac{r^2}{9}I_9,\qquad
s(X)=\operatorname{Tr}A(X)^2.
\tag{1}
$$

Let $\mathcal T_4$ be the space of real symmetric traceless rank-four tensors on $\mathbb R^9$, with the Euclidean tensor inner product. It has dimension

$$
\dim\mathcal T_4=\binom{12}{4}-\binom{10}{2}=450.
$$

Here and below symmetrization is the orthogonal, averaged symmetrization. Put

$$
F(X)=\operatorname{STF}_4\operatorname{Sym}(A(X)\otimes A(X))\in\mathcal T_4.
\tag{2}
$$

For any nonzero real radial $\chi\in C_c^\infty([0,R))$ that is smooth as a function of $X$, choose an orthonormal real basis $T_1,\ldots,T_{450}$ of $\mathcal T_4$ and define

$$
\Psi_a(X)=\chi(r)\langle T_a,F(X)\rangle\Omega_N(X),
\qquad a=1,\ldots,450.
\tag{3}
$$

These are 450 linearly independent physical Dirichlet form vectors in $B_R$, all orthogonal to the actual global zero state. Their complex span has the single Rayleigh quotient

$$
\boxed{
\mathcal R_4(\chi)
=\frac{\tfrac12\int\sum_{a=1}^{450}
 |\nabla(\chi\langle T_a,F\rangle)|^2\,d\mu_N}
 {\int\chi^2\|F\|^2\,d\mu_N},
\qquad
\lambda_{450}^D(R)\leq\mathcal R_4(\chi).
}
\tag{4}
$$

In particular this is an upper bound for $\lambda_{256}^D(R)$. Every integral is truncated by a compact cutoff; no eighth ground-state moment is required.

For a nonnegative nonincreasing radial cutoff, define three finite quantities

$$
\begin{aligned}
M_\chi&=\int\chi^2s^2\,d\mu_N,\\
D_\chi&=\int\chi^2r^2s\,d\mu_N,\\
B_\chi&=\int(\chi')^2s^2\,d\mu_N.
\end{aligned}
\tag{5}
$$

The first two are strictly positive for a nonzero cutoff. An explicit consequence of (4) is

$$
\boxed{
\lambda_{450}^D(R)
\leq
\frac{50336}{441}\frac{D_\chi}{M_\chi}
+\frac{143}{98}\frac{B_\chi}{M_\chi}.
}
\tag{6}
$$

Thus the sufficient information is a truncated anisotropy moment and a weighted cutoff cost. It is not necessary to exhibit 256 disjoint radial packets or to assume that a fixed fraction of the global ground state lies in the ball.

## Physical and symmetry justification

The accepted [threshold manuscript, theorem `thm:main`](../input/openai/threshold-bound-state/sections/01-introduction.tex), supplies the unique even Spin(9)-invariant zero state. Its [charge-domain and symbol lemma](../input/openai/threshold-bound-state/sections/02-algebra.tex), `lem:domains` and `alg:symbol`, gives, for every real smooth compactly supported gauge-invariant multiplier $f$,

$$
q_H[f\Omega_N]=\frac12\int|\nabla f|^2\,d\mu_N.
\tag{7}
$$

Gauge transformations act on the color indices and leave $G$, $A$, and $F$ unchanged. The multipliers in (3) are therefore physical. Compact support and local regularity of $\Omega_N$ put the vectors in the ball form domain. The construction is even in fermion parity.

Under spatial rotation, $F$ transforms as a symmetric traceless rank-four tensor. The complexification of this representation is irreducible: it is the degree-four spherical-harmonic representation in nine dimensions. One elementary description is that a rotation-invariant operator on that harmonic space has a zonal kernel, and the harmonic polynomial invariant under the stabilizer of one axis is unique up to scale; the kernel is consequently a scalar multiple of the reproducing kernel. This also rules out additional complex intertwiners.

The map

$$
T\longmapsto\chi\langle T,F\rangle\Omega_N
\tag{8}
$$

intertwines this representation with the physical rotation action. Both its Hilbert Gram form and its Hamiltonian form are invariant Hermitian forms. They are therefore scalar multiples of the same inner product on $\mathcal T_4\otimes\mathbb C$. In the basis used in (3),

$$
\begin{aligned}
\langle\Psi_a,\Psi_b\rangle
&=\frac{\delta_{ab}}{450}
\int\chi^2\|F\|^2\,d\mu_N,\\
q_H(\Psi_a,\Psi_b)
&=\frac{\delta_{ab}}{450}
\frac12\int\sum_c|\nabla(\chi\langle T_c,F\rangle)|^2\,d\mu_N.
\end{aligned}
\tag{9}
$$

For the second equality, compute the trace using (7) for each real basis multiplier, then use the invariant Hermitian form. This step is material: the argument does not extend the real scalar identity (7) to arbitrary complex multipliers by assuming that the ground-state current vanishes. The possible complex cross terms are fixed by representation invariance, not discarded.

The denominator in (9) is positive. The polynomial $F$ is nonzero, for example on a configuration with $X_1\ne0$ and $X_2=\cdots=X_9=0$. A nonzero analytic ground spinor cannot vanish on an open set, and a nonzero polynomial has no open zero set. Their product is consequently nonzero on an open subset of any nonempty radial region where $\chi\ne0$. The exact norm formula below also makes this positivity transparent. It follows that (8) is injective and gives 450 independent vectors.

Finally, $\int\chi F\,d\mu_N$ is a rotation-invariant vector in a nontrivial irreducible representation, so it vanishes. This proves $\langle\Omega_N,\Psi_a\rangle=0$ without a ground-state tail estimate. Equations (9) and Dirichlet min--max prove (4).

The ground-state scalar line is not being treated as a Hamiltonian-invariant subspace. The necessary coupling to perpendicular spinor directions is established in [ground-transform-coupling.md](ground-transform-coupling.md). Only its valid trial form identity is used here.

## Tensor estimate

For an auxiliary vector $t\in\mathbb R^9$, the polynomial represented by $F$ is

$$
\langle F,t^{\otimes4}\rangle
=(t^tAt)^2
-\frac4{13}|t|^2t^tA^2t
+\frac{2s}{143}|t|^4.
\tag{10}
$$

It is harmonic in $t$, as can be checked by one Laplacian, and is the degree-four harmonic projection of $(t^tAt)^2$. To compute its tensor norm, write $S=\operatorname{Sym}(A\otimes A)$. Its first and second traces are

$$
S'_{ij}=\frac23(A^2)_{ij},\qquad S''=\frac23s,
$$

while

$$
\|S\|^2=\frac13s^2+\frac23\operatorname{Tr}A^4.
$$

The orthogonal traceless projection and these contractions give

$$
\boxed{
\|F\|^2
=\frac{49}{143}s^2+\frac6{13}\operatorname{Tr}A^4,
\qquad
\frac{49}{143}s^2\leq\|F\|^2\leq s^2.
}
\tag{11}
$$

For the upper bound use $\operatorname{Tr}A^4\leq s^2$; in fact the displayed formula gives the slightly smaller factor $115/143$ in place of one. In particular $F=0$ if and only if $A=0$.

Use an orthonormal color basis and coordinates $X_k^a$. Direct differentiation of (1) gives

$$
\sum_{k,a}\|\partial_{X_k^a}A\|^2
=\left(20-\frac49\right)r^2
=\frac{176}{9}r^2.
\tag{12}
$$

Both symmetrization and traceless projection are orthogonal contractions. Since

$$
\partial F
=2\operatorname{STF}_4\operatorname{Sym}(A\otimes\partial A),
$$

equation (12) implies

$$
\boxed{
\sum_{k,a}\|\partial_{X_k^a}F\|^2
\leq\frac{704}{9}r^2s.
}
\tag{13}
$$

The polynomial $F$ is homogeneous of degree four in the physical coordinates $X$, so $X\cdot\nabla F=4F$. Therefore a radial cutoff has the exact pointwise identity

$$
\sum_a|\nabla(\chi F_a)|^2
=\chi^2\|\nabla F\|^2
+(\chi')^2\|F\|^2
+\frac{8\chi\chi'}r\|F\|^2.
\tag{14}
$$

For $\chi\geq0$ nonincreasing, the last term is nonpositive. Equations (11)--(14) bound the numerator in (4) by

$$
\frac{352}{9}D_\chi+\frac12B_\chi,
$$

and its denominator from below by $(49/143)M_\chi$. This proves (6). Smooth cutoffs constant near zero avoid any radial regularity issue there.

## Natural-radius criterion

For $R=Cs_N$, where

$$
s_N=\sqrt{N^2-1}\,N^{-1/6},
$$

define the dimensionless quantities

$$
\eta_N^2=\frac{M_\chi}{R^2D_\chi},
\qquad
\beta_N=\frac{R^2B_\chi}{M_\chi}.
\tag{15}
$$

Here $0<\eta_N\leq1$, because $s\leq r^4$ and $r\leq R$ on the support. The first quantity measures the weighted spatial anisotropy that survives the cutoff; the second measures its weighted boundary cost. Equation (6) reads

$$
\boxed{
\lambda_{450}^D(Cs_N)
\leq\frac1{C^2s_N^2}
\left(\frac{50336}{441}\eta_N^{-2}
+\frac{143}{98}\beta_N\right).
}
\tag{16}
$$

Consequently,

$$
\eta_N^{-2}+\beta_N=O(N^{2/3})
\quad\Longrightarrow\quad
\lambda_{450}^D(Cs_N)=O(N^{-1}),
\tag{17}
$$

and the stronger condition $\eta_N^{-2}+\beta_N=o(N^{2/3})$ gives $2N\lambda_{450}^D(Cs_N)\to0$.

In a shell with $r$ comparable to $R$, $\eta_N$ measures the relative quadrupole size $\sqrt{s}/r^2$ through the ratio in (15). Thus a relative anisotropy of order at least $N^{-1/3}$, together with the displayed control of the cutoff term, is sufficient for the target energy scale. This is a condition on actual truncated moments, not a claimed typical size of the BFSS anisotropy.

The ratios in (15) are unaffected if all relevant ground-state probability weights acquire the same small factor. They therefore do not require a rank-uniform positive probability inside the ball. Conversely, an extremely unfavorable ratio between the cutoff transition and its interior is recorded by $\beta_N$ and cannot be ignored.

There is also an optional additional trial. The vector $\chi\Omega_N$ is a rotation singlet and is orthogonal, in both norm and Hamiltonian form, to the 450-dimensional space (3). Hence

$$
\lambda_{451}^D(R)
\leq\max\left\{\mathcal R_4(\chi),
\frac{\tfrac12\int(\chi')^2\,d\mu_N}
 {\int\chi^2\,d\mu_N}\right\}.
\tag{18}
$$

This formula makes its additional weighted cutoff requirement explicit.

## Internal zero-state cutoff for a proper block

There is a separate, weaker-than-tightness condition for using a large proper-block zero state in a physical trial construction. It is useful to distinguish this internal cutoff issue from the energy cost of lifting the block into the full matrix model.

Let $n=N-1$, and let $\Omega_n$ be the accepted normalized zero state of the internal $SU(n)$ model. Fix $0<c<C$, and choose a real radial cutoff $\zeta_n$ equal to one for $r_n\le cs_n$, supported for $r_n<Cs_n$, and satisfying $|\zeta_n'|\le [(C-c)s_n]^{-1}$ in the Lipschitz form sense. Put

$$
p_n=\Pr_{\Omega_n}(r_n\le cs_n),\qquad
t_n=\Pr_{\Omega_n}(cs_n<r_n<Cs_n),\qquad
u_n=\frac{\zeta_n\Omega_n}{\|\zeta_n\Omega_n\|}.
$$

The exact scalar cutoff identity gives

$$
\boxed{
q_n[u_n]
\le\frac{t_n}{2(C-c)^2s_n^2p_n}.
}
\tag{19}
$$

In particular, $p_n\gg N^{-2/3}$ is sufficient for $q_n[u_n]=o(N^{-1})$, since $t_n\le1$ and $s_n^2\asymp N^{5/3}$. The weaker bound $p_n\ge c_0N^{-2/3}$ gives $q_n[u_n]=O(N^{-1})$. A fixed positive probability in the natural ball is not required. The sharper sufficient condition is $t_n/p_n=o(N^{2/3})$, directly from (19).

These compact internal vectors also have explicit coarse kinetic and potential bounds independent of the small normalization probability. In the notation $q_n=K_n+V_n+F_n$, the actual fermion estimate $F_n(X)\ge-B_n r_n$, $B_n=4\sqrt{2n(n^2-1)}$, gives

$$
\boxed{
K_n[u_n]+V_n[u_n]
\le q_n[u_n]+B_nCs_n
=q_n[u_n]+O(n^{7/3}).
}
\tag{20}
$$

Every radius moment of $u_n$ is bounded by its compact support. Thus using this cutoff does not require rank bounds on untruncated ground-state moments. Equations (19)--(20) provide the internal form data, not a bound on every derivative that an additional dressing might use.

For a $1+(N-1)$ split with block-center difference $d\in\mathbb R^9$, the center contribution to the full squared matrix radius is $(n/N)|d|^2$. Therefore an internal cutoff at $Cs_n$ and a relative center distance comparable to $s_N$ are geometrically compatible with a larger fixed multiple of the natural radius. This observation does not construct a full-space trial: a state supported exactly on the block-diagonal locus has zero ambient measure, and a normalized transverse profile, the physical gauge factors, and its full charge energy must still be controlled. In particular, the 256-dimensional relative-fermion fiber cannot be counted as 256 low physical states before that lift is established.

No lower bound on $p_n$ of the strength needed in (19) is presently proved. The radial barrier bounds small-core probability from above, and the accepted fixed-rank moments do not bound this natural-radius probability from below. Even if (19) were available, the energy of the full proper-block lift would remain a separate requirement. The unconditional 450-dimensional family in (3) has no such lift issue, but instead needs the actual anisotropy and cutoff ratios in (15).

## Missing estimate

The accepted uniqueness theorem gives one global zero state and its symmetries; its source explicitly permits constants to depend on fixed $N$. The fixed-rank moment result in [ground-measure.md](ground-measure.md) supplies moments below order five with constants depending on the unknown exterior starting radius. Neither result bounds $\eta_N$ below or $\beta_N$ above at $R=Cs_N$.

Absolute continuity and analyticity imply only $M_\chi,D_\chi>0$ at each fixed rank. They give no rank-uniform lower bound on their ratio. In particular, concentration near spatially isotropic Gram matrices $G\approx(r^2/9)I_9$ can make the useful quadrupole ratio small. Concentration close to the outer cutoff can independently make its weighted cost large. Neither behavior is ruled out by a lower-radius barrier or by ground-state uniqueness.

There is an explicit physical configuration showing why a pointwise anisotropy bound cannot follow from the radius alone. For $N\geq4$, choose nine Hilbert--Schmidt orthonormal traceless Hermitian matrices $T_i$ and set $X_i=(r/3)T_i$. Then $G=(r^2/9)I_9$ and $A=F=0$ at any prescribed radius. The matrices can be chosen noncommuting, for example by including an embedded noncommuting pair before completing the orthonormal list. Thus even noncommutation and natural radius do not enforce the required Gram anisotropy. A uniform radial ground-state quantile, if separately obtained, would still not by itself establish (17).

Thus (3) is an actual physical trial family and (4), (6), and (16) are unconditional finite-rank inequalities. The natural-scale estimate (17) is conditional on the stated measurable quantities. No assertion is made that the 256th Dirichlet gap is false for the actual model, and these trial vectors do not imply positive spectral atoms.

## Forty-fourth-batch continuation

The [compact binary data theorem](binary-compact-charge-data.md) sharpens the zero-state cutoff condition to the radial resistance $B_n(R)=\sup_xM_n(x)\int_x^Rdt/w_n(t)$, with cutoff energy between $1/(8B_n)$ and $1/(2B_n)$. Its strong natural-ball threshold is sufficient for the conditional physical binary energy lift and 256-dimensional trial space. The required actual radial-distribution lower bound remains unproved.
