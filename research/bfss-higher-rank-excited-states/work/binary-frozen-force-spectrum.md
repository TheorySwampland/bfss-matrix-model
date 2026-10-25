# Binary frozen force spectrum

Date: 2026-10-25. Batch: 103. The [entry](../ENTRY.md) was reread fully. The globally defined frozen polynomial family $H_2+\lambda\mathcal M$ has compact resolvent for every $\lambda>0$. As $\lambda\downarrow0$, its first ground-derived eigenvalues divided by $\lambda$ converge to the eigenvalues of $G\mathcal MG$, while its next eigenvalue divided by $\lambda$ diverges. There are also actual trial states giving an upper scale $\lambda^{2/5}$ for that next level. For the binary substitution $\lambda=m^{-5}$, those trials have child radius of order $m$ and energy of order $m^{-2}$.

These are spectral statements about this specified frozen form family. They are not a gap theorem for the physical binary channel. The trial scale reaches beyond the sublinear child cutoff in the proved [physical ground comparison](binary-ground-fast-graph-comparison.md), and its energy scale is the same as the outer kinetic scale of a width-$m$ packet. The distinction is needed before using any eigenvalue of the frozen family in a higher-rank argument.

The inputs are the actual [force multiplier and sharp bounds](binary-force-yukawa-bound.md), its [ground domain](binary-ground-force-domain.md), the [strict ground compression](binary-ground-cubic-ward.md), and the actual scalar fast-section estimates in [the SU(2) zero resolvent](su2-zero-resolvent.md). The new [ground force valley response](su2-ground-force-valley-response.md) supplies its more precise scalar-section coefficient. No preceding coefficient or resolvent calculation is repeated.

## Physical form family

Use the complete physical SU(2) space, with any finite center Clifford spectator, and put
$$
H=T+U+V_F,\qquad T=-\tfrac12\Delta_B,\qquad
F=\nabla U,\qquad
\mathcal M=\tfrac14(|F|^2+V_F(F)),\qquad r_0=|B|.
\tag{FFS1}
$$
Let $\kappa=16\sqrt{2/3}$. The established full Clifford bound gives
$$
\mathcal M\ge \tfrac18|F|^2-\frac{64}{3},
\qquad \mathcal M\ge-\frac{32}{3},
\qquad \|V_F(B)\|\le\kappa r_0.
\tag{FFS2}
$$
The first bound follows by completing the square in $|F|$; the second is the sharper pointwise minimum. Set
$$
c=\frac{67}{3},\qquad N=\mathcal M+c\ge I+\tfrac18|F|^2.
\tag{FFS3}
$$
An upper bound $N\le C(1+|F|^2)$ follows from the same Clifford inequality. Consequently its multiplication form domain is exactly $D(|F|)$, with an equivalent graph norm.

For $\lambda>0$, define $K_\lambda$ by the closed semibounded form
$$
q_{K_\lambda}[u]=q_H[u]+\lambda\langle u,\mathcal M u\rangle,
\qquad
\mathcal Q_\lambda=D(H^{1/2})\cap D(|F|).
\tag{FFS4}
$$
The pairing with $\mathcal M$ in (FFS4) is its multiplication form. The sum of the nonnegative closed forms $q_H$ and $\lambda q_N$ is closed; subtracting $\lambda c\|u\|^2$ gives (FFS4). Smooth compact physical fields form a dense core: proper scalar cutoffs converge in both form norms by the charge product rule, and local smoothing followed by gauge averaging gives the compact-support approximation. This specifies a self-adjoint form realization rather than an unspecified differential extension.

The full ground space lies in $D(K_\lambda)$, since $HG=0$ and $\mathcal MG\in L^2$. In fact the form equation against a ground input is represented by the vector $\lambda\mathcal MG$. No child spectral gap is assumed.

## Confinement from the force form

