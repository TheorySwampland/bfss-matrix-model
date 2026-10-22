# Coherent macro normal return

Batch 76 continuation: [the returned-child Yukawa observation](core-child-yukawa-capacity.md) captures a fixed positive fraction of this actual ordinary source and supplies an explicit fermionic rank decrement on its inherited support. Its heat-capacity operator keeps the full covariance and fallback; the combined capacity rate remains unresolved.

The correlated macro source can be returned to the complete ordinary children with its normal coordinate and cross-fermion factors removed at an explicitly controlled loss. The return uses the scalar-background normal vacuum on the same actual slice. Its difference from the full interacting quadratic vacuum is bounded in **operator norm**, including the extensive Gaussian and Slater overlap cost. This reference is independent of child coordinates and therefore commutes exactly with the complete-child spectral projections; no commutation of the actual interacting vacuum is assumed.

The raw returned coefficient has canonical ordinary slow energy, not an energy bound containing an uncomputed child connection. Its relative-center connection is computed in an explicit cap gauge, and the remaining derivative cost is paid. A wider residual collar also makes scalar localization affordable at the original mass scale. This gives an actual mass-order ordinary return on a sufficiently far regular macro family, with the failed geometry and all source cross-covariances retained.

This is a batch-75 forward result, pending independent review. The entry was reread in full. The accepted starting point is [the charged macro comparison](core-charged-macro-child-transfer.md), including its actual angular coverage, complete normal excitation and source retention. The exact inherited dilations and the distinction between actual low rows and depleted reference covariance come from [the coherent source calculation](core-coherent-complement-capacity.md) and [the native fallback descent](core-macro-fallback-descent.md). No forum, partner unit, other research unit, or `AGENTS2.md` was accessed.

## Actual normal and scalar reference

Keep the normalization

$$
d=N^2-1,\quad h=d^{-1},\quad
\delta_N=(Nd)^{-1/2},\quad N=m+n,\quad m,n\ge2,
\quad q=\sqrt{N/(mn)}.
\tag{V1}
$$

On an actual axial two-cluster slice, $y_i=r_iD+z_i+W_i$, $W_e=0$, put $R=|r|$, $g=qR$, and

$$
Z_i=L_{z_i^m}-R_{z_i^n},\qquad
S=\sum_i\operatorname{Tr}_V Z_i^2
=n|z^m|^2+m|z^n|^2\le NL^2,
\qquad V=\operatorname{Hom}(\mathbb C^n,\mathbb C^m).
\tag{V2}
$$

Assume the native hypotheses of the preceding comparison: $X<R<2X$, $r_e\ge R/2$, $|z|\le L$, and $\tau(z)\le ML/\sqrt N$ with $X\ge32ML$. The exact quadratic normal operators are the bosonic Hessian $Q(z,r)$ and cross one-body matrix $A(z,r)=\sum_i\gamma_i\otimes(qr_i+Z_i)$. Write $Q_0(r),A_0(r)$ for their values at $z=0$. On the same normal coordinates,

$$
Q_0=q^2(R^2I_8-vv^{\mathsf T})\otimes I_V,\qquad
A_0=(\gamma\cdot r)q\otimes I_V.
\tag{V3}
$$

The previous calculation gives, with $U=Q-Q_0$ and $E=A-A_0$,

$$
\begin{aligned}
Q_0+sU&\ge g^2I/8\quad(0\le s\le1),&
\|U\|_{\rm HS,\mathbb C}^2&\le65g^2S,\\
\|E\|_{\rm HS}^2&=16S,&
\|E\|&\le6\tau<g/2.
\end{aligned}
\tag{V4}
$$

Let $P(z,r)$ be the rank-one ground projection in the complete normal bosonic and cross-fermion space. Let $P_*(r)$ be the corresponding scalar-background projection. Both are uncut normalized Gaussian–Slater projections. They are compared on the same flattened normal Hilbert space, not by changing an actual source cutoff or its normalization.

## Gaussian and Slater fidelity

For the Gaussian factor interpolate $Q_s=Q_0+sU$. Its real precision is $G_s=\alpha_N\sqrt{(Q_s)_{\mathbb R}}$, with the same positive scalar $\alpha_N$ for every $s$. The normalized positive Gaussian obeys

$$
\|\dot\psi_s\|^2=
\frac18\operatorname{Tr}_{\mathbb R}
(G_s^{-1}\dot G_sG_s^{-1}\dot G_s).
\tag{V5}
$$

