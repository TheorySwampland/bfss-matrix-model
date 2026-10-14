# Comparable phase-space gap

Date: 2026-10-14. Batch: 043. The unit [ENTRY](../ENTRY.md) was reread fully. This note combines two new quantum derivations: the [covariant orbit transfer](comparable-orbit-transfer.md) and the [logarithmic quadratic bound](comparable-quadratic-log-bound.md). The critical family and the certified complex normal exponents at amplitude ratio $\gamma^2/t=1/10$ are inputs from [comparable critical profile](perpendicular-varying-profile.md). Old certificates were not rerun.

## Result

There is a residual gap for actual compact physical profiles near a comparable-amplitude critical orbit, including profiles whose position and momentum widths grow. It retains all 45 configuration directions, the complete Clifford fiber, and the inherited compact covariance. The estimate uses a bound on phase-space moments; it is not a bound for arbitrary momenta in a configuration tube.

Fix the critical representative

$$
\omega=(s=0,\ c=\gamma C^\star,\ a=0,
\ b_4=O_1,\ b_5=O_2,\ b_6=O_3,
\ b_7=b_8=b_9=0),
\qquad \gamma^2=\frac1{10},
\tag{1}
$$

with the matrix normalization used in the input note. Write $\mathcal O=K_0\omega$ for its compact orbit, $K_0=\operatorname{Spin}(3)\times\operatorname{Spin}(6)$, and $H$ for the stabilizer. The orbit has dimension 15. Its Euclidean normal space $N$ has dimension 30.

The orbit transfer gives an exact isometry $I_R$ from the appropriate $H$-covariant full-fiber profiles to compact physical sections in a tube around $R\mathcal O$. Locally it uses

$$
y=Rk\omega+R^{-1/2}kz,
\qquad k\in K_0/H,\quad z\in N,
\tag{2}
$$

with the exact Jacobian half-density and the induced fiber action. This formula retains the 15 orbit variables; a profile is not treated as a bump at only one center. The inherited conjugation and half-return relations are imposed as well, using their compact induced actions.

Let $Z$ range over the 30 multiplication operators $z_j$ and the 30 operators $D_{z_j}$. For a normalized profile $\phi$, define

$$
M_k(\phi)=
\left(\sum_{0\le j\le k}\ \sum_{W\in\{Z\}^j}
\|W\phi\|^2\right)^{1/2},
\qquad M_0(\phi)=1.
\tag{3}
$$

The constants below absorb the fixed finite number of words. The profile is compactly supported in $|z|<\rho R^{3/2}$, with fixed small $\rho$, so that (2) is a genuine tube coordinate chart over the whole orbit.

There are constants $c,C>0$ such that, for every such normalized inherited-domain profile and every real $\lambda$,

$$
\boxed{\quad
\|(K-\lambda)I_R\phi\|
\ge
\frac{
\left[cR-C\left(R^{-1/2}M_2(\phi)
+R^{-2}M_3(\phi)+R^{-7/2}M_4(\phi)\right)\right]_+
}{C\log\!\left(e+C M_1(\phi)^2\right)}.
\quad}
\tag{4}
$$

Here $K$ is the actual complete averaged quartic operator. The notation $[x]_+=\max(x,0)$ only records when the bound is informative.

In particular, fix $C_0<\infty$. There are $\varepsilon_0>0$ and $R_0$ such that

$$
M_k(\phi_R)\le C_0 M_R^k\quad(1\le k\le4),
\qquad
1\le M_R\le\varepsilon_0R^{3/4},
\tag{5}
$$

implies, for all real $\lambda$ and $R\ge R_0$,