Write $B_i\in\mathbb R^3$, $i=1,\ldots,9$, and let $A=\sum_iB_iB_i^{\mathsf T}$, $\tau=\operatorname{Tr}A=r_0^2$. The exact force identity is
$$
\frac14|F|^2=\tau U+3\det A\ge r_0^2U.
\tag{FFS5}
$$
For a fixed row $i$, let $n=B_i/|B_i|$ when $B_i\ne0$. Then
$$
|F|^2\ge4|B_i|^2\sum_{j\ne i}|B_i\times B_j|^2
=4|B_i|^4\sum_{j\ne i}|B_j-(n\cdot B_j)n|^2.
\tag{FFS6}
$$

Condition on $B_i$. The other eight rows have sixteen components perpendicular to $n$. The kinetic energy in those components, together with $\gamma$ times the last expression in (FFS6), is a sixteen-dimensional oscillator with frequency $2\sqrt{2\gamma}|B_i|^2$. Thus on the full Cartesian space,
$$
T+\gamma|F|^2\ge16\sqrt{2\gamma}\,|B_i|^2
\quad\text{as a quadratic form, for each fixed }i.
\tag{FFS7}
$$
The kinetic terms in $B_i$ and in the remaining parallel components were kept nonnegative. The direction $n$ depends only on the conditioned variable $B_i$, so no derivative of $n$ enters the transverse kinetic calculation. The estimate holds for every Clifford component and hence for the physical invariant subspace.

To turn (FFS7) into a radial estimate, choose a finite smooth physical partition $\chi_0^2+\sum_{i=1}^9\chi_i^2=1$. Take $\chi_0$ supported where $r_0<2$, and on the support of $\chi_i$ require $|B_i|^2\ge r_0^2/18$. Such a partition follows from $\max_i|B_i|^2\ge r_0^2/9$, with fixed angular switches and a radial interpolation near the origin. Its IMS error is bounded by a fixed $C_{\rm IMS}$.

Apply (FFS7) to each $\chi_i u$, keeping the inner piece nonnegative. Since $r_0^2\le4$ on the inner support, this gives
$$
\boxed{
T+\gamma|F|^2
\ge\frac{8\sqrt2}{9}\sqrt\gamma\,r_0^2
-\frac{32\sqrt2}{9}\sqrt\gamma-C_{\rm IMS}.
}
\tag{FFS8}
$$
All localization derivatives are included in $C_{\rm IMS}$. The constant is independent of $\gamma$.

Using $\gamma=\lambda/8$ in (FFS8) and (FFS2), one obtains
$$
K_\lambda
\ge\frac49\sqrt\lambda\,r_0^2-\kappa r_0
-C_{\rm IMS}-\frac{16}{9}\sqrt\lambda-\frac{64}{3}\lambda.
\tag{FFS9}
$$
Completing one half of the quadratic term gives the useful coercive version
$$
\boxed{
K_\lambda\ge\frac29\sqrt\lambda\,r_0^2
-192\lambda^{-1/2}-C_{\rm IMS}
-\frac{16}{9}\sqrt\lambda-\frac{64}{3}\lambda.
}
\tag{FFS10}
$$

For a fixed positive $\lambda$, the form norm therefore controls the spatial $L^2$ tail. On each compact ball it controls the ordinary first derivative after localization: the matrix potential is locally bounded, and the complementary localized form is bounded below by $-32\lambda/3$ using (FFS2). Local Rellich compactness, followed by the tail bound in (FFS10), proves
$$
\boxed{K_\lambda\text{ has compact resolvent for every }\lambda>0.}
\tag{FFS11}
$$
This proof does not use a gauge-fixed approximation of the force potential. The finite coordinate partition is only a quadratic-form proof device.

## Scaled spectral limit

