# Integrated graph observability under the actual Gibbs weight

**Batch 86 continuation.** The [actual future-filter example](core-thermal-filtered-force.md) shows that the prefix variance floor alone need not survive future Gibbs weighting; its shrinking domains have a divergent scalar-pressure debit and do not refute the integrated result below. The [frequency-curvature identity](core-thermal-frequency-curvature.md) removes the frequency cap and gives extensive well forcing while leaving actual drift and metric-derivative costs unpaid.

## Result

The actual Gibbs midpoint law has a positive extensive chronological-entropy rate after an explicit startup debit. The proof combines the Gaussian graph's velocity noise with the integrated drift budget of every finite-entropy path tilt. It retains the complete scalar weight, both midpoint endpoints, Dirichlet killing and the full Fock trace. No exceptional-path contribution is added.

The coefficient is uniform in rank and in native times $t\ge1$ whenever the accepted scalar pressure bound is uniform. Its present explicit value is still too small to pay the actual scalar-well exponent. This is a direct weighted temporal-loss theorem, not a closure of the original spectral question.

These are batch-85 forward derivations, pending independent review.

## Explicit theorem

Use $d=N^2-1$, $h=d^{-1}$, $\beta=td$, $m=16d$ and $D_F=2^{8d}$. Let the actual bounded open domain satisfy $|y|\le R_0$ and $\|a_y\|\le L$ on $D$, where $L>0$ and $a_y=2d\delta A_y$, $\delta=(Nd)^{-1/2}$. The actual color cap $\tau(y)\le M_0/\sqrt N$ permits $L=12M_0$. Put

$$
\begin{aligned}
\mathscr H_D&=-h^2\Delta_D+2U+2\Phi,\\
F_\beta(y)&=\log\operatorname{Tr}_{\mathcal F}e^{-2\beta\Phi(y)},\\
V_\beta(y)&=2U(y)-\beta^{-1}F_\beta(y),\qquad
L_\beta=-h^2\Delta_D+V_\beta,\\
Z_{\rm sc}&=\operatorname{Tr}e^{-tdL_\beta},\qquad
K_{\rm free}=|D|\left(\frac d{4\pi t}\right)^{9d/2}.
\end{aligned}
\tag{1}
$$

Define the actual scalar-pressure cost and positive constants

$$
\boxed{
\begin{aligned}
C_\beta&=-\inf_D V_\beta-\frac1{td}\log\frac{Z_{\rm sc}}{K_{\rm free}}
\ge0,\\
\widetilde C_\beta&=C_\beta+\frac{16R_0^2}{t^2},\qquad
\eta=\max\{1,16\widetilde C_\beta\},\\
K&=\frac8t+4L+\eta,\qquad
\kappa(t)=\frac{64}{\max\{8LK,1024/\eta\}}>0.
\end{aligned}}
\tag{2}
$$

The nonnegativity follows from $Z_{\rm sc}\le K_{\rm free}e^{-td\inf_DV_\beta}$. The complete heat trace obeys

$$
\boxed{
\operatorname{Tr}e^{-td\mathscr H_D}
\le
\exp\!\left[d\bigl(8\log2-\kappa(t)t\bigr)\right]Z_{\rm sc}.
}
\tag{3}
$$

Any choice $\eta\ge\max\{1,16\widetilde C_\beta\}$ is valid with the corresponding $K$ and $\kappa$. Thus a uniform upper bound on $C_\beta$ gives a fixed positive rate, as quantified below.

## Prefix energy and half-path entropy

Write $T=t/2$ for the native duration of one half path. Its Fock and one-particle propagators satisfy $\mathcal T_u'=-\mathcal Q(a_{Y_u})\mathcal T_u$ and $R_u'=R_ua_{Y_u}$, starting from the identity. Here $\mathcal Q$ is the accepted quadratic Majorana map and $d\,2\Phi(y)=\mathcal Q(a_y)$.

For the graph projector of $Z_u=(R_u^*,I)^T$, let $J_u$ be its upper-left block and $Q_u=P_u'$ its velocity. Put

$$
B_u=\log(R_u^*R_u),\qquad
S_u=2J_u-I=\tanh(B_u/2),\qquad
\ell_u=\operatorname{Tr}|a_{Y_u}|-\operatorname{Tr}S_ua_{Y_u}\ge0.
\tag{4}
$$

