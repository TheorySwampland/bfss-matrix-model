# Actual positive-endpoint exclusion

## Result

The positive endpoint cannot approximate a nonvanishing part of an actual mass-scale packet on a balanced, positive-potential interior region. This statement uses the packet's existing joint multiplication constraint and closes the differentiated-endpoint-error premise from [the preceding endpoint theorem](core-endpoint-kernel.md). It requires no small cross-pair bracket, no special Pauli configuration, and no claim that an endpoint projection preserves a Hamiltonian domain.

Let $L\ge0$ be the actual global physical BFSS operator or its native full Dirichlet realization, and set

$$
u\in\operatorname{Ran}\mathbf1_{[0,\varepsilon]}(L),
\qquad \|u\|\le1,
\qquad \varepsilon\le C_0h^{5/3},
\qquad h=d^{-1},\quad d=N^2-1,
\quad s=\sqrt{d/N},\quad\delta=hs.
\tag{1}
$$

Use Cartesian coordinates $y=xn$ and the accepted coefficient maps

$$
C_\alpha(y)=c(E(y)e_\alpha),\qquad
T_\alpha(y)=c(B(y)e_\alpha),\qquad
\nu_y=\sqrt{2s^2v(y)}=x^2\sqrt{2V(n)},
\qquad \mu_y=\|A(y)\|.
\tag{2}
$$

All scalar cutoffs below have compact support inside the physical configuration domain. On their enclosing region assume

$$
0<x_-\le x\le x_+,
\qquad \nu_y\ge\nu_0>0,
\qquad s\mu_y\le K.
\tag{3}
$$

The normalized endpoint annihilators and the actual joint constraint are

$$
a_{\sigma,\beta}=x^{-1}C_\beta+i\sigma\nu_y^{-1}T_\beta,
\qquad \sigma=\pm1,
\qquad \mathscr C=f+2x^3V,
\qquad \Phi=xf=x\mathscr C-\nu_y^2.
\tag{4}
$$

Choose nested real scalar cutoffs $0\le\theta_j\le1$, $j=0,1,2,3$, with $\theta_{j+1}=1$ near $\operatorname{supp}\theta_j$, and an additional enclosing cutoff when needed for local form estimates. They are physical gauge-invariant multipliers, satisfy $|\nabla\theta_j|\le Cs$, and stay in a region of the form (3). Define

$$
D=\left(\sum_{\beta=1}^{16}
\|\theta_3a_{+,\beta}u\|^2\right)^{1/2},
\qquad Y=\|\theta_0\mathscr C u\|.
\tag{5}
$$

Then the following quantitative estimate holds, with constants independent of $N$:

$$
\boxed{
\|\theta_0u\|^2\le C\bigl(D+h^{1/3}+Y^2\bigr).
}
\tag{6}
$$

The accepted [configuration-frequency constraint](core-configuration-frequency.md) supplies $Y=O(\sqrt h)$ for the usual balanced scalar observations. The previously established compact constraint $Y=O(h^{7/16})$ also suffices. Thus a fixed nonzero observed norm forces a fixed nonzero positive-endpoint defect on the enclosing observation. In particular, $D=o(1)$ and $Y=o(1)$ imply $\|\theta_0u\|=o(1)$.

The enclosing observation is part of the theorem: it is not asserted that an arbitrary tiny endpoint component of a packet controls its own enclosing annulus. Nor does (6) show that either endpoint, or the balanced region itself, captures a positive probability. The negative sign leads to a shifted operator with the opposite sign and is not excluded by this argument.

These are fiftieth-batch direct analytic derivations, pending independent review. The only prior inputs are the accepted actual packet, Gauss, balanced active-derivative, and joint-constraint estimates. No external source or numerical calculation is used. A separate fixed-model construction below also proves that the complete-fiber gap from the preceding batch is bounded above uniformly in rank; a large gap must therefore involve an additional energy constraint.

## Closing the charge-form defect

Write $q_L[z]=\|L^{1/2}z\|^2$. On a compact physical form vector, each actual charge satisfies $\|Q_\alpha z\|^2=q_L[z]$. This is used only in the compact interior form domain; it does not assert that a Dirichlet charge is self-adjoint or preserves the spectral range.

The normalized endpoint multiplier has a small commutator on a balanced low-form vector:

$$
\boxed{
\|[L,a_{\sigma,\beta}]z\|\le Ch
\quad\text{if}\quad
\|z\|\le1,\quad q_L[z]\le Ch,
\quad \operatorname{supp}z\subset\Omega_N\text{ satisfying (3)}.
}
\tag{7}
$$

Here the commutator is first interpreted distributionally; its explicit first-order expression has the stated $L^2$ bound. No second-order domain membership of $a_{\sigma,\beta}z$ is assumed in order to prove that bound.

The useful unnormalized identities are

$$
\begin{aligned}
[L,C_\beta]&=-2ihQ_\beta+6ihT_\beta,\\
[L,T_\beta]&=2hs(P_{A,\beta}+\mathcal G_\beta)
-2i\delta c(ABe_\beta),\\
\mathcal G_\beta&=h\sum_jc(G_je_\beta)\partial_{y_j},
\qquad G_{(i,a)}=[e_a,y_i]I_{16}.
\end{aligned}
\tag{8}
$$

The second identity uses $\Delta B=0$ and

$$
\partial_jB=-s(AE_j+G_j).
\tag{9}
$$

The actual physical Gauss estimate gives $\|\mathcal G_\beta z\|\le Cs^{-1}$, and the unnormalized estimate in [balanced kinetic control](core-balanced-kinetic.md) gives $\|P_{A,\beta}z\|\le Cs^{-1}$ under the hypotheses of (7). It is important to use that unnormalized estimate when $\|z\|$ is small; a relative form-energy bound is not inferred. Since $\|B\|=\nu_y\le Kx/2$ and $\mu_y\le K/s$, the last term in (8) is also $O(h)$. Therefore both unnormalized commutators in (8) have $O(h)$ norm on $z$.

Scalar normalization does not lose this scale. On (3),

$$
|\nabla\nu_y|\le s\mu_y\le K,
\qquad
\Delta\nu_y^{-1}
=-16d x^2\nu_y^{-3}
+3\nu_y^{-3}|\nabla\nu_y|^2,
\qquad
\Delta x^{-1}=-(9d-3)x^{-3}.
\tag{10}
$$

In particular the first scalar derivatives are bounded and the second scalar derivatives in (10) are $O(d)$. These formulas follow from $\Delta v=16Nx^2$ and $s^2N=d$. For a coefficient direction $X$, (9) and the accepted adjoint bound imply

$$
\|dB[X]\|\le7s\mu_y|X|\le7K|X|.
\tag{11}
$$

The compact ordinary kinetic bound gives $\|h\nabla z\|\le C$. In the product expansion of $[L,x^{-1}C_\beta]$ and $[L,\nu_y^{-1}T_\beta]$, the scalar Laplacians therefore cost $h^2d=O(h)$; scalar first derivatives acting on $z$ cost $h\|h\nabla z\|=O(h)$; and their contractions with $dB$ are controlled by (11). Together with (8), these bounds prove (7).

For an actual packet, one can apply (7) with scalar IMS rather than a second-order cutoff estimate. Let $w$ be a scalar cutoff supported in (3), and let $\zeta=1$ near its support with the same type of support and $|\nabla\zeta|\le Cs$. Scalar IMS gives

$$
q_L[\zeta u]
=\operatorname{Re}\langle\zeta^2u,Lu\rangle
+h^2\|\nabla\zeta\,u\|^2
\le C(\varepsilon+h^2s^2)\le Ch.
\tag{12}
$$

Locality of the first-order expression in (7) then gives $\|w[L,a_{\sigma,\beta}]u\|\le Ch$. Put

$$
D_w=\left(\sum_\beta\|w a_{\sigma,\beta}u\|^2\right)^{1/2},
\qquad
E_w=h^2\sum_\beta\||\nabla w|a_{\sigma,\beta}u\|^2.
\tag{13}
$$

Applying scalar IMS to $a_{\sigma,\beta}u$ and using $L(a u)=aLu+[L,a]u$ in the weak sense yields

$$
\sum_\beta q_L[w a_{\sigma,\beta}u]
\le C(h+\varepsilon)D_w+E_w.
\tag{14}
$$

The bounded Clifford norm $\|a_{\sigma,\beta}\|\le2$ implies $E_w\le Ch^2s^2=O(h^{3/2})$ when $|\nabla w|\le Cs$. Thus $D_w=o(1)$ gives

$$
\sum_{\alpha,\beta}
\|Q_\alpha(w a_{\sigma,\beta}u)\|^2=o(h).
\tag{15}
$$