The scalar precision factor cancels. The Sylvester equation for $\partial_s\sqrt{Q_s}$ and the lower spectral bound in (V4) give

$$
\|\dot\psi_s\|^2\le260\,S/g^2.
\tag{V6}
$$

For clarity, realification multiplies the squared Hilbert–Schmidt norm of $U$ by two. The Sylvester estimate is $\|\partial_s\sqrt{(Q_s)_{\mathbb R}}\|_{\rm HS}\le2\|U\|_{\rm HS,\mathbb C}/g$, and multiplication by its inverse square root on both sides contributes at most $\sqrt8/g$. Substitution in (V5) proves (V6). Integration along the unit interval bounds the Gaussian infidelity by the same quantity.

For the fermion factor, let $p,p_0$ be the negative one-particle projections of $A,A_0$. Their ranks are both $8mn$. The spectra of $A$ on its two signs are separated from the opposite eigenvalue $\mp g$ of $A_0$ by at least $3g/2$. Solving the two off-diagonal Sylvester equations in Hilbert–Schmidt norm therefore gives

$$
\|p-p_0\|_{\rm HS}^2
\le\frac4{9g^2}\|E\|_{\rm HS}^2.
\tag{V7}
$$

If $\vartheta_j$ are the principal angles between their occupied spaces, the Slater fidelity is $\prod_j\cos^2\vartheta_j$. Hence

$$
1-|\langle\Omega,\Omega_0\rangle|^2
\le\sum_j\sin^2\vartheta_j
=\tfrac12\|p-p_0\|_{\rm HS}^2
\le\frac{32S}{9g^2}.
\tag{V8}
$$

Adding the two infidelities, and using the exact rank-one projection norm identity, proves

$$
\boxed{\quad
\|P(z,r)-P_*(r)\|^2
\le\min\{1,264S/g^2\}
\le\min\{1,264mnL^2/R^2\}.
\quad}
\tag{V9}
$$

This includes the full extensive overlap cost. A small ratio $L/X$ alone is not enough at increasing rank; closeness requires $\sqrt{mn}\,L/X\ll1$. The bound is uniform over every child Clifford state and every spectator gauge representation because these factors are tensored with the identity.

## Reference Gauss action and relative derivative

Let $J_*(r)$ denote a normalized embedding of the scalar reference vacuum, so $J_*J_*^*=P_*$ and $J_*^*J_*=I$ on the complete slow space. Its color action is trivial. Indeed the occupied cross space is $E_-(\hat r)\otimes V$, with eight occupied spin slots. Its determinant contributes $(\det V)^8$, canceled by the fixed cross-spin twist $(\det V)^{-8}$. The Gaussian is color invariant.

Thus contraction by $J_*^*$ preserves total residual Gauss equivariance and leaves every actual remaining spectator charge present. When no spectator representation is present, separate child Gauss invariance follows from this proved neutral return. It is not an assumption on the original normal-excited state. Even in that special case the returned source covariance can entangle the two physical child factors and is never replaced by a product covariance.

The reference has no child-coordinate dependence. On the axial cap choose real gamma matrices and the real Spin(9) rotation

$$
S(\hat r)=
\frac{I+(\gamma\cdot\hat r)\gamma_e}
{\sqrt{2(1+\hat r_e)}}.
\tag{V10}
$$

A real occupied frame $U(\hat r)=S(\hat r)U(e)$ has $\operatorname{Tr}(U^{\mathsf T}dU)=0$. Its Slater Berry form is therefore zero. The positive real Gaussian also has zero Berry form. In this explicitly chosen reference gauge,

$$
J_*^*\partial_{r_i}J_*=0.
\tag{V11}
$$

This statement is about the scalar reference. It does not assign zero connection to the actual interacting line $P(z,r)$.

The full relative derivative budget is

$$
\sum_{i=1}^9(\partial_{r_i}J_*)^*(\partial_{r_i}J_*)
\le\left(16+\frac{21}{8\theta^4}\right)\frac{mn}{R^2}I,
\qquad r_e\ge\theta R.
\tag{V12}
$$

