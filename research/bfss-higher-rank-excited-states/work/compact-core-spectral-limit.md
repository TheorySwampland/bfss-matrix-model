# Compact core spectral limit

Date: 2026-10-14. Batch: 044. Status: the actual high-angular compact frame has subsequential centered probability-measure limits whose resolvents extend the inherited full normal minimum in a possibly larger Hilbert space. A new Cayley-transform certificate has an exact deficiency-projection limit and an explicit one-trial evaluation. Essential self-adjointness, uniqueness of the actual limit, and control at real conservative centers remain unproved. The deduction awaits independent review.

The unit [ENTRY](../ENTRY.md) was read in full. Inputs are the [high-angular compact core](high-angular-compact-core.md) and the actual fixed-profile transfer in [compact core resolvent certificate](compact-core-resolvent-certificate.md). This note uses the entire 45-mode normal expression and its inherited compact domain. It does not choose a self-adjoint normal boundary condition.

## Actual centered measure

Put $E=h^{-4/3}$ and $T_h=EP_h-E$. The operator $EP_h$ is unitarily equivalent to the original physical BFSS Hamiltonian. Let $f_h$ be a normalized odd column of the compact complete Clifford frame constructed from the fixed high-angular profile. Its actual centered spectral measure is

$$
\nu_h(B)=\langle f_h,\mathbf1_B(T_h)f_h\rangle,
\qquad
G_h(z)=\int_{\mathbb R}\frac{d\nu_h(x)}{x-z},
\qquad \operatorname{Im}z>0.
\tag{1}
$$

These are probability measures. The previous transfer identifies their means and variances:

$$
\alpha_h=\langle f_h,T_hf_h\rangle\longrightarrow\mu,
\qquad
s_h^2=\|(T_h-\alpha_h)f_h\|^2
=E^2a_h^2\Delta_h\longrightarrow\sigma^2<\infty.
\tag{2}
$$

The constants $\mu,\sigma^2$ are the full selected-profile normal integrals already prescribed there. Consequently $\sup_h\int x^2d\nu_h(x)<\infty$ for sufficiently small $h$. The actual measures are tight and every fast sequence has a weakly convergent subsequence with a probability limit. No spectral mass is lost merely by centering at the diverging energy $E$.

The nontrivial question is what selects that probability limit. Local transfer supplies more than (2), but does not by itself prove a unique ordinary self-adjoint normal resolvent.

## Inherited normal minimum

Here is the precise normal space relevant to the chosen complete-frame column. In the notation of the preceding certificate, $A_0$ is the leading cleared occupation/superspin/carrier operator. Let

$$
\mathscr D=A_0\mathcal D_0,\qquad
\mathscr H_A=\overline{\mathscr D},\qquad
S_0(A_0\psi)=A_0K\psi,
\qquad S=\overline{S_0}.
\tag{3}
$$

$\mathcal D_0$ is the complete inherited compact equivariant profile domain and $K=\mathcal K_4$. The already proved identity
$\langle A_0\chi,A_0K\psi\rangle=\langle A_0K\chi,A_0\psi\rangle$
makes (3) well defined and symmetric; its kernel argument also shows that $\ker A_0$ is preserved by $K$. All modes and matrix-valued fermion terms remain inside (3). This is a quotient of the actual compact profile domain, not a restriction to a classical ray or a frozen fermion vector.

Choose representatives for a countable graph-dense algebraic core of (3), including their successive $S_0$ images. The actual compact transfer gives linear maps $I_h$ on that core with

$$
\begin{aligned}
\langle I_hu,I_hv\rangle&\longrightarrow\langle u,v\rangle,\\
\|T_hI_hu-I_hS_0u\|&\longrightarrow0.
\end{aligned}
\tag{4}
$$

One can use the cleared physical polynomial/Haar operator applied to the corrected transfer. A representative in $\ker A_0$ tends to zero in both terms of (4), so the limiting statements are independent of the representative. No operator-norm extension of the corrected transfer to all of $L^2$ is needed. Every use of (4) concerns a fixed finite set of profiles.

The source in (1) corresponds to $u=A_0\phi/\|A_0\phi\|\in\mathscr D$, up to its actual normalization tending to one. In particular, it is in the domain of every algebraic power of $S_0$.

## Actual generalized-resolvent limit

After passage to one subsequence, all compressed matrix elements

$$
\langle I_hu,(T_h-z)^{-1}I_hv\rangle
\longrightarrow\langle u,\mathcal G(z)v\rangle
\tag{5}
$$

converge locally uniformly for nonreal $z$, first on the countable core and then on $\mathscr H_A$. To prove this, the bound $\|(T_h-z)^{-1}\|\le|\operatorname{Im}z|^{-1}$ gives normal families of scalar holomorphic functions. The spectral measures of every fixed core vector are tight by (4). Diagonal extraction and polarization therefore yield a normalized positive operator-valued measure $M$ on $\mathbb R$, with

$$
\mathcal G(z)=\int\frac{dM(x)}{x-z},
\qquad M(\mathbb R)=I.
\tag{6}
$$

