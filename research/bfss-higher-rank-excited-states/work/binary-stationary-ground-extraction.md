# Binary stationary ground extraction

Date: 2026-10-25. Batch: 107. The [entry](../ENTRY.md) and current next-step item 2 were read fully. An arbitrary positive-energy parent eigenvector has a stronger weighted tail in each actual, spectrally localized ground-channel extraction. The proof fixes one global physical column, retains its complete complementary forcing, regularizes the initially negative-Sobolev source by the actual finite center operator, and uses square-integrability to divide across the positive-energy shell.

The inputs are the [global physical ground column](binary-global-ground-column.md), its [moving response domain](binary-moving-response-symbol.md), the accepted [parent eigenstate moment](su3-zero-accumulation.md), and the new [positive-energy division theorem](binary-center-positive-division.md). No previous coefficient, exterior construction or absence theorem is repeated.

## Fixed-map result

Fix one cutoff exponent $8/9<\alpha<1$, one sufficiently large onset $R_*$, and the corresponding actual exterior isometry

$$
\mathcal I=\mathcal I_{R_*}:L^2(\{|C|>R_*\};\mathfrak g)
\longrightarrow\mathscr H_{\rm phys},\qquad
\mathfrak g=\operatorname{Ran}G.
\tag{SGE1}
$$

The complete finite center Clifford spectator is included in $\mathfrak g$. Put

$$
h=-\tfrac12\Delta_C+V(C),\qquad V=a_{R_*}A,
\qquad A=G\mathcal MG>0,
\qquad \rho_c=\langle C\rangle,\quad \rho_p=\langle X\rangle.
\tag{SGE2}
$$

The actual inner-smoothed coefficient equals $m(C)^{-5}$ outside $R_*$ and is nonnegative. All source bounds below concern this fixed map and this fixed operator. No identification of maps at different onsets is assumed.

Let

$$
H_{\rm phys}\Psi=E\Psi,\qquad E>0,\qquad \Psi\in D(H_{\rm phys}).
\tag{SGE3}
$$

Extend $g=\mathcal I^*\Psi$ by zero to $|C|\le R_*$. Choose a real $\phi\in C_c^\infty((0,\infty))$ equal to one on a neighborhood of $E$. For every fixed integer $n\ge0$,

$$
\boxed{
\sum_{|\eta|\le n}\|\rho_c^t p_C^\eta\phi(h)g\|<\infty
\qquad\text{for every }0\le t<\frac52+\frac92\alpha.
}
\tag{SGE4}
$$

In particular the explicit column with $\alpha=17/18$ gives every $t<27/4$. Given any requested $t<7$, one can choose $\alpha$ close enough to one first and obtain (SGE4) for that resulting fixed column. This last statement does not assert a common limiting column as $\alpha\uparrow1$.

A quantitative form is useful. Fix an available source exponent $5<\gamma<1+(9/2)\alpha$ and a parent moment $0\le b<5/2$. Then

$$
\sum_{|\eta|\le n}\|\rho_c^t p_C^\eta\phi(h)g\|
\le C_{R_*,E,\phi,\gamma,b,n}\|\rho_p^b\Psi\|,
\qquad 0\le t\le\gamma+b-1.
\tag{SGE5}
$$

The right side is finite by the accepted full SU(3) eigenstate moment theorem. The constants here are fixed-energy, fixed-map constants; no uniform estimate over the entire parent point spectrum or a changing family of columns is claimed.

## Actual weighted defect

On compact smooth exterior coefficients, define the full physical defect

$$
\mathfrak E=H_{\rm phys}\mathcal I-\mathcal I h.
\tag{SGE6}
$$

The global construction gives a fixed finite order $J$ and

$$
\|\mathfrak E u\|
\le C_\gamma\sum_{|\eta|\le J}
\|\rho_c^{-\gamma}p_C^\eta u\|.
\tag{SGE7}
$$

For the adjoint equation one needs a target weight as well. The actual global source construction gives, for every fixed $b\ge0$ needed here,

$$
\boxed{
\|\rho_p^{-b}\mathfrak E u\|
\le C_{\gamma,b}\sum_{|\eta|\le J}
\|\rho_c^{-(\gamma+b)}p_C^\eta u\|.
}
\tag{SGE8}
$$

This is an additional weighted statement about the actual source, not a consequence of the unweighted inequality alone. Here is the source justification. After left-ordering the finite center derivatives, each literal source term consists of a finite child/fast source column with its displayed inverse center power, followed by the fixed properly supported physical graph and normal-form kernels. The new moving-cutoff current is of this same form, with coefficient $m^{-1}K^{-s}$, $s<9/2$. The finite source family therefore factors as