The covariance in (4) is that of the normalized prefix $\mathcal T_u\mathcal T_u^*$, not the differently scaled changing-Schatten memory. The graph formula gives

$$
\boxed{
\|Q_u\|_{\mathrm{HS}}^2
=\frac12\operatorname{Tr}(a_{Y_u}^2-S_ua_{Y_u}S_ua_{Y_u})
\le2L\ell_u.
}
\tag{5}
$$

Here is a direct proof of the inequality. For a Hermitian contraction $S$, choose an involution $C=\operatorname{sign}(a)$ on the support of $a$, extend it on the kernel, and put $X=|a|$, $E=C-S$. Then $E^2\le2I-CS-SC$, $\operatorname{Tr}XEa\le L\ell$ and $\|Ea\|_{\mathrm{HS}}^2\le2L\ell$. The first trace bound follows by diagonalizing $a$; the second follows from $a^2\le L|a|$ and the displayed bound on $E^2$. Expanding $Sa=X-Ea$ gives $\|Q\|_{\mathrm{HS}}^2=\frac12[2\operatorname{Tr}XEa-\operatorname{Tr}EaEa]\le2L\ell$. No spectral gap or omission of soft modes is involved.

The prefix density $\rho_u=\mathcal T_u\mathcal T_u^*/\operatorname{Tr}\mathcal T_u\mathcal T_u^*$ gives the exact norm derivative

$$
\frac{d}{du}\log\|\mathcal T_u\|_{\mathrm{HS}}
=-\operatorname{Tr}_{\mathcal F}\rho_u\mathcal Q(a_{Y_u})
=\frac14\operatorname{Tr}S_ua_{Y_u},
\qquad
\log\|I\|_{\mathrm{HS}}=\frac12\log D_F.
\tag{6}
$$

Let $\mathcal F(ta)=\log\operatorname{Tr}_{\mathcal F}e^{-t\mathcal Q(a)}$ and $r_t(a)=\mathcal F(ta)-t\operatorname{Tr}|a|/4$. The complete mode product gives $0\le r_t(a)\le\log D_F$. The exact half-path entropy from [the midpoint identity](core-thermal-gibbs-midpoint.md) therefore satisfies

$$
\boxed{
\begin{aligned}
\mathcal E_{\rm half}
&=\frac1t\int_0^T\mathcal F(ta_{Y_u})\,du
-\log\|\mathcal T_T\|_{\mathrm{HS}}\\
&=\frac14\int_0^T\ell_u\,du
+\frac1t\int_0^Tr_t(a_{Y_u})\,du
-4d\log2\\
&\ge\frac1{8L}\int_0^T\|Q_u\|_{\mathrm{HS}}^2\,du
-4d\log2.
\end{aligned}}
\tag{7}
$$

This integrated prefix identity is the reason no pointwise comparison between the prefix temperature and the changing-Schatten memory temperature is needed.

## Actual midpoint law and every path tilt

Let $\mathbb P$ be the unrestricted free native loop law obtained by choosing its initial point uniformly in $D$. Split it at time $T$, and reverse the second half. Conditional on the shared endpoint pair $(x,z)$, its two forward half paths are independent free bridges from $x$ to $z$ of duration $T$. Their endpoint law has density $|D|^{-1}p_T(x,z)^2/p_t(x,x)$, where $p_s(x,z)=(d/(4\pi s))^{9d/2}e^{-d|x-z|^2/(4s)}$.

Under the actual scalar Gibbs law $\mathbb Q$, the conditional half bridges carry the actual scalar weight and killing, and the endpoint density is the squared killed half-kernel divided by $Z_{\rm sc}$. Equivalently, on the complete pair,

$$
\frac{d\mathbb Q}{d\mathbb P}
=\frac{K_{\rm free}}{Z_{\rm sc}}\,
\mathbf1_{\{Y_1,Y_2\subset D\}}\,
\exp\!\left[-d\sum_{i=1}^2\int_0^TV_\beta(Y_{i,u})\,du\right].
\tag{8}
$$

Let $\mathbb R\ll\mathbb Q$ have finite relative entropy. Its half paths may be coupled and its endpoint law may change. The chain identity from [the drift-entropy note](core-thermal-gibbs-drift-entropy.md), applied to the shared endpoint pair and the joint bridge filtration, gives

