# Assembly of the weighted stopped current

## Result and scope

This forty-fourth-batch continuation assembles the growing current on the original forest, pending independent review. The [weighted angular theorem](stopped-weighted-escape.md), equation (76), is taken as given. The entry was reread in full. Only this new note is written, and unchanged preceding proofs are not audited. A focused helper supplied the weighted radial calculation. The original maps, moving collars, canonical products, and frozen $\delta=(8\sqrt N)^{-1}$ remain fixed.

The completed assembly gives, uniformly in the escape truncation $L$, $E_f^L+\mathcal Z^L\le K_NE_s^L+\mathcal S^L+C_{N,R,q}M^2$. Here $\mathcal Z^L\ge0$ contains the retained radial squares, and $\mathcal S^L=C_r\delta^2\sum_kE_o^L[\xi_{k,\sigma}]$ is the explicit weighted outside-energy cost on the original radial auxiliary coefficients. The weighted angular, radial, diagonal, and original correction currents all enter this inequality. No weighted stopped-energy upper bound is used.

The full weighted free-center correction differs from the sum of marked descendant-free currents by a uniformly finite term. The old spectator reordering mechanism works also for outside free coordinates: its inverse-radius principal term cancels the added radius weight, while its compatibility errors retain enough decay for the original unweighted canonical graph. At the frozen $\delta$, the spectator-energy cost cannot be silently absorbed; its coefficient and the separate stopped-energy condition remain explicit below.

## Actual weight and generator budget

Use the notation and actual eigenmultiplet of the weighted-escape note:

$$
h=h_L(\Omega)=\frac{L\Omega}{L+\Omega},\qquad r_L=\sqrt h,
\qquad \psi=r_L\eta,\qquad M=\|\Psi\|,\qquad L\ge R.
\tag{1}
$$

For any fixed coordinate subset let $P=-i(x_I\cdot\partial_{x_I}+d_I/2)$ and $A_{h,P}=\{h,P\}/2=r_LPr_L$. The canonical product estimate, valid for the original actual and reordered coefficients $\zeta$, is

$$
\|\Omega^{-1/2}\nabla\zeta\|
\le C\left(R^{-1/2}E_{\rm can}[\zeta]^{1/2}
+N^{3/4}\|\zeta\|+R^{-3/2}\|\zeta\|\right).
\tag{2}
$$

All these unweighted graph budgets are bounded by $C_{N,R,q}M$. Since $r_L\le\sqrt\Omega$ and $|dr_L|\le(2\sqrt\Omega)^{-1}$, the product rule gives uniformly in $L$

$$
\boxed{
\|\Omega^{-2}P(r_L\zeta)\|
\le C_N\left(\|\Omega^{-1/2}\nabla\zeta\|
+R^{-3/2}\|\zeta\|\right)
\le C_{N,R,q}M.
}
\tag{3}
$$

If the subset is entirely free, its ordinary free gradient suffices instead of (2). This is a negative-weight generator estimate on the original graph. It does not require $\sup_L\|r_L\zeta\|<\infty$.

The original kernel proof of equation (67) of the weighted-escape note also permits arbitrary fixed weights on its two sides. For every actual consecutive map $H$ and fixed $p$,

$$
\|\Omega_{\rm out}^{p+5/2}(r_{L,{\rm out}}H-Hr_{L,{\rm in}})
\Omega_{\rm in}^{-p}\|\le P_{N,p}.
\tag{4}
$$

The reason is the original fixed fast gate: the two radii differ in square by at most $4N$, so the extra ratio at fixed $p$ has a uniform bound. The square-root radial difference and unchanged Gaussian second moment give the same five-halves gain. Taking adjoints gives the corresponding synthesis statement.

For an original local insertion $U=W^{\rm loc}-\Gamma\mathcal C\Gamma^*$, its diagonal commutes with $r_L$. On the common physical copied space, $\mathcal C$ is multiplication and commutes with its common $r_L$. Inserting (4) on either side of $\mathcal C$, whose weight is minus one, proves

