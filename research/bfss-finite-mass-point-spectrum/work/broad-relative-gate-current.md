# Broad relative gate in the physical squeeze current

## Result and scope

The broad binary operator-norm gate can be inserted into the bounded physical squeeze observable, with the original slow scalar factors and band transition retained. Its charge-current contribution is an exponentially small bounded operator on arbitrary physical input. This improves a vacuum-column estimate to an actual physical-current estimate: only the two Gaussian kernel legs of the observable are subjected to a Gaussian tail bound. No Gaussian tail assumption is made about the input vector.

Write $N=n+m$, $M=nm$, $d=\sqrt{N/M}\,c_e$, and let $a>0$ be a fixed small gate width. On the absolute internal operator tube specified below, the new contribution satisfies

$$
\boxed{
\|\mathcal M_{\gamma,v}(b)\|
\le C\sqrt M\left((ad)^{-1}+c_e^{-1}\right)\tau_a(b),
\qquad
\tau_a=\min\{1,C\exp(CN-ca^2d^3)\}^{1/4}.
}
\tag{1}
$$

The constants are independent of both block ranks. The physical radius is comparable to the slow radius at both kernel endpoints, with a rank-independent constant, even for an unbalanced split. The complete cutoff current, including derivatives of the original slow band factor, has zero compression to the actual broadly gated retained operator. It therefore factors exactly through that operator's actual discard.

The full one-chart source and current are displayed below. The nonlinear normal source, the slow band transition, and the scalar patch are retained. Equation (1) does not estimate those other terms. In particular, it does not lower the $N^{3/2}$ balanced radius needed for a perturbatively small complete Gaussian normal correction. It does remove the fixed-fast-radius restriction from this physical cutoff-current calculation at the $N^{5/6}$ Gaussian capture scale.