$$
\mathfrak E u=\sum_{|\eta|\le J}\mathcal K_\eta
\rho_c^{-\gamma}p_C^\eta u,
\qquad
\|\rho_p^{-b}\mathcal K_\eta\rho_c^b\|\le C_{\eta,b}.
\tag{SGE9}
$$

The finite graph and its complete physical pullback have these weighted kernel bounds. At a physical output point in the binary tube, $\rho_p\asymp\rho_c$ at that output foot, because the child radius is sublinear and the fast coordinate lies in the fixed tube. For a finite properly supported kernel product, its successive center radii are comparable; rescaled Schur bounds consequently survive conjugation by any prescribed fixed radius power.

The exact nonlocal positive-Gram remainder must also be included. It has the same estimate: conjugate its convergent power series by the radius weight and use the small weighted operator norm of the buffered graph. The weighted source remainder remains below the prescribed order. The common inner buffers give exact trace vanishing, while their nonlocal tails are controlled by this weighted operator estimate. One does not assume that the two endpoints of an arbitrarily long Gram product have comparable radii merely from support. Choose the onset once large enough for the finite weight interval used here; all other ingredients and the column then remain fixed.

Normal-form coordinate flows change the radius by a uniformly comparable factor on their source support, and preserve the same fixed weighted bounds. The complete actual Hamiltonian source has the same support convention and weighted remainder estimate. These observations prove the second assertion in (SGE9), including every complementary and buffer term. Inserting $\rho_c^b\rho_c^{-b}$ proves (SGE8).

## Stationary extraction and its source space

For every compact smooth exterior test $u$, self-adjointness and (SGE3) give

$$
\langle g,(h-E)u\rangle
=-\langle\Psi,\mathfrak E u\rangle.
\tag{SGE10}
$$

Thus the exact reduced equation is

$$
(h-E)g=-\mathfrak E^*\Psi
\tag{SGE11}
$$

as an exterior distribution. No Hamiltonian domain for $g$ is inferred at this step. In particular the right side is not initially an $L^2$ function.

For a real weight $\sigma$, define the concrete negative-Sobolev source class

$$
\mathcal X_{\sigma,J}
=\left\{\sum_{|\eta|\le J}p_C^\eta(\rho_c^{-\sigma}f_\eta):
f_\eta\in L^2\right\},
\qquad
\|F\|_{\mathcal X_{\sigma,J}}
=\inf\left(\sum_\eta\|f_\eta\|^2\right)^{1/2}.
\tag{SGE12}
$$

The infimum is over representations of the displayed distribution. Hilbert-space duality applied to (SGE8) shows that the adjoint source, after a smooth inner cutoff, belongs to this class at weight

$$
\sigma=\gamma+b<8,
\qquad
\|\text{cutoff }\mathfrak E^*\Psi\|_{\mathcal X_{\sigma,J}}
\le C\|\rho_p^b\Psi\|.
\tag{SGE13}
$$

Equivalently, pair with the vector of test derivatives $\{\rho_c^{-\sigma}p_C^\eta u\}_\eta$ and extend the resulting bounded linear functional from its Hilbert-space range. This proves the representation in (SGE12); it does not assume a stronger differential order for $\mathfrak E^*$.

The forcing retains the full complementary parent vector. More explicitly, with $\Pi=\mathcal I\mathcal I^*$ and $q=(1-\Pi)\Psi$,

$$
-\mathfrak E^*\Psi
=-\mathfrak E^*\mathcal I g-\mathfrak E^*q.
\tag{SGE14}
$$

Both terms are understood by the same test pairing. The vector $q$ contains every component outside the complete physical ground column, including the continuous child output and other physical channels. Neither term is dropped, and no inverse of a compressed parent Hamiltonian is assumed.

## Actual center spectral regularization

The needed spectral smoothing can be proved for this actual finite matrix Schrödinger operator. For every $\phi\in C_c^\infty(\mathbb R)$, fixed differential orders $j,n$ and fixed weight $s$, one has

$$
\rho_c^s p_C^\nu\phi(h)p_C^\eta\rho_c^{-s}
\in\mathcal B(L^2),
\qquad |\eta|\le j,\quad |\nu|\le n.
\tag{SGE15}
$$

Here $V$ and all its derivatives are bounded. The ordinary elliptic estimates identify the fixed powers of $h+c$ with the corresponding Sobolev graph norms, for sufficiently large fixed $c$. The compact spectral factor is therefore smoothing between any two fixed ordinary Sobolev spaces.

