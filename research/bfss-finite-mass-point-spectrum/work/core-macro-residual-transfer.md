# Fixed residual macro source transfer

The shrinking-residual macro estimate extends to a sufficiently small **fixed** residual radius. The mechanism is a radial uncertainty inequality in the full ordinary child coordinates, applied after the exact slice density has been flattened. It gives a positive native Dirichlet spectral gap, including the negative normal vacuum shift. A canonical distance frame then transfers this gap to the actual source and removes every covered macro branch at a small operator-norm cost. All residual Gauss conditions, full child Fock spaces, and cross-label source covariances remain present.

This is a new local source theorem, pending independent review. It does not show that the whole outgoing source is covered: residuals larger than the fixed radius, configurations without the required component gap, singleton splits, and every other failed macro cut remain in an explicitly retained fallback. The result addresses the native-to-source gap left by [the macro quantum comparison](core-source-quantum-geometry.md), rather than assuming global capture.

The unit's exact `ENTRY.md` and [input description](../input/README.md) were read in full for this continuation. The accepted inputs are the actual form comparison (B23)–(B26) and exact half-density cancellation in [the macro quantum comparison](core-source-quantum-geometry.md), and the normalized heat-frame and source-retention interfaces (13)–(26) in [the coherent complement calculation](core-coherent-complement-capacity.md). No forum, partner unit, other research unit, or `AGENTS2.md` was accessed.

## Native operator and domain

Use the actual normalization

$$
d=N^2-1,\qquad h=d^{-1},\qquad a_N=d/N,\qquad
\delta_N=(Nd)^{-1/2},\qquad N=m+n,\quad m,n\ge2.
\tag{R1}
$$

The differential expression is

$$
H_N=-h^2\Delta+a_N\sum_{i<j}\|[y_i,y_j]\|^2+\delta_NQ(A_y).
\tag{R2}
$$

In the exact two-cluster slice write

$$
y_i=r_iD+z_i+W_i,\qquad W_1=0,\qquad
D=\sqrt{\frac n{mN}}I_m\oplus-\sqrt{\frac m{nN}}I_n,
\qquad q=\sqrt{\frac N{mn}}.
\tag{R3}
$$

Here each $z_i$ is block diagonal and traceless in each block, while $W_i$ is off diagonal. Set $R=|r|$ and consider the genuine gauge-invariant Dirichlet domain with slice cuts

$$
X<R<2X,\qquad r_1>\theta R,\qquad
|z|^2+|W|^2<\rho^2,\qquad
\tau(z)<M_z\rho/\sqrt N,\qquad
\tau(W)<M_W\rho/\sqrt N,
\tag{R4}
$$

where $0<\theta<1$, $M_z,M_W>0$ are fixed and $\tau(v)=\|\sum_i v_i^2\|_{\rm op}^{1/2}$.
An additional constant, gauge-invariant fermion-band restriction may be imposed. It does not weaken any lower form bound below.

Write

$$
\ell=(m^2-1)+(n^2-1),\qquad s=\ell/d,\qquad
M_*=(1+\theta^{-1})M_z+M_W.
\tag{R5}
$$

Uniformly for $m,n\ge2$, one has $s\ge2/5$ and $mn/d\le1/3$.

The exact slice Jacobian has harmonic square root, so its half-density flattening contributes zero scalar potential. On that flattened native form domain, the accepted comparison retains

$$
H_{N,\Omega}\ge
-\kappa h^2\Delta_r+
H^{(\kappa)}_{{\rm child},m}+
H^{(\kappa)}_{{\rm child},n}+H_{\rm normal}(r)-E_0.
\tag{R6}
$$

The child kinetic coefficient is $\kappa h^2$, its quartic coefficient is $a_N$, and its Clifford coefficient is $\sqrt\kappa\delta_N$. These are the complete ordinary child operators with their actual inherited coordinate scaling; no child kernel projection is made. The principal gauge-slice square already enters $\kappa$ and the normal kinetic matrix in (R6). The residual group $S(U(m)\times U(n))$ still acts on the entire child, relative, and normal Fock tensor product.

