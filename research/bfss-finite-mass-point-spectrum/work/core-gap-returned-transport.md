# Core-gap returned transport

The actual canonical slow coefficient has the improved comparison

$$
\boxed{\qquad
q_{\rm slow}^{\rm phys}[\eta]
\le C\left(q[u]+\frac h{s^2}\|u\|^2\right),
\qquad \eta=J_R^*u.
\qquad}
\tag{1}
$$

Its additive energy scale is $h/s^2\asymp h^{3/2}$. This improves the accepted $h/s\asymp h^{5/4}$ floor but still exceeds the required $h^{5/3}$ mass scale. The proof treats the actual returned directional transport, the complete parity mixed square, and every old odd/mixed branch. The two centered $O(h)$ returns proved in the [preceding note](core-gap-covariant-response.md) are accepted inputs and are not rederived.

A second result makes the actual low-window Sylvester construction finite at mass-compatible accuracy. On a canonical window $|D_s|\le\delta\sqrt h$, its return equals two actual operator terms with squared tail $O(h\lambda)$. The corrected lift and its Schur target have the same positive metric $I+TT^*$, up to controlled interior boundary and window errors. These identities do not remove the remaining normal Hamiltonian return or transfer mass control automatically through a spectral cutoff.

These are fifty-third-batch results. The original positive point-spectrum problem and canonical mass-order comparison remain open.

## Setting

Retain

$$
h=(N^2-1)^{-1},\qquad s^2=(N^2-1)/N,
\qquad\lambda=hs,\qquad N=k+\ell,\quad k\le K,
\quad d_c=k\ell.
\tag{2}
$$

The component gap, slow radius and force-width constants are fixed. The full physical charge on the buffered tube is

$$
D=F+G,\qquad F=E+R_{\rm der},\qquad
G=D_s+Z,\qquad Z=R_{\rm curv}+h\mathcal C_v.
\tag{3}
$$

The exact density correction remains in $\mathcal C_v$. The original cut section is $J=J_R$, $P=JJ^*$, $Q=1-P$. Fast parity $\Gamma$ is even on $J$, anticommutes with $F$, and commutes with $G$. It preserves the original physical residual-Gauss space and the inherited minimal domain $\mathcal F_Q$.

Use the actual blocks

$$
A_0=J^*DJ=D_s+W,\quad
B=QDJ=B_{\rm e}+B_{\rm o},\quad
R=J^*D|_{\mathcal F_Q}=R_{\rm e}+R_{\rm o},\quad
C=QD|_{\mathcal F_Q}.
\tag{4}
$$

Here $B_{\rm e}=QGJ$ is bounded by $C\sqrt h$, while $B_{\rm o}=QFJ$ is a differential column. The accepted closed symmetric complementary charge has

$$
\|Cw\|\ge\gamma\|w\|,\qquad
\gamma=c_0\sqrt\lambda,\qquad
\|Rw\|\le\alpha_N\|Cw\|,\qquad
\alpha_N\le Cs^{-1/2}.
\tag{5}
$$

Let

$$
H_C=C^*C,\quad T=RC^\dagger,\quad
K=RC^\dagger B,\quad S_0=A_0-K,\quad
d=(1-\Pi)B,
\tag{6}
$$

where $\Pi$ is the projection onto the closed range of $C$. The accepted actual relation is
$\|S_0\eta\|^2+\|d\eta\|^2\le(1+O(s^{-1}))q[u]$.
The range defect remains part of this relation; no assertion that $C$ is self-adjoint or onto is needed.

## Stronger odd row

The complete odd row has a smaller relative norm than the full row:

$$
\boxed{\qquad
\|R_{\rm o}w\|\le C s^{-1}\|Cw\|,
\qquad w\in\mathcal F_Q.
\qquad}
\tag{7}
$$

Indeed the accepted fixed-window projected derivative estimate, including the exponentially small cut-Gaussian fast-charge row, gives

$$
\|R_{\rm o}w\|^2
\le C\frac hs\left(Nq[w]+\|w\|^2\right).
$$