$$
\|\Omega^{p+7/2}[r_L,U]\Omega^{-p}\|\le P_{N,p}.
\tag{5}
$$

The same factorization through an actual suffix proves (5) for $\mathcal B=HUH^*$, with an enlarged polynomial. These are multiplication/analysis kernel estimates; no derivative of a discarded coefficient occurs.

## Uniform outside current

Fix one original insertion, with the notation of [Spectator comparison](stopped-free-comparison.md). Its original suffix is $H$, its unchanged outside-first reordered map is $F$, and its following inside-only map is $K$. Retain

$$
\eta=Hu,\qquad \xi=Fu,\qquad
\mathcal B\eta=KU^o\xi+e_1,\qquad
d=K^*\eta-\xi,
\tag{6}
$$

with the accepted actual estimates

$$
\|\Omega^{5/2}e_1\|_{\rm rms}\le P_NM,
\qquad \|\Omega^{3/2}d\|\le P_NM.
\tag{7}
$$

Let $P_o$ dilate any fixed subset of the outside terminal coordinates. The subset may comprise their stopped coordinates, their free coordinates, or both. After $F$ it has a fixed counterpart $P_o^0$; every inside map preserves those coordinates and labels. The same original floor derivative that gave equation (20) of the spectator note therefore gives

$$
X=P_oK-KP_o^0,\qquad
\|\Omega^pX\Omega^{-p}\|\le P_{N,p},
\qquad
\|\Omega^{p+1}[P_o^0,U^o]\Omega^{-p}\|\le P_{N,p}.
\tag{8}
$$

The commutator formula is the old outside-parameter formula with $s_{o,\rm stop}$ replaced by the chosen coordinate subvector. Its squared norm is at most $|s_o|^2$. For the weighted $X$ bound, every row is an original scalar floor derivative followed by the unchanged analysis kernels; the fixed-gate radius ratio supplies every displayed fixed weight. Thus (8) does not introduce a new stopping order or auxiliary operator family beyond the already retained reordered comparison.

Put $\xi_h=r_L\xi$. Multiplying (6) by the output $r_L$ and commuting it only through $K$ and $U^o$ gives the exact identities

$$
r_L\mathcal B\eta=KU^o\xi_h+f_h,
\qquad d_h=K^*\psi-\xi_h,
\tag{9}
$$

where

$$
\begin{aligned}
f_h&=r_Le_1+(r_LK-Kr_L)U^o\xi+K[r_L,U^o]\xi,\\
d_h&=r_Ld+(K^*r_L-r_LK^*)\eta.
\end{aligned}
\tag{10}
$$

Equations (4)--(7) imply

$$
\boxed{\|\Omega^2f_h\|_{\rm rms}+\|\Omega d_h\|\le P_NM,}
\tag{11}
$$

uniformly in $L$. The lost half power in each original defect is explicit.

Use the original rational regularizations of $P_o$ and $P_o^0$. The bounded intertwining row in (8) gives the same exact four-term decomposition as the spectator note:

$$
\begin{aligned}
\langle r_L\mathcal B\eta\Gamma,P_{o,\epsilon}\psi\rangle
={}&\langle U^o\xi_h\Gamma,P_{o,\epsilon}^0\xi_h\rangle
+\langle U^o\xi_h\Gamma,P_{o,\epsilon}^0d_h\rangle\\
&+\langle U^o\xi_h\Gamma,X_\epsilon^*\psi\rangle
+\langle f_h\Gamma,P_{o,\epsilon}\psi\rangle.
\end{aligned}
\tag{12}
$$

The imaginary part of the first term is half the bounded commutator. By (8) at exponent $p=-1/2$ and $r_L\le\sqrt\Omega$, it is bounded by $P_N\|\xi\|^2$, uniformly in $L$. The third term is bounded by $P_N\|\xi\|\|\eta\|$: place a factor $\Omega^{1/2}$ on $U^o\xi_h$ and $\Omega^{-1/2}$ on $X_\epsilon^*\psi$, and use the fixed-weight versions of (8) and the inverse-radius bound for $U^o$.