To include weights, use the scalar Cauchy--Green formula for a compact almost-analytic extension of $\phi$, followed by the spectral theorem. A commutator of its resolvent with $C_j$ is a product of two resolvents and $[h,C_j]=-ip_j$; the next commutator of $p_j$ with a coordinate is constant, and higher ones vanish. Every prescribed iterated coordinate commutator of the spectral factor is bounded, since the extension can have a sufficiently high vanishing order in its imaginary part. Factoring additional fixed powers of $(h+c)^{-1}$ on both sides gives the same assertion between the required Sobolev graphs. Integer polynomial weights then follow by commuting coordinates through the operator. Interpolation of $\rho_c^{zs}B\rho_c^{-zs}$ gives the intermediate real weights. This proves (SGE15) with the actual matrix potential and with constants depending on only the specified finite derivative family.

In particular, for $0\le s\le\sigma$,

$$
\sum_{|\nu|\le n}\|\rho_c^s p_C^\nu\phi(h)F\|
\le C\|F\|_{\mathcal X_{\sigma,J}}.
\tag{SGE16}
$$

Apply (SGE15) to each $p_C^\eta\rho_c^{-\sigma}f_\eta$, using the bounded extra multiplier $\rho_c^{s-\sigma}$. This is the step that turns the actual high negative-Sobolev source into weighted $L^2$. A formal projection or an unregularized resolvent would not give (SGE16).

## Inner current and filtered equation

Choose a real radial smooth $\zeta$ equal to zero for $|C|\le2R_*$ and one for $|C|\ge3R_*$. The product $z=\zeta g$, extended by zero, satisfies on the whole center space

$$
(h-E)z=F,
\qquad
F=-\zeta\mathfrak E^*\Psi+[T_C,\zeta]g,
\tag{SGE17}
$$

where

$$
[T_C,\zeta]g
=-\sum_j\partial_j\bigl((\partial_j\zeta)g\bigr)
+\tfrac12(\Delta\zeta)g.
\tag{SGE18}
$$

This is a compactly supported distribution of order at most one; it requires no prior first derivative of $g$. It belongs to $\mathcal X_{\sigma,J}$ for every fixed $\sigma$, with norm at most $C_{R_*,\sigma}\|g\|$. Multiplication by $\zeta$ in the first term of (SGE17) also preserves the class by the literal product rule. Hence

$$
\|F\|_{\mathcal X_{\sigma,J}}
\le C\|\rho_p^b\Psi\|,
\qquad \sigma=\gamma+b<8.
\tag{SGE19}
$$

Define

$$
v=\phi(h)z,\qquad f=\phi(h)F.
\tag{SGE20}
$$

The spectral factor commutes with $h$ distributionally after the smoothing in (SGE16). Thus

$$
v\in L^2,\qquad (h-E)v=f,
\qquad
\sum_{|\nu|\le n}\|\rho_c^\sigma p_C^\nu f\|
\le C_n\|\rho_p^b\Psi\|
\tag{SGE21}
$$

for every prescribed finite $n$. The operator used here is $\phi(h)$, not a free momentum cap, and the order $\phi(h)\zeta g$ has not been interchanged without its commutator.

That commutator is harmless for a stated reason. If $c_*=1-\zeta$, its support is compact, and (SGE15), or the same iterated coordinate commutators before conjugation, gives

$$
\rho_c^s p_C^\nu\phi(h)c_*\in\mathcal B(L^2)
\quad\text{for every fixed }s,n.
\tag{SGE22}
$$

The same is true for $c_*\phi(h)$ and hence for $[\phi(h),\zeta]$. Thus the difference between $v$, $\phi(h)g$ and $\zeta\phi(h)g$ is rapidly weighted after spectral smoothing. This pays both the literal inner current and the filter/cutoff commutator, rather than treating them as zero.

## Positive-energy division and bootstrap

The equation (SGE21) has actual weighted $L^2$ forcing. The companion division theorem therefore applies with source weight $\sigma<8$ and yields

$$
\|\rho_c^{\sigma-1}v\|
\le C_{\sigma,E,V}
\bigl(\|\rho_c^\sigma f\|+\|v\|\bigr).
\tag{SGE23}
$$

It is essential to retain $Vv$. In free Fourier variables the exact numerator is $f-Vv$, and square integrability of $v$ forces its trace on $|\xi|=\sqrt{2E}$ to vanish. Division by the shell-normal coordinate then loses exactly one Sobolev derivative, equivalently one spatial weight. Since initially $\rho_c^5Vv\in L^2$, the first division can use no more than that potential weight. It supplies the intermediate weight needed to make $Vv$ belong to $L^2_\sigma$; a second division gives (SGE23). No direct weighted inverse of $h-E$ is assumed.