The complete row estimate and orthogonal block decomposition imply
$q[w]=\|Cw\|^2+\|Rw\|^2\le(1+\alpha_N^2)\|Cw\|^2$.
Using the actual singular gap in the norm term gives the coefficient
$C(hN/s+s^{-2})\le Cs^{-2}$, proving (7). All these estimates are on the full inherited complement. No low-occupation condition is placed on $w$ or $C^\dagger B\eta$.

The accepted odd-column estimate is

$$
\|B_{\rm o}\eta\|^2
\le C\frac hs\left(N\|D_s\eta\|^2+\|\eta\|^2\right).
\tag{8}
$$

Together with $\|R_{\rm e}C^\dagger\|\le C s^{-1/2}$ and (7), it gives

$$
\begin{aligned}
\|R_{\rm e}C^\dagger B_{\rm o}\eta\|
&\le C\sqrt h\,\|D_s\eta\|+C\frac{\sqrt h}{s}\|\eta\|,\\
\|R_{\rm o}C^\dagger B_{\rm e}\eta\|
&\le C\frac{\sqrt h}{s}\|\eta\|,\\
\|R_{\rm o}C^\dagger B_{\rm o}\eta\|
&\le C\sqrt{h/s}\,\|D_s\eta\|
+C\frac{\sqrt h}{s^{3/2}}\|\eta\|.
\end{aligned}
\tag{9}
$$

Thus the entire old odd and mixed return satisfies

$$
\boxed{
\|K_{\rm rest}\eta\|
\le C\sqrt h\,\|D_s\eta\|
+C\frac{\sqrt h}{s}\|\eta\|.
}
\tag{10}
$$

The first term is a small relative canonical-charge error. The squared second term is the intermediate floor $h/s^2$, not yet mass order.

## Actual directional transport source

Work on the inherited compact physical core in a fixed graded tensor trivialization. Write

$$
D_s=\sum_a\theta_a d_a,
\qquad d_a=-ih\mathsf D_a+v_a(b),
\qquad Z=h\sum_a\theta_a V_a,
\qquad \{\theta_a,\theta_b\}=\delta_{ab}.
\tag{11}
$$

The constant real vector fields $\mathsf D_a$ are the selected kinetic Clifford coefficients, with $\sum_a\mathsf D_a^2=\Delta_b$. The scalar coefficients $v_a$ contain the full selected slow commutator potential. Each $V_a$ is the original fast quadratic coefficient, including the density/spin term. Define

$$
n_a=Q(V_aJ-i\mathsf D_aJ),\qquad
B_{\rm e}=h\sum_a\theta_a n_a,\qquad
\mathcal P=h\sum_a n_a d_a.
\tag{12}
$$

The individual columns $n_a$ need not preserve the physical subspace. Their full contractions in (12) are the equivariant physical operators being used.

The actual even covariant source from the preceding note is
$\mathcal A_{\rm e}=G_QB_{\rm e}+B_{\rm e}D_s$.
It has the exact finite reduction

$$
\boxed{
\mathcal A_{\rm e}=\mathcal P-B_{\rm e}W+\mathcal R_0,
\qquad
\|\mathcal R_0\|\le Ch^2N\sqrt{d_c}+Ce^{-cN}.
}
\tag{13}
$$

Here the complete zeroth-order remainder, with its order fixed, is

$$
\begin{aligned}
\mathcal R_0={}&-\frac{h^2}{2}Q\Delta_bJ
-ih^2Q\sum_a V_a\mathsf D_aJ\\
&-ih^2Q\sum_{a,b}\theta_a\theta_b(\mathsf D_aV_b)J
+h^2QV^2J,
\qquad V=Z/h.
\end{aligned}
\tag{14}
$$

For the exact algebra, $[d_a,d_b]$ is a slow multiplication coefficient and commutes with $J$. Therefore

$$
[D_s^2,J]
=-ih\sum_a(\mathsf D_aJ)d_a-\frac{h^2}{2}\Delta_bJ.
$$