For clarity, the parameters and scalar error used here are

$$
\begin{aligned}
g_0&=q\theta X-2M_z\rho/\sqrt N,\\
\kappa&=1-\varepsilon-
\frac{8M_*^2\rho^2}{N\varepsilon g_0^2},\\
b&=1-\zeta-
\frac{8M_z^2\rho^2}{N\zeta q^2\theta^2X^2},\qquad
\mu=\sqrt{\kappa b},\\
E_0&=\frac{48N}{d\varepsilon g_0^2}
+4M_W\sqrt u\,\rho^2+16\rho
+8\sqrt2(1-\sqrt\kappa)\rho,
\end{aligned}
\tag{R7}
$$

with $u\le M_z^2\rho^4$. The full normal oscillator, including every cross fermion, has the fiberwise lower bound

$$
H_{\rm normal}(r)\ge-\Delta(R),\qquad
\Delta(R)=16mn(1-\mu)\delta_NqR.
\tag{R8}
$$

This negative normal vacuum term is retained throughout.

## Full child radial uncertainty

Let $D_z=9\ell$ be the real dimension of all internal child coordinates. For a smooth compactly supported vector in the native slice, integration by parts in $z$ gives

$$
D_z\|\psi\|^2
=-2\operatorname{Re}\int\langle\psi,z\cdot\nabla_z\psi\rangle
\le2\rho\|\psi\|\,\|\nabla_z\psi\|.
\tag{R9}
$$

The $r,W$ coordinates and the entire fermion module are spectator Hilbert fibers in this identity. The actual domain may have correlated cuts in $z$ and $W$: zero extension of a native Dirichlet vector in $z$ justifies the same identity, and $|z|\le\rho$ still holds. Closure extends it to the form domain. The vector field $z\cdot\nabla_z$ is residual-gauge invariant, so the identity applies without enlarging or replacing the residual Gauss space.

Consequently

$$
\kappa h^2\|\nabla_z\psi\|^2
\ge\frac{81\kappa s^2}{4\rho^2}\|\psi\|^2.
\tag{R10}
$$

The child quartic is nonnegative. The full child Clifford term in (R6) is bounded below by $-8\sqrt2\rho$, using $\sqrt\kappa\le1$ and the accepted all-Fock bound. The normal comparison (R8) remains true on the smaller correlated normal domain by zero extension into the whole normal fiber. Its dependence on $r$ produces no derivative term: (R6) is a form sum with the nonnegative relative kinetic term retained. Therefore

$$
\boxed{
H_{N,\Omega,J}\ge
\frac{81\kappa s^2}{4\rho^2}
-E_0-8\sqrt2\rho-\sup_{X<R<2X}\Delta(R).
}
\tag{R11}
$$

This is a bound on the actual Dirichlet operator. It is not an inequality for an ambient state merely supported predominantly in the domain, nor an IMS estimate for a cutoff of that state. The source transfer below is necessary for that application.

## Uniform fixed-radius gap

Put $\eta=\rho/X$, choose $\varepsilon=\zeta=\eta$, and define

$$
C_\kappa=1+\frac{8M_*^2}{\theta^2},\qquad
C_b=1+\frac{2M_z^2}{\theta^2},\qquad
C_\Sigma=C_\kappa+C_b.
\tag{R12}
$$

Assume

$$
\eta\le\min\left\{
\frac{\theta}{2M_z},\frac1{2\max(C_\kappa,C_b)}
\right\}.
\tag{R13}
$$

Because $Nq^2=N^2/(mn)\ge4$, one has

$$
g_0\ge q\theta X/2,\qquad
\kappa\ge1-C_\kappa\eta\ge\tfrac12,\qquad
b\ge1-C_b\eta\ge\tfrac12,\qquad
1-\mu\le\tfrac23C_\Sigma\eta.
\tag{R14}
$$

The last inequality follows from $(1-\mu)=(1-\kappa b)/(1+\mu)$ and $\mu\ge1/2$.
In particular,