This closes the differentiated endpoint error for either sign on actual packets. If a sharper cutoff with $|\nabla w|=O(h^{-1/2})$ is chosen instead, the explicit transition term $E_w$ in (14) must be retained; endpoint smallness on that transition then suffices. No second derivative of the scalar cutoff is needed in (12)--(15).

## A resolvent identity for all three-forms

Use every triple $1\le p<q<r\le9$, not just the thirty-two triples from the Pauli configuration. There are eighty-four. Let

$$
\ell=\gamma^{pqr},\qquad
J_\ell=\mathcal J(I_{\rm color}\otimes\ell),
\qquad
I_\ell(y)=\langle y_p,[y_q,y_r]\rangle,
\qquad
G_\ell=hJ_\ell-8sI_\ell(y).
\tag{16}
$$

Each $G_\ell$ is a Hermitian multiplication operator preserving the physical gauge constraint. Its operator norm on (3) is bounded independently of $N$: $h\|J_\ell\|=O(hd)=O(1)$, and $s|I_\ell|\le Cx\nu_y=O(1)$. Its scalar derivative part also obeys a uniform bound there. The cubic polynomial $I_\ell$ is harmonic, since its three spatial indices are distinct.

Two full, uncompressed Clifford contractions give

$$
\begin{aligned}
\sum_{\alpha,\beta}\ell_{\beta\alpha}
\{C_\beta,Q_\alpha\}
&=12hJ_\ell-96sI_\ell=12G_\ell,\\
\sum_{\alpha,\beta}\ell_{\beta\alpha}
\{T_\beta,Q_\alpha\}
&=4i[J_\ell,\Phi]
-32ihs\nabla I_\ell\cdot\nabla
=\frac{2i}{h}[G_\ell,L].
\end{aligned}
\tag{17}
$$

To obtain the first identity, the kinetic contraction uses $\sum_i\gamma^i\ell\gamma^i=-3\ell$, while the potential contraction is the cubic scalar $-96sI_\ell$. In the second, (9) combines the potential-frame and Gauss terms into the full quadratic commutator; its scalar first-order part is the displayed gradient of $I_\ell$. The last equality follows from

$$
[G_\ell,L]
=2h[J_\ell,\Phi]
-16h^2s\nabla I_\ell\cdot\nabla,
\tag{18}
$$

using $\Delta I_\ell=0$. These identities keep all color and angular directions.

Put $\kappa=x/\nu_y>0$ and define the actual endpoint defect contraction

$$
\mathcal D_{\sigma,\ell}
=\sum_{\alpha,\beta}\ell_{\beta\alpha}
\{x a_{\sigma,\beta},Q_\alpha\}.
\tag{19}
$$

Because $x a_{\sigma,\beta}=C_\beta+i\sigma\kappa T_\beta$, (17) gives the exact differential identity

$$
\mathcal D_{\sigma,\ell}
=12G_\ell-\frac{2\sigma\kappa}{h}[G_\ell,L]
+R_{\sigma,\ell},
\qquad
R_{\sigma,\ell}
=\sigma h\sum_{\alpha,\beta}\ell_{\beta\alpha}
c(E_{\nabla\kappa}e_\alpha)c(Be_\beta).
\tag{20}
$$

All normalization derivatives and the finite index contraction are bounded on (3), so $\|R_{\sigma,\ell}\|\le Ch$. Rearranging with the indicated left multiplication, without commuting $L$ past $\kappa$, yields

$$
\boxed{
\left(L+\frac{6\sigma h}{\kappa}\right)G_\ell u
=G_\ell Lu
+\frac{\sigma h}{2\kappa}
(\mathcal D_{\sigma,\ell}-R_{\sigma,\ell})u.
}
\tag{21}
$$

For $\sigma=+1$, the scalar shift is uniformly positive and of order $h$. This ordering is the reason a geometric error such as $\beta h\nabla u$ need not be estimated separately.

## Local energy propagation

The contracted source in (21) is controlled by the just-proved actual defect estimate. Expanding the anticommutator in (19), applying (14) also with the scalar factor $x$, and using $\|Q_\alpha u\|\le\sqrt\varepsilon$ gives

$$
\sum_\ell\|\theta_j\mathcal D_{\sigma,\ell}u\|^2
\le C\bigl(\varepsilon+hD+h^2s^2\bigr),
\qquad j=0,1,2.
\tag{22}
$$

