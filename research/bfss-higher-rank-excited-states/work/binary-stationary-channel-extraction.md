# Binary stationary channel extraction

Date: 2026-10-25. Batch: 107. The [entry](../ENTRY.md) was reread in full, and this note addresses current next step 2. An arbitrary parent spectral vector now has an actual normalized finite binary coefficient, an exact weak equation with the full physical adjoint source, and a quantitative relation between parent energy and center momentum. Combining that relation with the same batch's complete aperture theorem connects parent point data to the constructed radiation channels. The zero-velocity coefficient at an exact child threshold remains explicit.

The child window is fixed throughout. No uniformity in a growing child window or completeness of the finite binary column is asserted. These deductions await independent review.

## Exact normalized coefficient

Use the positive exterior column from [the exterior construction](binary-positive-exterior-column.md), with the notation

$$
\begin{gathered}
I_R=\mathcal J_R\mathcal U_R^*ZN,
\qquad Z=T(C)V(C)P,
\qquad G=Z^*Z,
\qquad N=G^{-1/2},\\
I_R^*I_R=I,
\qquad
h_R=T_C+E+a_R(C)M,
\qquad T_C=\frac12p_C^2,
\qquad E=H_2|_P,
\qquad M=P\mathcal MP.
\end{gathered}
\tag{1}
$$

Here $P$ contains complete finite positive child eigenspaces and all center Clifford components. The coefficient domain is $\Omega_R=\{r>R/16\}$. The physical normal-foot injection, moving response, proper child cutoff, full fast graph, exact positive Gram and normal connection are those of that construction. In particular, the actual source

$$
D_R=H_{\rm phys}I_R-I_Rh_R
\tag{2}
$$

obeys, for compactly supported smooth coefficients in $r>R$,

$$
\|D_Rg\|_{\rm phys}
\le C_W\sum_{|\mu|\le J}
\|r^{-\gamma}p_C^\mu g\|,
\qquad \gamma=5+\epsilon>5.
\tag{3}
$$

The left side has complete physical output. No projection is applied to the child or fast source.

For an arbitrary $\psi\in\operatorname{Dom}H_{\rm phys}$ and a real number $\lambda$, set

$$
\begin{aligned}
f_R&=I_R^*\psi
=N Z^*\mathcal U_R\mathcal J_R^*\psi,
&\quad\|f_R\|&\le\|\psi\|,\\
\zeta&=(H_{\rm phys}-\lambda)\psi.
\end{aligned}
\tag{4}
$$

The coefficient is not the unnormalized overlap $Z^*\mathcal U_R\mathcal J_R^*\psi$. Its exact physical projection is

$$
I_RI_R^*
=\mathcal J_R\mathcal U_R^*Z G^{-1}Z^*
\mathcal U_R\mathcal J_R^*.
\tag{5}
$$

In particular, the identity $\psi=I_Rf_R+\psi_\perp$, with $I_R^*\psi_\perp=0$, does not presume that $\psi_\perp$ vanishes.

Testing (2) against $\psi$ gives the exact distributional equation on $r>R$,

$$
\boxed{
(h_R-\lambda)f_R
=I_R^*\zeta-D_R^*\psi.
}
\tag{6}
$$

This argument uses $I_Rg\in\operatorname{Dom}H_{\rm phys}$ on the actual buffered source core. It requires no derivative of $f_R$. For a parent eigenvector, $\zeta=0$. For $\psi\in\operatorname{Ran}1_{[\lambda-\nu,\lambda+\nu]}(H_{\rm phys})$, one has $\|\zeta\|\le\nu\|\psi\|$.

## Bounded momentum and the full adjoint source

Fix a smooth annular cutoff $\eta_R(C)=\eta(C/R)$, with $0\le\eta\le1$ and support in $8<|C|/R<B$, and a scalar $\theta\in C_c^\infty(\mathbb R^9)$ with $\|\theta\|_\infty\le1$. Extend $f_R$ by zero outside $\Omega_R$ only when using the Fourier multiplier, and define

$$
u_R=\theta(p_C)\eta_Rf_R,
\qquad
h_0=T_C+E,
\qquad
A_J(\theta)=\sum_{|\mu|\le J}
\|p^\mu\theta(p)\|_\infty.
\tag{7}
$$