Ordering $\{D_s,Z\}J$ gives
$h\sum_aV_aJd_a-ih^2\sum_aV_a\mathsf D_aJ
-ih^2\sum_{a,b}\theta_a\theta_b(\mathsf D_aV_b)J$.
Substitution in the accepted identity
$\mathcal A_{\rm e}=Q([D_s^2,J]+\{D_s,Z\}J+Z^2J)-B_{\rm e}W$
proves (13)--(14). In particular the terms $v_a\mathsf D_aJ$ retain the original selected Gauss transport. The slow generator is not separately set to zero on the fast-valued vector $J\eta$.

The first and fourth terms of (14) have the accepted centered bounds from the preceding batch. Only the two cross terms are new. Their normal ordering has a finite dimension count. In $\sum_aV_a\mathsf D_aJ$, a vacuum derivative is its scalar phase plus a creation pair, and $V_a$ is a quadratic with the same color insertion. After $Q$ removes the vacuum term, the matched-color pair words have Hilbert--Schmidt norm $CN\sqrt{d_c}$, their phase/pair traces have that same bound, and the four-creation tensor has norm $Cd_c$. These are the accepted exact contractions of two rectangular color insertions, now applied to the ordered cross term.

For $\sum_{a,b}\theta_a\theta_b(\mathsf D_aV_b)J$, differentiation of the original coefficient introduces a second color insertion; for example $\mathsf D_aK_e^{-1}=-K_e^{-1}(\mathsf D_aK_e)K_e^{-1}$. Normal Gaussian coordinates leave fixed sums or convergent bounded integrals of words with two insertions. The accepted one-particle Clifford-color bound $\|\sum_a\theta_aT_a\|\le C\sqrt N$ bounds each ordered product by $CN$; reversing Clifford order adds only the Casimir contraction of size $CN$. Its normal pair action has norm at most $C\sqrt{d_c}$ times this one-particle matrix norm. The scalar vacuum part is removed by $Q$. Hence this cross term too is bounded by $CN\sqrt{d_c}$. Cut-section errors have the accepted exponential tails. This proves the new remainder estimate in (13) without repeating the preceding batch's centered-square proofs.

Since $h^2N\sqrt{d_c}\le C\sqrt h\lambda$ and
$\|B_{\rm e}^*H_C^{-1}\|\le C\sqrt h/\lambda$, the returned remainder is

$$
\|B_{\rm e}^*H_C^{-1}\mathcal R_0\|\le Ch+Ce^{-cN}.
\tag{15}
$$

## Bound on the returned directional source

The centered directional Gaussian estimate gives, for complex color-spin coefficients $z_a$,

$$
\left\|\sum_a z_an_a\right\|^2
\le C\sum_a w_a|z_a|^2,
\qquad w_a=\ell,k,N
\tag{16}
$$

on the small traceless block, large traceless block and relative center, respectively, with the fixed spin multiplicity understood. It is a positive Gram inequality and therefore also applies to spin-valued input tuples $d_a\eta$.

The accepted weighted kinetic estimate and separate physical block-potential bounds imply

$$
\sum_a w_a\|d_a\eta\|^2
\le C\left(N\|D_s\eta\|^2+\|\eta\|^2\right).
\tag{17}
$$

Indeed the kinetic part has exactly those weights. The weighted potential square is bounded by $Cs^2\int\varepsilon_{\rm off}^2|\eta|^2$, and the accepted bound
$\int\varepsilon_{\rm off}^2|\eta|^2\le C(q_{\rm slow}^{\rm phys}[\eta]+s^{-2}\|\eta\|^2)$
gives the same right side, since $s^2\asymp N$. Cauchy--Schwarz bounds their cross term. This is a physical canonical form estimate; it does not identify a gradient norm with $\|D_s\eta\|$.

Equations (12), (16), and (17), followed by the actual inverse bound, prove

$$
\boxed{
\|B_{\rm e}^*H_C^{-1}\mathcal P\eta\|
\le C\sqrt h\,\|D_s\eta\|
+C\frac{\sqrt h}{s}\|\eta\|.
}
\tag{18}
$$

No slow Clifford generator was commuted through $H_C^{-1}$. The additive term in (17) remains visible as the $\sqrt h/s$ returned floor. This bound is weaker than the frozen directional Gram estimate but is a genuine complete-complement operator estimate.