Positivity of every finite matrix of measures and its bound by the total Gram matrix extend the result from the countable core to the Hilbert completion. In particular, the scalar probability limit in (1) is $\nu(B)=\langle u,M(B)u\rangle$.

The full local operator relation survives:

$$
\boxed{
\mathcal G(z)(S-z)v=v\quad(v\in D(S)),
\qquad
(S^*-z)\mathcal G(z)=I.
}
\tag{7}
$$

For a core vector, the resolvent of the error in (4) shows the stronger physical norm statement

$$
(T_h-z)^{-1}I_h(S_0-z)v-I_hv\longrightarrow0.
\tag{8}
$$

Taking matrix elements proves the first identity in (7), and graph closure extends it. The second follows from the first identity at $\overline z$ by taking adjoints. Thus a source in $\operatorname{Ran}(S-z)$ already has a uniquely determined limit at that nonreal parameter.

There is a useful moment consequence. Every limiting source measure obeys

$$
\boxed{
\int x^j\,d\nu(x)=\langle u,S_0^ju\rangle
\quad(j=0,1,2,\ldots).
}
\tag{9}
$$

Here all absolute moments needed to interpret (9) are finite. For completeness, Fatou and (4) first give a finite second moment for each core vector. The Cauchy-transform identity (7) then implies the cross-measure relation

$$
dM_{v,S_0u}(x)=x\,dM_{v,u}(x),
\tag{10}
$$

by uniqueness of Cauchy transforms of finite measures. The right side is integrable by the second-moment bound and measure Cauchy–Schwarz. Applying (10) to both entries gives
$dM_{S_0u,S_0u}=x^2dM_{u,u}$; its total mass is $\|S_0u\|^2$. Iterating on the algebraic core proves (9). This also proves that the limiting first two moments equal the limits in (2), rather than merely satisfying lower-semicontinuity inequalities. It does not assert convergence of all higher moments of the original $\nu_h$; the transfer errors were not controlled under arbitrarily many centered physical Hamiltonian powers.

The meaning of (6)–(7) is an actual **generalized resolvent** of the minimum. It may involve an additional Hilbert-space component. One direct construction is to complete vector-valued step functions in the positive inner product defined by $M$. Constant functions embed $\mathscr H_A$ isometrically, and multiplication by $x$ is self-adjoint in the completion. Relation (10) and its second-moment identity show that multiplication by $x$ agrees with $S$ on the embedded minimal domain. Its compressed resolvent is (6). Thus the actual limit selects a self-adjoint dilation of the minimum; the argument does not assume that the original normal Hilbert space is reducing for that dilation.

If $S$ is self-adjoint, (7) forces $\mathcal G(z)=(S-z)^{-1}$, so every subsequence has the same limit and the full family in (1) converges. Without that theorem, equality of all local moments in (9) does not establish uniqueness: determinacy of this actual moment problem has not been proved either.

## New finite Cayley certificate

There is a sharper computable response bound than the residual-norm disk alone. Fix $z=x+i\eta$, $\eta>0$, and choose finitely many actual compact physical trials $w_j$. Put

$$
t_j=(T_h-z)w_j,\qquad s_j=(T_h-\overline z)w_j,
$$

$$
W_{ij}=\langle t_i,t_j\rangle=\langle s_i,s_j\rangle,
\qquad b_i=\langle t_i,f_h\rangle,
\qquad d_i=\langle s_i,f_h\rangle.
\tag{11}
$$

Take independent trials, so $W>0$. The actual Cayley transform

$$
U_h(z)=(T_h-\overline z)(T_h-z)^{-1}
=I+2i\eta(T_h-z)^{-1}
\tag{12}
$$

is unitary and maps every $t_j$ to $s_j$. Orthogonally project $f_h$ onto their two finite spans. The known part of $U_hf_h$ contributes $d^*W^{-1}b$ to $\langle f_h,U_hf_h\rangle$, while the unknown part has pairing at most the product of the two residual norms. Hence

$$
\boxed{
\left|G_h(z)-\frac{d^*W^{-1}b-1}{2i\eta}\right|
\le\frac{
\sqrt{(1-b^*W^{-1}b)(1-d^*W^{-1}d)}}{2\eta}.
}
\tag{13}
$$

Every entry is again an integral of actual compact functions. The bound uses the exact self-adjoint physical Cayley transform, and so needs no estimate for a complementary outgoing inverse. Compact normal trials and (4) evaluate its leading matrix entries by the full normal differential operator. Finite integration errors can be included before taking the projection residuals.

An explicit one-trial evaluation follows by taking $w_1=f_h$ at its exact mean $z=\alpha_h+i\eta$. From (2), $W=s_h^2+\eta^2$, $b=i\eta$, and $d=-i\eta$. Therefore

$$
\boxed{
\left|G_h(\alpha_h+i\eta)
-i\frac{s_h^2+2\eta^2}{2\eta(s_h^2+\eta^2)}\right|
\le\frac{s_h^2}{2\eta(s_h^2+\eta^2)}.
}
\tag{14}
$$

