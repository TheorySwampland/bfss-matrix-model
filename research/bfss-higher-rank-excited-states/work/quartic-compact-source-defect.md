# Quartic compact source defect

Date: 2026-10-16. Batch: 045. Status: the actual outgoing normal packet gives a quantitative nonzero deficiency projection for a compact smooth source. An explicit pair of conjugation-real compact sources contains one whose two deficiency projections are nonzero, with a lower bound for the limiting Cayley-disk radius. This concerns the complete inherited high-angular sector and newly constructed sources; it does not identify the projections of the previously fixed frame column or prove nonuniqueness of the physical BFSS limit. The deduction awaits independent review.

The unit [ENTRY](../ENTRY.md) was read in full. Inputs are the full [maximal-domain escape construction](quartic-escape-maximal-domain.md), its [equivariant tube](quartic-escape-equivariant-tube.md), the [sector-preserving conjugation](quartic-domain-conjugation-and-escape.md), and the actual [compact-profile spectral limit](compact-core-spectral-limit.md). No self-adjoint extension of the normal operator is selected.

## Full inherited minimum

Let $\mathcal D=\mathcal D_{\Lambda,\chi}$ be the complete compact smooth Hom-valued normal domain, with $\Lambda=(10,10,10,0)$, canonical-conjugation sign minus, and either prescribed half-return character $\chi$. Write

$$
S=\overline{K|_{\mathcal D}},\qquad
\mathcal N_\pm(\eta)=\ker(S^*\mp i\eta),\qquad \eta>0.
\tag{1}
$$

All 45 normal coordinates and the full linear Clifford matrix remain in $K$. The complete inherited domain, rather than an individual occupation or carrier quotient, is used throughout this note. Inner products are conjugate-linear in their first argument.

The maximal-domain construction supplies an explicit smooth $u=u_v\in D(S^*)$, with nonzero initial transverse section $v$, such that

$$
\begin{aligned}
\|\mathbf1_{r>R}u\|+\|\mathbf1_{r>R}S^*u\|&\le C_uR^{-1/2},\\
\langle u,S^*u\rangle-\langle S^*u,u\rangle&=-i\mathfrak f,\qquad
\mathfrak f=\frac{\|v\|^2}{\sqrt{21}}>0.
\end{aligned}
\tag{2}
$$

Its formula uses the nonzero fourth jet of the actual degree-twelve high-angular polynomial, the exact forced quadratic transport, and the invariant tube cutoffs. Thus $u$ and its differential image are concrete functions in the required sector. The conjugation $\Theta$ from the cited domain note is an antiunitary involution satisfying

$$
\Theta\mathcal D=\mathcal D,\qquad
\Theta S^*=S^*\Theta,\qquad
\Theta\mathcal N_+(\eta)=\mathcal N_-(\eta).
\tag{3}
$$

## Flux-to-source identity

The von Neumann decomposition at height $\eta$ is

$$
u=u_0+u_++u_-,\qquad
u_0\in D(S),\quad u_\pm\in\mathcal N_\pm(\eta).
\tag{4}
$$

The summands are direct in the graph topology; no Hilbert-space orthogonality between $\mathcal N_+$ and $\mathcal N_-$ is assumed. Minimal-domain terms have zero boundary pairing against $D(S^*)$, and the cross pairing of opposite deficiency signs vanishes. Hence (2) gives

$$
2\eta\bigl(\|u_-\|^2-\|u_+\|^2\bigr)=\mathfrak f.
\tag{5}
$$

Set

$$
g_-=(S^*-i\eta)u,\qquad
g_+=(S^*+i\eta)u.
\tag{6}
$$

The exact range orthogonality
$\operatorname{Ran}(S\mp i\eta)^\perp=\mathcal N_\mp(\eta)$
and (4) imply

$$
P_{\mathcal N_-}g_-=-2i\eta u_-,\qquad
P_{\mathcal N_+}g_+=2i\eta u_+.
$$

Combining these formulas with (5) yields the quantitative identity

$$
\boxed{
\|P_{\mathcal N_-}g_-\|^2
-\|P_{\mathcal N_+}g_+\|^2
=2\eta\mathfrak f.
}
\tag{7}
$$

In particular $\|P_{\mathcal N_-}g_-\|\ge\sqrt{2\eta\mathfrak f}$. The source in this inequality is obtained directly by applying the complete differential expression to the constructed outgoing packet. Computing a deficiency vector or an inverse is unnecessary.

## Compact source

Choose a fixed real smooth cutoff $\zeta$ with $0\le\zeta\le1$, equal to one on $(-\infty,1]$ and zero on $[2,\infty)$. In the tube put $\zeta_R=\zeta(r/R)$ and define

$$
f_R=\zeta_Rg_-.
\tag{8}
$$

The tube cutoff already bounds every massive coordinate by a fixed multiple of $r$, while the seven unscaled coordinates have compact support. Thus (8), extended by zero with the existing tube cutoff, is a compact smooth element of $\mathcal D$. The radial cutoff preserves every inherited symmetry.

By (2),

$$
\delta_R:=\|g_--f_R\|\le C_{u,\eta}R^{-1/2}.
$$

Choose any sufficiently large fixed $R$ with $\delta_R<\sqrt{2\eta\mathfrak f}$ and put

$$
q_R=\sqrt{2\eta\mathfrak f}-\delta_R>0.
$$

Projection contractivity and (7) give

$$
\boxed{
\|P_{\mathcal N_-}f_R\|\ge q_R,
\qquad
\inf_{w\in\mathcal D}\|f_R-(S-i\eta)w\|
\ge q_R.
}
\tag{9}
$$