$$
\frac{48N}{d\eta g_0^2}\le\frac{64}{\theta^2\rho X},\qquad
\sup\Delta\le\frac{64}{3\sqrt3}C_\Sigma\rho.
\tag{R15}
$$

The remaining terms in (R7) give

$$
E_0+8\sqrt2\rho+\sup\Delta
\le C_1\rho+\frac{C_2}{\rho X}+C_3\rho^4,
\tag{R16}
$$

where explicit rank-independent choices are

$$
C_1=8+16\sqrt2+\frac{64}{3\sqrt3}C_\Sigma,
\qquad C_2=\frac{64}{\theta^2},\qquad C_3=4M_WM_z.
\tag{R17}
$$

Using $s\ge2/5$ in (R11) proves

$$
\boxed{
H_{N,\Omega,J}\ge
\frac{81}{50\rho^2}
-C_1\rho-\frac{C_2}{\rho X}-C_3\rho^4.
}
\tag{R18}
$$

Thus the explicit additional condition

$$
C_1\rho^3+C_2\rho/X+C_3\rho^6\le\frac{81}{100}
\tag{R19}
$$

implies the uniform native gap

$$
\boxed{
H_{N,\Omega,J}\ge\frac{81}{100\rho^2}.
}
\tag{R20}
$$

Every sufficiently small fixed $\rho>0$ satisfies these conditions once $X$ is sufficiently large. Unlike the earlier heat-trace proof, no relation $\rho\asymp X^{-1/2}$ and no thermal condition $X\rho^2\gg1$ is used. At any $A>0$, set

$$
\beta=A\rho^2d.
\tag{R21}
$$

Functional calculus gives the operator bound

$$
\boxed{
0\le e^{-\beta H_{N,\Omega,J}}
\le e^{-81Ad/100}I.
}
\tag{R22}
$$

This does not itself bound the heat trace. The operator norm is the quantity needed for the source reduction below, so no Fock dimension or normal excitation entropy is charged at this step.

## Canonical domain and buffer

The domain can be selected without an eigenbasis or a Grassmannian net, including for unbalanced blocks. Let $\lambda_1\le\cdots\le\lambda_N$ be the eigenvalues of the actual first component. For $m=2,\ldots,N-2$, put $n=N-m$ and use the projector onto the top $m$ eigenvalues wherever $\lambda_n<\lambda_{n+1}$. Define $\Omega_m$ by (R4) in this spectral decomposition.

Strengthen (R13), if necessary, to $2M_z\rho<\theta X/2$. Inside any $\Omega_m$, every gap internal to either block is at most $2M_z\rho/\sqrt N$, while the cross gap is at least

$$
q\theta X-2M_z\rho/\sqrt N
>\theta X/\sqrt N.
\tag{R23}
$$

Since $q\sqrt N\ge2$, there is exactly one consecutive gap larger than $\theta X/\sqrt N$. Thus the open domains $\Omega_m$ are pairwise disjoint. The construction does not require the separating gap to contain zero; this matters for an unbalanced block whose scalar center can be close to zero.

Fix a buffer scale

$$
\ell_{\rm buf}=c_{\rm buf}\rho/\sqrt N,
\tag{R24}
$$

with $c_{\rm buf}>0$ fixed and small. Let

$$
a_m(y)=\operatorname{dist}(y,\Omega_m^c),\qquad
a(y)=\max_m a_m(y).
\tag{R25}
$$

These are invariant $1$-Lipschitz functions in the actual Cartesian Hilbert–Schmidt metric; $a_m$ vanishes outside $\Omega_m$. At most one of them is positive. Choose a Lipschitz angle $\vartheta:[0,\infty)\to[0,\pi/2]$ which is zero on $[0,1]$, equals $\pi/2$ on $[2,\infty)$, and has a fixed Lipschitz bound. Put

$$
\chi_m=\sin\vartheta(a_m/\ell_{\rm buf}),\qquad
\chi_0=\cos\vartheta(a/\ell_{\rm buf}).
\tag{R26}
$$