The fourth term is bounded by $P_NM\|\Omega^{-2}P_o\psi\|$, hence by $C_{N,R,q}M^2$ from (3). In the second term move $P_{o,\epsilon}^0$ onto $U^o\xi_h$. Its principal part is bounded by

$$
\|\Omega d_h\|\,
\|\Omega^{-1}U^oP_{o,\epsilon}^0\xi_h\|
\le P_NM\|\Omega^{-2}P_{o,\epsilon}^0\xi_h\|
\le C_{N,R,q}M^2.
\tag{13}
$$

The remaining commutator part is bounded by (8) and (11). All rational generators converge in the weight-minus-two space used in (3); their resolvent bounds follow from the coordinate dilation flow with growth $e^{2|t|}$, taking $\epsilon<1/8$. The same fixed-weight bounds apply to $X_\epsilon$ and the regularized commutators by their resolvent formulas. Consequently every term in the imaginary part of (12) has the required limit.

It follows that the actual weighted outside current exists and satisfies

$$
\boxed{
|\mathcal J_{o,k}^L|
\le C_{N,R,q}M^2,
\qquad
\mathcal J_{o,k}^L
=-\frac{2q}{16}\sum_\alpha\operatorname{Im}
\langle r_L\mathcal B_{k,\alpha}\eta\Gamma_\alpha,
P_o(r_L\eta)\rangle.
}
\tag{14}
$$

For stopped coordinates the pairing in (14) denotes the preceding rational limit. For free coordinates it is the ordinary weighted pairing at each fixed $L$, since $\Omega\mathcal B_k\eta\in L^2$ and the original free derivative is in $L^2$. No positive moment has been inferred while estimating this limit.

## Complete correction and marked descendant current

For insertion $k$, let $F_v$ be its original marked descendant-free dilation and $F_o$ its outside-free dilation. On every actual terminal product, $F_{\rm all}=F_v+F_o$ exactly, and therefore

$$
A_{h,F_{\rm all}}=A_{h,F_v}+A_{h,F_o}.
\tag{15}
$$

All three free currents are absolutely defined at fixed $L$. Summing (14) over the at most $N-1$ original insertions gives the completed comparison

$$
\boxed{
J_B(A_{h,F_{\rm all}};\eta)
=\sum_k\mathcal J_{{\rm desc},k}^L+O_{N,R,q}(M^2),
}
\tag{16}
$$

uniformly in $L$. This is a direct comparison for the complete correction in the growing escape identity. It does not require a weighted version of the old stopped virial identity or subtraction of separately defined unbounded interacting currents.

The actual primitive decomposition of each descendant current keeps exactly its radial and angular pieces and local diagonal. The copied-discard and radial transport errors have weight $5/2$. Their pairings with $A_{h,F_v}\eta$ are uniformly finite, because

$$
\|\Omega^{-5/2}A_{h,F_v}\eta\|
\le C_N\left(R^{-1/2}E_f[\eta]^{1/2}+R^{-3/2}M\right).
\tag{17}
$$

The accepted weighted diagonal bound is $\epsilon E_f^L[\eta]+C_{N,R,q,\epsilon}M^2$. The remaining assembly input is precisely the weighted primitive radial sign with its stopped and outside energy costs, derived next.

The compatible ancestor current also has a uniformly finite lift. The explicit bounded rows in the accepted ancestor proof preserve every fixed radius weight, by the same fixed-gate argument as (8). Its commutator formula therefore gives $\|\Omega^{p+1}[\mathcal B_k,P_v]\Omega^{-p}\|\le P_{N,p}$ for the full marked-ancestor dilation $P_v$. At $p=-1/2$, its expectation on $r_L\eta$ is bounded by $P_NM^2$. The difference between $r_L\mathcal B_k\eta$ and $\mathcal B_kr_L\eta$ has weight $7/2$ by (5), so (3) bounds its pairing with $P_v(r_L\eta)$. Thus that weighted ancestor current is $O_{N,R,q}(M^2)$ as well. The direct free identity (15) makes its subtraction unnecessary in (16).