The first-order product-rule errors cost $Chs$ in norm. All index sets here are fixed; (22) does not grow with the color dimension.

For the positive sign define

$$
b_j^2=\sum_\ell\|\theta_jG_\ell u\|^2,
\qquad e_j=\sum_\ell q_L[\theta_jG_\ell u].
\tag{23}
$$

Pair (21) with $\theta_j^2G_\ell u$ and use scalar IMS. Since $\kappa$ is bounded above and below on (3),

$$
e_j+chb_j^2
\le C\varepsilon b_j
+Chb_j\left(\sum_\ell\|\theta_j\mathcal D_{+,\ell}u\|^2\right)^{1/2}
+Ch^2b_j
+Ch^2s^2b_{j+1}^2.
\tag{24}
$$

The last term is exactly the scalar IMS collar error. This avoids applying $L$ to a cutoff packet and trying to discard its first-derivative source. After absorption, (22) and (1) imply

$$
b_j^2+h^{-1}e_j
\le C\left(hD+h^{4/3}+h^{3/2}+h^{1/2}b_{j+1}^2\right).
\tag{25}
$$

Here $(\varepsilon/h)^2=O(h^{4/3})$ and $hs^2=O(h^{1/2})$. The uniform local bound on $G_\ell$ gives $b_3=O(1)$. Three iterations of (25) therefore yield

$$
\boxed{
b_0^2\le Ch\bigl(D+h^{1/3}\bigr),
\qquad
e_0\le Ch^2\bigl(D+h^{1/3}\bigr).
}
\tag{26}
$$

In particular a vanishing endpoint norm defect gives both $\theta_0G_\ell u=o(\sqrt h)$ and the actual form energy $e_0=o(h^2)$. This use of nested cutoffs is compatible with $O(s)$ derivatives and requires no second derivative of a frequency cutoff.

## The joint constraint gives the contradiction

The sum over all eighty-four triples is essential to the next isotropic identity. A grade-three matrix $\ell$ commutes with $\gamma^i$ when the triple contains $i$ and anticommutes otherwise. Exactly $\binom83=56$ triples omit each fixed $i$. Therefore

$$
\sum_\ell[\ell,[\ell,A]]=-224A,
\qquad
\sum_\ell[J_\ell,[J_\ell,\Phi]]=224\Phi.
\tag{27}
$$

The second equality uses $[\mathcal J(C),\mathcal J(A)]=-i\mathcal J([C,A])$. It holds at every configuration.

For the Hermitian multiplier $F_\ell=\theta_0G_\ell$, its first derivative commutes with $F_\ell$, because $J_\ell$ is constant and the other part of $G_\ell$ is scalar. The exact matrix multiplier identity consequently gives

$$
\begin{aligned}
\sum_\ell q_L[F_\ell u]
={}&\operatorname{Re}
\left\langle\theta_0^2\sum_\ell G_\ell^2u,Lu\right\rangle
+h^2\sum_{j,\ell}\|(\partial_jF_\ell)u\|^2\\
&-h^2\left\langle\theta_0u,
\sum_\ell[J_\ell,[J_\ell,\Phi]]\theta_0u\right\rangle.
\end{aligned}
\tag{28}
$$

The nonnegative derivative term includes every scalar cutoff derivative and every cubic-gradient contribution. None is estimated as a potentially large separate geometric error. The potential factor is $2\Phi$ in $L$, which accounts for the coefficient of the final term in (28).

Let $n_0=\|\theta_0u\|$. Since $\Phi=x\mathscr C-\nu_y^2$, (27)--(28) imply

$$
e_0\ge224h^2\nu_0^2n_0^2
-Ch^2n_0Y-C\varepsilon b_0.
\tag{29}
$$

The last source uses the uniform operator bound for $G_\ell$ on the cutoff support. Combining (26) and (29), and writing $\Xi=D+h^{1/3}$, gives

$$
n_0^2
\le C\left(\Xi+n_0Y+h^{1/6}\sqrt\Xi\right)
\le C\left(D+h^{1/3}+Y^2\right).
\tag{30}
$$

Young's inequality was used in the final step. This proves (6) for the actual global and native Dirichlet packets. All multipliers inserted into form identities have compact interior support, so neither a Dirichlet charge-domain preservation nor a boundary extension of the packet is used.

## Why the complete-fiber gap cannot grow quadratically