Then

$$
\chi_0^2+\sum_m\chi_m^2=1,\qquad
|\nabla\chi_0|^2+\sum_m|\nabla\chi_m|^2
\le C\ell_{\rm buf}^{-2}.
\tag{R27}
$$

The good multiplier $\chi_m$ is supported at distance at least $\ell_{\rm buf}$ inside its true native domain. Keep the actual fallback domain

$$
\Omega_0=\{a<3\ell_{\rm buf}\}.
\tag{R28}
$$

Its multiplier $\chi_0$ has the same buffer from the added boundary. Where no macro domain exists, $\chi_0=1$. The fallback includes every singleton split and every failed radial, cone, residual, or operator cut.

The captured interior is nonempty with the intended fixed residual size. More precisely, fix strict fractional margins in all cuts (R4), including the absolute operator cuts. Their corresponding configurations have $a_m\ge2\ell_{\rm buf}$ for a sufficiently small rank-independent $c_{\rm buf}$. Here is a local estimate establishing that claim. Along a Cartesian perturbation of size $v$, Weyl's inequality preserves the cluster gap for $v\ll qX$. The spectral-projector transport is generated by an off-block skew matrix $K$ satisfying $\|K\|_{\rm HS}\le C v/(qX)$. In the moving block gauge, the central term obeys

$$
\|[K,r_iD]\|_{\rm HS}\le q|r_i|\|K\|_{\rm HS},
\tag{R29}
$$

and the residual term obeys

$$
\left(\sum_i\|[K,z_i+W_i]\|_{\rm HS}^2\right)^{1/2}
\le2\bigl(\tau(z)+\tau(W)\bigr)\|K\|_{\rm HS}.
\tag{R30}
$$

Because $q\sqrt N\ge2$ and $R<2X$, the transformed slice coordinates change by at most $C v$, uniformly in block ratio. The scalar centers are orthogonal projections of these coordinates, and both $\tau$ functions are $1$-Lipschitz in the tuple Hilbert–Schmidt norm. The smallest strict margin is of order $\rho/\sqrt N$, from the operator cuts. Taking $v\le2c_{\rm buf}\rho/\sqrt N$ keeps all cuts strict. This establishes the asserted buffer and includes open neighborhoods of the regular fixed-radius residual family. It does not assert that the actual source is concentrated in those neighborhoods.

## Source reduction with complete covariance

Let $H_J\ge0$ be the actual original realization of (R2), optionally with its genuine constant-band form restriction, for which the accepted normalized scalar heat frame is available. Use its actual Dirichlet restrictions on the domains above. Denote extension by zero by $\mathcal E_j$, set $\mathcal I=\{0\}\cup\{2,\ldots,N-2\}$, and put

$$
\mathcal A_\beta=
\sum_{j\in\mathcal I}\chi_j\mathcal E_je^{-\beta H_{\Omega_j,J}}\mathcal E_j^*\chi_j.
\tag{R31}
$$

The index set includes the single fallback and all admissible macro ranks. The normalized heat-frame estimate and finite wave propagation give

$$
\|\mathcal A_\beta-e^{-\beta H_J}\|
\le C\beta h^2\ell_{\rm buf}^{-2}
+2\operatorname{erfc}\left(\frac{\ell_{\rm buf}}{2h\sqrt\beta}\right)
=:\delta_\beta.
\tag{R32}
$$

At the time (R21),

$$
\boxed{
\delta_\beta\le C_{c_{\rm buf}}\frac A N
+C\exp\left(-c_{c_{\rm buf}}\frac N A\right).
}
\tag{R33}
$$

The constant is independent of the number of macro rank labels. The heat error is evaluated before the source count. No mass-scale IMS bound is claimed for the newly cut original vectors.

Let $\mathsf T=T\sqrt{1-\mathcal B}$ be the actual depleted source contraction, retaining all original filters in their original order, and let $C_{\rm out}=\mathsf T\mathsf T^*$. Suppose the accepted source argument gives, on the original low subspace $V$,