$$
\boxed{\quad
\|(K-\lambda)I_R\phi_R\|
\ge \frac{cR}{\log(e+C M_R^2)}
\ge \frac{c'R}{\log R}.
\quad}
\tag{6}
$$

The phase-space profile radius $M_R$ may grow as $R^{3/4}$. In the physical coordinates (2), both the normal displacement and the normal momentum divided by $R$ therefore have moment width of order $R^{1/4}$. Thus (6) treats growing profiles in a region where both $|b|$ and $|c|$ are of order $R$. It is a new region beyond the small-$c$ perpendicular tube.

## Actual reduced expression

Let $T=T_\omega\mathcal O$ and $N=T^\perp$. Denote by $G_N$ the compression of the constant kinetic matrix to $N$, and by $H_N$ the restriction of $D^2V_4(\omega)$. The leading reduced quadratic operator is

$$
Q_N=\frac12D_z^{\mathsf T}G_ND_z
+\frac12\langle z,H_Nz\rangle+F(\omega).
\tag{7}
$$

The complete Clifford matrix $F(\omega)$ acts on the full inherited finite fiber. It has not been replaced by one of its eigenvalues.

The orbit does not in general define a subspace preserved by $G$. The reduction in (7) is nevertheless the actual principal expression. Since the Hessian annihilates $T$, in the Euclidean splitting $T\oplus N$ one has

$$
GH=
\begin{pmatrix}
0&G_{TN}H_N\\
0&G_NH_N
\end{pmatrix}.
\tag{8}
$$

Its nonzero eigenvalues are exactly those of $G_NH_N$. Thus the certified complex hyperbolic modes descend to the zero-angular-momentum quotient. At the ratio in (1), the orbit's $G^{-1}$ Gram form is positive and nondegenerate: its color Schur block is $(8-24\gamma^2/\mu)I_3>0$. Consequently $G_N$ is nondegenerate with signature $(20,10)$. This is established directly in the orbit-transfer note and does not assume that an indefinite orthogonal complement coincides with the Euclidean one.

The exact reduced operator, with a symmetric extension away from the coordinate tube, has the form

$$
K_R=I_R^{-1}KI_R
=RQ_N+R^{-1/2}E_3+R^{-2}E_{4,R}
\tag{9}
$$

on supported profiles. Here $E_3$ is a full-fiber Weyl polynomial of total degree at most three. With $L=R^{3/2}$, the remainder is a finite sum of symmetric products of the form

$$
P(Z)\,b(z/L),
\qquad \deg P\le4,
\tag{10}
$$

including their adjoints. The matrix coefficients $b$ have fixed smooth compact extensions with uniformly bounded derivatives. Finite fiber generators are included among these coefficients.

The factorization (10), rather than an assertion of an isotropic symbol order in every phase-space derivative, is the relevant property. The exact gradient-form pullback keeps the expression symmetric. All normal kinetic terms, orbital derivative terms, Jacobian terms, the quartic potential, and the linear Clifford expression occur in (9).

## Logarithmic escape and remainder

The real symplectic normal form of $Q_N$ contains a two-coordinate loxodromic factor

$$
Q_{\mathrm h}=\beta\frac{x\cdot D_x+D_x\cdot x}{2}
+\vartheta(x_1D_{x_2}-x_2D_{x_1}),
\qquad \beta>0.
\tag{11}
$$

All other quadratic modes and the full Clifford matrix remain an arbitrary Hilbert-valued unitary factor. The [quadratic note](comparable-quadratic-log-bound.md) proves that

$$
A=\log(1+|x|^2)-\log(1+|D_x|^2)
\tag{12}
$$

satisfies

$$
i[Q_N,A]\ge cI,
\qquad
\|A\phi\|\le C\log(e+C M_1(\phi)^2).
\tag{13}
$$

One explicit constant before fixed-coordinate equivalences is $7\beta/20$. It follows from the exact commutator and the impossibility of simultaneous concentration in the position and momentum balls of radius $1/2$. The rotational part in (11) commutes with both logarithms.

Average (12) over the compact induced stabilizer, including the inherited discrete action where required. Since $Q_N$ commutes with that action, (13) survives. The averaged multiplier preserves the physical profile covariance. Its moment and commutator constants remain uniform by compactness.

For any fixed Weyl polynomial $P$ of degree $m$, replacing one canonical factor by its commutator with either logarithm gives

$$
\|[P,A]\phi\|\le C_P M_{m-1}(\phi).
\tag{14}
$$

Every derivative of either logarithm that occurs after this replacement is bounded. Moving its coefficient through the remaining canonical factors generates only further bounded derivatives and shorter words.

The slowly varying coefficients in (10) give one additional controlled term. After any fixed metaplectic coordinate change, write $b(z/L)$ by its Fourier integral. Each Fourier exponential is a Heisenberg translation of size $O(|\eta|/L)$. Since the gradients of the logarithms are bounded,

$$
\|[b(z/L),A]\|\le
\frac C L\int |\eta|\,|\widehat b(\eta)|\,d\eta.
\tag{15}
$$

The same estimate holds after up to four commutations with canonical coordinates. The coefficient extensions have uniform Fourier moments of every required finite order. Equations (14)–(15) therefore imply

$$
\|[E_3,A]\phi\|\le C M_2(\phi),
\qquad
\|[E_{4,R},A]\phi\|
\le C\left(M_3(\phi)+L^{-1}M_4(\phi)\right).
\tag{16}
$$

In particular, this step retains the actual variable metric remainder; it is not an estimate for a frozen polynomial alone.

Combining (9), (13), and (16) yields

$$
\langle\phi,i[K_R,A]\phi\rangle
\ge cR-C\left(R^{-1/2}M_2
+R^{-2}M_3+R^{-7/2}M_4\right).
\tag{17}
$$

The symmetric extended expression makes the exact residual pairing legitimate even though $A\phi$ need not remain compactly supported in the coordinate tube:

$$
|\langle\phi,i[K_R,A]\phi\rangle|
\le2\|(K_R-\lambda)\phi\|\,\|A\phi\|,
\qquad \lambda\in\mathbb R.
\tag{18}
$$

Only $K_R\phi$ is used in the residual. It agrees exactly with the physical pullback on the support of $\phi$. No self-adjoint extension of the quartic expression is selected. Equations (13), (17), and (18) prove (4).

Under (5), the first error in (17) is at most $CC_0\varepsilon_0^2R$. The other two are bounded by $CC_0\varepsilon_0^3R^{1/4}$ and $CC_0\varepsilon_0^4R^{-1/2}$. Choose $\varepsilon_0$ small and then $R_0$ large. They are absorbed into $cR$, proving (6).

## Localization cost and scope

An arbitrary global candidate is not known to satisfy (5) after localization. Even when it does, localization has a derivative cost. For a scalar invariant cutoff $\chi(z/M)$ inside the coordinate tube, supported where $|z|\le CM\ll L$, the actual reduced differential expression gives

$$
\|[K_R,\chi]\psi\|
\le C\left(
\frac R M\|1_{\mathcal A}D_z\psi\|
+\frac R{M^2}\|1_{\mathcal A}\psi\|
\right),
\tag{19}
$$

where $\mathcal A$ is its transition collar and $M\ge1$. The curved coefficients and finite orbital generators obey the same bound because $M/L$ is small. The scalar potential and complete Clifford expression commute with the cutoff.

If the normalized version of $\chi\psi$ meets (5) and $\|\chi\psi\|$ stays positive, a global residual tending to zero must therefore be accompanied by a collar derivative contribution of at least order $M/\log R$, apart from the displayed scalar collar term. Small exterior $L^2$ mass alone does not remove this possibility.

The proven exclusion is for compact physical profiles near the comparable orbit with the stated first four phase-space moments. It includes full-fiber entanglement, all 30 quotient configuration variables, all 15 induced orbit variables, and complex hyperbolic modes. It does not cover arbitrary momenta, relative orientations near the new Hessian degeneracy, or all configurations outside this tube. The real approximate-point spectrum of the complete inherited minimal operator remains open.