Let $G=\mathbf1_{\{0\}}(H)$, let $d=\operatorname{rank}G<\infty$, and define the finite ground matrix $A_0=G\mathcal MG$. For $0<\lambda\le1$, set
$$
B_\lambda=\lambda^{-1}H+N
=\lambda^{-1}K_\lambda+c.
\tag{FFS12}
$$
These forms have a common dense domain, are increasing as $\lambda\downarrow0$, and satisfy $B_\lambda\ge B_1\ge I$. The form unit ball of $B_1$ is compact in the physical Hilbert space by (FFS11).

In fact the following norm limit holds:
$$
\boxed{
(B_\lambda+1)^{-1}
\longrightarrow G(A_0+c+1)^{-1}G
\quad\text{in operator norm}.
}
\tag{FFS13}
$$
The right side acts as zero on the whole ground complement. It is a generalized scaled resolvent limit, not the resolvent of a densely defined operator on that complement.

Here is a direct proof. For $\|f_\lambda\|\le1$, put $u_\lambda=(B_\lambda+1)^{-1}f_\lambda$. Its $B_1$ form norm is uniformly bounded, so every sequence has a strongly convergent subsequence. Moreover $q_H[u_\lambda]\le C\lambda$, so every such limit lies in $G$. Passing to a subsequence with $f_\lambda$ weakly convergent to $f$, test the equation with $g\in G$. The $H$ form term is zero, and the remaining term is $\langle Ng,u_\lambda\rangle+\langle g,u_\lambda\rangle=\langle g,f_\lambda\rangle$. This passage is legitimate because $NG\subset L^2$. Its limit identifies
$$
u=G(A_0+c+1)^{-1}Gf.
$$
The operator on the right is finite rank, so its action on $f_\lambda$ also converges strongly. A contradiction sequence for the operator norm now proves (FFS13). This uses the actual compact form estimate rather than an isolated zero eigenvalue of $H$.

Let $\mu_1\le\cdots\le\mu_d$ be the eigenvalues of $A_0$, with multiplicity, and let $e_j(\lambda)$ be the ordered eigenvalues of $K_\lambda$. Then
$$
\boxed{
\frac{e_j(\lambda)}{\lambda}\longrightarrow\mu_j
\quad(1\le j\le d),\qquad
\frac{e_{d+1}(\lambda)}{\lambda}\longrightarrow+\infty.
}
\tag{FFS14}
$$
If $d=0$, only the second assertion, with $d+1=1$, is intended.

One can also verify (FFS14) directly by min--max. Trial subspaces in $G$ give the upper bounds for the first $d$ scaled eigenvalues. Any bounded family of scaled eigenvectors is bounded in the compact $B_1$ form ball and has $q_H\to0$. Its orthonormal limits lie in $G$; lower semicontinuity of the $N$ form gives the reverse finite-dimensional min--max bound. A bounded $(d+1)$-st scaled level would produce $d+1$ orthonormal ground vectors, a contradiction.

For any fixed $b>\|A_0\|$, the spectral projection of $K_\lambda$ below $b\lambda$ consequently has rank $d$ for small $\lambda$ and converges to $G$ in operator norm. The same compactness argument makes its unit sphere approach $G$; equality of the finite ranks supplies the two-sided projection convergence.

The established $A_0\ge\delta_0G$, $\delta_0=659/8-19\sqrt{13}>0$, implies
$$
\boxed{
\inf\sigma(K_\lambda)\ge\tfrac12\delta_0\lambda>0
\quad\text{for all sufficiently small }\lambda>0
\quad(d>0).
}
\tag{FFS15}
$$
If $G=0$, the bottom divided by $\lambda$ tends to infinity instead. The smallness threshold in (FFS15) is not quantified here. This conclusion concerns the frozen form family only.

## Uniform frozen localization

