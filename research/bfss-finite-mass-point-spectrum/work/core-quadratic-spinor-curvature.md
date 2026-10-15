# Actual spinor dispersion and transverse curvature

Status: a rank-independent lower bound on the dispersion of the actual modified Gaussian–Slater fast vacua, in terms of their transverse internal-curvature action. The proof retains the cubic dependence of the actual selected charge on its spinor. It does not identify that action with the entire internal curvature or prove global annular observation. Written 2026-10-16.

The inputs are the exact quadratic slice and modified charge in [actual quadratic capture](core-quadratic-capture.md), and the normalized weights in the [spinor frame](core-quadratic-spinor-frame.md). All modified vacua below are in one common density-flat fast coordinate space. The unmodified component-slice common-kernel theorem is not used.

## Result

Fix the radius bound, quadratic separation, peeled-rank bound and selected-symbol buffer of the quadratic construction. Decrease the fixed curvature threshold once more if necessary. Write

$$
\lambda=hs,\qquad \varepsilon=h/s,\qquad
w_g=f_g^2,\qquad 0\le w_g\le2,\qquad \int w_g\,dg=1.
\tag{1}
$$

For each active label, let $\Omega'_g(b)$ be the uncut, normalized Gaussian–Slater vacuum of the actual modified $E'_{v_g}$. Define

$$
\Phi_0(b)=\int w_g(b)|\Omega'_g(b)\rangle\langle\Omega'_g(b)|\,dg,
\qquad d_0(b)=1-\|\Phi_0(b)\|.
\tag{2}
$$

Every fast phase is retained. No phase convention for pairwise overlaps is required.

Use the real compact-bracket convention of the exact charge. Define its internal-curvature columns $\mathcal F_j\in\mathfrak k^9$ by

$$
C_s(v)^*B_{s0}(v)=\sum_{j=1}^9 n_j(v)\mathcal F_j,
\qquad n_j(v)=v^t\gamma^jv.
\tag{3}
$$

For $B_{s0}(v)=-\sum_{k<j}\gamma^{kj}v\otimes[b_k,b_j]$, the $k$th component is $(\mathcal F_j)_k=-[b_k,b_j]$. A simultaneous bracket sign changes none of the norms.

Let $Lz=\sum_i\{b_i,z_i\}$ and $E_b:\mathbb R^{8m}\to\ker L$ be an orthonormal slice frame. Let $Z(z)q=([q,z_i])_i$ be the fast-color gauge action into the slow tuple. Define

$$
\mathfrak C(b)=\sum_{j=1}^9
\big\|x\longmapsto Z(E_bx)^*\mathcal F_j\big\|_{\mathrm{HS}}^2.
\tag{4}
$$

This is the Hilbert–Schmidt norm of an actual linear map from the normal slice, with nine curvature columns. It is independent of the orthonormal frame $E_b$ and invariant under block gauge changes. There are constants $c,C,d_*>0$, independent of $m$ and the large block rank, such that

$$
\boxed{
d_0\ge c\min\{1,\mathfrak C\},
\qquad
\mathfrak C\le C d_0\quad\hbox{when }d_0\le d_*.
}
\tag{5}
$$

The second assertion is stronger locally. The truncation in the first is essential to the present proof: the number of active curvature directions may grow with rank.

Consequently an actual packet estimate

$$
\int d_0(b)\|\psi(b)\|^2\,db\le\mathcal E
\tag{6}
$$

implies

$$
\int\min\{1,\mathfrak C(b)\}\|\psi(b)\|^2\,db\le C\mathcal E.
\tag{7}
$$

It also controls the full $\mathfrak C$ moment on $\{d_0\le d_*\}$. No derivative of a vacuum, weight or packet enters (5).

## Actual polynomial charge

At fixed $b$, use the same real fast and slow Clifford spaces for all spinors. The accepted exact graph formula is

$$
T_v(z)=-C_f(v)H Z(z)^*C_s(v)^*,
\qquad H=L^*\mathcal A_0^{-*},\qquad \mathcal A_0=LV.
\tag{8}
$$

The maps $H,Z,L,V$ are independent of $v$, while $C_f,C_s$ and $B_{s0}$ are linear in $v$. The old frozen $E_v$ is linear and

$$
E'_v=E_v-s\,\theta_f\bigl(T_v(z)B_{s0}(v)\bigr).
\tag{9}
$$