## Complete parity mixed square

Set $F_Q=QFQ$ and $G_Q=QGQ$ on the inherited domain and define the parity-diagonal form

$$
\mathfrak h_{\rm d}[w]=\|F_Qw\|^2+\|G_Qw\|^2,
\qquad H_{\rm d}=H_{\rm e}\oplus H_{\rm o}.
\tag{19}
$$

It is the parity average of the form of $H_C$, so $H_{\rm d}\ge\gamma^2I$. The actual off-diagonal form $\mathfrak v$ is the difference $H_C-H_{\rm d}$; equivalently its quadratic value is $2\operatorname{Re}\langle F_Qw,G_Qw\rangle$. The following estimate includes $R_{\rm der}$ and $Z$:

$$
\boxed{
|\mathfrak v[w]|\le\kappa_N\mathfrak h_{\rm d}[w],
\qquad \kappa_N\le Cs^{-1/2}.
}
\tag{20}
$$

First record the graph controls used in its proof. The accepted preliminary estimate obtained by averaging the complete sixteen physical charges bounds the selected fast energy and the nonnegative canonical slow form by $C(q[w]+\lambda\|w\|^2)$. Equations (5) and $\|Cw\|^2\le2\mathfrak h_{\rm d}[w]$ therefore imply

$$
\|Ew\|^2+q_{\rm slow}[w]\le C\mathfrak h_{\rm d}[w],
\qquad
\|p_bw\|^2\le C\bigl(\mathfrak h_{\rm d}[w]+\|w\|^2\bigr).
\tag{21}
$$

The second estimate uses the accepted compact fermion bound on the kinematic slow form. It does not impose a separate slow Gauss condition on $w$. The singular gap controls $\|w\|^2\le\gamma^{-2}\mathfrak h_{\rm d}[w]$.

The accepted relative mixed-square estimate already controls $\{E,D_s\}$ by $Cs^{-1/2}(\|Ew\|^2+\lambda\|w\|^2)$, hence by the right side of (20). The additional derivative term must be treated separately. The exact missing momentum has the ordered form

$$
R_{\rm der}=\sum_{r\ne e,a}a_{ra}(b_e,t)p_{ra},
\tag{22}
$$

where $a_{ra}$ is fast-Clifford odd and anticommutes with the canonical slow Clifford coefficients. Its slow dependence is only through $b_e$. Consequently the kinetic part of $\{R_{\rm der},D_s\}$ is exactly

$$
\mathcal K_{\rm kin}
=-ih\sum_{r\ne e,a,c}c_{e,c}
(\partial_{b_e^c}a_{ra})p_{ra}.
\tag{23}
$$

At a perpendicular slow covector $\xi$, put $x=\sum_{r\ne e}[t_r,\xi_r]$ and $W_e=K_e^{-1}$. Apart from fixed spatial/spin factors, the fast/slow Clifford coefficient matrix in (23) has columns $W_eT_cW_ex$. The Casimir identity gives squared Hilbert--Schmidt norm at most $CN|x|^2$. Its rank is at most the fast color dimension $O(d_c)$; the nuclear norm is therefore at most $C\sqrt{Nd_c}|x|$. The operator norm of the corresponding bilinear in two independent Clifford sets is bounded by its nuclear norm. Since $|x|\le C|t||\xi|$, and $|t|\le R_N=C_*s^{-3/2}$, this gives

$$
\|\mathcal K_{\rm kin}w\|
\le Ch\sqrt{Nd_c}\,R_N\|p_\perp w\|.
\tag{24}
$$

Fourier transformation in $b_\perp$ is legitimate here: every coefficient being estimated depends only on $b_e,t$. Thus (24) preserves the integrability relation among the slow derivatives. Combining (21), the gap, and $d_c=O_K(N)$ bounds its quadratic form by
$Ch\sqrt{Nd_c}R_N\lambda^{-1}\mathfrak h_{\rm d}[w]
\le Cs^{-1/2}\mathfrak h_{\rm d}[w]$.

