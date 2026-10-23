# Buffered component-current deletion on the physical source

**Batch 88 continuation.** The [surviving soft-current witness](core-component-surviving-soft-current.md) has positive variance on the color complement but retains a nonzero current in an exact soft bosonic direction. Its explicit capped $U=4$ point has negative compressed multiplication potential and an inverse-regularization counterterm. This limits dropping the counterterm or boundary, without asserting source occupation or a physical heat lower bound.

## Result

The component-current variance has a sharp lower bound by the full fermion color Casimir. Its low spectral band can therefore be removed from the actual physical source with the original form-energy scale, using a buffer with exponentially small rank error. There is also direct finite propagation in the component variance itself, which confines the exact Schur correction to a narrow component-current shell.

After this deletion, the quantitative nested-current inequality has an actual positive counterterm lower bound. It yields an additive shifted-square estimate on the retained source under an explicit choice of reference parameters. The original Hamiltonian still contains its negative current counterterm and the remaining matrix interactions; no scalar-well or spectral exclusion is claimed.

This is one batch-87 route, pending independent review. It uses the accepted [buffered color observation](core-low-casimir-buffered-observation.md), [component current algebra](core-component-wick-influence.md), and [quantitative nested-current estimate](core-component-nested-current-bound.md). No helper, source-capture assumption or new trace-norm envelope is used.

## Physical domain and component variance

Keep the original physical Dirichlet form, including its Gauss constraint, on a bounded gauge-invariant native domain:

$$
\begin{gathered}
H=H_0+2\Phi\ge0,\qquad H_0=-h^2\Delta_D+2U,
\qquad d=N^2-1,\quad h=d^{-1},\\
|x|\le R,\qquad U\ge u_\star\ge0,
\qquad \sum_i x_i^2\le M^2I_N/N,\\
H_0\ge a_0I>0,
\qquad a_0=\inf_{N\ge N_0}\frac{(9-2h)^2}{4R^2}+2u_\star,
\qquad a_\star=4M^2.
\end{gathered}
\tag{1}
$$

All positivity and Schur arguments below are on this physical space. No ambient ungauged nonnegativity is asserted. The finite-Fock representation identities hold on the full Fock module.

Fix a real unit spatial direction $v$. Write $J_{ia}=\partial_{x_i^a}(2\Phi)$ and

$$
J_{v,a}=\sum_i v_iJ_{ia},\qquad
\mathscr V_v=\sum_aJ_{v,a}^2,
\qquad
P_v(\ell)=\mathbf1_{[0,\ell]}(\mathscr V_v).
\tag{2}
$$

The half-color actions associated with the two eigenspaces of $\gamma(v)$ have Casimirs $C_+^{(v)}$ and $C_-^{(v)}$. Their diagonal action is the original full color action, with Casimir $C_G$. The accepted exact identity is

$$
\mathscr V_v=\frac4{Nd}
\left[2(C_+^{(v)}+C_-^{(v)})-C_G\right].
\tag{3}
$$

These three Casimirs commute. In particular $\mathscr V_v$ commutes with $C_G$, the scalar operator $H_0$ and the total color action. Its spectral projections preserve the physical Dirichlet form domain without a coordinate derivative.

## Sharp comparison of the two color quantities

It suffices to take $v=e_9$. In a joint representation block, let $\lambda_\pm$ be the half-color highest weights and let $\nu$ be a diagonal constituent. The accepted half-Fock weight bound gives $\lambda_\pm\le8\rho$. Put $\lambda=\lambda_++\lambda_-\le16\rho$. Then $\nu\le\lambda$, and the root-length-two Casimir $c(\eta)=\langle\eta,\eta+2\rho\rangle$ obeys

$$
\begin{gathered}
c(\nu)\le c(\lambda),\qquad
\|\lambda\|^2\le16\langle\lambda,\rho\rangle,\qquad
c(\lambda)\le18\langle\lambda,\rho\rangle,\\
2[c(\lambda_+)+c(\lambda_-)]-c(\nu)
\ge\|\lambda_+-\lambda_-\|^2
+2\langle\lambda,\rho\rangle
\ge\frac19c(\nu).
\end{gathered}
\tag{4}
$$

The middle bound follows from $\langle\lambda,16\rho-\lambda\rangle\ge0$: the second factor is a nonnegative sum of simple roots and $\lambda$ is dominant. Casimir monotonicity proves the first bound by the same dominance argument. Substitution into (3), followed by spatial rotation, proves the full operator window

$$
\boxed{
\frac4{9Nd}C_G\le\mathscr V_v
\le\frac{320}{3}I-\frac4{Nd}C_G
\qquad(|v|=1).
}
\tag{5}
$$

The upper bound is the accepted maximum half-Casimir bound. The lower coefficient is sharp: the top diagonal component $16\rho$ in $V_{8\rho}\otimes V_{8\rho}$ has $C_G=24Nd$ and $\mathscr V_v=32/3$. This is a representation witness, not a source-occupation assertion.

Commutation of the two operators is essential for the resulting spectral inclusion:

$$
\boxed{
P_v(\ell)\le\mathbf1_{\{C_G\le(9\ell/4)Nd\}}.
}
\tag{6}
$$

Thus the accepted color buffer already controls any fixed sufficiently low component band. The direct propagation below additionally locates the Schur correction in this component variable.

## Exact propagation of the component variance

Define the joint square-root Casimirs

$$
\kappa_\pm=\sqrt{C_\pm^{(v)}/(2N)},\qquad
\kappa_G=\sqrt{C_G/(2N)},\qquad
\mathscr V_v=\frac8d(2\kappa_+^2+2\kappa_-^2-\kappa_G^2).
\tag{7}
$$

The Yukawa component parallel to $v$ preserves both half-color irreducible representations. Each perpendicular component contains one Majorana from each half, so it transforms as adjoint in each half-color action. Every component is adjoint under the diagonal color action. The adjoint tensor Casimir triangle therefore gives $|\kappa'_\pm-\kappa_\pm|\le1$ and $|\kappa'_G-\kappa_G|\le1$ for every nonzero Yukawa transition; the parallel half-color changes are zero.

The accepted maxima are $\kappa_\pm\le\sqrt{10d/3}$ and $\kappa_G\le\sqrt{12d}$. Applying $|a^2-b^2|\le2K|a-b|$ when both arguments lie in $[0,K]$ gives the exact support bound

$$
\boxed{
\mathbf1_I(\mathscr V_v)\Phi\mathbf1_J(\mathscr V_v)=0
\quad\text{if }\operatorname{dist}(I,J)>\Delta_N,
\qquad
\Delta_N=\frac{64\sqrt{10/3}+32\sqrt3}{\sqrt d}.
}
\tag{8}
$$

This conservative width is $O(N^{-1})$. It includes every half-color multiplicity and diagonal constituent. No smoothness or derivative of a spectral cutoff is involved.

## Positive outer component block

By (6) and the accepted compressed-field estimate, set

$$
\beta_\ell=\sqrt{540a_\star\ell},\qquad
\|P_v(\ell)\Phi P_v(\ell)\|\le\beta_\ell,
\qquad
\|\Phi P_v(\ell)\|
\le\sqrt{240a_\star}
\left(\sqrt{9\ell/4}+\sqrt{2/d}\right).
\tag{9}
$$

Choose fixed thresholds

$$
0<\ell_1<\ell_2<\frac{a_0^2}{2160a_\star},
\qquad t=\frac{2\beta_{\ell_2}}{a_0}<1.
\tag{10}
$$

Write $P_2=P_v(\ell_2)$, $Q_2=I-P_2$, and

$$
\begin{gathered}
A_2=P_2HP_2\ge(1-t)P_2H_0P_2,\qquad
B_2=Q_2HP_2=2Q_2\Phi P_2,\\
\|B_2\|\le\epsilon_N,
\qquad
\epsilon_N=2\sqrt{240a_\star}
\left(\sqrt{9\ell_2/4}+\sqrt{2/d}\right).
\end{gathered}
\tag{11}
$$

For an actual physical form vector $\Psi=p+q$, positivity gives the same exact Schur completion as in the color buffer. In particular

$$
\|H_0^{1/2}(p+A_2^{-1}B_2^*q)\|
\le\sqrt{q_H[\Psi]/(1-t)}.
\tag{12}
$$

This uses only form energy. There is no strong Hamiltonian or projected charge-domain assumption.

The inverse has a convergent Neumann expansion with normalized perturbation $T_2=2H_0^{-1/2}P_2\Phi P_2H_0^{-1/2}$, of norm at most $t$. Scalar $H_0$ functions preserve the component variance, and (8) bounds each perturbation step. Thus, with

$$
m_N=\max\left\{0,
\left\lfloor\frac{\ell_2-\ell_1}{\Delta_N}\right\rfloor-1\right\},
\qquad
z_N=\frac{\epsilon_N}{\sqrt{a_0}(1-t)}t^{m_N},
\tag{13}
$$

the first $m_N$ terms cannot connect the exterior source to $P_1=P_v(\ell_1)$. Summing the rest and using (12) proves

$$
\boxed{
\|H_0^{1/2}P_1\Psi\|
\le\sqrt{q_H[\Psi]/(1-t)}+z_N\|\Psi\|,
\qquad z_N\le C e^{-cN}.
}
\tag{14}
$$

All constants are fixed once the actual domain bounds and thresholds are chosen. This is the accepted buffer mechanism with the proved component propagation width, not a new unproved inverse estimate.

## Actual source energy and Schur shell

Suppose the original source map satisfies $\|X\|\le1$, $X^*X\ge aI$ and $q_H[Xf]\le e_N\|f\|^2$, with $e_N=o(h)$. Apply (14) to every column. Since the compressed potential is controlled by (9), the removed mass and its actual native form energy obey

$$
\boxed{
X^*P_1X\le C\eta_N I,
\qquad q_H[P_1Xf]\le C\eta_N\|f\|^2,
\qquad \eta_N=e_N+e^{-2cN}.
}
\tag{15}
$$