There is a useful dynamical consequence of the same compact form bound. For a normalized ground input let $\psi_\lambda(t)=e^{-itK_\lambda}g_0$, $0<\lambda\le1$. Since the scaled form energy is conserved and $B_\lambda\ge B_1$,
$$
q_{B_1}[\psi_\lambda(t)]
\le q_{B_\lambda}[\psi_\lambda(t)]
=\langle g_0,(A_0+c)g_0\rangle.
\tag{FFS15a}
$$
Equation (FFS10) at $\lambda=1$ therefore gives
$$
\boxed{
\sup_{0<\lambda\le1,\ t\in\mathbb R}
\left(\|r_0\psi_\lambda(t)\|+\|F\psi_\lambda(t)\|
+\|\nabla\psi_\lambda(t)\|+\|\sqrt U\,\psi_\lambda(t)\|\right)<\infty.
}
\tag{FFS15b}
$$
The force bound follows from $N\ge I+|F|^2/8$. To obtain the ordinary derivative and potential norms, localize first and use $T+U=H-V_F$, $q_H[\psi_\lambda]\le C\lambda$, and the linear bound on $V_F$ together with the already controlled first spatial moment. Removing the scalar cutoff then proves the asserted global ordinary form bounds. Constants are uniform over the finite ground unit sphere.

This first spatial moment holds for all times of the frozen model. In particular its norm outside child radius $K$ is at most $C/K$, uniformly in those times. It does not say that the exact physical binary dynamics have this property.

It also strengthens the small-complement statement in the separate [exact frozen evolution theorem](binary-frozen-ground-evolution.md). Put $p_\lambda=(1-G)\psi_\lambda$, $\tau=\lambda|t|$, and $D(\tau)=\tau+a\tau^2/2$, with the fixed ground constants from that theorem. Its estimates and (FFS15b) give
$$
\begin{aligned}
\|\rho^s p_\lambda(t)\|
&\le C_s[\lambda D(\tau)]^{(1-s)/2},
&&0\le s<1,\\
\|\nabla p_\lambda(t)\|+\|\sqrt U\,p_\lambda(t)\|
&\le C\left[\lambda(1+\tau)+\lambda^{1/4}D(\tau)^{1/4}\right].
\end{aligned}
\tag{FFS15c}
$$
Here $\rho=\langle B\rangle$. For the first line use interpolation between the uniformly bounded $\|\rho p_\lambda\|$ and the proved $\|p_\lambda\|\le C\sqrt{\lambda D(\tau)}$. For the second, the full charge estimate gives $\|H^{1/2}p_\lambda\|\le C\lambda(1+\tau)$, while
$$
\tfrac12\|\nabla p_\lambda\|^2+\|\sqrt U\,p_\lambda\|^2
\le q_H[p_\lambda]+\kappa\|\rho p_\lambda\|\,\|p_\lambda\|.
$$
Thus the exact complement tends to zero in these strict spatial and ordinary first-graph norms throughout the same sufficient time range $t=o(\lambda^{-3/2})$. The higher weighted derivatives required by the physical fast reconstruction are still not supplied. No separate unweighted action of $\mathcal M$ on the evolved complement is asserted.

There is also a qualitative all-time consequence. Let $\Pi_\lambda$ be the low projection below $b\lambda$ from (FFS14). It commutes with $K_\lambda$ and converges in norm to $G$, so
$$
\boxed{
\sup_{t\in\mathbb R}
\|(1-G)e^{-itK_\lambda}G\|
\le 2\|\Pi_\lambda-G\|\longrightarrow0.
}
\tag{FFS15d}
$$
Split the initial $G$ input into its $\Pi_\lambda$ and $1-\Pi_\lambda$ components. The first evolved component has distance at most $\|(1-G)\Pi_\lambda\|$ from $G$, and the second has norm at most $\|(1-\Pi_\lambda)G\|$. This proves the bound. Interpolation with (FFS15b) gives all-time convergence of the complement in every spatial weight $s<1$. Moreover $q_H[p_\lambda]=q_H[\psi_\lambda]\le C\lambda$ at all times, so the preceding ordinary form inequality gives all-time convergence also in the unweighted kinetic/potential graph. These qualitative conclusions have no stated rate. They concern leakage; convergence to the specific phase $e^{-i\lambda A_0t}G$ is still governed by the time-dependent estimate above. An $o(\lambda)$ frozen eigenvalue error cannot be discarded for arbitrarily large times.

