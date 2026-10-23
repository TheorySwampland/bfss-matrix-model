# Simultaneous balance saturation and actual energy concentration

## Result

Approaching the necessary balance-image coefficient $192$ forces simultaneous saturation of the actual normal-spin, radial uncertainty and sixteen-charge graph inequalities. It also forces the position, potential and balance images to concentrate at one positive energy of the same physical Hamiltonian:

$$
\boxed{\qquad \lambda_*=4\sqrt6\quad\text{for }\mathsf A=L/h.\qquad}
\tag{1}
$$

The three image equations are mutually consistent. They do not give a contradiction or a strict improvement above $192$. In particular, the free kinetic consequence of saturation is a sixteen-charge Dirac-oscillator equation, whose full angular term survives physical Gauss invariance. An explicit accepted physical monogenic family realizes the required radius for that free equation. This family is not an actual interacting low-energy well state.

These are batch-86 conditional rigidity results, pending independent review. They retain the actual physical operator, its native form and all charge outputs. No weak-current Gaussian calibration is repeated here, and no conclusion about the conditional connected fermion defect is drawn.

## Actual saturation premise

Use a normalized physical source $\Psi_N$ on the original compact capped annulus, with an unchanged environment allowed when the factorwise physical identities hold. Let

$$
\begin{gathered}
h=(N^2-1)^{-1},\qquad
L=-h^2\Delta+2\Phi+2U,\qquad B=\Phi+2U,\\
\mathsf A=L/h,\qquad S_\alpha=Q_\alpha/\sqrt h,
\qquad Y=B/\sqrt h,\qquad
\|f\|_{\mathcal H}^2=\|f\|^2+q_L[f]/h,\\
R_\alpha=c(E(y)e_\alpha),\qquad
P_\alpha=c(sb(y)e_\alpha),\qquad
C_\alpha=iR_\alpha P_\alpha,
\qquad \overline C=\frac1{16}\sum_\alpha C_\alpha,\\
J=-i\sqrt h\,(y\cdot\nabla+9d/2).
\end{gathered}
\tag{2}
$$

Assume the actual support lies in shrinking cells $r^2\to3$, $U\to4$, with all localization costs already included, and

$$
e_N=q_L[\Psi_N]=o(h),\qquad
\|B\Psi_N\|^2=O(h),\qquad
\frac{q_L[B\Psi_N]}{h^2}\le192+o(1).
\tag{3}
$$

The last condition is an additional numerical saturation premise. The existing original-source estimate with an unspecified graph constant does not prove it. Only the corresponding actual multiplication-image form energy is used; it is not inferred from the balance norm.

