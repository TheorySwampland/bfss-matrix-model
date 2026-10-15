# Radial vacuum and angular source on the negative branch

## Result

The actual negative-endpoint condition determines a conditional radial ground profile. It also isolates the nonvanishing fermion-spin source in the intermediate angular response. Both conclusions retain the complete physical Yukawa operator.

Use the accepted compact balanced observation $t=\chi u$, set $\mathsf A=L/h$, and write

$$
\nu=\nu_y=x^2\eta(n),\qquad
\mathscr C=f(n)+x^3\eta(n)^2,\qquad
W=6\nu/x,\qquad
\mathscr D=h\bigl(y\cdot\nabla+9d/2\bigr).
\tag{1}
$$

The new radial equation and its exact leading variance are

$$
\boxed{
\left(\mathscr D+\frac{x^2}{\nu}\mathscr C\right)t
=o_{L^2}(\sqrt h),\qquad
\frac1h\langle\mathscr Ct,w\mathscr Ct\rangle
=\frac32\langle t,w\nu^3/x^3\,t\rangle+o(1).
}
\tag{2}
$$

Here $w$ is any fixed bounded smooth scalar weight with the same local multiplier bounds as the observation. The corresponding dilation variance is $h^{-1}\langle\mathscr Dt,w\mathscr Dt\rangle=\frac32\langle t,wx\nu t\rangle+o(1)$.

After the unitary radial change $r=\log x$, $\widetilde t(r,n)=x^{9d/2}t(x,n)$, the first equation becomes

$$
\left(h\partial_r+\frac{f(n)}{\eta(n)}
+\eta(n)e^{3r}\right)\widetilde t=o_{L^2}(\sqrt h).
\tag{3}
$$

On the negative spectral fiber $f(n)=\lambda<0$, the kernel of the operator in (3) is one dimensional. The actual vector is $o(1)$ in $L^2$ from the orthogonal projection onto these conditional kernels, after discarding an $o(1)$ negative-fiber localization error. In that kernel the variable $\rho=x^3$ has the exact conditional density

$$
\boxed{
\frac{b^a}{\Gamma(a)}\rho^{a-1}e^{-b\rho}\,d\rho,
\qquad
a=-\frac{2\lambda}{3h\eta},\quad
b=\frac{2\eta}{3h},\quad
\rho_0=-\frac\lambda{\eta^2}.
}
\tag{4}
$$

This is a statement conditioned on the angular configuration and the full Yukawa spectral fiber. It does not prescribe the distribution of these conditioning variables. In particular it does not identify an unconditional radius law or provide angular derivative estimates for the radial projection.

For the angular result, put $J_a=\mathcal J(I\otimes\gamma^{mn})$, $a=(m,n)$, and let $R_{a\alpha}=i[J_a,Q_\alpha]$ denote the actual charge with its fermion coefficient frame rotated by $\gamma^{mn}$. On a subsequence with bounded enclosing intermediate spin norm, the complete actual source satisfies

$$
\boxed{
Q_\alpha(\chi J_a u)=iR_{a\alpha}t+o(1),\qquad
\sum_a\langle R_{a\alpha}t,F(\mathsf A)R_{a\beta}t\rangle
=32\delta_{\alpha\beta}\langle t,\nu^2F(W)t\rangle+o(1).
}
\tag{5}
$$

The source is nonzero at leading order. Its exact rotated-square identity agrees with (5), so this calculation supplies compatibility rather than an angular contradiction.

These fifty-eighth-batch analytic results are pending independent review. The accepted [finite creation ladder](core-negative-second-creation.md), [native Clifford response](core-negative-clifford-response.md), [native charge hierarchy](core-negative-iterated-charge.md), and [occupation constraint](core-negative-occupation-constraint.md) are used as inputs. No new external source, search snippet, download, or numerical computation is used.

## Native hypothesis

The operator $L$ is the actual global physical BFSS realization or its native full Dirichlet realization. The original packet has $\|u\|\le1$ and $u\in\operatorname{Ran}\mathbf1_{[0,\varepsilon]}(L)$, where $\varepsilon\le Ch^{5/3}$. All charge identities below are used on compact physical form vectors. They do not assert that a charge preserves a Dirichlet operator domain.

The observation and sufficiently many enclosing cutoffs lie in