This is an eighty-second-batch derivation, pending independent review. The starting points are the exact slice and broad gate in [Relative binary gate](binary-relative-gate.md), the open quadratic reference band in [Binary background band](binary-background-band.md#absolute-operator-tube), and the bounded observable in [Physical completion of the squeeze current](physical-squeeze-current.md#actual-gated-physical-squeeze-observable). The fixed-gate calculation in [Cutoff error of the physical squeeze observable](gated-squeeze-error.md) does not include the slow derivative of the present gate; that derivative is included here.

## Open chart and band

Use the exact ordered binary slice

$$
X_r=b_r+z_r,\quad b_r=c_rT_{n,m}+u_r,\quad
z_r=\begin{pmatrix}0&Z_r\\ Z_r^\dagger&0\end{pmatrix},\quad z_e=0,
\qquad D_f=16M.
\tag{2}
$$

The trace metric is used throughout. Fix a sufficiently small absolute $a_0>0$ and work on the open tube

$$
d=\sqrt{N/M}\,c_e>0,\qquad
|c_\perp|<a_0c_e,\qquad
\left(\sum_r\|u_r\|_{\rm op}^2\right)^{1/2}<a_0d.
\tag{3}
$$

The cross gap is comparable to $d$. The exact slice exists for every $z$; its gauge inverse and density depend only on $b_e$. With $K_r=\operatorname{ad}(b_r)|_{\mathfrak n}$, the reconstructed momentum coefficients obey

$$
\mathcal L_b p_z=-K_e^{-1}\sum_{r\ne e}K_rp_{z_r},\qquad
\mathcal L_z p_{b_\perp}=K_e^{-1}\sum_{r\ne e}[z_r,p_{b_r}],
\qquad
\|\mathcal L_b\|\le C,\quad
\|\mathcal L_z\|\le C\zeta/d,
\tag{4}
$$

where $\zeta^2=\sum_{r\ne e}\|Z_r\|_{\rm op}^2$. Thus the slow–fast reconstructed derivative is part of the actual charge, including in the formula for a slow cutoff derivative.

The calculation uses a smooth residual-gauge-equivariant line of the form

$$
\chi_b(z)=\psi_{R_b}(z)f_b,\qquad
\psi_R=(\det R/\pi^{D_f})^{1/4}e^{-z^{\mathsf T}Rz/2},
\qquad
cdI\le R_b\le CdI,
\tag{5}
$$

where $f_b$ is a normalized even fast fermion vector, independent of $z$. A local phase can be chosen, but the operators below are phase independent.

There are two distinct applications of (5). For the original common fast line, the calculation applies wherever its precision satisfies (5), and the original band factor $\sigma$ remains in every formula. No claim that $\sigma=1$ is needed. Alternatively, the physical principal quadratic band $P_b^{\rm pr}$ from [the exact annihilation factorization](binary-background-band.md#exact-annihilation-factorization) supplies (5) throughout (3): its real precision is

$$
R=G^{-1/2}(G^{1/2}OG^{1/2})^{1/2}G^{-1/2},\qquad
G\asymp I,\quad O\asymp d^2I.
\tag{6}
$$

This is a smooth even neutral reference band on an actual open set of noncommuting child matrices. It is not asserted to be a common zero line of the physical fast charges, or the ground line of the full interacting Hamiltonian. Choosing it instead of the common line changes the reference extraction; it does not silently replace the original extraction.

## Physical observable and full current

Let $q(b)$ be the actual real slow gate, with $0\le q\le1$. It may include the original auxiliary collar, original common-band factor, and spectator dependence. In the original construction $q=\vartheta\sigma$. Define

$$
A_z=-i(z\cdot\partial_z+D_f/2),\qquad
s=A_z\chi=i\left(z^{\mathsf T}Rz-D_f/2\right)\chi,
\qquad P=|\chi\rangle\langle\chi|,
\tag{7}
$$

$$
B_0=-\frac32\left(|\chi\rangle\langle s|+|s\rangle\langle\chi|\right),
\qquad \phi=q\gamma_a,\qquad
A_\phi=A_0+\phi B_0\phi.
\tag{8}
$$

Here $A_0$ is ordinary physical dilation in the exact slice. The correction is bounded and symmetric, with norm at most $C\sqrt M$, so (8) defines a self-adjoint observable on its dilation domain. A charge-current identity still starts on a common compact slice core.

For a fixed real physical charge $Q_v$, its full product rule is

$$
\boxed{
i[Q_v,A_\phi]-Q_v
=r_{0,v}+\phi\,i[Q_v,B_0]\,\phi
+\mathcal M_{q,v}+\mathcal M_{\gamma,v},
\qquad r_{0,v}=i[Q_v,A_0]-Q_v=-3B_{{\rm quad},v}.
}
\tag{9}
$$

The two cutoff terms are exactly

$$
\begin{aligned}
\mathcal M_{q,v}
&=i\left(\gamma_a[Q_v,q]B_0q\gamma_a
+q\gamma_aB_0\gamma_a[Q_v,q]\right),\\
\mathcal M_{\gamma,v}
&=iq^2\left([Q_v,\gamma_a]B_0\gamma_a
+\gamma_aB_0[Q_v,\gamma_a]\right).
\end{aligned}
\tag{10}
$$

All slow derivatives of $B_0$ belong to the second term of (9). In the exact decomposition

$$
Q_v=E_v+D_v^s+\mathcal B_{2,v}+R_{{\rm der},v}+\mathcal C_{3,v},
\tag{11}
$$

that term contains the commutators of $B_0$ with every summand. In particular $i[R_{{\rm der},v},B_0]$ contains both the derivative of the moving line and the first-order coefficient commutator multiplying $p_{b_\perp}$. No frozen replacement of this term is made. Equation (9) is consequently a complete one-chart current decomposition, even though only its cutoff terms are bounded here.

If the original real physical scalar factors $a_j$ form $\sum_j a_j^2=1$, the patched observable is $A_{\rm K}=A_0+\sum_j a_j\phi_jB_{0,j}\phi_ja_j$. Its full current is

$$
\begin{aligned}
i[Q_v,A_{\rm K}]-Q_v
={}&\sum_j a_j\left(r_{0,v}+\phi_j i[Q_v,B_{0,j}]\phi_j
+\mathcal M_{q,v,j}+\mathcal M_{\gamma,v,j}\right)a_j
+\mathcal R_{{\rm patch},v},\\
\mathcal R_{{\rm patch},v}
={}&i\sum_j\left([Q_v,a_j]\phi_jB_{0,j}\phi_ja_j
+a_j\phi_jB_{0,j}\phi_j[Q_v,a_j]\right).
\end{aligned}
\tag{12}
$$

Exact slice unitaries are understood in each summand. The ordinary-dilation scalar patch cancels by the partition identity, as in the existing physical construction. Neither the original scalar connection nor its source has been omitted in (12). Previous scalar-jet estimates on a fixed-fast-radius support do not automatically apply to the broadened support; (12) retains their actual replacement problem.

## Broad gate and exact symbol

For an integer $p\ge\max\{1,\log(8\min(n,m))\}$, set

$$
F_p(z)=\left(\sum_{r\ne e}\operatorname{tr}(Z_r^\dagger Z_r)^p\right)^{1/(2p)},
\qquad
x=\frac{\sqrt8F_p(z)}{ad},\qquad
\gamma_a=\theta(x),
\tag{13}
$$

where $\theta=1$ on $[0,1]$, $\theta=0$ on $[2,\infty)$, and $0\le\theta\le1$. The function $\theta(F_p)$ is smooth at zero because it is constant there. The Schatten comparison gives

$$
\max_r\|Z_r\|_{\rm op}\le F_p\le e^{1/2}\max_r\|Z_r\|_{\rm op},\qquad
\zeta\le\sqrt8F_p,\qquad |\nabla_zF_p|\le C.
\tag{14}
$$

The gate is invariant under the residual block gauge group. On its transition set $\mathcal T_a=\operatorname{supp}\theta'(x)$,

$$
\nabla_{b_e}\gamma_a=-\frac{x\theta'(x)}{c_e}T_{n,m},\qquad
\nabla_{b_\perp}\gamma_a=0,\qquad
|\nabla_z\gamma_a|\le C(ad)^{-1}\mathbf1_{\mathcal T_a}.
\tag{15}
$$

Thus the exact physical symbol, with the fixed gauge-reconstruction convention of (4), is

$$
\begin{aligned}
[Q_v,\gamma_a]=-i\Bigl(&\theta_s(\gamma^ev)\cdot\nabla_{b_e}\gamma_a
+\sum_{r\ne e}\theta_f(\gamma^rv)\cdot\nabla_{z_r}\gamma_a\\
&+\theta_f(\gamma^ev)\cdot\mathcal L_b\nabla_z\gamma_a\Bigr).
\end{aligned}
\tag{16}
$$

The term $\mathcal L_z\nabla_{b_\perp}\gamma_a$ is exactly zero. The density and orbit-spin multipliers commute with the gate. The Clifford symbol and (4) imply, for every fast vector,

$$
\|[Q_v,\gamma_a](b,z)\|
\le C\ell_a(b)\mathbf1_{\mathcal T_a},\qquad
\ell_a=(ad)^{-1}+c_e^{-1}.
\tag{17}
$$

The same exact symbol for $q$ includes the mixed term $\theta_f(\gamma^ev)\cdot\mathcal L_z\nabla_{b_\perp}q$. Since $\zeta\le2ad$ on the gate support,

$$
\|\gamma_a[Q_v,q](b,z)\|
\le C(1+a)|dq(b)|\mathbf1_{\operatorname{supp}\gamma_a}.
\tag{18}
$$

In particular (18) retains the original smooth band derivative $dq=\vartheta\,d\sigma+\sigma\,d\vartheta$. No plateau cancellation for the old collar is assumed on this enlarged support.

## Gaussian leg estimate

The covariance of the real Gaussian in (5) is $(2R)^{-1}\le C/d$. For unit complex vectors $u\in\mathbb C^n$, $w\in\mathbb C^m$, the real and imaginary parts of $u^\dagger Z_rw$ therefore have variance at most $C/d$. Nets of mesh $1/4$ on the two complex unit spheres have combined cardinality at most $9^{2N}$. Their usual matrix-norm comparison, a Gaussian scalar tail, and the eight spatial directions give

$$
\mathbb P_R(\mathcal T_a)
\le\min\{1,C\exp(CN-ca^2d^3)\}=\tau_a^4.
\tag{19}
$$

This argument does not require independence of the matrix entries or of the eight matrices. It thus applies to the noncommuting-background precision in (6), with the same rank dependence.

Put $k=D_f/2=8M$ and $Y=z^{\mathsf T}Rz$. Under the normalized Gaussian density, $Y$ has the gamma distribution of shape $k$ and scale one. Therefore

$$
\|s\|^2=k,\qquad
\mathbb E(Y-k)^4=3k^2+6k,\qquad
\|\mathbf1_{\mathcal T_a}\chi\|\le\tau_a^2,\qquad
\|\mathbf1_{\mathcal T_a}s\|\le C\sqrt M\,\tau_a.
\tag{20}
$$

Expanding the two rank-one summands of $B_0$, and using (17) at the differentiated endpoint, proves (1). The other cutoff term satisfies the separate bound

$$
\boxed{
\|\mathcal M_{q,v}(b)\|
\le C\sqrt M(1+a)|dq(b)|.
}
\tag{21}
$$

The estimates are uniform in $v$ of unit length, so an average over the sixteen original real charges introduces no rank factor. They are fiber operator estimates on arbitrary input; they do not replace an actual input vector by $\chi$.

## Actual retained compression

Set

$$
\mathsf B_a=\phi P\phi=q^2|h\rangle\langle h|,\qquad h=\gamma_a\chi,
\qquad \mathcal M_v=\mathcal M_{q,v}+\mathcal M_{\gamma,v}.
\tag{22}
$$

The operator $\mathsf B_a$ is a contraction but generally not a projection. The fast-odd terms of the symbols (16), (18) have zero compression between copies of $h$, because $\chi$ and $s$ have even fast parity. For the slow terms, the coefficient of each slow Clifford generator is a real function of $z$; the $b_e$ derivative in (15) is an example. For real multipliers $f,g$,

$$
\langle f\chi,B_0g\chi\rangle\in i\mathbb R.
\tag{23}
$$

Indeed $\psi_R$ is real and $s=i(Y-k)\chi$. The two kernel orientations in the compression of (10) are complex conjugates of (23), and their sum has zero real part. This argument does not commute the $z$-dependent slow coefficient through $B_0$. It proves

$$
\boxed{\mathsf B_a\mathcal M_v\mathsf B_a=0.}
\tag{24}
$$

For any bounded self-adjoint $B,M$ with $BMB=0$,

$$
M=\frac12\left((I+B)M(I-B)+(I-B)M(I+B)\right).
\tag{25}
$$

Let $V$ be the actual scalar analysis isometry, including the exact slice unitary, and use diagonal copies of (22). With

$$
\mathsf D_a=(I-\mathsf B_a)V,\qquad
\mathsf J_v=\tfrac12V^*(I+\mathsf B_a)\mathcal M_v,
\tag{26}
$$

equation (25) gives the physical identity

$$
\boxed{V^*\mathcal M_vV=\mathsf J_v\mathsf D_a+(\mathsf J_v\mathsf D_a)^*.}
\tag{27}
$$

This is the actual discard for the broadly gated extraction with the retained scalar and band factors. It is not the discard of the old fixed-fast-radius extraction. There is no derivative of the discard, inverse Gram factor, or division by $q$ in (27). Diagonal direct sums and the isometry $V$ incur no chart-label count.

## Physical weight and patch overlap

Put $B=|b|$. On the support of the broad gate,

$$
|z|^2=2\sum_{r\ne e}\|Z_r\|_{\rm HS}^2
\le2\min(n,m)\zeta^2
\le8\min(n,m)a^2d^2.
\tag{28}
$$

Since $B\ge c_e$ and $c_e^2=(M/N)d^2$,

$$
\frac{|z|^2}{B^2}\le8a^2\frac{N}{\max(n,m)}\le16a^2.
\tag{29}
$$

Let $\omega^2=1+|b|^2+|y|^2$ include any spectator coordinates and $\Omega^2=\omega^2+|z|^2$. Every endpoint of either kernel in (10) is in $\operatorname{supp}\gamma_a$, and hence

$$
\omega\le\Omega\le\sqrt{1+16a^2}\,\omega.
\tag{30}
$$

For fixed real $\alpha,\beta$, the fiber weighted bound is consequently

$$
\|\Omega^\alpha\mathcal M_{\gamma,v}\Omega^\beta\|
\le C_{\alpha,\beta,a}\omega^{\alpha+\beta}
\sqrt M\,\ell_a\tau_a,
\tag{31}
$$

and the same formula with $\ell_a\tau_a$ replaced by $(1+a)|dq|$ holds for $\mathcal M_{q,v}$. Inserting $I+\mathsf B_a$ in the row (26) preserves the endpoint comparison. A global weighted operator bound uses the supremum of the displayed slow coefficient on the chosen support; it does not replace that coefficient by a radius-independent number without a lower separation hypothesis.

There is also a useful overlap estimate for the scalar patch. With $H=\phi|\chi\rangle\langle s|\phi$,

$$
H\mathsf B_a=q^4|h\rangle\langle s,\gamma_a^2\chi\rangle\langle h|,
\qquad
\langle s,\gamma_a^2\chi\rangle
=-i\langle\chi,\gamma_a(z\cdot\partial_z\gamma_a)\chi\rangle.
\tag{32}
$$

Homogeneity of $F_p$ gives $z\cdot\partial_z\gamma_a=x\theta'(x)$, a uniformly bounded transition multiplier. Thus $\|H\mathsf B_a\|\le C\tau_a^4$, with the weight comparison (30). This controls the gate-overlap part of a scalar-patch factorization. It does not estimate the other scalar commutator jets in (12).

## Complete source and remaining normal term

For $J\eta=\chi_b\eta$, let $D_J=J^*Q_vJ$ be the actual compressed differential charge on a common slow core. The complete ungated normal source is

$$
\mathcal V=Q_vJ-JD_J=(I-P)Q_vJ.
\tag{33}
$$

The differential meaning of the right side includes all parameter derivatives of the line. In terms of (11), it contains $(I-P)E_vJ$, $(I-P)[D_v^s,J]$, $(I-P)\mathcal B_{2,v}J$, $(I-P)\mathcal C_{3,v}J$, and $(I-P)R_{{\rm der},v}J$. Here the slow commutator denotes the covariant difference between its actions on the full and coefficient fibers. The last term contains both $\mathcal L_z\partial_{b_\perp}\chi$ and $\mathcal L_z\chi p_{b_\perp}$; it is not an order-zero frozen error.

The exact source for the broadly gated embedding, with that same $D_J$, is

$$
\boxed{
Q_v\phi J-\phi JD_J
=q\gamma_a\mathcal V
+\gamma_a[Q_v,q]J
+q[Q_v,\gamma_a]J.
}
\tag{34}
$$

The last two columns have bounds

$$
\|\gamma_a[Q_v,q]J\|\le C(1+a)|dq|,
\qquad
\|q[Q_v,\gamma_a]J\|\le C\ell_a\tau_a^2.
\tag{35}
$$

Adjointness gives the same second estimate without $q$ for the projected gate source row $J^*[Q_v,\gamma_a]$ acting on arbitrary actual fast vectors. The complete first term in (34), rather than an omitted connection term, is the remaining normal source.

All formulas are invariant under changing the phase of the line or the residual block gauge frame. The scalar gate is invariant, $A_z$ commutes with the residual linear orthogonal action, and $B_0$ depends only on its two phase-covariant legs. Conjugating the exact sliced charge transports every term of (9), (12), and (34), including its connection. Likewise a change $D_J\mapsto D_J+K$ must change the source in (34) by $-\phi JK$. It cannot be credited as a physical-current improvement while its matching source is held fixed.

For fixed $a$ and $d^3\ge C_aN$, with a sufficiently large constant, (1) and (35) are exponentially small in $N$ up to the displayed polynomial prefactors. At a balanced split this is the center-radius scale $c_e\asymp N^{5/6}$; at a $1+(N-1)$ split it is $c_e\asymp N^{1/3}$. These are statements about the actual gate contribution to the physical observable and source on the open region (3).

The complete normal source is different. Already at the scalar axis, where the quadratic reference and original fast ground line agree, the exact full-column result in [Relative binary gate](binary-relative-gate.md#full-normal-column) gives

$$
\|\Pi_{\rm mix}\mathcal V_0\eta\|^2
=\frac{7NM}{d^2}\|\eta\|^2,\qquad
\|E_v^{-1}(1-P)\mathcal V_0\eta\|^2
\ge\frac{7NM}{2d^3}\|\eta\|^2.
\tag{36}
$$

That column includes the physical line derivative and gauge reconstruction. Its polynomial Gaussian legs are unaffected at leading order by a gate with exponentially small rejection. Thus a small first complete Gaussian correction still requires $d^3\gg NM$, or $c_e\gg N^{3/2}$ for balanced blocks. The broad physical-current estimate is compatible with this obstruction. Controlling the full current in (9), the scalar patch in (12), and the source in (34) at the smaller radius still requires a collective interacting band or another normal-current mechanism.

The full unit entry was reread for batch 82 and the Markdown style skill is applied. The exact binary slice, broad scalar gate and quadratic reference band are accepted own-unit inputs; the arbitrary-input cutoff-current estimate, actual retained-discard factorization and endpoint weight comparison are derived here. No external premise, numerical experiment, other research unit, forum, AGENTS2.md, shared metadata edit or historical proof edit was used.