There is a complementary limitation on the previous complete-fiber quantity

$$
\lambda_{N,\sigma}
=\min\operatorname{spec}\sum_C
(P_\sigma K_CP_\sigma)^*(P_\sigma K_CP_\sigma)
\tag{31}
$$

at the four-block configuration. The fixed-model decomposition permits an exact uniform upper bound

$$
\boxed{\lambda_{N,\sigma}\le C_\sigma\qquad(\sigma=\pm1).}
\tag{32}
$$

It does not contradict the positive-endpoint theorem, because the vectors giving (32) have Yukawa norm $O(h)$ and fail the negative Yukawa constraint required of an observed actual packet.

Refine the accepted real residual one-particle decomposition to

$$
V_{\rm res}\cong
(\mathbb R^{16})^{\oplus(4k^2-1)}
\oplus\bigoplus_{a=1}^4(\mathbb R^{48}_a)^{\oplus(k^2-1)}
\oplus\bigoplus_{a<b}(\mathbb R^{64}_{ab})^{\oplus2k^2}
\oplus\mathbb R^{160}.
\tag{33}
$$

The $64$ in (33) is a real dimension. The off-diagonal color space $\operatorname{Mat}_2(\mathbb C)$ under the two Pauli $SU(2)$ actions splits into two equivalent real four-dimensional models,

$$
\operatorname{Mat}_2(\mathbb C)=\mathbb H\oplus i\mathbb H,
\qquad
\mathbb H=\{B:J\overline B J^{-1}=B\},
\qquad J=i\sigma_2.
\tag{34}
$$

Tensoring with the sixteen real fermion coordinates and counting the $k^2$ matrix entries gives the two copies in (33). The one-particle matrices $\widehat A=(s/\nu_N)A$ and $D_C$ on each displayed model are fixed as $k$ varies.

For two identical real models $U\oplus U$, choose the Gaussian vector $\Omega$ defined by

$$
\bigl(c(v,0)+ic(0,v)\bigr)\Omega=0
\qquad(v\in U).
\tag{35}
$$

The diagonal action preserves this complex polarization and has complex trace zero. Hence

$$
\mathcal J(D\oplus D)\Omega=0
\qquad(D\in\mathfrak{so}(U,\mathbb C)).
\tag{36}
$$

This kills the paired contribution from every $D_C$, its adjoint, and $\widehat A$. Pair all identical summands in (33). Only the following coefficient space remains unpaired:

$$
V_{\rm red}=\mathbb R^{16}
\oplus\bigoplus_{a=1}^4(\mathbb R^{48}_a)^{\oplus\epsilon_k}
\oplus\mathbb R^{160},
\qquad \epsilon_k=(k^2-1)\bmod2.
\tag{37}
$$

Its real dimension is $176$ for odd $k$ and $368$ for even $k$. Tensoring its Clifford module with the paired vectors gives an isometric embedding $U_k$ into the full residual module. The scalar terms $\kappa_{\sigma,C}$ in the endpoint compression arise only from the fixed active thirty-two-dimensional space, so

$$
(P_\sigma K_CP_\sigma)U_k
=U_kK^{\rm red}_{\epsilon_k,\sigma,C},
\tag{38}
$$

where all operators on the right are fixed finite-dimensional matrices. The same relation holds for the adjoints. Thus the complete square sum contains the fixed reduced spectrum, proving (32). Both residual parities can be retained by choosing the corresponding parity in the unpaired module. Increasing $k$ by two adds only even numbers of every repeated model, giving the additional exact comparison

$$
\lambda_{8(k+2),\sigma}\le\lambda_{8k,\sigma}.
\tag{39}
$$

The compressed Yukawa operator has the form

$$
f_\sigma
=h\nu_N\left[\mathcal J(\widehat A_\perp)+c_\sigma I\right],
\tag{40}
$$

where $c_\sigma$ is fixed. Equation (36) kills its paired part, so $\|f_\sigma U_k\|\le Ch$. The full Yukawa operator has an additional active coupling of norm $O(h)$ and therefore obeys the same bound on these vectors. These are not vectors in a fixed negative Yukawa band. Their invariance under the physical stabilizer is also not asserted; (32) concerns exactly the full-fiber minimum in (31).