The infimum equals the projection norm: $\mathcal D$ is graph-dense for $S$, and $\operatorname{Ran}(S-i\eta)$ is closed. Formula (9) is an actual compact-source obstruction, stronger than non-density of the range without a specified source. After division by $\|f_R\|$, it gives a positive floor for the residual-norm certificate on a normalized compact source.

There is no graph-cutoff contradiction. The compact source in (8) is $\zeta_R(S^*-i\eta)u$, not $(S-i\eta)(\zeta_Ru)$. Their difference is $[K,\zeta_R]u$. For the outgoing phase and radial coefficient of the constructed packet,

$$
\varphi'(r)=\frac{2r^2}{\sqrt{21}},\qquad K_{\mathrm{rad}}=-\frac14\partial_r^2.
$$

The leading commutator therefore has norm

$$
\|[K,\zeta_R]u\|^2
=\frac{R\|v\|^2}{21}
\int_1^2 s^2|\zeta'(s)|^2\,ds+o(R).
\tag{10}
$$

This follows in the exact tube half-density coordinates from the normalized slice measure $r^{-2}dr$; the transport and dilation derivatives are lower order, and the tube-cutoff error decreases faster than any power. Thus truncating the packet itself does not approximate it in the minimal graph norm, although both tails in (2) tend to zero.

## Two-sided defect

A nonzero projection on only one deficiency space does not yet force a positive Cayley radius. The actual conjugation supplies a finite construction that handles both signs. Form

$$
f_{R,1}=\frac{f_R+\Theta f_R}{2},\qquad
f_{R,2}=\frac{f_R-\Theta f_R}{2i}.
\tag{11}
$$

Both belong to $\mathcal D$ and satisfy $\Theta f_{R,j}=f_{R,j}$. Because $\Theta$ exchanges the deficiency spaces,

$$
\|P_{\mathcal N_+}f_{R,j}\|
=\|P_{\mathcal N_-}f_{R,j}\|.
\tag{12}
$$

Moreover

$$
\|f_{R,1}\|^2+\|f_{R,2}\|^2=\|f_R\|^2,
\qquad
\|P_{\mathcal N_-}f_{R,1}\|^2
+\|P_{\mathcal N_-}f_{R,2}\|^2\ge\frac{q_R^2}{2}.
$$

The first identity uses the reality of the inner product of two $\Theta$-fixed vectors; the second is the triangle inequality squared applied to $f_R=f_{R,1}+if_{R,2}$. Consequently at least one nonzero member of this explicit pair, normalized as $\phi=f_{R,j}/\|f_{R,j}\|$, satisfies

$$
\boxed{
\|P_{\mathcal N_+}\phi\|^2
=\|P_{\mathcal N_-}\phi\|^2
\ge\frac{q_R^2}{2\|f_R\|^2}>0.
}
\tag{13}
$$

The assertion guarantees one member of a specified pair; it does not identify which member has the larger deficiency ratio without additional information. Either zero member is simply omitted.

The exact compact-trial Cayley formula from the preceding batch, now applied to this full inherited minimum, therefore has the strictly positive limiting radius

$$
\boxed{
\rho_\infty(i\eta;\phi)
=\frac{\|P_{\mathcal N_-}\phi\|
\,\|P_{\mathcal N_+}\phi\|}{2\eta}
\ge\frac{q_R^2}{4\eta\|f_R\|^2}>0.
}
\tag{14}
$$

For example, the concrete condition $\delta_R\le\sqrt{2\eta\mathfrak f}/2$ gives $\rho_\infty\ge\mathfrak f/(8\|f_R\|^2)$. Every constant here comes from the fixed outgoing transport section, its tail bound, and compact-source integrals.

## Physical transfer and limit

For each fixed $R$, the two profiles in (11) are admissible high-angular compact normal profiles. The accepted corrected transfer $I_h$ applies to each one and to every fixed compact trial. With $T_h=EP_h-E$ and $E=h^{-4/3}$ it gives

$$
\langle I_h\psi,I_h\varphi\rangle\longrightarrow
\langle\psi,\varphi\rangle,
\qquad
\|T_hI_h\psi-I_hK\psi\|\longrightarrow0.
\tag{15}
$$

This is the unselected full-profile transfer; no occupation or carrier projection is needed. The normalized physical images are actual compact sources of ordinary type $\Lambda$ and canonical-conjugation sign minus. Formula (14) describes the remaining radius after first taking their fixed-trial high-energy limit and then exhausting the full compact normal graph domain. It is not a lower bound for a joint limit in which trial profiles or $R$ change with $h$.

The previous probability-measure and generalized-resolvent argument applies with this full minimum. Its essential-self-adjointness route to uniqueness is now excluded: the maximal-domain construction proves $n_+(S)=n_-(S)=\infty$. Formula (14) further shows that, for at least one of the specified new compact sources, the full increasing compact-trial calculation leaves a positive scalar disk.

This does not prove that the actual BFSS sequence selects multiple limits. A unique physical generalized resolvent may still be selected by information outside the local normal problem. In particular, the physical limit may be a compression of a self-adjoint extension in a larger Hilbert space, as in the preceding batch. The outgoing packet and (14) do not determine that selection.

The claims also do not identify the deficiency projections of the previously fixed high-angular polynomial profile, nor of every completed superspin or occupation/carrier quotient. Those are narrower source and domain questions. No passage to a real conservative center, nonzero on-shell width, BFSS eigenvalue, or resonance follows from this compact-source defect calculation.
