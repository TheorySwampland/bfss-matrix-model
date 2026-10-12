# Local ground-state anisotropy bound

The exact BFSS ground state obeys a quantitative lower bound on every compactly truncated quadrupole moment. The bound uses its charge equation and the fermion estimate, so it supplies more than positivity from analyticity. At the natural radius, controlled local probability and radius ratios give relative anisotropy at least of order $N^{-1}$. This is weaker than the order $N^{-1/3}$ sufficient for the existing 450-dimensional trial. The probability ratios are retained explicitly; no uniform ground-state quantile is asserted. Written 2026-10-12. The new derivation has not received a separate independent review.

## Result

Let $\Omega_N$ be the accepted normalized zero state, put $d\mu_N=\|\Omega_N\|^2dX$, and use

$$
d=N^2-1,\qquad D=9d,\qquad
B_N=4\sqrt{2Nd},\qquad
H=-\tfrac12\Delta+V+Y,\qquad Y(X)\ge-B_NrI.
\tag{1}
$$

The fermion bound is proved in [core-separation.md](core-separation.md). The charge normalization and scalar multiplier identity are those of [ground-measure.md](ground-measure.md) and the accepted [charge algebra](../input/openai/threshold-bound-state/sections/02-algebra.tex). Define

$$
G_{ij}=\operatorname{Tr}(X_iX_j),\qquad
A=G-\frac{r^2}{9}I_9,\qquad s=\operatorname{Tr}A^2.
$$

Fix once and for all a real smooth nonincreasing function $\chi$ with $0\le\chi\le1$, $\chi=1$ on $[0,1/2]$, and compact support in $[0,1)$. Write

$$
\chi_R(X)=\chi(r/R),\qquad
k_\chi=1+\|\chi'\|_\infty+\|\chi''\|_\infty+\|\chi'''\|_\infty,
\qquad C_\chi=13200k_\chi^2.
\tag{2}
$$

For every $N\ge2$ and $R>0$, set

$$
\begin{aligned}
P_R&=\mu_N(B_R),&
p_R&=\int\chi_R^2\,d\mu_N,\\
Q_R&=\int\chi_R^2r^2\,d\mu_N,&
S_R&=\int\chi_R^2s\,d\mu_N.
\end{aligned}
\tag{3}
$$

All four are finite and positive. The actual ground-state estimate is

$$
\boxed{
S_R\ge
\frac{8^{3/2}}{\sqrt{C_\chi}}
\frac{Q_R^{3/2}}
{\sqrt{\left(B_NR+\dfrac{(D+3)^2}{R^2}\right)P_{2R}}}.
}
\tag{4}
$$

The numerical constant is deliberately coarse. It is independent of $N$, $R$, the normalization probability of the cutoff, and the unknown exterior starting radius. Only local integrals occur; no global moment assumption is needed for (4).

For the quantities in [core-trial.md](core-trial.md), use this same cutoff and write

$$
M_R=\int\chi_R^2s^2\,d\mu_N,\qquad
\mathcal D_R=\int\chi_R^2r^2s\,d\mu_N,\qquad
\eta_R^2=\frac{M_R}{R^2\mathcal D_R},\qquad
q_R=\frac{Q_R}{R^2p_R}\in(0,1).
\tag{5}
$$

An immediate consequence is

$$
\boxed{
\eta_R^2\ge
\frac{8^{3/2}}{\sqrt{C_\chi}}
\frac{q_R^{3/2}\sqrt{p_R/P_{2R}}}
{\sqrt{B_NR^3+(D+3)^2}}.
}
\tag{6}
$$

This is an unconditional finite-rank inequality involving measurable properties of the exact ground state. A rank-uniform lower bound on its right side still requires the displayed local ratios.

## Compact quadrupole response

Let $T_1,\ldots,T_{44}$ be an orthonormal real basis of the symmetric traceless $9\times9$ matrices, with $\operatorname{Tr}T_aT_b=\delta_{ab}$. Put

$$
g_a(X)=\operatorname{Tr}(T_aG(X)),\qquad
f_a=\chi_Rg_a,\qquad v_a=f_a\Omega_N.
\tag{7}
$$