The potential part is
$\mathcal K_{\rm pot}=-ih\sum_{r\ne e,a}a_{ra}\partial_{ra}V_s$,
where $V_s$ is the selected slow potential. Its color contraction reduces by
$\sum_aT_a(\operatorname{ad}_{b_j})_{ca}=[T_{b_j},T_c]$
up to the fixed Hermitian convention. There is one $T_c$ insertion and a bounded background factor. In the fast dilation $t=\sqrt{h/s}\,z$, the prefactor is $h\sqrt\lambda$. The squared coefficient budget for the boson/fast-fermion bilinear, with slow Clifford coefficients retained, is $CNd_c$. The accepted finite-band creation/annihilation estimate therefore bounds its form by

$$
|\langle w,\mathcal K_{\rm pot}w\rangle|
\le Cs^{-1/2}\left(\|Ew\|^2+\lambda\|w\|^2\right).
\tag{25}
$$

This estimate is on every fast occupation sector and is summed by its finite band structure; it is not a source-only occupation cutoff. Equation (21) supplies the desired bound by $\mathfrak h_{\rm d}$.

For the remaining full mixed term, the actual tube estimate is $\|Z\|\le C\sqrt h$. Also
$\|Fw\|^2=\|F_Qw\|^2+\|R_{\rm o}w\|^2\le C\mathfrak h_{\rm d}[w]$.
Thus $2|\langle Fw,Zw\rangle|\le C\sqrt{h/\lambda}\mathfrak h_{\rm d}[w]=Cs^{-1/2}\mathfrak h_{\rm d}[w]$.
Finally compression by $Q$ subtracts the product of the original rows. Their bounds are $\|R_{\rm e}w\|\le C\sqrt h\|w\|\le Cs^{-1/2}\mathfrak h_{\rm d}[w]^{1/2}$ and, by (7), $\|R_{\rm o}w\|\le Cs^{-1}\mathfrak h_{\rm d}[w]^{1/2}$. The compression correction is therefore only $Cs^{-3/2}\mathfrak h_{\rm d}[w]$. This proves (20) with every original term retained.

## Actual odd part of the normal inverse

The closed-form representation of (20) gives a bounded self-adjoint, parity-odd operator

$$
\mathcal V=H_{\rm d}^{-1/2}(H_C-H_{\rm d})H_{\rm d}^{-1/2},
\qquad \|\mathcal V\|\le\kappa_N,
\tag{26}
$$

where the middle expression is interpreted through the form. For large $N$, $\kappa_N<1$, and

$$
H_C^{-1}=H_{\rm d}^{-1/2}(I+\mathcal V)^{-1}H_{\rm d}^{-1/2}.
\tag{27}
$$

Only odd powers of $\mathcal V$ contribute to the parity off-diagonal of the middle inverse. Hence

$$
\|\pi_{\rm e}(I+\mathcal V)^{-1}\pi_{\rm o}\|
\le\frac{\kappa_N}{1-\kappa_N^2}.
\tag{28}
$$

This controls the actual $F_QB_{\rm e}$ return without estimating that differentiated source separately. The form of $H_{\rm o}$ dominates $\|F_Qw_{\rm o}\|^2$. Since $F_Q$ is symmetric on the inherited core, the form-adjoint map $H_{\rm o}^{-1/2}F_Q$ extends to a contraction from the even $L^2$ space. Together with $\|B_{\rm e}^*H_{\rm e}^{-1/2}\|\le C\sqrt h/\gamma$, equations (27)--(28) prove

$$
\boxed{
\|B_{\rm e}^*H_C^{-1}F_QB_{\rm e}\|
\le C\frac{\sqrt h}{\gamma}\kappa_N\sqrt h
\le C\frac{\sqrt h}{s}.
}
\tag{29}
$$

The inverse still acts on the complete complementary space. The argument uses its actual parity off-diagonal, rather than declaring it zero from frozen anticommutation. The domain of $F_QB_{\rm e}$ in (29) is supplied by the bounded form-adjoint extension, so no uniform second derivative of a general slow input has been assumed.

## Canonical comparison at the intermediate scale

