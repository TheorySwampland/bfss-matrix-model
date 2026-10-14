# The first charge of the negative descendant

## Result

The actual negative descendant constructed in [the preceding batch](core-negative-descendant.md) has a controlled first supercharge row. Every charge has the same explicit Hamiltonian spectral intensity at energy scale $h$. The row retains the joint multiplication constraint. Its double negative-endpoint annihilator tends to zero, while the preceding nonzero charge leakage persists. In particular, the charge does not reach the opposite endpoint at leading order. With a uniform endpoint Gram gap, its new component lies in the one-active-fermion sector.

These conclusions hold for the actual global physical Hamiltonian and its native full Dirichlet realization. The native proof uses interior differential identities and the actual Dirichlet resolvent. It does not assume that a charge has a self-adjoint Dirichlet realization or preserves a Dirichlet spectral interval.

Use the notation and enclosing balanced positive-potential observations from [endpoint stability](core-endpoint-stability.md) and [the negative descendant](core-negative-descendant.md):

$$
h=d^{-1},\qquad s=\sqrt{d/N},\qquad
u\in\operatorname{Ran}\mathbf1_{[0,\varepsilon]}(L),\quad
\|u\|\le1,\quad \varepsilon\le C_0h^{5/3},
\tag{1}
$$

$$
0<x_-\le x\le x_+,\qquad
\nu_y=\sqrt{2s^2v(y)}\ge\nu_0,\qquad
s\|A(y)\|\le K.
\tag{2}
$$

All observations are physical scalar multipliers with compact interior support and enclosing cutoffs whose first derivatives are $O(s)$. Put

$$
\begin{aligned}
a_\beta&=x^{-1}C_\beta-i\nu_y^{-1}T_\beta
       =c(U_\beta),\\
G_\ell&=hJ_\ell-8sI_\ell,\qquad
\ell=\gamma^{pqr},\quad p<q<r,\\
z_\ell&=\chi G_\ell u,\qquad
v_\ell=h^{-1/2}z_\ell,\qquad
w_{\alpha\ell}=h^{-1}Q_\alpha z_\ell,\\
\mathsf A&=L/h,\qquad S_\alpha=Q_\alpha/\sqrt h,\qquad
W=6\nu_y/x,\\
D&=\left(\sum_\beta\|\chi_{\rm out}a_\beta u\|^2\right)^{1/2},
\qquad \tau=\sqrt D+h^{1/6}.
\end{aligned}
\tag{3}
$$

The notation $\mathsf A$ distinguishes the scaled Hamiltonian from the one-particle Yukawa matrix $A(y)$. Assume $D=o(1)$ for the asymptotic assertions. Extend $W$ outside the observations to a bounded positive scalar multiplier with $|\nabla W|\le Cs$. Its values outside the support of the descendants have no effect on the displayed limiting intensities.

For every fixed bounded continuous real function $F$ on $[0,\infty)$ and every $\alpha,\beta$,

$$
\boxed{
\operatorname{Re}\sum_\ell
\langle w_{\alpha\ell},F(L/h)w_{\beta\ell}\rangle
=
672\delta_{\alpha\beta}
\langle u,\chi^2\nu_y^2F(6\nu_y/x)u\rangle+o(1).
}
\tag{4}
$$

The real symmetric Gram is specified; its imaginary antisymmetric part is retained. The additional constraint and channel conclusions are

$$
\boxed{
\sum_{\alpha,\ell}\|\mathscr Cw_{\alpha\ell}\|^2=o(1),
\qquad
\sum_{\alpha,\ell,\beta,\gamma}
\|a_\gamma a_\beta w_{\alpha\ell}\|^2=o(1).
}
\tag{5}
$$

These are fifty-second-batch direct analytic derivations from accepted inputs, pending independent review. No external reference or numerical computation is used.

## Resolvent comparison in the form norm

Let $\mathcal H_{\mathsf A}$ denote the actual physical form space with norm

$$
\|t\|_{\mathcal H_{\mathsf A}}^2
=\|t\|^2+q_L[t]/h.
\tag{6}
$$

The preceding theorem gives, for the fixed eighty-four-component row,