The fermion contribution is exactly $16mn/R^2$, obtained from $\tfrac12\sum_i\operatorname{Tr}(\partial_i p_0)^2$. For the Gaussian, write $B=R^2I_8-vv^{\mathsf T}$. Direct differentiation gives $\sum_i\|\partial_iB\|_{\rm HS}^2=32r_e^2+42|v|^2$; the square-root Sylvester bound in (V5) then gives the second term of (V12). On the stated $\theta=1/2$ cap the total constant is $58$.

## Joint capture of the actual correlated source

Use the complete inherited child sum $H_c=\widetilde H_m+\widetilde H_n$ and the positive shifted normal operator $\mathscr N$ from the preceding note. Its native form comparison can retain the relative kinetic term:

$$
H_{\Omega,J}\ge K_r+H_c+\tfrac12\mathscr N-\epsilon_X,
\qquad K_r=-h^2\Delta_r,\qquad
\epsilon_X=C(L^2/X+X^{-1/2}),
\qquad
\mathscr N\ge c\frac Xd(1-P).
\tag{V13}
$$

Here the actual normalized angular frame is included in the value of $\epsilon_X$. All inequalities hold after the exact half-density unitary and zero extension; the full source cutoffs remain in the vector being tested.

For a native vector $u$, (V9) and (V13) give

$$
\begin{aligned}
\|(1-P_*)u\|^2
&\le2\|(1-P)u\|^2
+2\sup_{\operatorname{supp}u}\|P-P_*\|^2\,\|u\|^2\\
&\le C\frac dX\left(q_{H_{\Omega,J}}[u]+\epsilon_X\|u\|^2\right)
+C\frac{mnL^2}{X^2}\|u\|^2.
\end{aligned}
\tag{V14}
$$

The last term is already bounded by a constant times $d\epsilon_X/X$. Thus the reference normal return has the same useful capture regime as the actual normal occupation estimate.

Now let $\Pi_\Lambda$ be the product of the two **complete** child spectral projections at inherited energy $\Lambda$, as in (C40) of the preceding note. On the common product reference space,

$$
[P_*(r),\Pi_\Lambda]=0,
\qquad
J_*^*\Pi_\Lambda=\Pi_\Lambda J_*^*.
\tag{V15}
$$

This is exact because the reference depends only on $r$ and the normal variables. It asserts no commutation involving $P(z,r)$ or the coupled native Dirichlet heat.

For an upstream source vector $u$ supported on the actual macro domain, set $\varepsilon_f=\|(1-P)u\|^2$, $\varepsilon_c=\|(1-\Pi_\Lambda)u\|^2$, and $\sigma=\sup_{\operatorname{supp}u}\|P-P_*\|$. Then

$$
\boxed{\quad
\|(1-P_*\Pi_\Lambda)u\|^2
\le(\sqrt{\varepsilon_f}+\sigma\|u\|)^2+\varepsilon_c.
\quad}
\tag{V16}
$$

The vacuum comparison is applied to $u$ **before** the nonlocal child projection. No bound on $P-P_*$ outside its original $z$ support is required. In particular the previously surviving row $\Pi_\Lambda u$ may now be contracted by $J_*^*$ with the explicit loss (V14), even though it has spread outside that support.

For an actual native heat row $u=U_\Omega e^{-\beta H_{\Omega,J}/2}v$, define

$$
q=\frac1{e\beta}+\epsilon_X,\qquad
\varepsilon_{\rm ret}=C\frac dXq.
\tag{V17}
$$

The native heat comparison gives $\varepsilon_c\le q\|v\|^2/\Lambda$, while (V14) gives the reference return loss at most $\varepsilon_{\rm ret}\|v\|^2$. Therefore the joint return loses at most $\varepsilon_{\rm ret}+q/\Lambda$ in input Gram norm. All normal factors are removed by the actual bounded contraction, while the entire two-child source and its covariance are retained.

## Canonical energy of the raw ordinary return

There is a stronger option than carrying the optional global spectral cutoff into the next stage. Define

$$
f=J_*^*u,\qquad f_\Lambda=J_*^*\Pi_\Lambda u=\Pi_\Lambda f.
\tag{V18}
$$

The raw return $f$ retains the compact child support of $u$. Its complete child energy satisfies

$$
q_{H_c}[f]\le q_{H_c}[u],
\tag{V19}
$$

because $J_*$ has no child-coordinate dependence and commutes with the complete inherited child form. This is a genuine canonical child-energy estimate, with no uncomputed child Berry term.

For the relative derivative, (V11) gives