The accepted positive metric is
$L_{\rm e}=B_{\rm e}^*H_C^{-1}B_{\rm e}\ge0$, with $\|L_{\rm e}\|\le C/s$.
Substituting (13) into its exact even-return identity gives

$$
S_0=(I+L_{\rm e})(D_s+W)
-B_{\rm e}^*H_C^{-1}\mathcal P
-B_{\rm e}^*H_C^{-1}F_QB_{\rm e}
-B_{\rm e}^*H_C^{-1}\mathcal R_0
-K_{\rm rest}.
\tag{30}
$$

The bounds (10), (15), (18), and (29) yield

$$
\|S_0\eta-(I+L_{\rm e})(D_s+W)\eta\|
\le C\sqrt h\,\|D_s\eta\|
+C\frac{\sqrt h}{s}\|\eta\|.
\tag{31}
$$

The accepted diagonal bound is
$\|W\eta\|\le Ch\sqrt N\|D_s\eta\|+Ch\|\eta\|$.
Left multiplication by $(I+L_{\rm e})^{-1}$ costs at most one, and the two relative coefficients tend to zero. Absorbing them for sufficiently large $N$ gives

$$
\|D_s\eta\|^2
\le C\left(\|S_0\eta\|^2+\frac h{s^2}\|\eta\|^2\right).
\tag{32}
$$

For the actual coefficient $\eta=J^*u$, (6) now proves (1). The range equation $d=(1-\Pi)B$ remains part of the accepted reconstruction and has not been omitted from the domain formulation.

All differential identities above are first on the compact physical core. A canonical-graph approximation of the accepted compactly supported coefficient also controls $B_{\rm o}\eta$ by (8), hence $DJ\eta$ and $S_0\eta$. The displayed bounds therefore extend to the inherited actual coefficient domain. No additional eigenvector regularity, separate child singlet condition on the fast-valued complement, or first-order self-adjoint Dirichlet realization is used.

The three additive returns bounded at $\sqrt h/s$ in this proof are the directional transport, the actual parity off-diagonal inverse, and the mixed odd source. Their combined cancellation or sharper relative canonical structure would be needed to cross from $h/s^2$ to $h^{5/3}$. Their separate norm bounds do not supply that step.

## Narrow-window return and positive metric

Let $S$ now denote the global self-adjoint physical canonical slow charge, to distinguish its spectral calculus from the inherited tube domains. Fix the accepted invariant compact slow cutoff $\chi$ and

$$
a=\delta\sqrt h,\qquad E_a=1_{[-a,a]}(S),\qquad
\mathcal N=B\chi E_a,\qquad
\beta=\|\mathcal N\|\le C\sqrt h,
\qquad r=a/\gamma=O(s^{-1/2}).
\tag{33}
$$

The complete source includes the derivative of $\chi$ in its odd part. Its output is interior before the nonlocal spectral projection acts on the input. The preceding batch's actual square-based Sylvester column, with $A_C=H_C^{-1}$, is

$$
X=-\sum_{n\ge0}
\left(A_C^nC^\dagger\mathcal N S^{2n}
+A_C^{n+1}\mathcal N S^{2n+1}\right)E_a,
\qquad
CX-XS=-\mathcal N+\mathcal R,
\tag{34}
$$

where the series converges in the original $C$ graph domain and $\|\mathcal R\|\le Ce^{-cs}\beta$. The true Dirichlet residual and its weak adjoint-domain meaning are retained. Define

$$
X_2=-C^\dagger\mathcal N-A_C\mathcal NS.
\tag{35}
$$

Summing only the terms $n\ge1$, using polar decomposition, gives

$$
\|X-X_2\|\le\frac\beta\gamma\frac{r^2}{1-r},\qquad
\|C(X-X_2)\|\le\beta\frac{r^2}{1-r},\qquad
\|R(X-X_2)\|\le\alpha_N\beta\frac{r^2}{1-r}.
\tag{36}
$$

Thus the complete returned tail satisfies

$$
\boxed{
\|R(X-X_2)\|\le C\frac{\sqrt h}{s^{3/2}},
\qquad
\|R(X-X_2)\|^2\le C\frac h{s^3}\asymp Ch\lambda.
}
\tag{37}
$$