Write $u_N=\langle U\rangle$, $m_{2,N}=\|Y\Psi_N\|^2$, $c_N=\langle\overline C\rangle$ and $j_N^2=\|J\Psi_N\|^2$. The [balance uncertainty](core-balance-graph-uncertainty.md#finite-uncertainty) and the [actual graph inequality](core-balance-current-transport.md#exact-balance-image-inequality) imply

$$
\boxed{
\begin{gathered}
m_{2,N}\longrightarrow8\sqrt6,\qquad
c_N\longrightarrow2\sqrt6,\qquad
j_N^2\longrightarrow3\sqrt6,\\
\frac{q_L[B\Psi_N]}{h^2}\longrightarrow192.
\end{gathered}
}
\tag{4}
$$

For clarity, the graph upper premise and its finite inequality give $\limsup m_{2,N}\le8\sqrt6$, while the balance uncertainty gives the reverse lower bound. The exact signed uncertainty then gives $\liminf c_N\ge2\sqrt6$. Its pointwise upper bound is $c_N\le\langle r\sqrt{2U}\rangle\to2\sqrt6$. Finally the exact position-charge row gives $j_N^2=3c_N/2+o(1)$. These implications use the actual signed quantities rather than separate scalar kinetic estimates.

## Simultaneous normal relation

Define the constants

$$
\kappa_*:=\sqrt{8/3},\qquad
a_*:=\sqrt6/4,\qquad
c_*:=2\sqrt6,
\qquad
\kappa_*a_*=1,
\qquad 6\kappa_*=2c_*=\lambda_*.
\tag{5}
$$

Then every charge label satisfies the actual vector limits

$$
\boxed{
\begin{aligned}
\|P_\alpha\Psi_N+i\kappa_*R_\alpha\Psi_N\|&\longrightarrow0,\\
\|J\Psi_N-ia_*Y\Psi_N\|&\longrightarrow0,\\
\|S_\alpha Y\Psi_N-c_*P_\alpha\Psi_N\|&\longrightarrow0,\\
\|S_\alpha P_\alpha\Psi_N-2Y\Psi_N\|&\longrightarrow0.
\end{aligned}
}
\tag{6}
$$

The first statement follows from the exact positive row identity

$$
\frac1{16}\sum_\alpha
\|P_\alpha\Psi+i\kappa R_\alpha\Psi\|^2
=2\langle U\rangle+\kappa^2\langle r^2\rangle
-2\kappa\langle\overline C\rangle.
\tag{7}
$$

Its right side tends to zero at $\kappa=\kappa_*$ by (4). Since the number of labels is fixed, the averaged limit gives each individual limit. It also shows saturation of each normal-spin endpoint in expectation; no differentiated endpoint projector is introduced.

For the radial relation use $[J,Y]=-i(B+6U)$. With the same inner-product convention as the charge form, the exact norm expansion is

$$
\|(J-iaY)\Psi\|^2
=\|J\Psi\|^2+a^2\|Y\Psi\|^2
-a\langle B+6U\rangle.
\tag{8}
$$

The global mean $\langle B\rangle$ tends to zero by $\|B\Psi_N\|=O(\sqrt h)$, and (4) makes the right side vanish at $a=a_*$. This is a controlled radial first-order relation. It is not a pointwise radial wavefunction formula or a claim about conditional fermion Gaussianity.

The third line of (6) is the equality condition in the exact positive-square graph decomposition. Its residual norm tends to zero because both the total graph energy and its projected potential-row energy tend to $192$. The real projection coefficient divided by $h$ tends to $c_*$. The final line is the exact source equation $S_\alpha P_\alpha\Psi=2Y\Psi-P_\alpha S_\alpha\Psi$, since $\|S_\alpha\Psi_N\|\to0$ and $P_\alpha$ is bounded on the cap.

## Same-operator positive band

Put $z_N=Y\Psi_N$, $p_{\alpha,N}=P_\alpha\Psi_N$ and $r_{\alpha,N}=R_\alpha\Psi_N$. These are actual physical form vectors with uniformly bounded $\mathcal H$ norm. Equations (6) give, in the dual of that actual form space,

$$
\boxed{
\| (\mathsf A-\lambda_*)p_{\alpha,N}\|_{\mathcal H'}\to0,
\qquad
\| (\mathsf A-\lambda_*)z_N\|_{\mathcal H'}\to0.
}
\tag{9}
$$

Indeed write $S_\alpha p_{\alpha,N}=2z_N+d_{\alpha,N}$ and $S_\alpha z_N=c_*p_{\alpha,N}+t_{\alpha,N}$, where both remainders tend to zero in $L^2$. Applying the same charge to an $L^2$ remainder is interpreted only in $\mathcal H'$, with norm at most that remainder's norm. Thus $\mathsf A p_{\alpha,N}=2c_*p_{\alpha,N}+2t_{\alpha,N}+S_\alpha d_{\alpha,N}$ and $\mathsf A z_N=2c_*z_N+c_*d_{\alpha,N}+S_\alpha t_{\alpha,N}$. This proves (9) without a raw-charge graph estimate or charge invariance of a Dirichlet domain.

The position image has the compatible equation

$$
\boxed{\qquad
\| (\mathsf A-\lambda_*)r_{\alpha,N}\|_{\mathcal H'}\to0.
\qquad}
\tag{10}
$$

One way to prove it is to retain the accepted position commutator $[\mathsf A,R_\alpha]=-2i\sqrt h\,S_\alpha+6iP_\alpha$. The scalar-position multiplier is uniformly bounded on $\mathcal H$ by the exact position-form identity. Since $\|\mathsf A\Psi_N\|_{\mathcal H'}\le\sqrt{q_L[\Psi_N]/h}\to0$, this commutator gives $\mathsf A r_{\alpha,N}-6ip_{\alpha,N}\to0$ in $\mathcal H'$. The first line of (6) then gives $6ip_{\alpha,N}-6\kappa_*r_{\alpha,N}\to0$ in $L^2$, proving (10).

These dual statements give actual spectral concentration. For each fixed $\delta>0$ and each image $f_N=z_N,p_{\alpha,N},r_{\alpha,N}$,

$$
\boxed{\qquad
\|\mathbf1_{\{|\mathsf A-\lambda_*|\ge\delta\}}f_N\|_{\mathcal H}
\longrightarrow0.
\qquad}
\tag{11}
$$

To see this, the spectral expression for the squared dual norm is $\int (t-\lambda_*)^2/(1+t)\,d\mu_{f_N}(t)$. Away from the fixed $\delta$-interval, $(1+t)^2/(t-\lambda_*)^2$ is bounded on $t\ge0$. Multiplication gives the vanishing form-norm tail (11). This uses the genuine spectral resolution of $L$, including its continuous part if present; it does not create a spectral atom.

The limiting norms and energies are consistent:

$$
\begin{array}{c|ccc}
f_N&r_{\alpha,N}&p_{\alpha,N}&z_N\\ \hline
\|f_N\|^2&3&8&8\sqrt6\\
q_{\mathsf A}[f_N]&12\sqrt6&32\sqrt6&192
\end{array}
\tag{12}
$$

Every entry in the second row is $\lambda_*$ times the entry above it. The images are related outputs of the same original source; they are not independent state copies for counting purposes.

## Full kinetic oscillator identity

Write the free kinetic charge as $K_\alpha=-ih\sum_{j=1}^{9d}\Gamma_{\alpha j}\partial_j$, with $\Gamma_{\alpha j}=c(E_je_\alpha)$. For each fixed label these constant Clifford matrices satisfy $\{\Gamma_{\alpha j},\Gamma_{\alpha l}\}=2\delta_{jl}$. Define the full angular Clifford operator

$$
\mathscr L_\alpha
=-\sum_{j<l}\Gamma_{\alpha j}\Gamma_{\alpha l}
(y_j\partial_l-y_l\partial_j),
\qquad
\overline{\mathscr L}=\frac1{16}\sum_\alpha\mathscr L_\alpha.
\tag{13}
$$

The sign is chosen so that a homogeneous common monogenic polynomial of degree $\ell$ has $\mathscr L_\alpha=\ell$. Direct expansion, including the angular commutator, gives

$$
\boxed{
\frac1{16}\sum_\alpha\|(K_\alpha-i\kappa R_\alpha)\Psi\|^2
=\|h\nabla\Psi\|^2+\kappa^2\langle r^2\rangle
-9\kappa-2\kappa h\langle\overline{\mathscr L}\rangle.
}
\tag{14}
$$

The underlying commutator is $[K_\alpha,R_\alpha]=-ih(9d)-2ih\mathscr L_\alpha$. Neither all-sixteen averaging nor physical Gauss invariance sets the final term of (14) to zero.

For the actual saturated source, $K_\alpha\Psi_N-i\kappa_*R_\alpha\Psi_N=Q_\alpha\Psi_N-(P_\alpha+i\kappa_*R_\alpha)\Psi_N\to0$. Also $\|h\nabla\Psi_N\|^2=e_N-2\langle B\rangle+2u_N\to8$. Thus (14) imposes the actual angular expectation

$$
\boxed{\qquad
h\langle\overline{\mathscr L}\rangle
\longrightarrow2\sqrt6-\frac92>0.
\qquad}
\tag{15}
$$

This is the angular contribution missing from a scalar-oscillator argument. The vector limits above have no rate relative to the free oscillator's order-$h$ spacing; they do not themselves justify projection onto its exact annihilation kernel.

## Free physical consistency example

The accepted [common physical vacuum construction](core-joint-highest-weight.md#common-physical-vacuum) provides a gauge-singlet even vacuum $\Omega$ and homogeneous gauge-invariant polynomials

$$
p_\ell(y)=\left[\operatorname{Tr}(y_1+iy_2)^2\right]^{\ell/2},
\qquad \ell\in2\mathbb N_0,
\qquad
\sum_j\Gamma_{\alpha j}\partial_j(p_\ell\Omega)=0
\quad\text{for every }\alpha.
\tag{16}
$$

For any fixed $\kappa>0$, normalize the free physical vectors

$$
\Psi^{\rm free}_{N,\ell}(y)
=c_{N,\ell}\,e^{-\kappa r^2/(2h)}p_\ell(y)\Omega.
\tag{17}
$$

They obey the physical Gauss condition and all sixteen equations $(K_\alpha-i\kappa R_\alpha)\Psi^{\rm free}_{N,\ell}=0$ exactly. Their radial density is proportional to $r^{9d+2\ell-1}e^{-\kappa r^2/h}$, so

$$
\boxed{
\langle r^2\rangle_{\rm free}
=\frac{h(9d+2\ell)}{2\kappa},\qquad
\operatorname{Var}_{\rm free}(r^2)
=\frac h\kappa\langle r^2\rangle_{\rm free},\qquad
\mathscr L_\alpha\Psi^{\rm free}_{N,\ell}
=\ell\Psi^{\rm free}_{N,\ell}.
}
\tag{18}
$$

Choose even degrees with $\ell/d\to2\sqrt6-9/2$ and take $\kappa=\kappa_*$. Then $\langle r^2\rangle_{\rm free}\to3$ and its variance tends to zero, while the angular term realizes precisely (15). Thus the scalar prediction $r^2=9/(2\kappa_*)$ is not forced by the sixteen free equations plus Gauss invariance.

This example verifies only that particular proposed radius contradiction fails. It does not impose the interacting endpoint $P_\alpha+i\kappa_*R_\alpha\to0$, the negative Yukawa offset, the quartic value $U\to4$, a color cap or the complete low-energy equation. The accepted common-family calculation in fact retains a substantial interacting potential variance. No free vector is promoted to an actual well source here.

## Native-form endpoint and balance image

The first line of (6) strengthens to convergence in the actual form norm. Put $A_\alpha=P_\alpha+i\kappa_*R_\alpha$. The exact anticommutators give

$$
\begin{gathered}
S_\alpha A_\alpha\Psi_N
=2Y\Psi_N+2i\kappa_*J\Psi_N-A_\alpha S_\alpha\Psi_N,\\
\boxed{\qquad
\|A_\alpha\Psi_N\|_{\mathcal H}\longrightarrow0.
\qquad}
\end{gathered}
\tag{19}
$$

Indeed the first two terms cancel in norm by the radial relation in (6) and $\kappa_*a_*=1$; the last tends to zero since $A_\alpha$ is bounded on the cap. Together with its already proved norm convergence, the physical same-charge form identity proves (19). No derivative of a norm-small remainder is assumed small.

There is a further norm consequence at the original accepted fourth-moment scope $\|Y^2\Psi_N\|\le C$. The actual mixed commutators imply $[Y,A_\alpha]=-i\sqrt h\,G_\alpha-2\kappa_*\sqrt h\,P_\alpha=O(\sqrt h)$ on the cap. Thus

$$
\begin{aligned}
\|A_\alpha Y\Psi_N\|^2
&=\operatorname{Re}\langle A_\alpha\Psi_N,A_\alpha Y^2\Psi_N\rangle
+\operatorname{Re}\langle\Psi_N,[Y,A_\alpha^*A_\alpha]Y\Psi_N\rangle\\
&\le C\|A_\alpha\Psi_N\|\,\|Y^2\Psi_N\|
+C\sqrt h\,\|Y\Psi_N\|\longrightarrow0.
\end{aligned}
\tag{20}
$$

This propagates the endpoint relation to the actual balance image in norm. It uses the original fourth moment explicitly, rather than extending a local form-multiplier Ward estimate from a region with an additional gap. No form convergence of $A_\alpha Y\Psi_N$ is asserted.

## Remaining rigidity

The actual near-minimal graph premise forces normal-spin polarization, a radial first-order equality, an interacting positive output band and an order-$d$ angular Clifford expectation. All those constraints are compatible at the level proved here. Establishing a strict graph gap above $192$ would require an additional incompatibility between the interacting endpoint and the surviving angular physical sector; neither the scalar oscillator nor the free Gauss constraint supplies it.

All actual identities begin on the compact physical core and extend by form closure. Norm-small outgoing remainders are differentiated only in the actual form dual. The free family is used solely for the explicitly separate free consistency claim. The research-unit entry was reread in full; no other unit, forum, `AGENTS2.md`, old-note edit, shared metadata or commit was used.