$$
\partial_{r_i}f
=J_*^*\partial_{r_i}u
+(\partial_{r_i}J_*)^*(1-P_*)u.
\tag{V20}
$$

For every $\alpha>0$, (V12), (V13) and (V20) imply

$$
\boxed{\quad
q_{H_c+K_r}[f]
\le(1+\alpha)
\left(q_{H_{\Omega,J}}[u]+\epsilon_X\|u\|^2\right)
+(1+\alpha^{-1})\frac{58mn}{d^2X^2}
\|(1-P_*)u\|^2.
\quad}
\tag{V21}
$$

The same upper bound holds for $f_\Lambda$, since its child projector also commutes with $K_r$ and the canonical child Hamiltonians. In addition $f_\Lambda$ has the exact inherited child spectral cap $H_c\le2\Lambda$ on its range.

For the native heat row (V17), (V21) gives a canonical ordinary energy of at most $(1+\alpha)q$ plus the displayed small relative derivative correction. For a fixed general residual $L$ and $\beta\asymp\sqrt X$, this tends to zero uniformly in rank whenever the source geometry and reference capture errors are small. The usual fixed-$L$ overlap regime $N^{4/3}\ll X\ll N^6$ satisfies these inequalities with power margins.

The raw source is not obtained by assuming that the earlier $\Pi_\Lambda$ was harmless. The exact relation $f_\Lambda=\Pi_\Lambda f$ proves $\|f_\Lambda\|\le\|f\|$, and (V19) proves the raw energy bound independently. Replacing the filtered reference by this larger raw source is therefore a new, valid input-Gram comparison. The original physical filters preceding the macro analysis remain unchanged.

## Exact covariance after normal return

Let $T_j'$ denote the surviving source rows from the preceding complete-child transfer, including its unchanged failed-geometry row $T_0'$. In each good branch write $T_j'=\Pi_{\Lambda,j}S_j$ with the actual upstream native heat row $S_j$. Define

$$
R_0=T_0',\qquad
R_j=J_{*,j}^*T_j'\quad(j\text{ good}),\qquad
R=(R_j)_j.
\tag{V22}
$$

All cross blocks of the new covariance are exactly