The actual extraction order is momentum after position. Equation (6) gives

$$
\begin{aligned}
(h_0-\lambda)u_R
={}&\theta(p_C)\eta_R I_R^*\zeta
-\theta(p_C)\eta_RD_R^*\psi\\
&-\theta(p_C)\eta_Ra_RMf_R
+\theta(p_C)[T_C,\eta_R]f_R.
\end{aligned}
\tag{8}
$$

The source term is well-defined in $L^2$: its adjoint is $D_R\eta_R\overline\theta(p_C)$, whose input has literal compact support in $r>R$. The bound (3) and the product rule give

$$
\|\theta(p_C)\eta_RD_R^*\|
\le C_{W,\eta}R^{-\gamma}A_J(\theta).
\tag{9}
$$

Thus taking the adjoint has not silently discarded the high child response, graph normalization, inner buffer current or fast output. All are already inside $D_R$ before (9).

The rough coefficient in the last term of (8) causes no derivative assumption. In distributions,

$$
[T_C,\eta_R]
=-\sum_j\partial_j\bigl((\partial_j\eta_R)\,\cdot\,\bigr)
+\frac12\Delta\eta_R.
\tag{10}
$$

Moving the displayed derivative onto the smooth multiplier yields

$$
\|\theta(p_C)[T_C,\eta_R]\|_{L^2\to L^2}
\le C_\eta\left(
R^{-1}\|p\theta\|_\infty+R^{-2}\right).
\tag{11}
$$

Together with the actual matrix potential, this proves

$$
\boxed{
\begin{aligned}
\|(h_0-\lambda)u_R\|
\le{}&\|\zeta\|+C_{W,\eta}\Bigl[
R^{-1}\|p\theta\|_\infty+R^{-2}\\
&\hspace{32mm}+R^{-5}\|M\|
+R^{-\gamma}A_J(\theta)\Bigr]\|\psi\|.
\end{aligned}
}
\tag{12}
$$

In particular the right side is $\|\zeta\|+C_{W,\eta,\theta}R^{-1}\|\psi\|$ for a fixed cap. This is an estimate on an extracted arbitrary parent spectral vector, not a prepared center packet.

## Actual energy shell

Write $P_e$ for the complete eigenspace projection of $E$. The free finite-window shell is

$$
S_{\lambda,w}
=\sum_{e\in\sigma(E)}
P_e\,1_{\{|p_C|^2/2+e-\lambda|\le w\}},
\qquad w>0.
\tag{13}
$$

Since $h_0$ is self-adjoint, (12) gives

$$
\|(1-S_{\lambda,w})u_R\|
\le w^{-1}\bigl(\|\zeta\|+C_{W,\eta,\theta}R^{-1}\|\psi\|\bigr).
\tag{14}
$$

For an eigenvector and $w=R^{-\alpha}$, $0<\alpha<1$, the error is $O(R^{\alpha-1})$. The channels with $e>\lambda+w$ have empty shell. Those with $e<\lambda-w$ have the literal shell $|p_C|\simeq\sqrt{2(\lambda-e)}$. At $e=\lambda$, (13) retains the zero-momentum region. The matrix $M$ was not replaced by its diagonal part when obtaining this conclusion.

## Local inverse away from a child threshold

The simple shell estimate does not use the full ellipticity of a fixed low-momentum region. Suppose first that

$$
d_\lambda=\operatorname{dist}(\lambda,\sigma(E))>0.
\tag{15}
$$

Choose a fixed low-momentum cutoff $\theta_0$ supported so close to zero that $|p|^2/2<d_\lambda/4$ there. For large $R$, the entire finite matrix

$$
e_R(C,p)=|p|^2/2+E-\lambda+a_R(C)M
\tag{16}
$$

is invertible on a neighborhood of the support of $\eta_R(C)\theta_0(p)$, with a fixed inverse bound depending on $d_\lambda$ and $M$. Keep the noncommuting potential inside this inverse. Fix any smooth extension of this inverse away from that neighborhood; it need not be an inverse there, since every symbol below remains supported inside the stated region.