The retained source $Y=(I-P_1)X$ therefore has

$$
\boxed{
\|Y\|\le1,\qquad
G_Y:=Y^*Y\ge(a-C\eta_N)I,
\qquad q_H[Yf]\le C'\eta_N\|f\|^2.
}
\tag{16}
$$

The energy estimate uses the triangle inequality for the nonnegative physical form, including the removed form energy in (15). It does not infer energy from norm smallness. There is no additive $O(h)$ term. The actual observation keeps the covariance blocks $P_1XX^*P_1$, $P_1XX^*(I-P_1)$ and their complements; the retained covariance is exactly $(I-P_1)XX^*(I-P_1)$.

An exact Schur reduction retains the energy inequality with coefficient one. For $A_1=P_1HP_1$, $B_1=(I-P_1)HP_1$, and $a_1=a_0-2\beta_{\ell_1}>0$,

$$
\begin{gathered}
H_{{\rm eff},1}=(I-P_1)H(I-P_1)-\Sigma_1\ge0,
\qquad\Sigma_1=B_1A_1^{-1}B_1^*,\qquad
q_{H_{{\rm eff},1}}[Yf]\le e_N\|f\|^2,\\
\boxed{
\Sigma_1=\Pi_{1,N}\Sigma_1\Pi_{1,N},\qquad
0\le\Sigma_1\le\frac{\|B_1\|^2}{a_1}\Pi_{1,N},\qquad
\Pi_{1,N}=\mathbf1_{(\ell_1,\ell_1+\Delta_N]}(\mathscr V_v).
}
\end{gathered}
\tag{17}
$$

The original boundary, bosonic resolvent and all intermediate current interactions remain in $A_1^{-1}$. The shell statement is exact. Its width is not converted into a free form error, and no assertion about its representation multiplicity is made.

## Closing the counterterm premise in the nested-current estimate

The source in (16) has actual component variance bounded below. For the isotropic reference parameter $b>0$, put

$$
T_b=\frac{\mathscr V_v}{4b},\qquad
T_Y=Y^*T_bY,
\qquad
\boxed{T_Y\ge\frac{\ell_1}{4b}G_Y.}
\tag{18}
$$

This closes the lower-counterterm premise left conditional in the nested-current note. Its pointwise uncertainty bound also becomes an additive compressed multiplication estimate:

$$
\boxed{
(I-P_1)\sum_a\left(\sqrt b\,x_v^a+
\frac{J_{v,a}}{2\sqrt b}\right)^2(I-P_1)
\ge\frac{\ell_1}{1300b}(I-P_1).
}
\tag{19}
$$

Here $x_v=\sum_i v_ix_i$, and $v$ is fixed; no moving spatial frame is introduced.

For the first-order square $R_s$ with derivative coefficient $sh$, the accepted bound is $T_Y\le913(R_{s,Y}+s^2K_{v,Y})$. Write $E_N=C'\eta_N$ and $a_Y=a-C\eta_N>0$. The original form and fermion norm give

$$
K_{v,Y}\le K_\star G_Y,
\qquad K_\star=E_N/a_Y+8\sqrt2R,
\qquad
R_{s,Y}\ge\left(\frac1{913}
-\frac{4bs^2K_\star}{\ell_1}\right)T_Y.
\tag{20}
$$

Consequently the explicit sufficient condition and actual source gain are

$$
\boxed{
bs^2\le\frac{\ell_1}{7304K_\star}
\quad\Longrightarrow\quad
R_{s,Y}\ge\frac1{1826}T_Y
\ge\frac{\ell_1}{7304b}G_Y.
}
\tag{21}
$$

For sufficiently large rank, $K_\star\le8\sqrt2R+1$, so the parameters may be fixed independently of $N$. The source has the original $o(h)$ native form scale by (16), rather than an added $O(h)$ allowance. The estimate concerns its shifted component square: the complete Hamiltonian identity still contains $-T_b$, the actual $x_v^T(B_\xi-bI)x_v$, retained kinetic energy and retained Yukawa field. Those terms prevent (21) from being declared a positive full-Hamiltonian gap.

## Scope and provenance

The simultaneous [low-energy spectral deletion](core-low-casimir-spectral-deletion.md) applies to this fixed-direction component buffer. It replaces the exact Schur comparison by the ordinary compressed Hamiltonian after an actual low-energy spectral observation, with quadratic eigenvalue error and relative source-energy error tending to zero. Its heat-capacity upper bound remains unproved.

The new ingredient is the sharp relation between component variance and total color, together with exact propagation in the component variable. It supplies an actual energy-preserving deletion and a Schur correction aligned with the component counterterm. It also turns the previously conditional lower-counterterm premise into a proved statement on a real retained source. The resulting constants do not settle the scalar well or the remaining physical spectrum.

The unit entry was reread in full. Only the own-unit accepted current, representation, physical-form and buffer results were used. This was one focused route with no helpers. No other research unit, forum, AGENTS2.md, old proof, shared metadata or commit was used or changed. The new derivation awaits independent review.