This is below mass order. The exact scale comparison uses $hs^4=1-N^{-2}$. It is an actual graph-series estimate, with no phase quantization or fast occupation cutoff.

Let $L_B=RH_C^{-1}B=TT^*\ge0$ be the accepted complete positive metric. The two surviving returns are exactly

$$
\boxed{
RX=-K\chi E_a-L_B\chi S E_a+\mathcal T_a,
\qquad \mathcal T_a=R(X-X_2).
}
\tag{38}
$$

If $H_D=D^*D$ and $\mathcal H_\perp=RH_C^{-1}QH_DJ$, the accepted full identity is $K=\mathcal H_\perp-L_B(S+W)$. Therefore for $I_a=J\chi E_a+X$,

$$
\boxed{
\begin{aligned}
Q(DI_a-I_aS)&=\mathcal R,\\
J^*(DI_a-I_aS)
&=(I+L_B)([S,\chi]+W\chi)E_a
-\mathcal H_\perp\chi E_a+\mathcal T_a.
\end{aligned}
}
\tag{39}
$$

The cutoff and diagonal contribution is $O(h)$; (37) controls the infinite tail. The remaining $\mathcal H_\perp$ is the full actual normal Hamiltonian return. Equation (39) is an exact reorganization of $S_0$, not a new cancellation of $K$. In particular it does not prove a mass estimate for $S_0\chi E_a$ from one for the unfiltered coefficient.

## Interior adjoint reciprocity

The accepted graph-analytic shifted left inverse and its retained residual are

$$
\mathcal T(z)=(I-z^2A_C)^{-1}(C^\dagger+zA_C),
\qquad
\mathcal D(z)=I-(C-z)\mathcal T(z).
\tag{40}
$$

On each fixed disk $|z|\le\rho\gamma$, the buffered shifted-cokernel argument gives
$\|\mathcal D(z)\mathcal N\|\le C_\rho e^{-c_\rho s}\beta$.
Differentiating the graph-analytic expression at zero and using $CA_C=(C^\dagger)^*$ proves

$$
\boxed{
\mathcal D'(0)=C^\dagger-(C^\dagger)^*,\qquad
\|(C^\dagger-(C^\dagger)^*)\mathcal N\|
\le Ce^{-cs}\beta/\gamma.
}
\tag{41}
$$

This is an interior-source reciprocity statement. It does not make the minimal charge or its Moore--Penrose inverse globally self-adjoint. The bounded identity $C^\dagger(C^\dagger)^*=A_C$ gives

$$
\bigl((C^\dagger)^2-A_C\bigr)\mathcal N
=C^\dagger(C^\dagger-(C^\dagger)^*)\mathcal N.
\tag{42}
$$

Both sides map into the actual minimal graph domain. Applying $R$ through $T=RC^\dagger$ shows
$TC^\dagger\mathcal N=L_B\chi E_a+O(e^{-cs}\alpha_N\beta/\gamma)$.

Apply $C^\dagger$ to the actual Sylvester equation (34). It gives
$X=-C^\dagger\mathcal N+C^\dagger XS+C^\dagger\mathcal R$.
Together with (41)--(42), this identifies the actual Schur target as

$$
\boxed{
\chi E_a-TX=(I+L_B)\chi E_a+\mathcal E_a,
\qquad
\|\mathcal E_a\|\le Cs^{-3/2}+Ce^{-cs}/s,
\qquad
\|\mathcal E_aSE_a\|\le C\sqrt h/s^{3/2}+Ce^{-cs}.
}
\tag{43}
$$

The exact inherited interface remains
$S_0\chi E_a=(\chi E_a-TX)S+J^*(DI_a-I_aS)-T\mathcal R$.
The unresolved slow row in (39) remains in that equation. Positivity of $I+L_B$ does not remove it, and the product $\chi E_a$ is not asserted positive or invertible.