Every $f_a$ is gauge invariant and real. Local elliptic regularity makes $v_a$ a physical smooth compactly supported vector, so all operator moments below are well-defined. Define the summed positive spectral measure

$$
\nu_R(\mathcal B)=\sum_{a=1}^{44}
\langle v_a,\mathbf1_{\mathcal B}(H)v_a\rangle,
\qquad m_j=\int E^j\,d\nu_R(E).
\tag{8}
$$

There is no assumption that this measure has an atom. The three bounds needed are

$$
\boxed{
m_0=S_R,\qquad m_1\ge8Q_R,\qquad
m_3\le C_\chi
\left(B_NR+\frac{(D+3)^2}{R^2}\right)P_{2R}.
}
\tag{9}
$$

The exact zeroth moment follows from $\sum_ag_a^2=s$. For the first moment, the real scalar ground-state identity gives

$$
m_1=\frac12\int\sum_a|\nabla f_a|^2\,d\mu_N.
\tag{10}
$$

Let $\nabla_\top$ denote the tangential part of the ambient Euclidean gradient on a sphere of radius $r$. Direct differentiation, using the orthogonal traceless projection, gives

$$
\sum_a|\nabla g_a|^2=\frac{176}{9}r^2,
\qquad
\partial_rg_a=\frac{2g_a}{r},
\qquad
\sum_a|\nabla_\top g_a|^2
=\frac{176}{9}r^2-\frac{4s}{r^2}.
\tag{11}
$$

Since $G\succeq0$ and $\operatorname{Tr}G=r^2$, one has $s\le8r^4/9$. Thus the last quantity in (11) is at least $16r^2$. The radial part of $\sum_a|\nabla f_a|^2$ is a sum of squares, and its tangential part is $\chi_R^2\sum_a|\nabla_\top g_a|^2$. This proves $m_1\ge8Q_R$. In particular, a negative radial cross term cannot destroy the lower bound.

## Third moment estimate

Write the sixteen real charges as

$$
Q_\alpha=-i\sigma_\alpha(\nabla)+W_\alpha(X),
\qquad Q_\alpha\Omega_N=0,
\qquad
q_H(u)=\frac1{16}\sum_\alpha\|Q_\alpha u\|^2.
\tag{12}
$$

Their real Clifford symbols obey $\sigma_\alpha(z)^2=|z|^2I/2$. The quadratic commutator multipliers obey $W_\alpha^2=VI$, and $X\cdot\nabla W_\alpha=2W_\alpha$. These are the massless charge identities in the accepted source.

For any real smooth compactly supported scalar $f$, the ground equation first gives

$$
H(f\Omega_N)=-\sum_j(\partial_jf)\partial_j\Omega_N
-\tfrac12(\Delta f)\Omega_N.
$$

Applying $Q_\alpha$ and using $Q_\alpha\partial_j\Omega_N=-(\partial_jW_\alpha)\Omega_N$ gives the local identity

$$
\begin{aligned}
Q_\alpha H(f\Omega_N)
={}&i\sum_j\sigma_\alpha(\nabla\partial_jf)\partial_j\Omega_N\\
&+\sum_j(\partial_jf)(\partial_jW_\alpha)\Omega_N
+\frac i2\sigma_\alpha(\nabla\Delta f)\Omega_N.
\end{aligned}
\tag{13}
$$

It contains first derivatives of $\Omega_N$ only. The apparent second derivative from $H$ has been removed by the charge equation.

Here are bounds for (13), including the dependence on the ambient dimension. Fix one real $T$ with $\operatorname{Tr}T^2=1$, put $g=\operatorname{Tr}(TG)$, and let $f=\chi_Rg$. Then $\|T\|_{\mathrm{op}}\le1$, $|g|\le r^2$, and $|\nabla g|\le2r$. Define the local positive integrals

$$
J_K(R)=\int_{B_R}|\nabla\Omega_N|^2dX,\qquad
J_V(R)=\int_{B_R}V\,d\mu_N.
\tag{14}
$$