In particular

$$
\frac{\eta}{s_h^2+\eta^2}
\le\operatorname{Im}G_h(\alpha_h+i\eta)
\le\frac1\eta.
\tag{15}
$$

Replacing $s_h^2$ by its actual normal limit $\sigma^2$ evaluates the limiting disk at every fixed $\eta>0$. Unlike a formal infinite moment expansion, (14) is valid at any positive height. At $\eta=\sigma>0$, for example, the limiting disk has center $3i/(4\sigma)$ and radius $1/(4\sigma)$. This is a concrete bound for the actual high-energy source response, not an on-shell width estimate.

## Exact compact-trial obstruction

Let $\mathscr D_N\uparrow\mathscr D$ be finite-dimensional trial spaces graph-dense for $S$, and evaluate the limiting version of (13) on the normalized normal source $u$. Write

$$
\mathcal N_z=\ker(S^*-z),\qquad
\mathscr T_N=(S-z)\mathscr D_N,
\qquad
\mathscr S_N=(S-\overline z)\mathscr D_N.
\tag{16}
$$

For nonreal $z$, the ranges of $S-z$ and $S-\overline z$ are closed, since their norms bound $|\operatorname{Im}z|$ times the input norm. Graph density therefore implies convergence of the two trial projections to the projections onto those full ranges. The radius of the limiting Cayley disk is exactly

$$
\boxed{
\rho_\infty(z;u)
=\frac{\|P_{\mathcal N_{\overline z}}u\|
\,\|P_{\mathcal N_z}u\|}{2\eta}.
}
\tag{17}
$$

Its center also converges: the isometry
$(S-z)v\mapsto(S-\overline z)v$
extends to the closed range, so the known projected Cayley pairing converges. Formula (17) describes the best limit of this entire increasing compact-trial calculation. If either source deficiency projection vanishes, the disks shrink to one actual value. If their product is positive, compact-trial density in the Hilbert norm alone cannot shrink this radius. Additional information about the normal boundary data is needed. A positive radius does not prove that the actual BFSS sequence has multiple limits; it measures what this local-domain calculation leaves undetermined.

Equivalently, any two subsequential generalized resolvents satisfy

$$
\mathcal G_1(z)-\mathcal G_2(z)
=P_{\mathcal N_z}
[\mathcal G_1(z)-\mathcal G_2(z)]
P_{\mathcal N_{\overline z}}.
\tag{18}
$$

This follows directly from (7): the difference vanishes on $\operatorname{Ran}(S-z)$ and has range in $\mathcal N_z$. The unresolved part of the actual limit is therefore localized to the true deficiency spaces of the full selected normal minimum, rather than to an unspecified whole-space inverse.

The companion [domain conjugation and escape](quartic-domain-conjugation-and-escape.md) establishes a commuting antiunitary for the full inherited high-angular normal sector and identifies an actual finite-time escaping principal trajectory. Equality of the full-sector deficiency indices does not establish their vanishing. Nor is an individual occupation/carrier quotient automatically invariant under that antiunitary. Neither fact is silently substituted for a zero right side in (17).

## Approach to a real conservative center

At fixed positive height the subsequential convergence above is locally uniform, and the exact even/odd identity from the preceding batch makes their original-energy responses differ by $O(E^{-1})$. This determines their common limiting upper-half-plane function. It does not identify its real boundary with a uniform limit of the actual finite-$h$ outgoing functions.

There is a limited, precise real-directed consequence. Fix a real $x$ at which a subsequential limiting $\mathcal G$ has a finite scalar upper boundary value $g(x+i0)$. A sufficiently slow diagonal $\eta_h\downarrow0$ along that subsequence gives

$$
G_h(x+i\eta_h)\longrightarrow g(x+i0).
\tag{19}
$$

Indeed first choose heights tending to zero for the limiting boundary value, then use the already proved fixed-height convergence on successive long tails of the sequence. This has no rate and evaluates a complex-energy approach. If $g(x+i0)\ne0$, reciprocals converge along the same diagonal. It does not evaluate $G_h(x+i0)$ or a moving actual conservative center.

For a finite regular real boundary value $G_h=p_h+iq_h$, the scalar Feshbach function is $1/G_h$. A radiating conservative center has $p_h=0$ and original-energy width $1/q_h$. Thus passing from (13) or (19) to that width needs uniform control of the boundary-height error and localization of the real conservative zero. The established high-angular boundary theorem gives the outgoing values away from its retained exceptions, but presently supplies neither estimate uniformly in this high-energy limit. At a zero-width atom, the finite-value description must instead be replaced by the retained pole and its residue.

The new outcome is a probability-valued actual subsequential limit with all inherited compact-profile moments, a precise generalized-resolvent interpretation, and computable Cayley disks whose ultimate uncertainty is the deficiency product (17). A unique normal resolvent and the passage to real conservative centers remain separate unproved steps. No arbitrary self-adjoint extension, vanishing width, eigenvalue, or resonance is inferred.