The polynomial lower bound from the preceding batch and (32) are compatible. A mass-scale negative-branch argument must use an actual energy or joint-constraint condition, rather than seek an unconditional $N^2$ lower bound for (31). The positive-sign resolvent proof above supplies precisely such an actual-packet mechanism. For the negative sign, (21) contains $L-6h/\kappa$ and no analogous positive local-energy estimate has been obtained.

## The negative branch has an actual outgoing descendant

The opposite sign nevertheless gives a quantitative constraint on an actual packet. Retain the region, cutoff nesting, and packet assumptions above, and now define

$$
D_-=\left(\sum_\beta\|\theta_3a_{-,\beta}u\|^2\right)^{1/2},
\qquad
\tau=\sqrt{D_-}+h^{1/6},
\qquad
W(y)=\frac6{\kappa(y)}=\frac{6\nu_y}{x}.
\tag{41}
$$

The symbol $W$ in this section is a positive scalar multiplier, not the active coefficient space used in the preceding fixed-model construction. On (3), $0<w_-\le W\le w_+<\infty$ and $|\nabla W|\le C$. Define the actual descendant row

$$
z_\ell=\theta_0G_\ell u,\qquad
w_\ell=Wz_\ell,
\qquad \ell\in\{\gamma^{pqr}:p<q<r\}.
\tag{42}
$$

First, without any endpoint smallness assumption, these compact physical images obey

$$
\sum_\ell\|z_\ell\|^2\le Ch,
\qquad
\sum_\ell q_L[z_\ell]\le Ch^2,
\qquad
\sum_\ell q_L[w_\ell]\le Ch^2.
\tag{43}
$$

To prove the norm bound, apply scalar IMS directly to $C_\beta u$. The first identity in (8), the compact bound on $T_\beta$, and the actual packet charge norm give

$$
\sum_\beta q_L[\theta_jC_\beta u]\le Ch.
\tag{44}
$$

The first identity in (17), with its scalar product-rule terms, then gives $\sum_\ell\|\theta_jG_\ell u\|^2\le Ch$ for every required cutoff, including the enclosing ones. In (28) with $\theta_0$ replaced by such a cutoff, the spectral source is at most $C\varepsilon\sqrt h$, the potential term is $O(h^2)$, and

$$
h^2\sum_{j,\ell}\|(\partial_j(\theta G_\ell))u\|^2
\le Ch^2+Ch^2s^2
\sum_\ell\|\theta_{\rm out}G_\ell u\|^2
\le Ch^2.
\tag{45}
$$

Here $\nabla G_\ell=-8s\nabla I_\ell$ is scalar and uniformly bounded on (3); the enclosing cutoff equals one on the support of $\nabla\theta$. This proves the second estimate in (43). Finally, the charge product rule for the bounded scalar multiplier $W$, with its bounded first derivative, proves the third. No descendant is asserted to lie in the original spectral interval.

For a physical form vector $v$, use the scaled graph norm

$$
\|v\|_{h,L}^2=\|v\|^2+h^{-1}q_L[v],
\qquad
\|\mathcal R\|_{-h,L}
=\sup_{v\ne0}
\frac{|\langle v,\mathcal R\rangle|}{\|v\|_{h,L}},
\tag{46}
$$

and use its direct-sum version for rows. Extending $W$ as any bounded scalar multiplier outside the support of $z_\ell$ does not change the following weak residual:

$$
\boxed{
\left\|\bigl((L-hW)z_\ell\bigr)_\ell\right\|_{-h,L}
\le Ch^{3/2}\tau.
}
\tag{47}
$$

The exact source retained in (47) is

$$
\begin{aligned}
(L-hW)z_\ell
={}&\theta_0G_\ell Lu
-\frac{h\theta_0}{2\kappa}
(\mathcal D_{-,\ell}-R_{-,\ell})u\\
&+[L,\theta_0]G_\ell u.
\end{aligned}
\tag{48}
$$

Thus the variable coefficient $W$ remains in its actual position; it has not been commuted through $L$ or replaced by a constant energy. The first two terms on the right have row $L^2$ norm at most

$$
C\left(\varepsilon
+h\sqrt{\varepsilon+hD_-+h^2s^2}+h^2\right).
$$

Only first derivatives of $\theta_0$ are needed for the last term. Fix one actual charge $Q_\alpha$ and let $B_\theta=[Q_\alpha,\theta_0]$. The formal identity

$$
[L,\theta_0]=Q_\alpha B_\theta+B_\theta Q_\alpha
$$