Use the Hilbert norm on the direct sum of the sixteen charge images, with their average weight $1/16$. The right side of (13) satisfies

$$
\left(\frac1{16}\sum_\alpha
\|Q_\alpha H(f\Omega_N)\|^2\right)^{1/2}
\le k_\chi\left(
5\sqrt{J_K(R)}+4\sqrt{J_V(R)}
+\frac{3(D+3)}R\sqrt{P_R}\right).
\tag{15}
$$

For completeness, each ingredient in this bound is as follows. Derivatives of $\chi_R$ in the following calculation are physical radial derivatives.

* The Hessian of $f$ is

    $$
    \begin{aligned}
    \nabla^2f={}&2\chi_R(T\otimes I_d)
    +\frac{\chi_R'}r(X\otimes\nabla g+\nabla g\otimes X)\\
    &+g\left(\frac{\chi_R''}{r^2}-\frac{\chi_R'}{r^3}\right)X\otimes X
    +g\frac{\chi_R'}r I_D.
    \end{aligned}
    $$

    For its first term, the constant coefficient kinetic charge with $T$ applied to the spatial derivative index has symbol square $|Tz|^2/2$. Consequently its norm on $u$ is at most $\|\nabla u\|/\sqrt2$. Apply this to $u=\chi_R\Omega_N$ and commute the cutoff once. The resulting bound for the first Hessian term is $\sqrt2\sqrt{J_K}+2\sqrt2\|\chi'\|_\infty\sqrt{P_R}/R$.

    The next two lines containing rank-one tensors contribute at most $[2\sqrt2\|\chi'\|_\infty+(\|\chi''\|_\infty+\|\chi'\|_\infty)/\sqrt2]\sqrt{J_K}$. In the final isotropic term, replace the kinetic charge acting on $\Omega_N$ by $-W_\alpha\Omega_N$; its bound is $\|\chi'\|_\infty\sqrt{J_V}$. These bounds use the Clifford symbol norm before estimating the directional derivative, avoiding a spurious factor of $D$ in front of $J_K$.

* For the second term of (13), the radial part of $\nabla f$ contributes at most $2\|\chi'\|_\infty\sqrt{J_V}$ by $X\cdot\nabla W_\alpha=2W_\alpha$. The other part is $2\chi_R D_{TX}W_\alpha$, where $D_{TX}$ is directional differentiation along $TX$. If $C_{ij}=[X_i,X_j]$, its derivative is the action of $T\otimes1+1\otimes T$ on the spatial two-form $C$, so $|D_{TX}C|\le2|C|$. Orthogonality of the gamma two-forms in the spin trace gives

    $$
    \frac1{16}\sum_\alpha\|(D_{TX}W_\alpha)u\|^2
    =\frac12|D_{TX}C|^2\|u\|^2
    \le4V\|u\|^2.
    $$

    The remaining contribution is therefore at most $4\sqrt{J_V}$. The trace is over charge directions, so this identity holds for every fermionic vector $u$ without a spin assumption on $u$.

* Finally, $g$ is harmonic and homogeneous of degree two, so

    $$
    \Delta f=g\left(\chi_R''+\frac{D+3}{r}\chi_R'\right).
    $$

    Differentiation and the bounds for $g$ and $\nabla g$ give

    $$
    |\nabla\Delta f|
    \le\frac{\|\chi'''\|_\infty+2\|\chi''\|_\infty
    +(D+3)(\|\chi''\|_\infty+3\|\chi'\|_\infty)}R
    \le\frac{3k_\chi(D+3)}R.
    $$

    Its contribution to (13) is at most $3k_\chi(D+3)\sqrt{P_R}/(2\sqrt2R)$. Including the first Hessian term's cutoff error gives the last term in (15).

All ratios by $r$ are harmless: the cutoff is constant near zero. Combining the displayed bounds gives (15). Squaring with $(a+b+c)^2\le3(a^2+b^2+c^2)$ and summing over the 44 choices of $T$ yields

$$
m_3\le3300k_\chi^2
\left(J_K(R)+J_V(R)+\frac{(D+3)^2}{R^2}P_R\right).
\tag{16}
$$

To bound the positive local integrals, choose the radial Lipschitz cutoff $\zeta$ equal to one on $B_R$, decreasing linearly to zero on $R<r<2R$. The scalar ground identity and (1) give

$$
\begin{aligned}
\frac12\int|\nabla(\zeta\Omega_N)|^2dX
+\int\zeta^2V\,d\mu_N
&=q_H(\zeta\Omega_N)-\int\zeta^2\Omega_N^\dagger Y\Omega_NdX\\
&\le\left(\frac1{2R^2}+2B_NR\right)P_{2R}.
\end{aligned}
\tag{17}
$$

Since $\zeta=1$ on $B_R$, this implies

$$
J_K(R)+J_V(R)\le
\left(\frac1{R^2}+4B_NR\right)P_{2R}.
\tag{18}
$$

Substitution into (16), with $P_R\le P_{2R}$, proves the last part of (9) with the constant in (2).

## Moment consequence

For every positive measure on $[0,\infty)$, Hölder gives $m_1^3\le m_0^2m_3$. Apply this to (8) and substitute (9). This proves (4). No localization error or spectral weight is dropped in this step.

Weighted Cauchy–Schwarz and $r\le R$ on the cutoff support give

$$
M_R\ge\frac{S_R^2}{p_R},\qquad
\mathcal D_R\le R^2S_R,\qquad
\eta_R^2\ge\frac{S_R}{R^4p_R}.
\tag{19}
$$

Combining (19) with (4) and the definition of $q_R$ proves (6).

## Rank scaling

At $R=Cs_N$, where $s_N=\sqrt d\,N^{-1/6}$ and $C>0$ is fixed,

$$
B_NR^3+(D+3)^2
=\left(4\sqrt2C^3+81\right)d^2+54d+9.
\tag{20}
$$

Consequently, if both $q_R$ and $p_R/P_{2R}$ are bounded below independently of rank, (6) gives

$$
\eta_R\ge\frac{c_{C,\chi}}{\sqrt{N^2-1}}.
\tag{21}
$$

The hypotheses in this sentence have not been proved for the BFSS ground state. They concern the cutoff's normalized radius moment and a local probability ratio; the absolute probability of $B_R$ may be arbitrarily small.

Even under those hypotheses, (21) supplies only $\eta_R^{-2}=O(N^2)$. The existing sufficient criterion for $\lambda_{450}^D(Cs_N)=O(N^{-1})$ is

$$
\eta_R^{-2}+\beta_R=O(N^{2/3}),\qquad
\beta_R=\frac{R^2\int|\partial_r\chi_R|^2s^2\,d\mu_N}{M_R}.
\tag{22}
$$

Thus the anisotropy control proved here is weaker by a factor $N^{4/3}$ in the inverse-square term, or $N^{2/3}$ in the anisotropy amplitude. The natural-scale denominator in (20) shows exactly where this loss remains: the local third-moment estimate sees both the fermion scale $B_NR$ and the ambient-dimensional cutoff scale $D^2/R^2$. Both are of order $N^{7/3}$.

This note does not bound the separate weighted boundary cost $\beta_R$. For the fixed cutoff above, its explicit elementary constraint is

$$
\beta_R\le\|\chi'\|_\infty^2
\frac{\int_{R/2<r<R}s^2\,d\mu_N}
{\int_{r\le R/2}s^2\,d\mu_N},
\tag{23}
$$

whose denominator is positive at every fixed rank. Control of this ratio is additional information. A favorable probability ratio alone is insufficient because the weight $s^2$ may vary strongly across the transition.

The new content is the actual local inequality (4), its charge-based third-moment mechanism (9), and the quantitative lower bound (6) on the trial's anisotropy ratio. They exclude arbitrarily strong local isotropization at fixed values of the displayed moments and probabilities. They do not yet prove the natural-core level count or a positive spectral atom. Improving (21) to the size required in (22) remains open. A separate [radial Clifford trial](radial-clifford-trial.md) now supplies a protected denominator independently of spatial Gram anisotropy; it leaves a different unproved condition on the truncated radial spinor derivative and cutoff cost.