Use right quantization,

$$
\operatorname{Op}_{\rm R}(q)g(C)
=(2\pi)^{-9}\iint e^{i(C-Y)\cdot p}q(p,Y)g(Y)\,dY\,dp.
\tag{17}
$$

Then the adjoint of a symbol compactly supported in $Y$ is literally supported in that same position set. Put

$$
\begin{gathered}
\mathcal Lq=ip\cdot\partial_Cq-\frac12\Delta_Cq,
\qquad
q_0=\theta_0(p)\eta_R(C)e_R(C,p)^{-1},\\
q_{k+1}=-(\mathcal Lq_k)e_R^{-1},
\qquad
Q_N=\operatorname{Op}_{\rm R}\left(\sum_{k=0}^{N-1}q_k\right).
\end{gathered}
\tag{18}
$$

Every symbol remains supported in the same annulus and fixed momentum cap. Integration by parts in $Y$ is exact and gives

$$
Q_N(h_R-\lambda)
=\theta_0(p_C)\eta_R+\mathcal E_N,
\qquad
\mathcal E_N=\operatorname{Op}_{\rm R}(\mathcal Lq_{N-1}).
\tag{19}
$$

A center derivative costs $R^{-1}$; derivatives of $a_R$ cost still more. The fixed-momentum kernel estimates therefore give

$$
\|\mathcal E_N\|\le C_NR^{-N},
\quad
\|Q_N\|+\sum_{|\mu|\le J}\|p_C^\mu Q_N^*\|\le C_N,
\quad
\operatorname{supp}_C Q_N^*g\subset\operatorname{supp}\eta_R.
\tag{20}
$$

The last assertion permits direct use of (3), without applying $D_R$ to a nonlocal input outside its source domain. Apply (19) to (6), and choose $N>\gamma$:

$$
\boxed{
\|\theta_0(p_C)\eta_Rf_R\|
\le C_{W,\lambda,\eta,\theta_0}
\left(\|\zeta\|+R^{-\gamma}\|\psi\|\right).
}
\tag{21}
$$

There is no hidden center Sobolev norm on the right. The constants deteriorate as $\lambda$ approaches the fixed child threshold set.

## Exact threshold block and finite-matrix mixing

Suppose now that $\lambda\in\sigma(E)$. Let $P_0=P_{\lambda}$ be the entire threshold block and $P_c=P-P_0$. Choose the low-momentum cap below every nonzero gap $|e-\lambda|$, and fix $\kappa>0$ small enough that

$$
\widetilde e_R=e_R+\kappa P_0
\tag{22}
$$

is invertible throughout that cap for large $R$. If $P_c=0$, the following complement statement is empty. Otherwise repeat (18) with initial target $P_c\theta_0\eta_R$ and inverse $\widetilde e_R^{-1}$. This gives

$$
\widetilde Q_N(h_R-\lambda+\kappa P_0)
=P_c\theta_0(p_C)\eta_R+\widetilde{\mathcal E}_N.
\tag{23}
$$

When $a_RM=0$, every symbol on the left has zero $P_0$ column. The resolvent identity and its differentiated versions therefore give the actual off-diagonal bound

$$
\|\widetilde Q_NP_0\|\le C_WR^{-5}.
\tag{24}
$$

More precisely its input has annular support: for any larger cutoff $\widetilde\eta_R=1$ on $\operatorname{supp}\eta_R$, it equals $\widetilde Q_NP_0\widetilde\eta_R$. In particular, (6) and (23) prove

$$
\boxed{
\|P_c\theta_0(p_C)\eta_Rf_R\|
\le C\left[
\|\zeta\|+R^{-\gamma}\|\psi\|
+R^{-5}\|\widetilde\eta_RP_0f_R\|
\right]+C_NR^{-N}\|\psi\|.
}
\tag{25}
$$

The $R^{-5}$ term is the full threshold-to-complement matrix mixing. It is retained, rather than declaring the threshold projection invariant under $M$.

## Connection to the complete radiation aperture

The same batch's [point-spectrum aperture theorem](binary-point-spectrum-aperture.md), equations (PA5) and (PA22), proves, for every fixed smooth annular $\eta$ and smooth cap $\theta_1$ separated from zero momentum,