## Weighted primitive radial comparison

Use a separate parameter $0<\sigma<1/4$ for the original radial auxiliary coefficient, reserving $\tau$ for the angular theorem. In the notation of [Actual radial sign](stopped-descendant-current.md), let

$$
\rho=\rho_1(r_v/R_c),\qquad
R_c^2=R^2+\delta^2|s|^2,\qquad
\mathcal F=\mathcal F_0\rho,\qquad
\eta_{\rm ext}=\mathcal Fu,
\tag{18}
$$

where $\mathcal F_0$ is the same bounded original row with only its initial radial factor omitted. Define

$$
\beta_\sigma=\beta(\rho/\sigma),\qquad
b_\sigma=\beta_\sigma/\rho,\qquad
\xi_\sigma=\mathcal Fb_\sigma u=\mathcal F_0\beta_\sigma u.
\tag{19}
$$

The quotient is extended by zero near $\rho=0$, exactly as before. No actual coefficient is divided by a profile, and no graph bound for the bare row $\mathcal F_0$ is used. All profile and Clifford transports below are the original scalar radial transports.

Put $M_L=\|r_L\eta\|$. The moderate-weight source estimate and prefix norm capture of the weighted-escape note apply to the already canonical input $u$. With $\psi_\sigma=r_{L,{\rm out}}\xi_\sigma$, the exact original source formula is

$$
T'\xi_\sigma-q\xi_\sigma\Gamma
=\mathcal F_0\beta_\sigma g
-i\mathcal F c(db_\sigma)u
+E b_\sigma u,
\qquad E=T'\mathcal F-\mathcal FT.
\tag{20}
$$

The first two terms after multiplication by $r_L$ have norm at most $P_N\sigma^{-3/2}R^{-1}M_L+C_{N,R,q,\sigma}M$. This uses moderate analysis, the actual prefix source, and the old first-derivative budget for $b_\sigma$; the factor $\rho$ in $\mathcal F$ is retained. For the last term, the all-form canonical weighted intertwiner on the *original unweighted* canonical vector $b_\sigma u$ gives

$$
\|r_{L,{\rm out}}E b_\sigma u\|_{\rm rms}
\le R^{-1/2}\|\Omega_{\rm out}E b_\sigma u\|_{\rm rms}
\le C_{N,R,q,\sigma}M.
\tag{21}
$$

The derivative of $r_L$ in the charge product rule is uniformly finite on $\xi_\sigma$. Consequently

$$
T'\psi_\sigma=q\psi_\sigma\Gamma+g^{\psi_\sigma},
\qquad
\|g^{\psi_\sigma}\|_{\rm rms}
\le\frac{P_N\sigma^{-3/2}}R M_L+C_{N,R,q,\sigma}M.
\tag{22}
$$

All positive weighted vectors here are multiplied after extraction. Equation (21) invokes only an all-form bound on a bounded scalar multiple of the original canonical prefix, never an eigenstate extraction theorem on a weighted physical state.

For clarity, the first derivatives of the growing weight include all three coordinate groups. Write the surviving marked coordinates as $(y,z)$ and outside coordinates as $s$, and set $\lambda=L/(L+\Omega)$. Then

$$
dr_L=\frac{r_L\lambda}{2\Omega^2}
(y\cdot dy+z\cdot dz+s\cdot ds).
\tag{23}
$$

Thus, with $C_y=c(y)$, $C_z=c(z)$, and $C_s=c(s)$,

$$
\begin{aligned}
g^{r_L\xi}&=r_Lg^\xi-i\frac{r_L\lambda}{2\Omega^2}(C_y+C_z+C_s)\xi,\\
S(r_L\xi)&=r_LS\xi-i\frac{r_L\lambda}{2\Omega^2}C_y\xi,\\
O(r_L\xi)&=r_LO\xi-i\frac{r_L\lambda}{2\Omega^2}C_s\xi,\\
F_v(r_L\xi)&=r_LF_v\xi-i\frac{r_L\lambda|z|^2}{2\Omega^2}\xi.
\end{aligned}
\tag{24}
$$