$$
0<x_-\le x\le x_+,\qquad
\nu\ge\nu_0>0,\qquad s\|A_y\|\le K,
\qquad |\nabla\chi_j|\le Cs,\qquad \sqrt h\,s=o(1).
\tag{6}
$$

The accepted estimate $\nu\le Kx/2$ supplies an upper bound for $\nu$. Consequently $\eta=\nu/x^2$ is bounded above and below on the angular directions supporting $t$.

Write

$$
\begin{gathered}
\|z\|_{\mathcal H}^2=\|z\|^2+q_{\mathsf A}[z],\qquad
C_\alpha=c(E_y e_\alpha),\qquad T_\alpha=c(B e_\alpha),\\
a_\alpha=C_\alpha/x-iT_\alpha/\nu,\qquad
b_\alpha=a_\alpha/2,\qquad S_\alpha=Q_\alpha/\sqrt h.
\end{gathered}
\tag{7}
$$

The negative-endpoint assumptions and the accepted endpoint IMS estimate give

$$
q_{\mathsf A}[t]=o(1),\qquad
b_\alpha t=o_{\mathcal H}(1),\qquad
b_\alpha,b_\alpha^*:\mathcal H\longrightarrow\mathcal H
\text{ uniformly}.
\tag{8}
$$

For a single fixed $\alpha$, the exact CAR are $b_\alpha^2=0$ and $\{b_\alpha,b_\alpha^*\}=1$. No inverse of the complete cross-frame Gram matrix is needed. The accepted one-creation result is