$$
(C_R)_{jj'}=R_jR_{j'}^*
=J_{*,j}^*(C')_{jj'}J_{*,j'}
\quad(j,j'\text{ good}),
\tag{V23}
$$

with the evident one-sided contraction when one index is the fallback. The actual normal overlap and every original cutoff remain inside these products. A diagonal fidelity estimate has not been substituted for the covariance.

If the preceding retained input Gram has lower bound $r'I_V$, the normalized row and (V14)–(V16) give

$$
\Pi_VR^*R\Pi_V\ge(r'-\varepsilon_{\rm ret})\Pi_V,
\qquad
\dim V\le N_{[r'-\varepsilon_{\rm ret},\infty)}(C_R),
\tag{V24}
$$

provided the threshold is positive. This advances the actual surviving correlated source after $\Pi_\Lambda$. It does not assume an independent-child product covariance or remove the failed geometry.

Alternatively use the raw rows $G_j=J_{*,j}^*S_j$, with the fallback unchanged. They obey the stronger energy estimate (V21), retain their true compact slow support, and have an input Gram no smaller than the corresponding $R$ row. Their full covariance $(G_jG_{j'}^*)$ is kept. This raw ordinary source is the useful starting point for the direct form propagation below.

## Direct mass-form source return

The wide-collar regime permits a stronger theorem on the actual low row itself, without using a heat contraction at each step. Let

$$
\mathsf X=T|_V,\qquad
\mathsf X^*\mathsf X\ge gI_V,\qquad
\mathsf X^*H\mathsf X\le EI_V,\qquad \|T\|\le1.
\tag{V25}
$$

These are the accepted actual-source norm and form bounds. They are not imposed on the depleted full reference $T\sqrt{1-\mathcal B}$.

Use the actual normalized macro and angular scalar frame, retaining its failed-geometry label. Its summed squared gradient obeys

$$
\Gamma\le C\left(\frac N{L^2}+\frac1{a^2X^2}\right),\qquad
\mathcal I=h^2\Gamma.
\tag{V26}
$$

Here the inner and outer residual collars are comparable fixed fractions of $L$, and their operator-cut margins are of order $L/\sqrt N$. The normalized charge-row product rule gives the exact scalar IMS identity on the original form domain,

$$
\sum_jq_{H_j}[\chi_j u]
=q_H[u]+h^2\int\sum_j|\nabla\chi_j|^2|u|^2.
\tag{V27}
$$

The native forms agree on these genuinely buffered cutoffs. This proof uses the averaged sixteen-charge row on a charged space, or its genuine constant-band restriction; it does not assume separate finite ordinary kinetic and potential moments of $u$.

Let $K$ be the bounded analysis-and-return row: the fallback component is its actual scalar restriction, while every good component is the scalar restriction, exact half-density unitary and contraction $J_{*,j}^*$. Its norm is at most one. Applying (V14) to the actual localized row and summing (V27) gives

$$
\ell_{\rm ret}:=
C\frac dX(E+\mathcal I+\epsilon_X),\qquad
\mathsf X^*K^*K\mathsf X
\ge(g-\ell_{\rm ret})I_V.
\tag{V28}
$$

The $mnL^2/X^2$ fidelity term is included in $d\epsilon_X/X$. There is no number-of-labels factor.

The new reference Hamiltonian is the unchanged actual native fallback Hamiltonian on that label and the complete canonical slow product $H_c+K_r$ on each good label. Denote this nonnegative direct sum by $H_{\rm new}$. Equation (V21) proves

$$
\boxed{\quad
\mathsf X^*K^*H_{\rm new}K\mathsf X\le E_{\rm new}I_V,
\qquad
E_{\rm new}\le
(1+\alpha)(E+\mathcal I+\epsilon_X)
+(1+\alpha^{-1})\frac{C}{dX^2}\ell_{\rm ret}.
\quad}
\tag{V29}
$$

This propagates an actual canonical ordinary energy. Every child Fock factor and the full remaining Gauss condition survive. The normal projection is justified by (V28); it is not inserted as an exact vacuum assumption.

To connect with the original depleted covariance, retain its actual data

$$
0\le\mathcal B\le I,\qquad
\Pi_V\mathcal B\Pi_V\le\varepsilon_{\rm crit}I_V,\qquad
C_{\rm out}=T(1-\mathcal B)T^*.
\tag{V30}
$$

Since $(1-\sqrt{1-b})^2\le b$ for $0\le b\le1$ and $K,T$ are contractions,

$$
\|KT(1-\sqrt{1-\mathcal B})\Pi_V\|
\le\sqrt{\varepsilon_{\rm crit}}.
\tag{V31}
$$

Thus the same original spectral subspace is counted by

$$
\boxed{\quad
\dim V\le
N_{[\,r_{\rm new},\,\infty)}(K C_{\rm out}K^*),\qquad
r_{\rm new}=
\left(\sqrt{g-\ell_{\rm ret}}-\sqrt{\varepsilon_{\rm crit}}\right)^2,
\quad g-\ell_{\rm ret}>\varepsilon_{\rm crit}.
\quad}
\tag{V32}
$$

Every cross block of $K C_{\rm out}K^*$ is retained. The form estimate (V29) concerns the actual row $KT|_V$. It does **not** infer a form estimate for $KT\sqrt{1-\mathcal B}|_V$. This distinction permits another actual return while leaving the critical depletion comparison until the final bounded row. No new critical-source premise is needed at each stage.

The new actual energy also supplies its own legitimate heat retention. If $g'=g-\ell_{\rm ret}>0$, spectral Jensen gives

$$
\mathsf X^*K^*e^{-tH_{\rm new}}K\mathsf X
\ge g'e^{-tE_{\rm new}/g'}I_V.
\tag{V33}
$$

This is a fresh consequence for a new canonical reference operator, not an increase of a previously shortened heat time for the old operator. Combining it with (V31) gives the corresponding depleted-source heat count, with the complete covariance $K C_{\rm out}K^*$.

## A rank-uniform mass-scale regime

Put

$$
\mathfrak m_N=d^{-1}N^{-4/3}.
\tag{V34}
$$

Assume the actual source in (V25) has $E\le E_0\mathfrak m_N$ with fixed $E_0$ and a fixed positive retained norm $g$. Choose two fixed positive parameters $\eta,\zeta$ with $2\eta<3+\zeta$, and use genuine reference collars and macro centers of sizes

$$
L=N^{1/6+\eta},\qquad
X=N^{20/3+\zeta},\qquad
a\asymp L/X+X^{-3/4}.
\tag{V35}
$$

A source with a smaller regular residual lies inside these wider collars; no concentration at radius $L$ is assumed. The widened native comparison and frame must use the same actual cutoffs throughout.

The scalar IMS and native comparison costs satisfy

$$
\frac{\mathcal I}{\mathfrak m_N}
\le C\left(N^{-2\eta}+N^{-4-\zeta/2}\right),
\qquad
\frac{\epsilon_X}{\mathfrak m_N}
\le C\left(N^{-3+2\eta-\zeta}+N^{-\zeta/2}\right).
\tag{V36}
$$

Both tend to zero. Equations (V28)–(V29) then give

$$
\ell_{\rm ret}=O(N^{-8-\zeta}),\qquad
\frac1{dX^2}\frac{\ell_{\rm ret}}{\mathfrak m_N}=O(X^{-3}).
\tag{V37}
$$

Choose $\alpha\to0$ slowly enough that $\alpha^{-1}X^{-3}\to0$, for example $\alpha=N^{-\eta}$ with sufficiently small fixed $\eta$. Then

$$
\boxed{\quad
\mathsf X^*K^*K\mathsf X\ge(g-o(1))I_V,\qquad
\mathsf X^*K^*H_{\rm new}K\mathsf X
\le(E_0+o(1))\mathfrak m_N I_V.
\quad}
\tag{V38}
$$

This is a mass-order ordinary return for the actual far regular macro source, uniformly over $m,n\ge2$. It keeps the failed-geometry native row. It does not prove that a given global point state puts its norm in this far regular macro family.

The far powers in (V35) are sufficient choices, not claimed sharp thresholds. Their origin is explicit: the mixing remainder $X^{-1/2}$ must lie below $\mathfrak m_N$, while the operator-cut collar must make $h^2N/L^2$ smaller than that same mass scale. A fixed residual collar cannot satisfy the latter inequality at large rank; enlarging the native collar is essential here.

## Exact rank inheritance and finite iteration

For either returned child of rank $k$, the actual ordinary dilation is

$$
s_{N,k}=\frac{d_k}{d_N}(k/N)^{1/3},\qquad
\lambda_{N,k}=(N/k)^{1/6}\sqrt{d_k/d_N},\qquad
z^{(k)}=\lambda_{N,k}\widetilde z^{(k)}.
\tag{V39}
$$

It gives the exact mass identity

$$
\boxed{\quad
\frac{\mathfrak m_N}{s_{N,k}}
=\frac kN\,\mathfrak m_k.
\quad}
\tag{V40}
$$

Thus the complete returned rank-$k$ child has own-normalization form energy at most $(E_0+o(1))(k/N)\mathfrak m_k$, as an operator on the same correlated joint source. Its sibling and all relative-center factors remain present. This is not a separate retained image for each child and does not imply a child eigenvector.

The identities $s_{N,j}s_{j,k}=s_{N,k}$ and $\lambda_{N,j}\lambda_{j,k}=\lambda_{N,k}$ hold exactly. However, a descendant of rank $n$ rooted at $N$ must pay errors against

$$
\frac{\mathfrak m_N}{s_{N,n}}
=\frac nN\mathfrak m_n,
\tag{V41}
$$

not merely against its own larger mass scale. In particular, the leading direct-IMS and normal-mixing conditions at that descendant are

$$
L_n^2\gg N n^{-2/3},\qquad
X_n\gg N^2n^{14/3},
\tag{V42}
$$

together with $L_n^2/X_n=o((n/N)\mathfrak m_n)$ and the displayed geometric hypotheses. These are the actual ancestor scale costs. They are not removed by a coordinate change.

For a finite sequence of returns, each applied to an actual canonical factor of the current ordinary product, retain every failed-geometry branch. The weighted errors $s_{N,n}\mathcal I_n$ and $s_{N,n}\epsilon_n$ must be summed over the physical factors actually processed. Simultaneous splitting of two different tensor factors does not replace this sum by one color-tree path. Choosing the energy multipliers with bounded $\prod(1+\alpha_n)$ and paying the weighted derivative terms in (V29) propagates the joint actual energy. The norm losses (V28) are likewise added along the actual sequence.

The resulting complete bounded return row $K_{\rm tot}$ obeys the same final covariance formula $K_{\rm tot}C_{\rm out}K_{\rm tot}^*$. The critical-depletion comparison (V31) is made only once at the end. All leaf covariances, relative-center factors and failed native branches remain. On a fixed fully returned binary forest, the surviving Clifford module has dimension

$$
2^{8\left(\sum_{\text{leaf }a}(k_a^2-1)+I\right)}
=2^{8\left(\sum_a k_a^2-1\right)},
\qquad I=(\#\text{leaf})-1,
\tag{V43}
$$

before any further physical restriction. The removed factor $2^{8(N^2-\sum_a k_a^2)}$ is the actual product of the captured normal Fock dimensions. This is a capacity reduction of the proven reference row, not a claim that every original source reaches such a forest or that the remaining covariance factorizes.

## Actual core coverage after return

The raw return has a useful support advantage: integrating only the normal variable does not move the child coordinates. On a good branch,

$$
|z^{(k)}|\le L,
\qquad
|\widetilde z^{(k)}|\le L/\lambda_{N,k}.
\tag{V44}
$$

An actual lower-radius observation follows from its form bound, without replacing it by an exact child eigenstate. Choose fixed $0<\rho_0<\rho_1<(81/(16\sqrt2))^{1/3}$. The full kinematic one-child charge-row and Dirichlet radial inequality give a positive normalized gap on the radius-$\rho_1$ ball:

$$
H_{k,B_{\rho_1}}\ge
\left(\frac9{2\rho_1}-\frac{8\sqrt2\rho_1^2}{9}\right)^2
=:\gamma_{\rho_1}>0.
\tag{V45}
$$

This is the same averaged-charge Cauchy–Schwarz argument used for the complete two-child barrier in the preceding note, now in $9d_k$ coordinates. It remains valid with any spectator representation.

Use an invariant scalar square partition which equals the inner branch on $|\widetilde z^{(k)}|\le\rho_0$, whose inner support lies in the radius-$\rho_1$ ball, and whose derivative is bounded by a fixed constant. Here $G$ denotes the actual good component of $KT|_V$ from (V38), not the depleted reference row. Exact IMS and global kinematic nonnegativity imply

$$
\boxed{\quad
G^*\mathbf1_{\{|\widetilde z^{(k)}|\le\rho_0\}}G
\le C_{\rho_0,\rho_1}
\left((E_0+o(1))\frac kN\mathfrak m_k+h_k^2\right)I_V,
\qquad h_k=d_k^{-1}.
\quad}
\tag{V46}
$$

Thus a large returned child is captured in the explicit own-rank core annulus between $\rho_0$ and $L/\lambda_{N,k}$, up to the displayed actual observation loss. Small-rank children need not have a small loss and are retained in full.

If this radial observation is implemented as another actual cutoff, its inherited root energy cost is

$$
\frac{s_{N,k}h_k^2}{\mathfrak m_N}
=\frac{N k^{1/3}}{d_k}
\asymp\frac N{k^{5/3}}.
\tag{V47}
$$

It is mass-safe for $k\gg N^{3/5}$, including balanced children. For smaller descendants, (V46) remains an observation bound, but this particular cutoff cannot be assigned an unproved mass-order form cost.

This also identifies why far rank recursion is not automatic. For a balanced child, the upper support in (V44), with (V35), is only of order $N^{1/6+\eta}$. The descendant far threshold in (V42) is of order $N^{20/3}$. The source therefore enters a correlated lower-rank **core** problem, not another far macro domain merely by virtue of the return. A strongly hierarchical configuration can support several far returns, but its actual geometry and every weighted budget must be checked.

## Remaining capacity

The new theorem removes the normal spectator on a quantitatively covered branch and returns an actual canonical ordinary source, with the full covariance and the original depleted reference preserved. The direct wide-collar version reaches the original mass scale, and the own-rank identity (V40) pays the child normalization exactly. The surviving post-$\Pi_\Lambda$ source is also covered by the explicit joint projection (V16), without extending the vacuum comparison past its supported slow region.

The global problem still includes failed macro geometry and the correlated lower-rank core covariance. The latter has the compact upper support (V44), the actual inner observation (V46), and complete mass-order energy data, but no finite-mass point-state or trace-capacity exclusion follows just from those form constraints. No free-center continuum packet is identified with an atom, and no independent-child covariance or vanishing actual ground-line connection is assumed. Physics Atlas #70 remains unresolved.