$$
\|\theta_1(p_C)\eta_RI_R^*P_{\rm sing}(H_{\rm phys})\|
\le C_{W,\eta,\theta_1}
\left(R^{-2}+R^{2-\gamma}\right).
\tag{26}
$$

Here $P_{\rm sing}=1-P_{\rm ac}$ includes the whole point and singular continuous subspace. That theorem covers the entire indicated phase-space region by finitely many forward or backward escaping product apertures. Its right-ordered finite expansion matches exactly the extraction order used here; no first-order interchange of $\eta_R$ and $\theta_1(p_C)$ is being treated as an $O(R^{-2})$ error. It also permits the shrinking cap $\theta_1(p)=\theta(p)(1-\chi(p/R^{-\beta}))$ for each fixed $0<\beta<1$, with a constant depending on $\beta$ and a fixed smooth $\chi$ equal to one near zero.

Let $\psi$ be an actual parent eigenvector at $\lambda$, and let $\theta$ be any fixed compact momentum cutoff. Partition it into the low cap above and a cap separated from zero. Equations (21), (25) and (26) yield

$$
\boxed{
\|(P-P_{\lambda})\theta(p_C)\eta_RI_R^*\psi\|
\le C_{W,\lambda,\eta,\theta}R^{-2}\|\psi\|,
}
\tag{27}
$$

where $P_{\lambda}=0$ if $\lambda\notin\sigma(E)$. Thus every bounded-momentum component in this fixed physical child window has the stated quantitative suppression unless it lies in the complete exact child-threshold block. Its nonzero-momentum portion also obeys (26).

The separate [threshold momentum estimate](binary-threshold-momentum-extraction.md) strengthens the remaining block: for $\lambda\in\sigma(E)$,

$$
\left\|T_C\theta(p_C)\eta_RP_{\lambda}I_R^*\psi\right\|
\le CR^{-2}\|\psi\|,
\qquad
\left\|1_{\{|p_C|\ge v\}}\theta(p_C)\eta_RP_{\lambda}I_R^*\psi\right\|
\le C(Rv)^{-2}\|\psi\|.
\tag{28}
$$

In particular every mesoscopic lower momentum cutoff $v=R^{-\beta}$ with $0<\beta<1$ gives vanishing threshold output above that scale. The proof uses a larger actual extraction, the complete source in (6), local Caccioppoli and the exact double commutator with $\eta_R$. It does not infer the estimate from a classical trajectory.

The shrinking-cap form of (26) gives the stronger singular-projection rate away from that scale. Combining it with (27), for $u_R=\theta(p_C)\eta_RI_R^*\psi$ and every fixed $0<\beta<1$,

$$
\boxed{
\|u_R-\chi(p_C/R^{-\beta})P_{\lambda}u_R\|
\le C_{W,\lambda,\eta,\theta,\beta}R^{-2}\|\psi\|.
}
\tag{29}
$$

This formula identifies both the exact complete child-threshold block and the unresolved small center-momentum region. The stationary kinetic bound (28) remains a distinct description at the inverse-radius scale itself; (29) has no endpoint assertion at $\beta=1$.

At the exact threshold the larger smoothed coefficient used in the threshold note has local kinetic source $O(R^{-5})$. Its harmonic replacement on a nested actual annulus, with the same boundary traces on both boundary components, differs by $O(R^{-3})$ in $L^2$ and $O(R^{-4})$ in gradient norm. These are equations (18)–(19) of that note. The replacement chooses no angular harmonic or decay branch and imposes no core matching condition.

Equations (6), (12), (21), (25), (27), (28) and (29) establish an actual stationary connection to the finite radiation channels. They do not force the threshold coefficient below the inverse-radius momentum scale to vanish. They also give no estimate on $\psi_\perp$ in (5), on unbounded center momenta, on omitted child windows or on other collision descriptions. The maps are the actual family $I_R$; no weighted conclusion for one fixed map $I_{R_*}$ follows without an additional comparison of these maps. These are precisely the limits that prevent the finite-window conclusion from establishing parent point-spectrum absence or channel completeness.