Here $S$ contains all marked stopped charges and $O$ the complete outside canonical charge. Every charge derivative of the weight costs at most $C\|\Omega^{-1/2}\xi\|$, hence at most $CM/\sqrt R$ on the original radial coefficient. The spectator derivative is retained explicitly.

The old scalar mismatches also give the required weighted replacement on the same output product. Write $h_\rho=c(d\rho_f)$, $\xi_0=\mathcal F_0u$, and

$$
z_\sigma^h=r_L(\eta_{\rm ext}-\rho_f\xi_\sigma).
\tag{25}
$$

The exact old decomposition is $\eta_{\rm ext}-\rho_f\xi_\sigma=\mathcal F(1-\beta_\sigma)u+W_\rho b_\sigma u$, with $W_a=\mathcal Fa-a_f\mathcal F$. Its weight-two scalar error becomes uniformly finite after multiplication by $r_L$. Keeping $\rho(1-\beta_\sigma)\le2\sigma$ in the first term, and using (20)--(22) in the exact forced equation, gives

$$
\begin{aligned}
\|z_\sigma^h\|&\le P_N\sigma M_L+C_{N,R,q,\sigma}M,\\
\|D_{\rm free}z_\sigma^h\|
&\le P_N\left(q\sigma+\frac{\sigma^{-3/2}}R\right)M_L
+C_{N,R,q,\sigma}M,\\
\|\Omega h_\rho r_L(\xi_0-\xi_\sigma)\|
&\le P_N\sqrt\sigma M_L+C_{N,R,q,\sigma}M,\\
\|r_L\xi_\sigma\|&\le P_NM_L+C_{N,R}M.
\end{aligned}
\tag{26}
$$

The third line uses the original Glaeser bound in the small-$\rho_f$ region and the old scalar transport of $\beta_\sigma$. The last line uses $\mathcal F_0\beta_\sigma$, whose norm and moderate-weight bound are independent of $\sigma^{-1}$. These bounds use the canonical charge graph and its free summand, with every interacting factor retained.

Since $A_{h,F_v}=r_LF_vr_L$, the two original radial slot replacements now apply to (26). The first radial transport error has weight $5/2$ and is uniformly finite by (17). All remaining mixed $MM_L$ terms are bounded, for any $\epsilon>0$, by $\epsilon q^2M_L^2+C_{N,R,q,\sigma,\epsilon}M^2$. The resulting replacement cost is

$$
\left(P_N\sqrt\sigma+\frac{P_N}{q\sigma^{3/2}R}+\epsilon\right)q^2M_L^2
+C_{N,R,q,\sigma,\epsilon}M^2.
\tag{27}
$$

The remaining radial form is exactly the old canonical radial form on $\psi_\sigma$. If $w=\rho_0^2$ and $J_w=\{c(dw),F_v\}/2$, then

$$
r_LJ_wr_L=\tfrac12\{c(dw),A_{h,F_v}\}.
\tag{28}
$$

There is no further weight residue in (28). Apply the accepted canonical radial redistribution inequality to the forced coefficient (22). It gives a positive square $c_0\|\sqrt b F_v\psi_\sigma\|^2$ with $b=-w_0'(r_v/R_c)/(r_vR_c)\ge0$, stopped cost $CE_s[\psi_\sigma]$, and outside cost $C\delta^2E_o[\psi_\sigma]$. The source-square term is bounded by $P_N\sigma^{-3}R^{-2}M_L^2+CM^2$.

On the original transition, $bh\le C\delta^{-2}/\Omega$. Equation (24) therefore returns the positive square to the original coefficient, at only a fixed numerical loss and $C\delta^{-2}R^{-1}M^2$. The stopped and outside derivative errors in (24) are also uniformly finite. For the marked stopped term, use the original exact mismatch $n_\sigma^h=r_L(\xi_\sigma-b_{\sigma,f}\eta_{\rm ext})$. Its scalar transport has weight two, so $\|n_\sigma^h\|\le CM$, while its exact forced equation gives

