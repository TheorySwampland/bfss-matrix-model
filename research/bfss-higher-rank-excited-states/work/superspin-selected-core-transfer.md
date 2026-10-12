# Superspin selected core transfer

Date: 2026-10-12. Status: an exact normalized-charge localization lemma, pending independent review. The unit [ENTRY.md](../ENTRY.md), [STATUS.md](../STATUS.md), and [batch 018](../output/batch-018.md) were read for this continuation. The argument transfers a strict compact-region ordinary bound to the full charge orbit of an exact superspin eigenvector. It keeps the ordinary and superspin thresholds distinct and requires no semiclassical realization of the superspin projector on a finite oscillator band.

## Selected constituent

Let

$$
\kappa=(n,b,m,r),\qquad n\ge b,\qquad m>6,
\qquad 0\le r\le m,
$$

on either Spin(9) weight lattice, and assume $b\ge m+4$. Define

$$
\lambda_*=(n,b,m+2,r).
\tag{1}
$$

The active Clifford module is $F=44\oplus84\oplus128$, of dimension $256$. The [exact harmonic rule](minimal-channel-orbit.md#exact-statement) gives

$$
V_{\lambda_*}\subset44\otimes V_\kappa,
\tag{2}
$$

with multiplicity one: the harmonic distance is two, every interlacing gap is nonnegative, and the multiplicity polynomial has leading coefficient one at degree two. The $84$ weights cannot raise one coordinate by two, and the $128$ constituents lie on the other lattice. Thus (2) is also the multiplicity in $F\otimes V_\kappa$.

Put $\Gamma=P^J_{\lambda_*}$, the exact ordinary isotypic projection. On positive spectral support let $c_\alpha=Q_\alpha H^{-1/2}$ be the sixteen normalized charges, with $\{c_\alpha,c_\beta\}=2\delta_{\alpha\beta}$. Their monomials are written $c_I$ for increasing subsets $I\subset\{1,\ldots,16\}$. The exact operator decomposition is

$$
\mathscr H^+\simeq F\otimes\mathscr K,
\qquad H=1_F\otimes h,
\qquad U_J=U_F\otimes U_W,
\qquad C=1_F\otimes C_{\mathscr K}.
\tag{3}
$$

Here $C$ is canonical color conjugation. In particular the following calculation preserves its prescribed sign.

The finite Clifford average of $\Gamma$ is the partial normalized trace over $F$. On the exact superspin-$\kappa$ space it is therefore

$$
\boxed{
2^{-16}\sum_Ic_I^*\Gamma c_I
=a_\kappa I,
\qquad
a_\kappa=\frac{\dim V_{\lambda_*}}{256\dim V_\kappa}.
}
\tag{4}
$$

Indeed this average commutes with the full Clifford matrix algebra. Its partial trace also commutes with the irreducible $V_\kappa$ rotation action, so Schur's lemma makes it scalar; the total trace determines that scalar. The multiplicity Hamiltonian factor in (3) is unaffected.

The coefficient in (4) has a uniform positive lower bound. To see this explicitly, put

$$
l_1=n+\tfrac72,\qquad l_2=b+\tfrac52,
\qquad t=m+\tfrac32,\qquad z=r+\tfrac12.
$$

The Spin(9) Weyl dimension formula gives

$$
\frac{\dim V_{\lambda_*}}{\dim V_\kappa}
=\frac{t+2}{t}
\prod_{i=1}^2\frac{l_i^2-(t+2)^2}{l_i^2-t^2}
\frac{(t+2)^2-z^2}{t^2-z^2}.
\tag{5}
$$

The first and last factors exceed one. Since $b\ge m+4$ gives $l_2\ge t+5$ and $l_1\ge t+6$, each middle factor exceeds $1/2$. Consequently

$$
\boxed{a_\kappa\ge a_0:=\frac1{1024}.}
\tag{6}
$$

This bound has no dependence on $n/b$, the dimension of $V_\kappa$, or the dimension of an eigenstate's charge orbit.

## Localized mass

Let $H\psi=E\psi$, $E>0$, with exact superspin/color label $(\kappa,\chi)$, and set $\zeta_I=c_I\psi$. Write $\mathbb E_I=2^{-16}\sum_I$. Let $\eta$ be a real bounded smooth scalar cutoff invariant under ordinary rotations and color conjugation, with bounded gradient. Define

$$
M_\eta=\mathbb E_I\|\eta\zeta_I\|^2,
\qquad
\mathcal I_\eta=
\sum_{\alpha=1}^{16}\mathbb E_I
\|[Q_\alpha,\eta]\zeta_I\|^2.
\tag{7}
$$

For the exact application of [uniform Clifford transfer](uniform-clifford-transfer.md), use the globally bounded map $L=P_+\eta P_+$ on positive spectral support and its finite average

$$
\mathcal A(L)=2^{-16}\sum_Ic_I Lc_I^*.
\tag{8}
$$

Every ordinary constituent of the source charge orbit has third row at least $m-2>4$. An invariant scalar cutoff preserves that ordinary support, while every zero mode is an ordinary singlet. Hence $L\zeta_I=\eta\zeta_I$, with no zero-mode leakage, and the first-order defect on the source orbit is exactly $[Q_\alpha,\eta]$.

The operator $\mathcal A(L)$ commutes with the normalized charges, ordinary rotations, superspin, and color conjugation. Put $D=L-\mathcal A(L)$. The exact finite-orbit estimate and norm orthogonality from the cited transfer theorem give

$$
\mathbb E_I\|D\zeta_I\|^2\le E^{-1}\mathcal I_\eta,
\qquad
\mathbb E_I\|\mathcal A(L)\zeta_I\|^2
=M_\eta-\mathbb E_I\|D\zeta_I\|^2.
\tag{9}
$$

Because $\mathcal A(L)\psi$ still has exact superspin $\kappa$, equation (4) applies to its complete charge orbit. Using $\|v+w\|^2\ge\tfrac12\|v\|^2-\|w\|^2$ and the contractivity of $\Gamma$ now proves

$$
\begin{aligned}
\mathbb E_I\|\Gamma\eta\zeta_I\|^2
&\ge\frac{a_\kappa}{2}
\mathbb E_I\|\mathcal A(L)\zeta_I\|^2
-\mathbb E_I\|D\zeta_I\|^2\\
&\ge\frac{a_0}{2}M_\eta-2E^{-1}\mathcal I_\eta.
\end{aligned}
\tag{10}
$$

Thus a fixed positive portion of localized charge-orbit mass is visible in the selected ordinary constituent, up to the actual cutoff-commutator budget. Applying a highest-weight character projector with a growing dimension is unnecessary. The average in (8) can be nonlocal; no support assertion about its output is used.

## Localized energy

Suppose every ordinary $(\lambda_*,\chi)$ form vector supported in the support of $\eta$ satisfies

$$
q_H[v]\ge(E+g)\|v\|^2
\qquad\text{for some }g>0.
\tag{11}
$$

Define the source-orbit localized energy defect

$$
\mathcal D_\eta
=\mathbb E_I\left(q_H[\eta\zeta_I]
-E\|\eta\zeta_I\|^2\right).
\tag{12}
$$

The ordinary projection $\Gamma$ reduces $H$ and commutes with $\eta$. Consequently $\Gamma\zeta_I$ and $(1-\Gamma)\zeta_I$ are both exact energy-$E$ eigenvectors. For the unselected part the scalar eigenfunction localization identity gives

$$
q_H[\eta(1-\Gamma)\zeta_I]
-E\|\eta(1-\Gamma)\zeta_I\|^2
=\frac12\bigl\||\nabla\eta|(1-\Gamma)\zeta_I\bigr\|^2
\ge0.
\tag{13}
$$

Orthogonally split (12), use (11) only on the selected part, and then apply (10). This gives the exact useful bound

$$
\boxed{
\mathcal D_\eta
\ge\frac{a_0g}{2}M_\eta
-\frac{2g}{E}\mathcal I_\eta.
}
\tag{14}
$$

No lower bound for unselected ordinary types at the superspin threshold has been assumed.

There is also a direct positive version of (14). With the normalization $Q_\alpha^2=H$, scalar eigenfunction localization gives, for every $\alpha$,

$$
q_H[\eta\zeta_I]-E\|\eta\zeta_I\|^2
=\|[Q_\alpha,\eta]\zeta_I\|^2.
$$

Therefore $\mathcal I_\eta=16\mathcal D_\eta$. Rearranging (14) yields

$$
\boxed{
\mathcal D_\eta
\ge\frac{a_0g}{2+64g/E}\,M_\eta.
}
\tag{15}
$$

In particular, if $E\asymp E_b$ and $g\asymp E_b$ with $E_b=b^{2/3}$, then $\mathcal D_\eta\ge cE_bM_\eta$, uniformly in the angular label. Formula (14) remains available when keeping the cutoff density explicit is more convenient.

## Fixed-tail application

Let $\tau^W_{\kappa,\chi}$ be the target's own exact superspin threshold and $\tau^J_{\lambda_*,\chi}$ the selected ordinary threshold. The application needs the actual signed leading comparison

$$
\tau^W_{\kappa,\chi}-\tau^J_{\lambda_*,\chi}=o(E_b),
\qquad
\tau^J_{\lambda_*,\chi}\asymp E_b.
\tag{16}
$$

The separate [fixed-tail superspin threshold calculation](su3-fixed-tail-superspin-threshold.md) supplies (16). It is not inferred from the ordinary/superspin minimum identity. The selection (1) changes the ordinary finite occupation deficit from $m+r-4$ to $m+r-2$. Both selected ordinary and exact superspin coefficients are $3p^{2/3}$, where $p=\lceil(m+r-2)/2\rceil$, with the same extra-pair exception for integral $r=0$, even $m$, and $\chi=-(-1)^{n+b}$. Increasing $m$ by two preserves that exception. Neither lattice has another signed exception in these two matched threshold statements.

Fix $A<\infty$. The actual ordinary compact-region theorem for the fixed tail $(m+2,r)$, on the [integral lattice](su3-fixed-tail-global-exclusion.md) and its [half-integral extension](su3-half-integral-fixed-tail.md), supplies a constant $d_A>0$ such that

$$
q_H[v]\ge
\left(\tau^J_{\lambda_*,\chi}+d_AE_b\right)\|v\|^2,
\qquad \operatorname{supp}v\subset\{|X|\le AE_b\}.
\tag{17}
$$

For a hypothetical exact superspin eigenvalue $E\le\tau^W_{\kappa,\chi}$, equations (16)--(17) imply (11) with $g=d_AE_b/2$ for sufficiently large $b$. Also $E\gtrsim E_b$: by (4), some $\Gamma\zeta_I$ is nonzero, and this is an ordinary eigenvector at the same energy; the global ordinary threshold lower bound therefore gives $E\ge\tau^J_{\lambda_*,\chi}$. The upper bound $E\le\tau^W_{\kappa,\chi}\lesssim E_b$ gives the reverse comparison.

For any invariant core cutoff $\eta$ supported in $|X|\le AE_b$, equation (15) consequently yields

$$
\boxed{
\mathbb E_I\left(q_H[\eta\zeta_I]
-E\|\eta\zeta_I\|^2\right)
\ge c_AE_b\,\mathbb E_I\|\eta\zeta_I\|^2.
}
\tag{18}
$$

This is the required exact-superspin compact-region contribution to an eigenfunction IMS argument. The exterior comparison must still use $\tau^W_{\kappa,\chi}$ and its own normalized-charge restoration. Neither (16) nor (18) identifies the two thresholds exactly, and neither assigns an ordinary-sector threshold to the superspin restriction.

The argument replaces the proposed direct finite-band superspin construction for this purpose. A frozen phase-space Clifford equivalence alone would still require control of its momentum-dependent quantization and connection terms before being used as an actual superspin projection. No such additional assertion is needed or made here.