The rank-three real gamma matrix is skew-symmetric, so $v^t\gamma^{kij}v=0$. Expanding $\gamma^k\gamma^{ij}$ proves (3). Thus the actual family has degree one and three, with correction coefficient

$$
\mathscr C(v,z)=\sum_{i,j=1}^9\gamma^iv\,n_j(v)\otimes A_{ij}(z),
\qquad
A_{ij}(z)=\bigl(H Z(z)^*\mathcal F_j\bigr)_i.
\tag{10}
$$

In particular it cannot be treated as a linear spinor family. Set $t=\sqrt\varepsilon x$, so $E'_v/\sqrt\lambda$ has uniformly bounded normalized coefficients. Let $\mathcal H_3$ be orthogonal projection onto degree-three spherical harmonics on $S^{15}$, acting coefficientwise, and define

$$
\mathscr R_3(v,x)=\mathcal H_3[\mathscr C(v,E_bx)],
\qquad
\mathfrak D(b)=\int_{S^{15}}
\|\mathscr R_3(v,\cdot)\|_{\mathrm{HS}}^2\,d\sigma(v).
\tag{11}
$$

Exactly, since $s\sqrt\varepsilon=\sqrt\lambda$,

$$
\mathcal H_3[E'_v/\sqrt\lambda]
=\theta_f(\mathscr R_3(v,x)).
\tag{12}
$$

This is multiplication linear in $x$, with no fast or slow derivative.

## Bounded spinor weight

The real unit spinor sphere is $\operatorname{Spin}(9)/\operatorname{Spin}(7)$, so Haar measure pushes forward to normalized spherical measure on $S^{15}$. This representation fact is described in the appendix of [Daura Serrano, Kohn and Lawn, “G-invariant spin structures on spheres”](https://link.springer.com/article/10.1007/s10455-022-09855-z). Only this group action is used from that source.

For $\mathscr P=\mathcal H_1\oplus\mathcal H_3$ and each fixed $M<\infty$, there is $c_M>0$ such that any measurable density $0\le\omega\le M$, $\int\omega\,d\sigma=1$, satisfies

$$
\int\omega|p|^2\,d\sigma\ge c_M\int|p|^2\,d\sigma,
\qquad p\in\mathscr P.
\tag{13}
$$

A nonzero polynomial in this fixed finite-dimensional space has a zero set of measure zero. Compactness of its $L^2$ unit sphere therefore gives, for sufficiently small $\tau_M>0$,

$$
\sup_{\|p\|_{L^2}=1}\sigma\{|p|\le\tau_M\}<1/(2M).
\tag{14}
$$

Otherwise uniformly convergent unit polynomials would limit to a unit polynomial with a positive-measure zero set. At least half the weighted mass lies outside the set in (14), proving (13). The same Gram-matrix inequality holds for Hilbert-valued polynomials, independently of their target dimension.

A group density pushes forward with the same upper bound, even if it varies on a stabilizer fiber. In particular (13) applies with $M=4$ to the original weight restricted and normalized on any set of weighted mass at least $1/2$. The degree-one special case gives $\int w_gv_gv_g^t\,dg\ge cI_{16}$; the cubic part requires the full statement.

## Fidelity and oscillator energy

For active labels set

$$
F_{gh}=|\langle\Omega'_g,\Omega'_h\rangle|^2.
\tag{15}
$$

The uniform bounds on the actual canonical phase-to-fermion map put every bosonic and fermionic excitation frequency of $E_h'^2/\lambda$ in a fixed interval $[c,C]$. Its zero vector is the product of the actual scalar Gaussian, including its quadratic phase, and the pure fermionic vacuum. Then

$$
F_{gh}\ge\tfrac12
\quad\Longrightarrow\quad
\lambda^{-1}\|E'_h\Omega'_g\|^2\le C(1-F_{gh}).
\tag{16}
$$

Here is a dimension-independent proof. Express the $g$ vacuum in the creation variables of the $h$ oscillator. The bosonic symplectic singular-value decomposition has squeezing parameters $r_\nu$; passive factors preserve the target vacuum. The fermionic canonical pair decomposition has angles $\theta_\nu$. Thus

$$
F_{\mathrm b}=\prod_\nu(\cosh r_\nu)^{-1},
\qquad
\langle\mathcal N_{\mathrm b,h}\rangle_g=\sum_\nu\sinh^2r_\nu,
\tag{17}
$$

and

$$
F_{\mathrm f}=\prod_\nu\cos^2\theta_\nu,
\qquad
\langle\mathcal N_{\mathrm f,h}\rangle_g=2\sum_\nu\sin^2\theta_\nu.
\tag{18}
$$

Occupied-projector principal angles give the equivalent Slater formula. Since $F_{gh}=F_{\mathrm b}F_{\mathrm f}\ge1/2$, each factor is at least $1/2$ and every $r_\nu$ is bounded by a fixed constant. Therefore

$$
\sum_\nu\sinh^2r_\nu\le C\sum_\nu\log\cosh r_\nu,
\qquad
\sum_\nu\sin^2\theta_\nu\le-\sum_\nu\log\cos^2\theta_\nu.
\tag{19}
$$

The full excitation number is at most $C[-\log F_{gh}]\le C(1-F_{gh})$. The uniform upper excitation frequency proves (16). The symplectic transformation includes the complete Gaussian phase.

## Detecting the cubic coefficient

The positive operator $\Phi_0$ has trace one, so

$$
\int\!\!\int w_gw_h(1-F_{gh})\,dg\,dh
=1-\operatorname{Tr}\Phi_0^2
\le1-(1-d_0)^2\le2d_0.
\tag{20}
$$

Choose active $g_0$ with inner average at most $2d_0$. If $d_0\le1/8$, the set $\mathcal G=\{h:F_{g_0h}\ge1/2\}$ has weighted mass $p\ge1-4d_0\ge1/2$. Its normalized density $\widetilde w_h=p^{-1}w_h\mathbf1_{\mathcal G}$ is bounded by four. By (16),

$$
\int\widetilde w_h\,\lambda^{-1}\|E'_h\Omega'_{g_0}\|^2\,dh
\le C d_0.
\tag{21}
$$

The vector $E'_v\Omega'_{g_0}/\sqrt\lambda$ is a Hilbert-valued polynomial in $\mathscr P$ in the common fast coordinates. Apply (13), then project orthogonally onto $\mathcal H_3$ and use (12):

$$
\int_{S^{15}}\|\theta_f(\mathscr R_3(v,x))\Omega'_{g_0}\|^2
\,d\sigma(v)\le C d_0.
\tag{22}
$$

For real $r$, $\theta_f(r)^2=|r|^2/2$. The Gaussian covariance in $x$ is bounded below by $cI$, because its positive quadratic oscillator symbol has uniform lower and upper bounds. Hence

$$
\int_{S^{15}}\|\theta_f(\mathscr R_3(v,x))\Omega'_{g_0}\|^2
\,d\sigma(v)\ge c\mathfrak D(b).
\tag{23}
$$

This lower bound does not depend on its fermionic Slater state. Consequently

$$
\mathfrak D(b)\le C d_0(b)\qquad(d_0\le1/8).
\tag{24}
$$

The label $g_0$ is selected only for a pointwise proof, with no differentiation or measurable selection required.

## Cubic spinor kernel

For a real $9\times9$ matrix $A$ put

$$
\mathcal T_A(v)=\sum_{i,j}A_{ij}\gamma^iv(v^t\gamma^jv).
\tag{25}
$$

Its cubic harmonic vanishes exactly when $A$ is scalar. Indeed vanishing means $\mathcal T_A(v)=Mv$ on the unit sphere for a fixed real $M$. A unit vector in the $\pm1$ eigenspace of $\gamma(n)$ has vector bilinear $\pm n$, by anticommutation with each transverse gamma matrix. On the two eigenspaces the identity therefore gives

$$
M=\gamma(An)\gamma(n)\qquad\hbox{for every unit }n\in S^8.
\tag{26}
$$

Taking the trace shows that the symmetric part of $A$ is $cI$. If $K$ is its skew part, taking $n=e_j$ makes the nonscalar part of (26) equal to $\sum_iK_{ij}\gamma^i\gamma^j$. Its bivector support must consist of pairs containing $j$ for every $j$. These supports have empty intersection in nine dimensions; hence $K=0$.

Conversely $\sum_i(v^t\gamma^iv)\gamma^iv=v$ on the real unit spinor sphere. This holds at a $\gamma^9$-positive reference spinor and everywhere by Spin(9) transitivity. Scalar $A$ therefore contributes only degree one. Finite-dimensional norm equivalence yields

$$
\int_{S^{15}}|\mathcal H_3\mathcal T_A(v)|^2\,d\sigma(v)
\asymp\|A-(\operatorname{tr}A)I/9\|_{\mathrm{HS}}^2.
\tag{27}
$$

Apply this fixed 81-dimensional statement to every real fast-color and every normal-coordinate component of (10).

## Removing the scalar spatial tensor

Write $L^*q=(L_iq)_i$, with $L_iq=A_iq+qB_i$ in rectangular complex notation. The fixed radius and quadratic gap imply

$$
\|L_i\|\le C,\qquad
\|L^*q\|\ge a\|q\|,\qquad
\|[L_i,L_j]\|\le C\kappa,
\tag{28}
$$

where $a>0$ is rank independent. The lower bound also follows from invertibility of $LV$ and the upper bound on $V$.

For arbitrary $q_j$ and $c$, set $e_{ij}=L_iq_j-\delta_{ij}c$. First,

$$
\|q_j\|\le a^{-1}(\|c\|+\|e_{\cdot j}\|).
\tag{29}
$$

For each $i$ choose $j\ne i$. The exact relation

$$
L_ic=L_je_{ij}+[L_i,L_j]q_j-L_ie_{jj}
\tag{30}
$$

gives

$$
a\|c\|\le C\|e\|+C\kappa a^{-1}\|c\|.
\tag{31}
$$

Decrease the fixed curvature threshold to absorb the last term. Then $\|c\|+(\sum_j\|q_j\|^2)^{1/2}\le C\|e\|$, and

$$
\sum_j\|L^*q_j\|^2
\le C\inf_c\sum_{i,j}\|L_iq_j-\delta_{ij}c\|^2.
\tag{32}
$$

Take $q_j=\mathcal A_0^{-*}Z(E_bx)^*\mathcal F_j$. Both $\mathcal A_0$ and its inverse have uniform bounds. Equations (27)–(32), summed over an orthonormal $x$ basis, prove

$$
c\mathfrak C(b)\le\mathfrak D(b)\le C\mathfrak C(b).
\tag{33}
$$

The upper bound only uses fixed coefficient bounds. Together with (24), this proves the second part of (5), with $d_*=1/8$. For $d_0>d_*$, the first part follows from $\min\{1,\mathfrak C\}\le1$; for $d_0\le d_*$ it follows from the second part.

## Scope

The detected tensor is the actual internal-curvature action on normal slice directions through $Z^*\mathcal F_j$. No inequality identifying it with $\sum_{i<j}\|[b_i,b_j]\|^2$ has been proved here. Its kernel is a further algebraic question.

The proof does not infer an unbounded charge norm from the projection defect of an arbitrary physical vector. Its intermediate vector is an actual Gaussian–Slater vacuum; (16) is the necessary energy comparison on that vector.

Equation (7) applies to a physical packet after (6) is proved retaining graph rotation and the full slow-spinor coefficient space. A corrected-packet bound $\mathcal E=C(Q_{\mathrm{row}}/\lambda+s^{-2}M_{\mathrm{row}})$ gives exactly that right side in (7). It does not supply original annular mass, an exact eigenvector or point-spectrum exclusion.

## Provenance

The unit entry was read in full. The accepted quadratic graph and scalar frame were used at their stated scope without re-auditing them. The fidelity comparison, bounded-weight polynomial estimate, cubic harmonic calculation and transverse-curvature estimate are derived here. The linked primary paper was consulted only for the Spin(9) action on the unit spinor sphere. No numerical computation, other research unit, partner local source or excluded input was used.

## Full-curvature continuation

The companion [corrected packet theorem](core-quadratic-vacuum-compatibility.md) now resolves the algebraic kernel question at the same fixed small-curvature threshold. An exact Hilbert–Schmidt identity shows that (4) controls all rectangular commutators, hence $\ell\sum\|[A_i,A_j]\|_{\rm HS}^2+k\sum\|[B_i,B_j]\|_{\rm HS}^2$. On the original paid physical support, the potential and normal-coordinate cutoffs bound this quantity uniformly, allowing an untruncated observed moment. The frozen-background theorem (5) is unchanged; this additional original-packet conclusion uses the companion proof and its explicit support hypotheses.

## Fifty-eighth-batch continuation

The [actual vacuum-geometry theorem](core-quadratic-vacuum-geometry.md) now proves the matching upper bound by constructing one common horizontal Gaussian–Slater reference. Consequently the scalar dispersion is comparable to the truncated full weighted curvature. Its all-sixteen modified frozen source is controlled by that curvature; a nonzero normal derivative at a commuting background prevents differentiating this norm comparison as a physical source estimate.