$$
\|T'n_\sigma^h\|_{\rm rms}
\le P_N\sigma^{-4}R^{-1}M_L+C_{N,R,q,\sigma}M.
\tag{29}
$$

Here the conservative original profile-jet bound $P_N\sigma^{-4}$ controls $\Omega|db_\sigma|$. Canonical graded decomposition and the scalar product rule consequently imply

$$
E_s[\psi_\sigma]
\le C\sigma^{-2}E_{{\rm stop},k}^{\eta,L}
+P_N\sigma^{-8}R^{-2}M_L^2+C_{N,R,q,\sigma}M^2.
\tag{30}
$$

Combining (22)--(30), and imposing $qR\ge1$ to simplify the floor terms, proves the actual weighted radial bound

$$
\boxed{
\begin{aligned}
\mathcal J_{{\rm rad},k}^L
\ge{}&c_0\|\sqrt{bh}\,F_v\xi_{k,\sigma}\|^2
-C\sigma^{-2}E_{{\rm stop},k}^{\eta,L}
-C_r\delta^2E_o^L[\xi_{k,\sigma}]\\
&-\left(P_N\sqrt\sigma+\frac{P_N}{q\sigma^8R}+\epsilon\right)q^2M_L^2
-C_{N,R,q,\sigma,\epsilon}M^2.
\end{aligned}
}
\tag{31}
$$

The constant $c_0>0$ incorporates the fixed numerical square loss, and $C_r$ incorporates the fixed outside charge product-rule loss. The spectator energy is $E_o^L[\xi]=16^{-1}\sum_\alpha\|r_LO_\alpha\xi\|^2$ on its actual product, including every outside interacting factor and free center. Neither $\delta$ nor any map has changed.

## Complete weighted energy inequality

Let

$$
\mathcal Z_{\rm rad}^L
=c_0\sum_k\|\sqrt{b_kh}\,F_{v(k)}\xi_{k,\sigma}\|^2,
\qquad
\mathcal S_0^L=C_r\delta^2\sum_kE_o^L[\xi_{k,\sigma}].
\tag{32}
$$

Use the accepted weighted angular estimate with its independent parameters $\tau,\mu$. Each marked stopped charge occurs at most $N$ times, so $\sum_kE_{{\rm stop},k}^{\eta,L}\le NE_s^L[\eta]$. Equations (16)--(17) and (31) therefore give, for arbitrary $\varepsilon_d>0$,

$$
\boxed{
J_B(A_h;\eta)
\ge\mathcal Z_{\rm rad}^L-K_0E_s^L[\eta]-\mathcal S_0^L
-\vartheta q^2M_L^2-\varepsilon_dE_f^L[\eta]
-C_{N,R,q,\sigma,\tau,\mu,\varepsilon_d}M^2,
}
\tag{33}
$$

where conservative budgets are

$$
\begin{aligned}
K_0&=CN\sigma^{-2}+\frac{NP_N}{\mu\tau^2},\\
\vartheta&\le NP_N\sqrt\sigma+N\mu+NP_N\tau^{1/4}
+\frac{NP_N}{q\sigma^8R}+\frac{NP_N}{q\tau^3R}
+\varepsilon_{\rm Y}.
\end{aligned}
\tag{34}
$$

The last term is the finite sum of freely chosen Young parameters. First choose $\sigma,\tau,\mu$ and those parameters polynomially small in rank; then enlarge the original radius floor polynomially. This makes $\vartheta\le1/8$. The constants multiplying $M^2$ need only be finite and independent of $L$.

The accepted corrected escape identity and canonical coercivity, after returning the energy filter to the actual coefficient, give

$$
\begin{aligned}
\mathfrak m_T(v;A_h)+2J_B(A_h;\eta)&=O_{N,R,q}(M^2),\\
\mathfrak m_T(v;A_h)
&\ge\tfrac32E_f^L[\eta]-C_NE_s^L[\eta]
+\kappa Z_a^2-C_{N,R,q}M^2,\\
q^2M_L^2&=E_s^L[\eta]+E_f^L[\eta]+O_{N,R,q}(M^2).
\end{aligned}
\tag{35}
$$