$$
\boxed{
\begin{aligned}
H(\mathbb R\Vert\mathbb P)
&\le H(\mathbb R\Vert\mathbb Q)+tdC_\beta,\\
dY_{i,u}
&=\left[\frac{z-Y_{i,u}}{T-u}+v_{i,u}\right]du
+\sqrt{2/d}\,dW_{i,u}^{\mathbb R},\\
\sum_{i=1}^2\mathbb E_{\mathbb R}\int_0^T|v_{i,u}|^2du
&\le\frac4dH(\mathbb R\Vert\mathbb P).
\end{aligned}}
\tag{9}
$$

For clarity, conditional martingale representation can be taken in the joint $18d$-dimensional Brownian filtration of the two reference half bridges. Its stochastic-logarithm entropy is $d/4$ times the summed control energy. The entropy of the shared endpoint pair is nonnegative and has only been discarded in the last inequality. Thus (9) does not assert that the tilted halves remain independent, nor that their actual drift is the free drift.

## Integrated velocity observability

On each half use the compact middle-half tent

$$
w(u)=
\begin{cases}
4u/T-1,&T/4\le u\le T/2,\\
3-4u/T,&T/2\le u\le3T/4,\\
0,&\text{otherwise}.
\end{cases}
\qquad
\int_0^Tw\,du=T/4,\quad |w'|\le4/T.
\tag{10}
$$

Write $b_i=(z-Y_i)/(T-u)+v_i$ for the complete tilted drift. Since both endpoints and both surviving paths lie in the radius-$R_0$ domain, the free part has norm at most $8R_0/T$ on the tent. Therefore (9) implies

$$
\boxed{
\mathbb E_{\mathbb R}
\sum_i\int_0^Tw|b_i|^2\,du
\le\frac{128R_0^2}{t}
+\frac8dH(\mathbb R\Vert\mathbb P).
}
\tag{11}
$$

Indeed the free contribution before the inequality $|b_i|^2\le2|b_{0,i}|^2+2|v_i|^2$ is $32R_0^2/T=64R_0^2/t$ for the pair. The tent avoids both endpoint singularities; no boundary or pointwise Gibbs-drift bound is assumed.

The [actual graph equation](core-thermal-gibbs-graph.md), with the sharp force Casimir, remains valid under $\mathbb R$: its velocity noise has trace quadratic variation at least $512d$ per half, its geometric drift has norm at most $2L\|Q_i\|_{\mathrm{HS}}$, and its drift response satisfies $\|F_{a_{b_i}}(P_i)\|_{\mathrm{HS}}\le8\sqrt2\sqrt d\,|b_i|$. Let

$$
\mathcal V=\sum_i\int_0^T\|Q_{i,u}\|_{\mathrm{HS}}^2\,du,
\qquad
\mathcal B=\sum_i\int_0^Tw|b_i|^2\,du.
\tag{12}
$$

Apply Itô's formula to $\|Q_i\|_{\mathrm{HS}}^2$, multiply by $w$, integrate and take expectation. The endpoint terms vanish. The noise contributes at least $2(512d)(T/4)=128td$. The derivative of $w$ costs at most $(8/t)\mathbb E\mathcal V$, the geometric drift costs $4L\mathbb E\mathcal V$, and Young's inequality gives $2w|\langle Q_i,F_{a_{b_i}}(P_i)\rangle| \le\eta w\|Q_i\|_{\mathrm{HS}}^2+(128d/\eta)w|b_i|^2$. Hence

$$
\boxed{
128td
\le K\,\mathbb E_{\mathbb R}\mathcal V
+\frac{128d}{\eta}\mathbb E_{\mathbb R}\mathcal B,
\qquad K=\frac8t+4L+\eta.
}
\tag{13}
$$

The martingale has zero mean after localization. Passage to the displayed expectation is justified by the finite control energy in (9) and the deterministic bound $\|Q_i\|_{\mathrm{HS}}\le\|a_{Y_i}\|_{\mathrm{HS}}\le\sqrt m\,L$. Only an integrated squared drift is charged.

## Gibbs variational bound

Set $v=\mathbb E_{\mathbb R}\mathcal V/(8Ltd)$ and $j=H(\mathbb R\Vert\mathbb Q)/(td)$. Substitute (9) and (11) into (13). This gives

$$
\boxed{
128
\le8LK\,v+\frac{1024}{\eta}j
+\frac{1024}{\eta}
\left(C_\beta+\frac{16R_0^2}{t^2}\right).
}
\tag{14}
$$