$$
\sum_\ell\|v_\ell\|_{\mathcal H_{\mathsf A}}^2\le C,\qquad
r_\ell=(\mathsf A-W)v_\ell,\qquad
\|(r_\ell)_\ell\|_{\mathcal H_{\mathsf A}'}\le C\tau.
\tag{7}
$$

Write

$$
R=(1+\mathsf A)^{-1},\qquad B=(1+W)^{-1},\qquad
\gamma_h=\sqrt h\,\|\nabla W\|_\infty=O(h^{1/4}).
\tag{8}
$$

The scalar charge product rule implies

$$
\|[\mathsf A,W]\|_{\mathcal H_{\mathsf A}\to
 \mathcal H_{\mathsf A}'}\le C\gamma_h,\qquad
\|[R,W]\|_{L^2\to\mathcal H_{\mathsf A}}\le C\gamma_h.
\tag{9}
$$

Here the second estimate follows from
$[R,W]=-R[\mathsf A,W]R$ and the resolvent map from the form dual to the form space. Both $B$ and any fixed smooth function of $W$ act boundedly on the form space, by the same product rule.

The exact identity

$$
(R-B)v_\ell
=-B[R,W]v_\ell-BRr_\ell
\tag{10}
$$

therefore improves the preceding $L^2$ comparison to

$$
\boxed{
\|((R-B)v_\ell)_\ell\|_{\mathcal H_{\mathsf A}}
\le C(\tau+\gamma_h).
}
\tag{11}
$$

No derivative is applied to $r_\ell$.

## Passing through the true native charge

For the global realization, charge-resolvent commutation and (11) immediately give the corresponding resolvent comparison on $w_{\alpha\ell}=S_\alpha v_\ell$. The following local proof also covers the native Dirichlet realization and is sufficient for both.

Choose a fixed compact interior radial cutoff $\zeta$ equal to one near the descendant support, and another such cutoff $\zeta_1$ equal to one near $\operatorname{supp}\zeta$. The charges are used as actual differential form maps
$S_\alpha:\mathcal H_{\mathsf A}\to L^2$, with

$$
\|S_\alpha f\|^2=q_L[f]/h.
\tag{12}
$$

For $f\in\operatorname{Dom}\mathsf A$, the interior distribution identity $S_\alpha^2f=\mathsf Af$ gives

$$
S_\alpha(\zeta_1S_\alpha f)
=\zeta_1\mathsf Af+[S_\alpha,\zeta_1]S_\alpha f.
\tag{13}
$$

Consequently $\zeta_1S_\alpha R:L^2\to\mathcal H_{\mathsf A}$ is uniformly bounded. One obtains (13) first on smooth interior approximants and then by the local distribution identity and the displayed bound. The compactly supported output belongs to the physical Dirichlet form space.

Since $[\mathsf A,S_\alpha]=0$ as an interior differential identity,

$$
(1+\mathsf A)\zeta S_\alpha Rv_\ell
=S_\alpha v_\ell+[\mathsf A,\zeta]S_\alpha Rv_\ell.
\tag{14}
$$

The last source equals
$[\mathsf A,\zeta](\zeta_1S_\alpha Rv_\ell)$. Its form-dual norm is at most $C\sqrt h\|v_\ell\|$, using the scalar charge commutator and (13). Thus

$$
\|RS_\alpha v_\ell-\zeta S_\alpha Rv_\ell\|_{\mathcal H_{\mathsf A}}
\le C\sqrt h\,\|v_\ell\|.
\tag{15}
$$

Combine this with (11), the support of $Bv_\ell$, and
$\|[S_\alpha,B]\|\le C\gamma_h$:

$$
\boxed{
\|((R-B)w_{\alpha\ell})_\ell\|
\le C(\tau+\gamma_h+\sqrt h).
}
\tag{16}
$$

Also $\|[R,B]\|\le C\gamma_h$. Polynomial telescoping now gives comparison for every continuous function of $R$. Since $B$ stays in a compact subinterval of $(0,1)$, functions supported near $R=0$ show that the charge row has no mass escaping to arbitrarily high scaled energy. Approximation then yields

$$
\boxed{
\|(F(\mathsf A)w_{\alpha\ell}
       -F(W)w_{\alpha\ell})_\ell\|=o(1)
}
\tag{17}
$$

for every fixed bounded continuous $F$ on $[0,\infty)$. In particular, if $[w_-,w_+]$ contains the range of $W$ on the observation, then for every fixed $\eta>0$,

$$
\sum_\ell\|
\mathbf1_{[0,w_--\eta]\cup[w_++\eta,\infty)}(L/h)
w_{\alpha\ell}\|^2=o(1).
\tag{18}
$$

At a negative lower endpoint the first interval is interpreted as empty. This statement does not claim control in a shrinking spectral interval.

## Charge intensity and the real Gram

For a fixed smooth real $g$, the scalar charge product rule gives

$$
\begin{aligned}
\langle S_\alpha v_\ell,g(W)S_\alpha v_\ell\rangle
={}&\operatorname{Re}\langle g(W)v_\ell,\mathsf Av_\ell\rangle\\
&-\operatorname{Re}
\langle[S_\alpha,g(W)]v_\ell,S_\alpha v_\ell\rangle\\
={}&\langle v_\ell,Wg(W)v_\ell\rangle
+O(\tau+\gamma_h)
\end{aligned}
\tag{19}
$$

after summing the fixed row. The error estimate uses (7), the bounded form norm of $g(W)v_\ell$, and the first scalar derivative of $g(W)$. Uniform approximation on the compact range of $W$ extends the identity to continuous $g$.

The preceding weighted intensity states

$$
\sum_\ell\langle v_\ell,f(W)v_\ell\rangle
=112\langle u,\chi^2x\nu_yf(W)u\rangle+o(1).
\tag{20}
$$

Apply (19), (20), and (17), with $f=WF$. The factor $W=6\nu_y/x$ gives the coefficient $672$ in (4). In particular,

$$
\sum_\ell\|w_{\alpha\ell}\|^2
=672\|\chi\nu_yu\|^2+o(1).
\tag{21}
$$

For every real unit vector $\theta\in\mathbb R^{16}$, the actual differential charge $S_\theta=\sum_\alpha\theta_\alpha S_\alpha$ has the same interior square and form identity. Repeating the argument and polarizing $\theta$ proves the real mixed-charge statement (4), including in the native realization.

## The joint constraint survives the charge

The balanced unnormalized commutator estimate from [balanced kinetic control](core-balanced-kinetic.md) implies, for every form vector $t$ supported in the observation,

$$
\|[Q_\alpha,\Phi]t\|
\le Ch\|t\|_{\mathcal H_{\mathsf A}},
\qquad
\|[S_\alpha,\mathscr C]t\|
\le C\sqrt h\|t\|_{\mathcal H_{\mathsf A}}.
\tag{22}
$$

For the first estimate, substitute $\|A(y)\|\le K/s$ and
$q_L[t]=h\,q_{\mathsf A}[t]$ into the unnormalized bound there. The second follows from
$\mathscr C=x^{-1}(\Phi+\nu_y^2)$, the scalar product rule, and bounded first derivatives of $x^{-1}$ and $\nu_y$ on the observation. Both $\Phi$ and $\mathscr C$ are bounded multipliers there. Equation (22) also shows that $\mathscr C$ preserves this local form space with a uniform bound.

Write $T_\alpha=[S_\alpha,\mathscr C]$. Testing (7) against $\mathscr C^2v_\ell$ is legitimate and gives the exact real identity

$$
\begin{aligned}
\operatorname{Re}\langle\mathscr C^2v_\ell,\mathsf Av_\ell\rangle
={}&\|\mathscr Cw_{\alpha\ell}\|^2\\
&+\operatorname{Re}\langle
\mathscr CT_\alpha v_\ell+T_\alpha\mathscr Cv_\ell,
w_{\alpha\ell}\rangle .
\end{aligned}
\tag{23}
$$

Its left side equals
$\langle\mathscr Cv_\ell,W\mathscr Cv_\ell\rangle+
\operatorname{Re}\langle\mathscr C^2v_\ell,r_\ell\rangle$.
The inherited estimate $\sum_\ell\|\mathscr Cv_\ell\|^2\le Ch$ and (22) yield

$$
\boxed{
\sum_\ell\|\mathscr Cw_{\alpha\ell}\|^2
\le C(\tau+\sqrt h).
}
\tag{24}
$$

This does not require a form-energy estimate for the charge image itself.

## The actual leading charge operator

The universal compact estimate from the preceding batch is

$$
\sum_\ell\|G_\ell t\|^2
\le C\bigl(q_L[t]+h\|t\|^2\bigr).
\tag{25}
$$

For an enclosing scalar cutoff $\eta$, the native interior identity
$Q_\alpha^2u=Lu$ gives

$$
\begin{aligned}
q_L[\eta Q_\alpha u]
&=\|Q_\alpha(\eta Q_\alpha u)\|^2\\
&=\|\eta Lu+[Q_\alpha,\eta]Q_\alpha u\|^2\\
&\le C(\varepsilon^2+h^2s^2\varepsilon).
\end{aligned}
\tag{26}
$$

Here $\|Q_\alpha u\|\le\sqrt\varepsilon$ follows from the actual form identity. Compact interior approximation justifies the first equality; no charge spectral invariance is used. Combining (25) and (26) shows
$\|\chi G_\ell Q_\alpha u\|\le C\sqrt{h\varepsilon}$.

Let $\widehat\ell=I_{\rm color}\otimes\ell$. The exact first-order differential operator

$$
\begin{aligned}
\mathcal T_{\ell\alpha}
:=\frac{[Q_\alpha,G_\ell]}h
={}&h\sum_j c(\widehat\ell E_je_\alpha)\partial_j\\
&+i\,c(\widehat\ell Be_\alpha)
+8is\,c(E_{\nabla I_\ell}e_\alpha)
\end{aligned}
\tag{27}
$$

satisfies

$$
\boxed{
w_{\alpha\ell}
=\mathcal T_{\ell\alpha}(\chi u)+\rho_{\alpha\ell},
\qquad
\|(\rho_{\alpha\ell})_{\alpha,\ell}\|
\le C\left(\sqrt{\varepsilon/h}+\sqrt h\,s\right)
=O(h^{1/4}).
}
\tag{28}
$$

The cutoff products follow from the enclosing $G$-row norm $O(\sqrt h)$. The additional replacement of $\chi\mathcal T u$ by $\mathcal T(\chi u)$ costs $O(hs)$ and fits the displayed error.

For fixed $\ell,\alpha$, write

$$
\mathcal T=h\sum_jc(D_j)\partial_j+c(V_0),\qquad
D_j=\widehat\ell E_je_\alpha.
\tag{29}
$$

The vectors $D_j$ are constant and orthonormal. The coefficient $V_0$ is uniformly bounded: $B$ is bounded, and the exact cubic-gradient identity
$\sum_\ell|\nabla I_\ell|^2=14v(y)$ bounds $s\nabla I_\ell$. In particular

$$
\|\mathcal Tt\|\le C(\|h\nabla t\|+\|t\|).
\tag{30}
$$

## Double annihilation and the first active sector

On (2), the endpoint vectors satisfy

$$
\|U_\beta\|\le C,\qquad
\|dU_\beta[X]\|\le C|X|,\qquad
\sum_j\|\partial_jU_\beta\|^2\le Cd.
\tag{31}
$$

These follow from $U_\beta=x^{-1}Ee_\beta-i\nu_y^{-1}Be_\beta$, the positive lower bound for $\nu_y$, and the balanced derivative estimate $\|dB[X]\|\le C|X|$.

For $t=\chi u$, the actual endpoint IMS estimate and the bounded potential imply

$$
\eta_a^2:=
\sum_\beta\bigl(\|a_\beta t\|^2+
\|h\nabla(a_\beta t)\|^2\bigr)=o(1),
\qquad
\eta_a\le C(D+\sqrt{hD}+hs).
\tag{32}
$$

Indeed $q_L[a_\beta t]\le C(h+\varepsilon)D+Ch^2s^2$, while
$\|h\nabla(a_\beta t)\|^2\le
q_L[a_\beta t]+C\|a_\beta t\|^2$ on the balanced support.

The anticommutator $\mathcal S_\beta=\{a_\beta,\mathcal T\}$ is

$$
\begin{aligned}
\mathcal S_\beta
&=2hX_\beta\cdot\nabla
+h\sum_jc(D_j)c(\partial_jU_\beta)
+2\langle U_\beta,V_0\rangle,\\
(X_\beta)_j&=\langle U_\beta,D_j\rangle.
\end{aligned}
\tag{33}
$$

The vector field $X_\beta$ is uniformly bounded. The multiplication row is also uniformly bounded, since $hd=1$ and (31) controls its sum. More precisely,

$$
\begin{aligned}
[a_\gamma,\mathcal S_\beta]
=2h\,c\left(
dU_\beta[X_\gamma]-dU_\gamma[X_\beta]
-\sum_j\langle U_\gamma,\partial_jU_\beta\rangle D_j
\right),
\qquad
\|[a_\gamma,\mathcal S_\beta]\|\le Ch.
\end{aligned}
\tag{34}
$$

The last vector has bounded norm by the directional derivative bound in (31) and orthonormality of the $D_j$. The Clifford coefficient pairing is complex bilinear; the estimates use the associated Hermitian norms.

Now use the exact algebraic identity

$$
a_\gamma a_\beta\mathcal T
=\mathcal T a_\gamma a_\beta
-\mathcal S_\gamma a_\beta
+\mathcal S_\beta a_\gamma
+[a_\gamma,\mathcal S_\beta].
\tag{35}
$$

Equations (30)--(34), together with the differentiated product
$h\nabla(a_\gamma a_\beta t)$, bound every term on the right by
$C\eta_a+Ch$. With (28), this proves the quantitative version of (5):

$$
\boxed{
\left(\sum_{\alpha,\ell,\beta,\gamma}
\|a_\gamma a_\beta w_{\alpha\ell}\|^2\right)^{1/2}
\le C(D+h^{1/4})=o(1).
}
\tag{36}
$$

This statement uses no endpoint projection regularity and no lower bound on the endpoint Gram matrix.

There is a uniform consequence even when that matrix degenerates. Write
$H=I+iM$ for the negative annihilators, with eigenvalues
$0\le\lambda_j\le2$. The skew frame matrix has

$$
\sum_j\lambda_j=16,\qquad
\sum_j\lambda_j^2\le32.
\tag{37}
$$

In the canonical nonzero modes, $a=2\sqrt H\,b$. Thus

$$
\sum_{\beta,\gamma}
(a_\gamma a_\beta)^*(a_\gamma a_\beta)
=16\left[
\left(\sum_j\lambda_j n_j\right)^2
-\sum_j\lambda_j^2n_j
\right].
\tag{38}
$$

The opposite endpoint $P_+$ fills all nonzero modes, so the right side is at least
$16(256-32)=3584$ there. It is positive and commutes with this endpoint projection. Consequently

$$
\boxed{
\sum_{\alpha,\ell}\|P_+w_{\alpha\ell}\|^2=o(1).
}
\tag{39}
$$

If additionally $\|M\|\le1-\gamma_0$ on the observation, then every $\lambda_j\ge\gamma_0$. Equation (38) bounds the projection to two or more active occupations uniformly below, giving

$$
\sum_{\alpha,\ell}
\|P_{\ge2}w_{\alpha\ell}\|^2=o(1).
\tag{40}
$$

The nonzero first-charge leakage proved in the preceding batch applies with the squared observation used there. Under nonvanishing inner mass, it gives
$\sum\|a_\beta w_{\alpha\ell}\|^2\ge c>0$ for that row. The vacuum component is killed by $a_\beta$, while (40) suppresses higher occupation. Hence the one-active-fermion component has a nonzero aggregate norm. Without the Gram gap, (36) and (39) are the valid uniform statements; no unweighted one-occupation decomposition is claimed.

## The retained second-charge source

The first row has an exact symmetric source identity in the actual form dual:

$$
\boxed{
S_\beta w_{\alpha\ell}+S_\alpha w_{\beta\ell}
=2\delta_{\alpha\beta}(Wv_\ell+r_\ell).
}
\tag{41}
$$

It follows from the interior superalgebra and compact support. Equivalently, for every physical form test $t$,

$$
\langle S_\beta t,w_{\alpha\ell}\rangle+
\langle S_\alpha t,w_{\beta\ell}\rangle
=2\delta_{\alpha\beta}\langle t,Wv_\ell\rangle
+O(\tau)\|t\|_{\mathcal H_{\mathsf A}}.
\tag{42}
$$

The individual second charges are asserted only in the form dual. The antisymmetric second-charge component has not been removed, and no charge-image form-energy bound is inferred from (41).

The resulting first-stage system has the original negative descendant, sixteen actual charge rows with known order-$h$ spectral intensity, vanishing joint constraint, suppressed weighted double occupation, and the explicit nonzero source $Wv_\ell$. It explains why the first charge does not feed the excluded positive endpoint. It does not exclude the negative branch or construct an original mass-window state.

## Fifty-third-batch continuation

The [finite native hierarchy](core-negative-iterated-charge.md) iterates actual spectrally regularized interior charges while retaining form control, the variable-energy residual, joint constraint and every antisymmetric word. Strong adjacent Clifford relations and the propagated occupation filtration extend the first-charge result here. They do not identify the top word with highest active occupation or exclude the negative branch.