The same proof gives the explicit stationary radiation compatibility

$$
\boxed{
\left.\widehat{f-Vv}\right|_{|\xi|=\sqrt{2E}}=0
\quad\text{in the Sobolev trace sense.}
}
\tag{SGE24}
$$

The source in this condition still contains (SGE14), as well as the inner current. Its vanishing trace is a necessary condition on the complete forcing; it does not say that $\widehat f$ vanishes by itself, or that the complementary forcing is absent.

Because (SGE21) controls every fixed derivative of $f$, weighted local elliptic estimates for the equation give every fixed center derivative of $v$ at the same weight $\sigma-1$. Fixed-radius balls have comparable weights, and all required derivatives of $V$ are bounded, so the usual finite Sobolev induction has uniform spatial constants. Equations (SGE19), (SGE22) and (SGE23) prove (SGE5). The accepted parent moment $\rho_p^b\Psi\in L^2$ for every $b<5/2$, followed by the available fixed-map exponents $\gamma<1+(9/2)\alpha$, proves (SGE4).

Without the parent moment input, the same argument still proves every weight $t<(9/2)\alpha$. The additional $5/2$ in (SGE4) comes from the actual full parent moment in (SGE8), not from a repeated bootstrap of the ground equation while ignoring its complement.

## Transfer to the uncorrected proper ground extraction

The result is not restricted to an artificially defined response coefficient. Use the same global fast map $\mathcal F$, moving child cutoff $T$, and physical chart, but omit the ground response in its input column. Define

$$
\mathcal I^{(0)}=\mathcal F T G N_0,
\qquad N_0=(GT^*TG)^{-1/2}.
\tag{SGE25}
$$

This is the actual normalized proper ground preparation in that same global physical frame. It retains its proper child cutoff; it is not an uncut child-ground projection on arbitrary parent configurations.

The ground-specific threshold response gives $\|Y(C)\|\le C_\nu\kappa^{-(1-\nu)/2}$ for every $0<\nu<1/2$. Comparing the two finite positive Grams, with $\kappa=m^{-1}$ and $a=m^{-5}$, therefore gives

$$
\|\rho_p^{-b}(\mathcal I-\mathcal I^{(0)})u\|
\le C_{b,q}\|\rho_c^{-(q+b)}u\|,
\qquad q<\frac{19}{4}.
\tag{SGE26}
$$

The leading term is $aY$; the Gram difference is smaller. The complete common physical map is handled by the same weighted kernel bounds used in (SGE8). This uses the actual finite threshold susceptibility and regularized response estimate, not an unproved $L^2$ inverse of $H$ at zero.

Taking the adjoint gives

$$
\|\rho_c^{q+b}(\mathcal I^*-(\mathcal I^{(0)})^*)\Psi\|
\le C_{b,q}\|\rho_p^b\Psi\|.
\tag{SGE27}
$$

Choose $q>9/2$, still below $19/4$. Since $\gamma-1<(9/2)\alpha<9/2$, this difference has more weight than (SGE5) requires. The spectral smoothing estimate consequently transfers (SGE4)--(SGE5), including every fixed center derivative, to
$\phi(h)(\mathcal I^{(0)})^*\Psi$.

Likewise the reconstructed vector $\mathcal I\zeta\phi(h)g$ has the corresponding physical radius moments, by the weighted bounds of the same global column. The smooth exterior cutoff places its input in the domain of $\mathcal I$. This statement concerns a filtered ground-channel component of $\Psi$, not the whole eigenvector.

## Scope and remaining forcing

The new conclusion is a fixed-map stationary weighted bootstrap for an arbitrary positive-energy parent eigenvector, with an actual spectral regularization and complete domain/source accounting. The exponent is stronger than the inherited parent moment and transfers to the normalized uncorrected proper ground extraction.

The proof gives no weight improvement for the unfiltered high center-frequency remainder from the stated negative-Sobolev source alone. It also gives no new parent moment for the complementary vector in (SGE14). Either a stronger complementary source estimate or a matching/injectivity argument is needed to advance beyond these limits. The positive finite matrix $A$ does not provide a sign for that full forcing, so its repulsiveness cannot replace such an argument.

The shell compatibility (SGE24) and the channel wave operator do not imply asymptotic completeness, vanishing of $\Psi$, or a positive parent eigenvalue. These new stationary deductions await independent review.