## A higher-level scale

Let $J$ be the actual compactly cut scalar fast embedding for the SU(2) $1+1$ end, with its true density and Weyl equivariance. Choose a normalized fixed smooth allowed slow profile and dilate it to radius $L$, denoting it by $f_L$. Its support lies in $L<r<2L$ and $\|\nabla f_L\|\le C/L$.

The accepted full charge-column bounds give
$$
q_H[Jf_L]\le C L^{-2}.
\tag{FFS16}
$$
Indeed the retained charge differs from the free charge by $O(L^{-3}\nabla+L^{-5/2})$, and its complete complementary charge has norm at most $C(L^{-3/2}\|\nabla f_L\|+L^{-1}\|f_L\|)$. Both pieces are included in (FFS16).

The actual scalar compression of $\mathcal M$ is
$$
J^*\mathcal MJ
=\bigl(4\sqrt2\,r^3+32+35\sqrt2\,r^{-3}\bigr)I
+O(r^{-\infty})
\tag{FFS17}
$$
in the specified physical section; its derivation and cutoff scope are in [ground force valley response](su2-ground-force-valley-response.md). In particular,
$$
q_{K_\lambda}[Jf_L]\le C(L^{-2}+\lambda L^3+\lambda).
\tag{FFS18}
$$

The ground overlap $\|GJf_L\|$ tends to zero, since this physical section has total child radius at least $L$ and the full ground space is finite with spatial tails. Subtract that overlap and normalize to get $v_L\perp G$. Its $H$ form is unchanged. The change in its $\mathcal M$ expectation is bounded using $\mathcal MG\in L^2$, so (FFS18) remains valid up to a harmless $O(\lambda)$ term. On the space $G\oplus\mathbb Cv_L$, every off-diagonal entry is $\lambda\langle\mathcal Mg,v_L\rangle$ and is bounded by $C\lambda$.

Set $L=\lambda^{-1/5}$. Min--max on this $(d+1)$-dimensional actual physical trial space proves
$$
\boxed{
e_{d+1}(\lambda)\le C\lambda^{2/5}.
}
\tag{FFS19}
$$
The same construction with any fixed finite number of disjoint slow profiles gives analogous upper bounds for the next finitely many levels, with constants depending on that number. No matching lower power or level-spacing asymptotic is asserted.

## Binary interpretation and limit

Substituting $\lambda=m^{-5}$ in the proved scales gives
$$
e_j(m^{-5})=\mu_jm^{-5}+o(m^{-5})\quad(j\le d),
\qquad e_{d+1}(m^{-5})\le Cm^{-2},
\qquad L=\lambda^{-1/5}=m.
\tag{FFS20}
$$
The existence of these frozen discrete eigenvalues does not supply higher-rank eigenvectors. Their model has a globally applied force multiplier, whereas the completed binary coefficient is justified by a local physical reconstruction with a sublinear child cutoff. Its ground preparation uses $K=m^{7/8}$ up to annular constants. The trial radius in (FFS20) leaves that scale.

Moreover a width-$m$ outer packet has kinetic scale $m^{-2}$. The upper bound for the first additional frozen level is therefore not a gap parametrically larger than the outer kinetic scale. It cannot justify an adiabatic ground projection with that unproved gap. The qualitative separation $e_{d+1}(\lambda)/\lambda\to\infty$ is a different assertion.

The frozen spectral theorem is useful for interpreting the singular perturbation and the exact frozen evolution, while also exposing the limit of a polynomial truncation used globally. Actual parent propagation must keep the complete residual output and control the physical cone, reconstruction and moving outer coordinate. Neither compactness of $K_\lambda$ nor its positive ground-derived cluster decides the original positive-point-spectrum question. These new deductions await independent review.