Here $v=f(H_{\rm can})\eta$ and $Z_a=\|\sqrt{h'(\Omega)/\Omega}\,F_{\rm all}v\|$ are unchanged from the weighted-escape note. The loss from $2$ to $3/2$ in the free coefficient uses its already proved off-shell graph bound; it changes only the stopped constant and bounded error.

Take $\varepsilon_d=1/8$ in (33) and $\vartheta\le1/8$. Substitute (33) into (35) and absorb the weighted-mass term with the last line of (35). This proves

$$
\boxed{
E_f^L[\eta]+\mathcal Z^L
\le K_NE_s^L[\eta]+\mathcal S^L+C_{N,R,q}M^2,
\qquad L\ge R,
}
\tag{36}
$$

where $\mathcal Z^L=2\mathcal Z_{\rm rad}^L+\kappa Z_a^2\ge0$, $\mathcal S^L=2\mathcal S_0^L$, and $K_N=C_N+2K_0+1/4$ after harmless enlargement. All auxiliary choices are polynomial, every constant is independent of $L$, and the radius floor may depend on the massive band and those choices. The constant in $\mathcal S^L$ can be renamed $C_r$ without changing its explicitly retained role.

This is the unconditional weighted escape assembly supplied by the original frame. In particular it does not require a positive-radius moment in advance and does not convert an unweighted stopped-energy lower bound into an upper bound.

## Spectator and stopped-energy condition

For any fixed $0<\epsilon<1$, monotone-weight analysis of $\mathcal F_0\beta_\sigma$ and the actual prefix norm comparison give $\|r_L\xi_{k,\sigma}\|^2\le M_L^2+C_{N,R}M^2$. Using (22), the complete canonical graded energy, and the bounded charge derivatives in (24), one obtains

$$
E_o^L[\xi_{k,\sigma}]
\le(1+\epsilon)\left(q+\frac{P_N\sigma^{-3/2}}R\right)^2M_L^2
+C_{N,R,q,\sigma,\epsilon}M^2.
\tag{37}
$$

Thus the sufficient generic spectator estimate following from the retained records is

$$
\mathcal S^L
\le C_r\delta^2N(1+\epsilon)
\left(1+\frac{P_N\sigma^{-3/2}}{qR}\right)^2
q^2M_L^2+C_{N,R,q,\sigma,\epsilon}M^2.
\tag{38}
$$

At the frozen $\delta=(8\sqrt N)^{-1}$, its limiting coefficient is $C_r(1+\epsilon)/64$. The fixed radial constant has not been certified small enough to make this coefficient less than one. Enlarging $R$ alone cannot remove it.

If an additional actual-range estimate supplies $\mathcal S^L\le s_0(E_s^L+E_f^L)+C M^2$ for some $s_0<1$, then (36) yields

$$
(1-s_0)E_f^L+\mathcal Z^L
\le(K_N+s_0)E_s^L+C M^2.
\tag{39}
$$

Under that additional spectator premise, a uniform upper bound on $E_s^L$ gives the first total-radius moment through (35) and monotone convergence. More generally, the unconditional sufficient requirement from (36) is $\sup_L(E_s^L+\mathcal S^L)<\infty$. Neither requirement is proved here. The assembly closes the weighted radial, angular, ancestor, outside-current, and diagonal contributions, while retaining the actual weighted spectator-energy and stopped-energy obligations. The finite-mass point-spectrum question remains unresolved.

## Forty-fifth-batch continuation

The [explicit spectator calculation](stopped-spectator-absorption.md) replaces the unspecified radial constant by a certified bound when $K_3=\sup t^3[-w_0'(t)]\le26$. An explicit smooth profile instantiates the original profile axioms and gives a spectator coefficient at most $3/4$ at the unchanged aperture. Its new complete inequality absorbs that cost. This is a theorem for the instantiated frame, not an identification of coefficient arrays from different numerical profiles.