is used weakly on the physical interior. Insert an enclosing cutoff $\eta=1$ near $\operatorname{supp}\nabla\theta_0$. For every physical form test vector,

$$
\begin{aligned}
\left|\langle v,[L,\theta_0]G_\ell u\rangle\right|
&\le Chs\left(
\sqrt{q_L[v]}\,\|\eta G_\ell u\|
+\|v\|\sqrt{q_L[\eta G_\ell u]}
\right)\\
&\le Ch^2s\,\|v\|_{h,L}.
\end{aligned}
$$

The second line uses (43) on the enclosing cutoff. Consequently this collar source is $O(h^{7/4})$ in the dual norm, rather than an uncontrolled second-order cutoff term. Since $\varepsilon=O(h^{5/3})$ and $h^2s=O(h^{7/4})$, the preceding source bounds prove (47). The same argument works for the native Dirichlet form: all coefficient commutators are supported in the interior, and no self-adjoint Dirichlet charge is introduced.

The negative-sign local energy identity from (21) also gives

$$
\left|
\sum_\ell q_L[z_\ell]
-h\sum_\ell\langle z_\ell,Wz_\ell\rangle
\right|
\le Ch^2\tau.
\tag{49}
$$

Indeed its three source terms are bounded using (43), (22) with $D_-$, and $h^2s^2\sum_\ell\|\theta_1G_\ell u\|^2=O(h^{5/2})$. Combining (49) with the lower bound (29) gives the nontrivial norm estimate

$$
\boxed{
\sum_\ell\|z_\ell\|^2
\ge ch\|\theta_0u\|^2
-Ch\bigl(\|\theta_0u\|Y+\tau\bigr).
}
\tag{50}
$$

In particular, if $\|\theta_0u\|\ge b_0>0$, $D_-=o(1)$, and $Y=o(1)$, then both descendant rows $(z_\ell)_\ell$ and $(w_\ell)_\ell$ have squared norm comparable to $h$. Their form energies have upper bound $Ch^2$, and (49) gives an order-$h^2$ lower bound for the $z$ row. This is an actual outgoing energy scale, not a mass-window invariance statement.

There is also a precise spectral interpretation for the weighted row $w_\ell=Wz_\ell$. Let $\Pi_\lambda=\mathbf1_{[0,\lambda]}(L)$. Testing (47) against $\operatorname{Ran}\Pi_\lambda$ gives

$$
\boxed{
\left(\sum_\ell\|\Pi_\lambda w_\ell\|^2\right)^{1/2}
\le C\sqrt h\left[
\frac{\lambda}{h}
+\tau\sqrt{1+\frac{\lambda}{h}}
\right].
}
\tag{51}
$$

The proof uses $h\Pi_\lambda w_\ell=\Pi_\lambda Lz_\ell-\Pi_\lambda\mathcal R_\ell$ in the form-dual sense, $\|\Pi_\lambda Lz_\ell\|\le\lambda\|z_\ell\|$, and the graph-norm bound $\|v\|_{h,L}\le\sqrt{1+\lambda/h}\|v\|$ on this true spectral subspace. It does not commute $W$ with $\Pi_\lambda$. The form bound in (43) separately gives

$$
\sum_\ell
\|\mathbf1_{(Ah,\infty)}(L)w_\ell\|^2
\le\frac{Ch}{A}.
\tag{52}
$$

Under the nonvanishing observation and vanishing-defect assumptions of (50), division by the actual row norm is now justified. For fixed $a>0$ and $A>1$, the fraction of the weighted row outside $[ah,Ah]$ is at most $C_{b_0}(a^2+A^{-1}+\tau^2(1+a))$ for sufficiently large rank. Taking small $a$, large $A$, and then the packet limit gives relative capture at scale $h$. This claim applies to the weighted descendant with its proved norm lower bound. It is not a relative capture assertion for a possibly tiny mean or an approximation by an eigenvector at a single energy.

## Fifty-first-batch continuation

The [negative-descendant theorem](core-negative-descendant.md) proves endpoint and joint-constraint inheritance after normalization by $\sqrt h$, the exact aggregate energy coefficient $672$, and the spectral pushforward intensity with weight $112\chi^2x\nu_y$ under the variable energy $6\nu_y/x$. A separate Hermitian pairing forces a nonzero fraction of the descendant's charge energy outside the negative endpoint. Thus inherited norm constraints do not justify iterating the mass-window argument. Negative-endpoint exclusion remains open.