The choice of $\eta$ in (2) makes the last term at most $64$. Since $v,j\ge0$,

$$
v+j\ge
\frac{64}{\max\{8LK,1024/\eta\}}
=\kappa(t).
\tag{15}
$$

Let $\mathcal E_\Sigma$ be the sum of the two actual half-path entropies. Equation (7) implies $\mathcal E_\Sigma\ge\mathcal V/(8L)-8d\log2$. The exact Gibbs variational formula therefore yields

$$
\boxed{
\begin{aligned}
-\log\mathbb E_{\mathbb Q}e^{-\mathcal E_\Sigma}
&=\inf_{\mathbb R\ll\mathbb Q}
\left\{\mathbb E_{\mathbb R}\mathcal E_\Sigma
+H(\mathbb R\Vert\mathbb Q)\right\}\\
&\ge td\,\kappa(t)-8d\log2.
\end{aligned}}
\tag{16}
$$

Finally the exact midpoint Gram identity has integrand $e^{-\mathcal E_\Sigma}\operatorname{Re}\alpha_{12}$ with $|\alpha_{12}|\le1$. Thus $\operatorname{Tr}e^{-td\mathscr H_D}/Z_{\rm sc} \le\mathbb E_{\mathbb Q}e^{-\mathcal E_\Sigma}$, which proves (3). The endpoint Fock phase is bounded only at this final inequality. The proof has not used a signed trace as a probability density or dropped the scalar Gibbs normalization.

## Uniform pressure specialization

Suppose $U\ge u_-$ on $D$ and the actual scalar pressure obeys $\log Z_{\rm sc}\ge ctd$. The full Fock bound and containing-ball volume estimate in the drift-entropy note imply

$$
\boxed{
C_\beta\le
8\sqrt2R_0-2u_--c
+\frac{8\log2+\frac92\log(eR_0^2/(18t))}{t}.
}
\tag{17}
$$

For $t\ge1$ set

$$
\boxed{
\begin{aligned}
K_0&=8\log2+\frac92\log\frac{eR_0^2}{18},\\
C_0&=\max\{0,\,8\sqrt2R_0-2u_--c+\max(K_0,0)\},\\
\eta_0&=\max\{1,16(C_0+16R_0^2)\},\\
\kappa_0&=
\frac{64}{\max\{8L(8+4L+\eta_0),1024/\eta_0\}}>0.
\end{aligned}}
\tag{18}
$$

One may use $\eta_0$ throughout the proof. Then $C_\beta\le C_0$ and the resulting $\kappa(t)\ge\kappa_0$, uniformly over the stated ranks and times. In particular, $\operatorname{Tr}e^{-td\mathscr H_D} \le e^{d(8\log2-\kappa_0t)}Z_{\rm sc}$.

On the [actual scalar well](core-scalar-balance-well.md), take $R_0^2=3+\epsilon$, $u_-=4-\epsilon$, and any fixed $c<5/4$ for all sufficiently large ranks. This supplies the stated positive uniform multiplicative rate. It still does not pay the well. Indeed the particular certificate in (2) satisfies

$$
\boxed{
\kappa(t)\le\frac2{L^2}
=\frac1{72M_0^2}
\le\frac1{72r_0^2}
\qquad\text{when }L=12M_0,\quad |y|\ge r_0.
}
\tag{19}
$$

The first inequality uses $K\ge4L$. The last uses the necessary nonempty-cap relation $|y|^2\le N\tau(y)^2\le M_0^2$. Near $r_0^2=3$ this sufficient coefficient is far below $5/4$. Equation (19) is an upper bound on the displayed certificate, not on the true weighted chronological entropy or full matrix energy shift.

## Provenance

The own-unit ENTRY was reread in full. Accepted inputs are the complete Clifford normalization, exact Gibbs midpoint identity, sharp-Casimir graph noise, actual scalar well and pressure. The companion drift-entropy derivation supplies the endpoint-resolved relative-entropy accounting. The prefix energy identity, integrated two-half velocity estimate and positive actual Gibbs variational rate are derived here. A focused helper supplied the prefix defect calculation; no independent review was commissioned. No numerical certificate, free-to-conditioned probability transfer, external premise, forum, other unit, AGENTS2.md, old-file edit, shared metadata edit or commit is used. The increasing-rank spectral question remains unresolved.