$$
\Pi_V\mathsf T^*e^{-\beta H_J}\mathsf T\Pi_V
\ge\widetilde r_\beta\Pi_V.
\tag{R34}
$$

For the source convention of the coherent complement calculation, $\mathfrak m=d^{-1}N^{-4/3}$, and the retention exponent at (R21) satisfies $\beta\mathfrak m=A\rho^2N^{-4/3}$. Thus this fixed-radius reference time is shorter than the inverse-mass time for large $N$; the accepted temperature reduction applies and does not consume a new mass-form budget.

Decompose $\mathcal A_\beta=\mathcal A_\beta^{\rm good}+\mathcal A_\beta^{\rm bad}$. From (R22) and the exact normalization (R27),

$$
0\le\mathcal A_\beta^{\rm good}
\le e^{-81Ad/100}\sum_m\chi_m^2
\le e^{-81Ad/100}I.
\tag{R35}
$$

This is why neither a label count nor a heat-trace estimate is needed. Equations (R32), (R34), and (R35) yield the actual input-Gram lower bound

$$
\Pi_V\mathsf T^*\mathcal A_\beta^{\rm bad}\mathsf T\Pi_V
\ge\left(\widetilde r_\beta-\delta_\beta-e^{-81Ad/100}\right)\Pi_V.
\tag{R36}
$$

In the single macro frame, set

$$
\mathsf T_{\rm bad}=\mathcal E_0^*\chi_0\mathsf T,\qquad
C_{\rm bad}=\mathsf T_{\rm bad}\mathsf T_{\rm bad}^*,\qquad
F_{\rm bad}=e^{-\beta H_{\Omega_0,J}/2}.
\tag{R37}
$$

Min–max and equality of the nonzero singular spectra give

$$
\boxed{
\dim V\le
N_{[\,\widetilde r_\beta-\delta_\beta-e^{-81Ad/100},\,\infty)}
\left(F_{\rm bad}C_{\rm bad}F_{\rm bad}\right),
}
\tag{R38}
$$

provided the displayed threshold is positive. In a preexisting direct-sum source label space, carry out the construction in every label with uniform hypotheses and keep the entire fallback row. Then

$$
(C_{\rm bad})_{\alpha\alpha'}
=\mathcal E_{\alpha,0}^*\chi_{\alpha,0}
(C_{\rm out})_{\alpha\alpha'}
\chi_{\alpha',0}\mathcal E_{\alpha',0}.
\tag{R39}
$$

All off-diagonal outer-label blocks survive. Likewise, before removal the complete macro covariance is $J_\chi C_{\rm out}J_\chi^*$, including its good–bad and good–good cross blocks. The proof removes the good term only in the **input Gram representation** (R35)–(R36). It does not assert that deleting output cross blocks gives a Loewner bound. Equation (R38) is justified by singular spectra after that valid input-space comparison.

For a source with different inherited child coefficients, (R31)–(R39) apply only after expressing that actual factor and its metric in the normalization (R1)–(R2), or after making the corresponding exact dilation. Uniformity for an entire existing outer bank must use its actual scaling constants. The theorem does not silently identify different native Hamiltonians.

## Remaining scope

The native gap (R20) and source reduction (R38) establish a fixed-radius result stronger than the earlier shrinking-radius branch. In particular, the ordinary residual need not tend to zero with the macro center separation; every sufficiently small fixed residual ball with the prescribed genuine buffers is controlled. The exact child Fock factors are retained, the residual Gauss law is not factorized, and the normal vacuum deficit is paid explicitly.

The fallback is still substantial. The source-support family with ordinary residual norm of order one can lie outside every controlled fixed ball, even when its commutator potential is small. This note gives no estimate that shrinks that residual norm, no elimination of low component-gap configurations, and no bound on the complete fallback heat or covariance. The precise next task is a dynamical estimate for that retained fallback or a normalized further decomposition which preserves its full ordinary child dynamics and pays its actual operator-norm errors. The finite-mass point-spectrum question remains open.