$$
(\mathsf A-W)b_\alpha^*t=o_{\mathcal H'}(1),\qquad
\|b_\alpha^*t\|_{\mathcal H}=O(1),\qquad
\langle b_\alpha^*t,w b_\alpha^*t\rangle
=\langle t,wt\rangle+o(1).
\tag{9}
$$

Scalar weights below commute with the fermion multipliers and have asymptotically vanishing commutators with $\mathsf A$ as maps $\mathcal H\to\mathcal H'$. Their charge commutators are $o(1)$ after division by $\sqrt h$.

## The actual radial annihilator

Fix the same index $\alpha$ in the charge and in the physical mode, and abbreviate $b=b_\alpha$, $S=S_\alpha$. The uncontracted exact physical identities are

$$
\{Q_\alpha,C_\alpha\}=-2i\mathscr D,
\qquad
\{Q_\alpha,T_\alpha\}=2(\nu^2+\Phi)=2x\mathscr C.
\tag{10}
$$

The second identity retains the full Yukawa term $\Phi=xf=x\mathscr C-\nu^2$. Expanding the scalar normalization derivatives in (7) gives

$$
\begin{aligned}
B_-:=\{S,b\}
&=-\frac i{\sqrt h}\left(x^{-1}\mathscr D+x\nu^{-1}\mathscr C\right)
+O_{L^2\to L^2}(\sqrt h),\\
B_+:=\{S,b^*\}
&=-\frac i{\sqrt h}\left(x^{-1}\mathscr D-x\nu^{-1}\mathscr C\right)
+O_{L^2\to L^2}(\sqrt h).
\end{aligned}
\tag{11}
$$

The normalization error is a bounded Clifford multiplication operator. Its bound uses the bounded first derivatives of $x^{-1}$ and $\nu^{-1}$ on (6), with no dimension-dependent sum of coefficient norms.

Both terms $Sbt$ and $bSt$ tend to zero by (8), so $B_-t=o(1)$. Multiplying its formula by $ix\sqrt h$ proves the first equation of (2). The cutoff is already part of $t$; equivalently its contribution to $\mathscr Dt$ is $h(y\cdot\nabla\chi)u=O(hs)=o(\sqrt h)$.

The creation formula and $St=o(1)$ give

$$
B_+t=S b^*t+o(1)
=\frac{2ix}{\nu\sqrt h}\mathscr Ct+o(1).
\tag{12}
$$

For a real scalar weight $w$ as above, the charge form identity and (9) imply

$$
\begin{aligned}
\langle S b^*t,wS b^*t\rangle
&=\operatorname{Re}\langle b^*t,w\mathsf A b^*t\rangle+o(1)\\
&=\langle b^*t,wW b^*t\rangle+o(1)
=\langle t,wWt\rangle+o(1).
\end{aligned}
\tag{13}
$$

The first step uses $[S,w]=o(1)$ on this bounded form family; the weak residual is paired only with a bounded form vector. Thus

$$
\frac4h\langle\mathscr Ct,w x^2\nu^{-2}\mathscr Ct\rangle
=\langle t,wWt\rangle+o(1).
\tag{14}
$$

Replacing $w$ by $w\nu^2/x^2$ proves the variance in (2). Replacing the dilation through the already proved vacuum equation gives its stated variance. In particular $\|\mathscr Ct\|=O(\sqrt h)$, and this conclusion has been obtained directly from the actual one-creation charge.

## Canonical radial fluctuation

The vacuum equation identifies a complete pair of radial quadratures. Put

$$
c_0=\frac2{x\sqrt W},\qquad
P=-\frac i{\sqrt h}\left(c_0\mathscr D+\frac h2x\partial_xc_0\right),
\qquad
X=\frac{2x}{\nu\sqrt{hW}}\mathscr C.
\tag{15}
$$

The symmetric ordering makes $P$ formally self-adjoint on compact radial vectors because $\mathscr D^*=-\mathscr D$. Its difference from $-2i\mathscr D/(x\sqrt{hW})$ is $O(\sqrt h)$. The variable $X$ is Hermitian multiplication. Equations (2) and (14) give

$$
Pt=iXt+o(1),\qquad
\langle Pt,wPt\rangle
=\langle Xt,wXt\rangle
=\langle t,wt\rangle+o(1),\qquad
\langle Pt,wXt\rangle=-i\langle t,wt\rangle+o(1).
\tag{16}
$$

The displayed inner products use the convention that the second argument is linear. The exact interior commutator is

$$
\boxed{[P,X]=-2i+i\frac{x}{\nu^2}\mathscr C.}
\tag{17}
$$

Indeed $x\partial_x\mathscr C=3\nu^2/x$, while both $c_0$ and $2x/(\nu\sqrt W)$ are homogeneous of degree $-3/2$. The scalar ordering correction commutes with $X$. Equation (17) therefore follows by a one-dimensional product rule. On $t$, its last term has norm $O(\sqrt h)$. Equations (16)--(17) describe a minimum-uncertainty radial vacuum at the observed scale. They do not by themselves control arbitrary powers of the quadratures.

## Conditional kernel projection

Let $D_N=9d$. In polar coordinates the physical configuration measure is $x^{D_N-1}dx\,dn$, with the finite-dimensional fermion fiber retained. The unitary map

$$
(Ut)(r,n)=e^{D_Nr/2}t(e^r,n)=\widetilde t(r,n)
\tag{18}
$$

maps this to $dr\,dn$ and sends $\mathscr D$ to $h\partial_r$. Since $x^2/\nu=1/\eta(n)$, it sends the first equation of (2) exactly to (3).

Choose constants $0<\eta_-\le\eta\le\eta_+$ on the angular support of $t$. There are fixed $0<m_0<M_0<\infty$ such that

$$
m_0\le x^3\eta^2\le M_0
\quad\text{on }\operatorname{supp}t.
\tag{19}
$$

At each angular configuration, use the spectral resolution of the full Hermitian operator $f(n)$. Define the angular fiber projection

$$
\Pi_-:=\mathbf1_{[-2M_0,-m_0/2]}(f(n)).
\tag{20}
$$

No derivative of $\Pi_-$ is taken. On its complement, $|\lambda+x^3\eta^2|\ge m_0/2$ on the support of $t$ (enlarging the harmless constant for the lower spectral tail). Hence (2) implies

$$
\|(1-\Pi_-)t\|=O(\sqrt h).
\tag{21}
$$

The projection $\Pi_-$ commutes with the radial operator in (3), since $f$ and $\eta$ are independent of $r$. Thus the radial residual of $\widetilde t_-:=U\Pi_-t$ remains $o(\sqrt h)$. The angular restriction to $[\eta_-,\eta_+]$ also commutes with that operator. These operations are used solely in the radial direct integral; no full Hamiltonian form bound for the sharply projected vector is asserted.

On a retained fiber define the closed first-order operator

$$
\mathcal B_{\lambda,\eta}
=h\partial_r+F_{\lambda,\eta}(r),
\qquad F_{\lambda,\eta}(r)=\lambda/\eta+\eta e^{3r}
\tag{22}
$$

on $L^2(\mathbb R,dr)$, initially on compact smooth functions and then with its maximal closed realization. The compact original radial vector extends by zero outside its annulus, so it belongs to this radial form domain. The normalized kernel vector is

$$
g_{\lambda,\eta,h}(r)
=\left(\frac{3b^a}{\Gamma(a)}\right)^{1/2}
\exp\left[-\frac{\lambda r}{h\eta}
-\frac{\eta e^{3r}}{3h}\right],
\quad a=-\frac{2\lambda}{3h\eta},\quad b=\frac{2\eta}{3h}.
\tag{23}
$$

It decays at both ends because $\lambda<0$, and solving the first-order equation proves that it spans the kernel. Its normalization follows by substituting $\rho=e^{3r}$.

The partner operator has a uniform positive gap. Its quadratic-form identity is

$$
\begin{aligned}
\mathcal B\mathcal B^*
&=-h^2\partial_r^2+F^2+hF'\\
&=-h^2\partial_r^2+
\left(\eta e^{3r}+\lambda/\eta+3h/2\right)^2
-3h\lambda/\eta-9h^2/4\\
&\ge 3h|\lambda|/\eta-9h^2/4
\ge c h.
\end{aligned}
\tag{24}
$$

The last constant is uniform over (20) and $\eta\in[\eta_-,\eta_+]$ for small $h$. If $P_{\lambda,\eta}$ is the orthogonal projection onto $g_{\lambda,\eta,h}$, polar decomposition or the identity $1-P=\mathcal B^*(\mathcal B\mathcal B^*)^{-1}\mathcal B$ gives

$$
\|(1-P_{\lambda,\eta})v\|^2
\le\frac1{ch}\|\mathcal B_{\lambda,\eta}v\|^2.
\tag{25}
$$

This transfers the nonzero spectral gap of $\mathcal B\mathcal B^*$ to the orthogonal complement of the kernel of $\mathcal B^*\mathcal B$. It does not erroneously assert a positive gap on the kernel itself.

Let $\mathcal P$ be the direct integral of these orthogonal kernel projections on the retained spectral fibers. Integrating (25), then using (3) and (21), proves

$$
\boxed{
\|Ut-\mathcal P U\Pi_-t\|=o(1).
}
\tag{26}
$$

The full Yukawa eigenspace, including all degeneracies, is retained in this statement. The projected vector has the form $g_{\lambda,\eta,h}(r)\xi(n,\lambda)$; the vector amplitude $\xi$ is unrestricted by this radial argument. Since $f$ is gauge covariant and $\eta$ is gauge invariant, this direct-integral construction commutes with the gauge action and preserves the physical gauge condition in $L^2$. No spinor coefficient has been commuted through an angular derivative. In particular (26) does not supply an angular Sobolev bound for $\xi$ or for $\mathcal P$.

## Conditional fluctuation law

Equation (23) gives (4) exactly, with

$$
\mathbb E(\rho\mid n,\lambda)=\rho_0=-\lambda/\eta^2,
\qquad
\operatorname{Var}(\rho\mid n,\lambda)
=\frac{3h}{2\eta}\rho_0.
\tag{27}
$$

For clarity this conditional expectation concerns the projected kernel vector; its amplitude measure is $\|\xi(n,\lambda)\|^2$. The norm comparison (26) transfers every bounded radial observable, including $h$-dependent ones, between the actual vector and the projected vector with an $o(1)$ error.

On the retained parameter range $a\ge c/h$. The characteristic function of the standardized Gamma variable is

$$
\mathbb E\exp\left(i\tau\frac{\rho-\rho_0}
{\sqrt{3h\rho_0/(2\eta)}}\right)
=e^{-i\tau\sqrt a}(1-i\tau/\sqrt a)^{-a}
\longrightarrow e^{-\tau^2/2},
\tag{28}
$$

uniformly on compact $\tau$ sets and uniformly in the retained parameters. The variance equals one, giving uniform tightness. Thus the conditional standardized variable converges weakly to a standard normal law. The same conclusion holds for

$$
\frac{x-x_0}{\sqrt{h/W_0}},\qquad
x_0^3=-\lambda/\eta^2,\qquad W_0=6x_0\eta,
\tag{29}
$$

by the uniformly smooth change $x=\rho^{1/3}$ on this positive compact root range. It also holds for $\mathscr C/\sqrt{(3h/2)(-\lambda\eta)}$. These statements allow bounded angular/spectral weights in the retained direct integral and bounded continuous functions of the displayed fluctuations. They narrow the conditional radial support to width $\sqrt{h/W_0}$.

The first two actual quadratic moments were separately established in (2), (14), and (16). The $L^2$ comparison (26) alone does not justify all higher unbounded polynomial moments. The angular amplitude and its kinetic cost remain separate questions.

## Angular coefficient correction

This batch uses the exact definitions

$$
T_a=L_a+J_a/2,\qquad
B_a=h(32L_a-20J_a)=h(32T_a-36J_a).
\tag{30}
$$

For $\tau_a=\chi\sqrt hT_a u$, $j_a=\chi\sqrt hJ_a u$, $\lambda_a=\chi\sqrt hL_a u$, and $b_a=\chi B_a u/\sqrt h$, solving these definitions gives

$$
\boxed{
j_a=\frac89\tau_a-\frac1{36}b_a,
\qquad
\lambda_a=\frac59\tau_a+\frac1{72}b_a.
}
\tag{31}
$$

The coefficient of $\tau_a$ in the second equation is $5/9$. The corresponding zero-energy matrix in the preceding batch is therefore
$\left(\begin{smallmatrix}64&40\\40&25\end{smallmatrix}\right)/81$. Those two linked formulas in [the occupation note](core-negative-occupation-constraint.md) have been corrected with authorization. Its positive-energy matrix, unconditional lower bounds, and actual first-charge Gram are unaffected.

## Isolation of the retained angular source

For this section assume, on the subsequence under discussion, that an enclosing observation $\eta_{\rm out}$ satisfies

$$
\sum_a\|\eta_{\rm out}\sqrt hJ_a u\|^2\le C.
\tag{32}
$$

All cutoffs needed below have collars inside this observation. Choose $\chi\prec\xi\prec\eta_{\rm out}$. The accepted intermediate-spin argument gives

$$
\tau_a^\xi=\xi\sqrt hT_a u,
\qquad q_{\mathsf A}[\tau_a^\xi]=o(1).
\tag{33}
$$

Thus $Q_\alpha(\xi T_a u)=S_\alpha\tau_a^\xi=o(1)$, and restriction to the support of $\chi$ gives $\chi Q_\alpha T_a u=o(1)$. Total rotations act on the spinor index of the charge by fixed matrices, so $[T_a,Q_\alpha]$ is a fixed linear combination of the $Q_\beta$. Since $\|Q_\beta u\|\le\sqrt\varepsilon$, it follows that

$$
\chi T_aQ_\alpha u=o(1).
\tag{34}
$$

For another cutoff $\zeta=1$ near $\operatorname{supp}\chi$, the accepted actual differentiated-packet estimate is

$$
q_L[\zeta Q_\alpha u]
\le C(\varepsilon^2+h^2s^2\varepsilon),
\qquad \|\zeta Q_\alpha u\|^2\le C\varepsilon.
\tag{35}
$$

The universal compact angular form bound
$\|B_a z\|\le C\sqrt{q_L[z]+h\|z\|^2}$ therefore implies

$$
\|\chi B_aQ_\alpha u/h\|
\le C\sqrt{\varepsilon/h}=o(1).
\tag{36}
$$

Combining (34)--(36) with $36J_a=32T_a-B_a/h$ gives $\chi J_aQ_\alpha u=o(1)$. To replace $\chi Q_\alpha u$ by $Q_\alpha t$, retain the actual cutoff term
$[Q_\alpha,\chi]=-ihc(E_{\nabla\chi}e_\alpha)$. Moving $J_a$ through its Clifford multiplier costs

$$
h\|\nabla\chi\|\,\|\eta_{\rm out}J_a u\|
+Ch\|\nabla\chi\|\,\|u\|
\le C\sqrt h\,s+Chs=o(1).
\tag{37}
$$

Consequently

$$
\boxed{J_aQ_\alpha t=o_{L^2}(1).}
\tag{38}
$$

Define the rotated coefficient charge $R_{a\alpha}=i[J_a,Q_\alpha]$. Since $J_a$ is a constant fermion multiplication operator, $\chi J_a u=J_a t$. Equations (33) and (38) now give

$$
Q_\alpha(\chi J_a u)=iR_{a\alpha}t+o(1),\qquad
Q_\alpha(\chi L_a u)=-\frac i2R_{a\alpha}t+o(1).
\tag{39}
$$

The complete spectral Gram (5) follows by this $L^2$ comparison from the preceding batch's actual charge Gram. No extra form-energy estimate for the individual raw source vector $R_{a\alpha}t$ is asserted here.

## Exact square of the angular source

Let $K_a=\gamma^{mn}$. It is a real orthogonal skew matrix, so rotating every fermion coefficient in $Q_\alpha$ by $I\otimes K_a$ gives the Hermitian charge $R_{a\alpha}$. The Clifford automorphism preserves the fermionic Gauss contraction. Its square on physical compact vectors is consequently

$$
R_{a\alpha}^{\,2}=-h^2\Delta+\nu^2+2\Phi^{K_a}.
\tag{40}
$$

For each spatial gamma matrix, twenty-eight pairs $a$ avoid its index and eight contain it. Hence

$$
\sum_aK_a\gamma^iK_a^T=(28-8)\gamma^i=20\gamma^i,
\qquad \sum_a\Phi^{K_a}=20\Phi.
\tag{41}
$$

Summing (40) gives the exact form identity

$$
\boxed{
\sum_a\|R_{a\alpha}t\|^2
=36q_L[t]-32\langle t,\Phi t\rangle
=32\langle t,\nu^2t\rangle+o(1).
}
\tag{42}
$$

The last equality uses $\Phi=x\mathscr C-\nu^2$, (2), and $q_L[t]=o(h)$. It agrees with (5) at $F=1$. Thus the finite response intensity is accounted for by actual rotated physical charges.

The rotation algebra also gives $[J_a,[J_a,Q_\alpha]]=Q_\alpha$ and therefore

$$
\sum_a[J_a,R_{a\alpha}]=36iQ_\alpha.
\tag{43}
$$

In particular the source remains in the scaled mixed commutator,
$[S_\alpha,\sqrt hJ_a]=iR_{a\alpha}$. Small commutators among the scaled physical spins do not make this mixed commutator small. The identities above retain the source needed by a higher Ward calculation. On subsequences where (32) fails, only the preceding batch's unconditional intermediate-spin and orbital lower bounds are asserted.

## A fixed radial oscillator row

The same physical mode also closes a finite bosonic ladder for every fixed number of rungs. This is a dynamical statement, with a radial interpretation supplied by (11), and does not require counting the full fermion module.

First record the form upgrade needed in the construction. If $z$ is uniformly bounded in $\mathcal H$, $(\mathsf A-\lambda W)z=r=o_{\mathcal H'}(1)$, and $bz=o_{L^2}(1)$, then $bz=o_{\mathcal H}(1)$. Indeed the accepted endpoint commutator bound is $[\mathsf A,b]:\mathcal H\to L^2$ uniformly. With $v=bz$, the form identity is

$$
q_{\mathsf A}[v]
=\lambda\langle v,Wv\rangle
+\langle b^*v,r\rangle
+\langle v,[\mathsf A,b]z\rangle=o(1).
\tag{44}
$$

Here $v$ and $b^*v$ are already bounded in $\mathcal H$ by the multiplier estimate. Thus no weak-band hypothesis on $bz$ has been assumed.

The bosonic anticommutators in (11) commute with $b$ and $b^*$ up to a uniform $O(\sqrt h)$ multiplication operator:

$$
[B_\pm,b]=O(\sqrt h),\qquad
[B_\pm,b^*]=O(\sqrt h).
\tag{45}
$$

For this same-index radial row, homogeneity gives $[\mathscr D,b]=[\mathscr D,b^*]=0$ exactly. The only leading commutator in (11) is therefore proportional to $[\mathscr C,b]$ or $[\mathscr C,b^*]$, which is $O(h)$ by the full physical Yukawa multiplication formula on the balanced patch. The normalization remainder is $O(\sqrt h)$ and $b,b^*$ are bounded. This proves (45) without suppressing an angular derivative.

Starting with $z_0=t$, construct $z_{n+1}$ as the accepted bounded native regularized-charge representative of $S b^*z_n$. Use fixed nested cutoffs and filters for any prescribed finite terminal rung. The native transfer lemma establishes its weak band and the adjacent-charge return relation. Inductively,

$$
\begin{gathered}
\|z_n\|_{\mathcal H}=O_n(1),\qquad
(\mathsf A-nW)z_n=o_{\mathcal H'}(1),\qquad
bz_n=o_{\mathcal H}(1),\\
z_{n+1}=Sb^*z_n+o_{L^2}(1),\qquad
Sz_n=nWb^*z_{n-1}+o_{L^2}(1)\quad(n\ge1).
\end{gathered}
\tag{46}
$$

For completeness, the creation step needs only the one-mode vacuum. Put $e=C_\alpha/x=b+b^*$. The accepted coordinate identity is $[\mathsf A,e]=W(e-2b)+o_{\mathcal H\to\mathcal H'}(1)$. Since $bz_n=o_{\mathcal H}(1)$, it gives $(\mathsf A-(n+1)W)b^*z_n=o_{\mathcal H'}(1)$. Native charge transfer then gives the band and return relation for $z_{n+1}$.

The remaining endpoint step uses (45):

$$
\begin{aligned}
bz_{n+1}
&=bSb^*z_n+o(1)\\
&=b^*\{S,b\}z_n-Sz_n+Sb^*bz_n+o(1)\\
&=b^*bSz_n-Sz_n+o(1)=o(1).
\end{aligned}
\tag{47}
$$

The terms containing $bz_n$ are small in form norm before $S$ is applied. In the last line insert the already available return relation in (46) and use $b^*bb^*=b^*$. Apply (44) only after the new weak band has been obtained. This completes the induction. In particular no unbounded charge has been applied to an uncontrolled $o(L^2)$ remainder.

Weighted charge intensity gives $\langle z_{n+1},wz_{n+1}\rangle=(n+1)\langle z_n,wWz_n\rangle+o(1)$. Define

$$
\zeta_n=\frac{W^{-n/2}}{\sqrt{n!}}z_n.
\tag{48}
$$

For fixed $m,n$ and fixed bounded continuous $F$, the complete spectral Gram is

$$
\boxed{
\langle\zeta_n,F(\mathsf A)\zeta_m\rangle
=\delta_{nm}\langle t,F(nW)t\rangle+o(1).
}
\tag{49}
$$

Different rungs are orthogonal by their distinct joint $\mathsf A,W$ relations: subtracting the two weak form identities gives $(n-m)\langle z_n,wWz_m\rangle=o(1)$ for smooth scalar $w$, and $W$ has a positive lower bound. This remains valid even when the separate numerical intervals $n\operatorname{range}(W)$ and $m\operatorname{range}(W)$ overlap. Approximation by smooth scalar functions and native spectral transfer give (49).

On the paired row $\{\zeta_n,b^*\zeta_n\}$ one has

$$
\begin{aligned}
W^{-1/2}B_-\zeta_n&=\sqrt n\,\zeta_{n-1}+o(1),\\
W^{-1/2}B_+\zeta_n&=\sqrt{n+1}\,\zeta_{n+1}+o(1),\\
S\zeta_n&=\sqrt{nW}\,b^*\zeta_{n-1}+o(1),\\
Sb^*\zeta_n&=\sqrt{(n+1)W}\,\zeta_{n+1}+o(1).
\end{aligned}
\tag{50}
$$

The empty lowering term at $n=0$ is zero. The paired vector $b^*\zeta_n$ has weak energy $(n+1)W$, equal norm to $\zeta_n$, and is orthogonal to every vacuum-row vector by $b\zeta_m=o(1)$. Thus this actual finite row realizes the oscillator formulas $\mathsf A=W(c^*c+b^*b)$ and $S=\sqrt W(b^*c+c^*b)$ at leading order. Repeated operations mean the bounded native regularizations used in (46). The number of rungs is fixed before taking the limit; no estimate uniform in a growing rung number is claimed.

## Scope

The radial kernel and conditional Gamma law give a new actual restriction on the negative branch. The original angular/spectral amplitude remains free in this argument, and its angular kinetic energy is not controlled by differentiating the kernel projection. The angular source calculation is consistent with the already forced spin cost. The fixed oscillator row has outgoing energies of order $nh$. These results do not exclude the negative branch, prove a Spin(9) singlet, or create additional vectors in the original $h^{5/3}$ spectral window.

## Fifty-ninth batch continuation

The fifty-ninth batch derives the [exact radial-angular form](core-negative-radial-angular-form.md), retaining Berry, Born–Huang, clamping and projected-charge sources. It also upgrades the radial profile to an unscaled physical form comparison. Its error is not proved small after division by $h$, and no angular exclusion is inferred.