The same metric describes the actual lift's norm. Put $X_0=-C^\dagger\mathcal N$. Equation (41) and the bounds $\|C^\dagger\mathcal N\|,\|(C^\dagger)^*\mathcal N\|\le\beta/\gamma$ give
$X_0^*X_0=\mathcal N^*A_C\mathcal N+O(e^{-cs}\beta^2/\gamma^2)$.
The middle term is exactly $E_a\chi L_B\chi E_a$. The full series has
$\|X-X_0\|\le(\beta/\gamma)r/(1-r)$.
Orthogonality of the original $P$ and $Q$ parts then proves

$$
\boxed{
I_a^*I_a=E_a\chi(I+L_B)\chi E_a+\mathcal G_a,
\qquad \|\mathcal G_a\|\le Cs^{-3/2}+Ce^{-cs}/s.
}
\tag{44}
$$

No new projection gap or polar-normalization inverse is assumed.

## Spectral-tail scope

The narrower window is justified by an actual coefficient norm estimate, not by assumed preservation of corrected energy. Before using the new comparison (1), the accepted canonical bound already gives

$$
\|(1-E_a)\eta\|^2
\le C_\delta\left(q[u]/h+\|u\|^2/s\right).
\tag{45}
$$

This tends to zero at the original mass scale. Leakage of $E_a\eta$ beyond a cutoff with $\chi\eta=\eta$ is bounded by the same norm tail. No graph-commutator bound for $S_0$ and $E_a$ follows from it.

There is a quantitative window tradeoff. For
$a^2=\delta^2h/s^\tau$, $\tau\ge0$, equations (36) give

$$
\|R(X-X_2)\|^2\le C\frac h{s^{3+2\tau}}.
\tag{46}
$$

The previously accepted coefficient bound gives tail
$C(s^\tau q[u]/h+s^{\tau-1}\|u\|^2)$;
in particular $0\le\tau<1$ retains vanishing norm loss without using (1), and $\tau=1/2$ makes the returned tail $O(h^2)$. After (1) has been proved independently, its stronger coefficient estimate improves that tail to

$$
C\left(s^\tau q[u]/h+s^{\tau-2}\|u\|^2\right).
\tag{47}
$$

These are norm-capture statements. They do not assert that a mass-order Schur charge is preserved by the nonlocal canonical cutoff. The actual comparison still stops at $h/s^2$.

## Source and remaining question

The accepted inputs are this unit's [capture estimate](core-gap-capture.md), [effective-charge construction](core-gap-effective-charge.md), [mass-comparison construction](core-gap-mass-comparison.md), and [covariant-response construction](core-gap-covariant-response.md). Their proofs were not independently re-audited. In particular the two centered $O(h)$ returns and the Clifford-color estimate are used at their accepted scope.

The new work is the stronger odd row, the reduction of the full even source to directional transport plus a controlled zeroth-order remainder, the complete actual parity mixed-square bound, its actual inverse return, the resulting intermediate canonical comparison, and the finite low-window return with its interior positive metric. The source calculations retain the original Gauss and density terms; the operator calculations retain the actual minimal domain and cokernel.

The unit ENTRY was reread in full. Two existing helpers supplied complementary derivations in `/tmp/bfss-batch53-covariant-transport.md` and `/tmp/bfss-batch53-returned-sylvester.md`; no additional agent was spawned. No external literature, other research unit, partner-local or partner-linked derivation, excluded batch-30 material, forum exchange, or numerical research computation was used. Only this new note is edited by this task.

The remaining question is whether the three $\sqrt h/s$ returned contributions in (31) have a further combined canonical metric structure or cancellation. The separate estimates leave the energy scale $h^{3/2}$, above $h^{5/3}$. No positive observed mass, child spectral atom, or resolution of the original point-spectrum problem follows yet.

## Fifty-fourth-batch continuation

The fifty-fourth-batch [combined-return calculation](core-gap-combined-return.md) retains the actual domains and reorganizes the remaining returns into four combined terms with a mass-compatible remainder. Its actual two-sided compressed estimate and low-source reciprocity give the new norm-retaining filtered coefficient a canonical error $h/s^3$, below mass order. The unfiltered coefficient keeps the bound proved here, and the new theorem retains the fixed-gap, bounded-background and captured-norm premises.
