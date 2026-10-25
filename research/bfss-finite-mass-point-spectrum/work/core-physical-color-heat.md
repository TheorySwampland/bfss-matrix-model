# A kinetic upper color barrier for the physical core

**Batch 90 continuation.** The [joint color--potential observation](core-joint-color-potential-observation.md) applies this physical barrier to the original cap source by scalar localization, then reconstructs a finite physical patch row with its full Gram and form budget. The [collective gauge-angle estimate](core-color-window-kinetic-heat.md) improves the actual kinetic heat exponent without spending a new kinetic fraction. Strict interacting capacity remains unproved.

## Result

The physical charge inequality and the Gauss angular kinetic bound give a positive gap on sufficiently high fermion color types in a genuine bounded well domain. This uses the actual kinetic energy and Yukawa interaction together. The gap survives arbitrary coupling strength to the lower color types: finite propagation in the square-root Casimir and a weighted Sylvester equation give exponentially small high-color content on the actual low-energy spectral space.

At the scalar well $r^2\to3$, $U\to4$, the resulting upper threshold for the normalized fermion Casimir is

$$
c_\star=36\sqrt6-81=7.181630\ldots .
\tag{1}
$$

Every fixed cut strictly above $c_\star$ can be imposed with exponentially small error on the low spectral space of the true well-domain operator. The same constant bounds the limiting mean normalized Casimir of a physical low-energy well source, without a thermal or quasifree assumption. Together with the existing low-color deletion, this gives a genuine two-sided color-window heat target. The required strict capacity below $256$ is still unproved; neither well capture nor a heat upper bound is inferred from the narrower window.

This is a batch-89 derivation, pending independent review. It is distinct from the negative multiplication witnesses in [the surviving joint well](core-surviving-joint-well.md): those witnesses do not include the kinetic constraint used here.

## Actual physical input

Write

$$
\begin{gathered}
d=N^2-1,\qquad n=9d,\qquad h=d^{-1},\\
L=K+2U+2\Phi\ge0,\qquad K=-h^2\Delta_\Omega^D,\qquad
H_0=K+2U,\\
C=C_G,\qquad \mathsf K=\sqrt{C/(2N)},\qquad
0\le C\le24Nd\,I.
\end{gathered}
\tag{2}
$$

Here $\Omega$ is a bounded gauge-invariant open native domain contained in $r\le R$. The operator is the full physical Dirichlet realization of the actual BFSS expression. All fermion components, both parities and all rotation types remain. The constants $R$ and any scalar potential bounds below are independent of rank. No self-adjoint Dirichlet supercharge is needed.

Two accepted physical form estimates are used. The [charge inequality](core-casimir-potential-entropy.md#normalization), with $T=K/2$, states

$$
\langle\psi,\Phi\psi\rangle
\ge-2\sqrt{T[\psi]\,\langle\psi,U\psi\rangle}.
\tag{3}
$$

The [Gauss angular inequality](core-orbit-casimir-heat.md#native-kinetic-allocation), including radial Hardy, states

$$
\begin{gathered}
K\ge\frac1{R^2}\left[\gamma_N I+h^2p_N(C)\right],\qquad
\gamma_N=\frac{(9-2/d)^2}{4},\\
p_N(c)=\frac{9d-2}{18(N-1)}c
+\frac{c^2}{324(N-1)^2}.
\end{gathered}
\tag{4}
$$

Both are inequalities on the actual physical form domain. The angular and radial contributions in (4) use different gradient components. Neither is added to another estimate spending the same kinetic energy.

The finite-Fock Casimir projections commute with $H_0$, preserve the physical operator and Dirichlet form domains, and the Yukawa field has propagation at most one in $\mathsf K$:

$$
\mathbf1_I(\mathsf K)\Phi\mathbf1_J(\mathsf K)=0
\quad\text{if }\operatorname{dist}(I,J)>1,
\qquad
\|2\Phi\|\le M_R:=8\sqrt2R.
\tag{5}
$$

These are the actual [buffered color inputs](core-low-casimir-buffered-observation.md). They concern the full Yukawa field, including transitions outside a retained color band.

## Necessary color moment of a physical low-energy source

First let $\|\psi\|=1$, $e=q_L[\psi]$ and $u=\langle\psi,U\psi\rangle$. Equation (3) implies

$$
\frac e2\ge\left(\sqrt{T[\psi]}-\sqrt u\right)^2,
\qquad
K[\psi]\le2u+2\sqrt{2ue}+e.
\tag{6}
$$

Combining with (4) gives the exact finite-rank moment constraint

$$
\boxed{
h^2\langle\psi,p_N(C)\psi\rangle
\le R^2\left(2u+2\sqrt{2ue}+e\right)-\gamma_N.
}
\tag{7}
$$

Put $\widehat C=C/(Nd)$. The operator polynomial on the left is

$$
h^2p_N(C)
=a_N\widehat C+b_N\widehat C^2,\qquad
a_N=\frac{N(9d-2)}{18d(N-1)}\longrightarrow\frac12,\qquad
b_N=\frac{N^2}{324(N-1)^2}\longrightarrow\frac1{324}.
\tag{8}
$$

For a normalized physical sequence with $e_N\to0$, support radii $R_N^2\to3$, and $u_N\to4$, boundedness $0\le\widehat C\le24$ and (7) imply

$$
\limsup_{N\to\infty}
\left\langle\frac{\widehat C}{2}
+\frac{\widehat C^2}{324}\right\rangle
\le\frac{15}{4}.
\tag{9}
$$

Scalar Jensen on the spectral measure of $\widehat C$ therefore gives

$$
\boxed{
\limsup_{N\to\infty}\langle\widehat C\rangle
\le c_\star.
}
\tag{10}
$$

Indeed the positive root of $c/2+c^2/324=15/4$ is (1). The stronger joint first-and-second-moment statement is (9). This argument requires only the actual physical form, the displayed radius bound, and the mean potential limit. It does not require a pointwise potential ceiling, a strong Hamiltonian estimate, a fermionic eigenvector, or a bound on the balance variance.

For a bounded source map, the homogeneous version of (7) applies to each input column. In particular it constrains the actual conditional color expectation after normalizing that column; it is not a statement about the dimension fraction of a Fock spectral band.

## A positive high-color block on the true well domain

Now assume the genuine spatial domain also satisfies $U\le u_+$. For $c>0$ define

$$
\begin{gathered}
P_c^\uparrow=\mathbf1_{\{C\ge cNd\}},\\
t_N(c;R)=\frac{\gamma_N+a_Nc+b_Nc^2}{2R^2},
\qquad
t_\infty(c;R)=
\frac{81/4+c/2+c^2/324}{2R^2}.
\end{gathered}
\tag{11}
$$

For every normalized physical form vector in $\operatorname{Ran}P_c^\uparrow$, (4) gives $T[\psi]\ge t_N(c;R)$. If $t_N(c;R)>u_+$, then (3) gives the actual compressed-form gap

$$
\boxed{
A_c:=P_c^\uparrow L P_c^\uparrow
\ge g_N(c;R,u_+)P_c^\uparrow,\qquad
g_N(c;R,u_+)
=2\left(\sqrt{t_N(c;R)}-\sqrt{u_+}\right)^2.
}
\tag{12}
$$

The inequality follows by minimizing $(\sqrt T-\sqrt u)^2$ over $T\ge t_N$ and $0\le u\le u_+$. It applies to every physical high-color vector, including all multiplicities. No commutation of $C$ with $L$ is used.

Suppose $R_N^2\to3$, $u_{+,N}\to4$. For each fixed $c_2>c_\star$, there are $g>0$ and $N_0$ with $A_{c_2}\ge g$ for $N\ge N_0$. More generally, the sufficient condition is $t_\infty(c_2;R)>u_+$ with a fixed positive margin. This may fail on a larger core domain; the assertion is not extended to a domain lacking its potential ceiling.

## Transfer through a bounded interaction of arbitrary size

Fix $c_3>c_2$ with the gap just proved, and set

$$
\begin{gathered}
P_2=P_{c_2}^\uparrow,\quad Q_2=I-P_2,\quad
A=P_2LP_2,\quad B=P_2LQ_2=2P_2\Phi Q_2,\\
\Pi_E=\mathbf1_{[0,E]}(L),\qquad
0\le E\le E_\star<g,\qquad
L_E=L|_{\operatorname{Ran}\Pi_E},\\
b_i=\sqrt{c_i d/2}\quad(i=2,3),\qquad
S=P_2\Pi_E.
\end{gathered}
\tag{13}
$$

The exact Sylvester equation is

$$
AS-SL_E=-BQ_2\Pi_E.
\tag{14}
$$

The right side is supported in the boundary shell $b_2\le\mathsf K\le b_2+1$ by (5). The proof below does not require $\|B\|<g-E_\star$.

For completeness, use integer bins $F_j=\mathbf1_{[j,j+1)}(\mathsf K)$ and $W=\lfloor\mathsf K\rfloor-\lfloor b_2\rfloor$ on $\operatorname{Ran}P_2$. The interaction $V=2P_2\Phi P_2$ decomposes into at most five diagonals

$$
V=\sum_{m=-2}^{2}V_m,\qquad
V_m=\sum_jF_{j+m}VF_j,\qquad
\|V_m\|\le M_R.
\tag{15}
$$

Orthogonality of both the input bins and their shifted output bins proves the norm bound. The width two is a conservative consequence of (5). Thus, for $\alpha>0$,

$$
\begin{gathered}
A_\alpha=e^{\alpha W}Ae^{-\alpha W}=A+\mathcal E_\alpha,\\
\|\mathcal E_\alpha\|
\le4M_R(e^{2\alpha}-1)=:\delta_\alpha.
\end{gathered}
\tag{16}
$$

The scalar operator $H_0$ commutes with $W$. At each fixed rank the weight and its inverse are bounded, since the fermion space is finite dimensional. They preserve the operator domain. Choose a fixed $\alpha>0$ so small that $\delta_\alpha<(g-E_\star)/2$.

The real part of $A_\alpha$ is bounded below by $g-\delta_\alpha$. Its heat semigroup therefore has norm at most $e^{-s(g-\delta_\alpha)}$, by the norm differential inequality and bounded perturbation of $A$. Multiplying (14) by the weight and integrating the separated semigroups gives

$$
\begin{aligned}
Z:=e^{\alpha W}S
&=-\int_0^\infty
e^{-sA_\alpha}
e^{\alpha W}BQ_2\Pi_E\,e^{sL_E}\,ds,\\
\|Z\|
&\le\frac{e^{2\alpha}M_R}{g-E_\star-\delta_\alpha}.
\end{aligned}
\tag{17}
$$

The source weight is bounded by $e^{2\alpha}$ on its boundary shell. Differentiating $e^{-sA_\alpha}Ze^{sL_E}$ verifies the integral identity; approximation on the operator domain handles the unbounded diagonal part. The positive separation makes the integral converge in operator norm.

The estimate also holds in the $H_0^{1/2}$ form norm. Indeed, $H_0\le A+M_R$ on $\operatorname{Ran}P_2$, so

$$
\|H_0^{1/2}A^{-1}\|
\le\sqrt{g^{-1}+M_Rg^{-2}}.
\tag{18}
$$

Bounded perturbation inversion of $A_\alpha$, followed by
$A_\alpha Z=ZL_E-e^{\alpha W}BQ_2\Pi_E$, therefore bounds
$\|H_0^{1/2}Z\|$ uniformly. Because $H_0$ commutes with the weight, removing it on the deeper band proves

$$
\boxed{
\|H_0^{1/2}P_{c_3}^\uparrow\Pi_E\|
+\|P_{c_3}^\uparrow\Pi_E\|
\le C e^{-\alpha(b_3-b_2-2)}
\le C e^{-\eta N},
\qquad E\le E_\star.
}
\tag{19}
$$

All constants are independent of $N$ and $E$ in the stated range. The exponent uses the order-$N$ distance between fixed normalized color cuts. The norm-only estimate is insufficient for the later form comparison; (18) is the required additional graph input.

## Ordinary upper-band deletion and heat

Choose three fixed cuts $c_\star<c_2<c_3<c_4<24$ in the shrinking-well setting, or the corresponding positive-gap range of (12). Let

$$
P=P_{c_4}^\uparrow,\qquad Q=I-P,\qquad
D^\downarrow=QLQ.
\tag{20}
$$

The adjacent lower shell of $Q$ through which $2Q\Phi P$ acts lies above $c_3Nd$ for all sufficiently large $N$. Consequently both $P\Pi_E$ and that shell applied to $\Pi_E$ obey (19). The exact form decomposition, retaining its cross term, gives a number $\tau_N\le Ce^{-\eta N}$ such that

$$
\boxed{
\begin{aligned}
\bigl|q_{D^\downarrow}[Qv]-q_L[v]\bigr|
&\le\tau_N\|v\|^2,\\
0\le\|v\|^2-\|Qv\|^2
&\le\tau_N\|v\|^2,
\qquad v\in\operatorname{Ran}\Pi_{E_\star}.
\end{aligned}
}
\tag{21}
$$

The exponent is reduced once to absorb products and fixed constants. Both forms are the restrictions of the original nonnegative physical form. The Hamiltonian in (20) is the ordinary compression; no favorable local replacement for a Schur correction is introduced.

At each fixed rank the bounded-domain physical operators have compact resolvent. Min--max, injectivity of $Q$ on the low spectral space, and (21) imply

$$
\lambda_j(L)\le\lambda_j(D^\downarrow)
\le\lambda_j(L)+C\tau_N
\quad\text{whenever }\lambda_j(L)\le E_\star.
\tag{22}
$$

The fixed $E_\star$ factor in the Rayleigh denominator is absorbed in $C$. Hence for $\beta>0$,

$$
\boxed{
\operatorname{Tr}\!\left(\Pi_{E_\star}e^{-\beta L}\right)
\le e^{C\beta\tau_N}\operatorname{Tr}e^{-\beta D^\downarrow}.
}
\tag{23}
$$

For native time $\beta=t/h$, fixed $t>0$, the factor tends to one. The same holds at any varying time with $\beta_N\tau_N\to0$. This is a low-energy comparison, not a comparison of the full heat of $L$ by a factor tending to one.

## Two-sided physical window and source

The low-Casimir buffer can be imposed simultaneously. Choose its fixed lower cut $c_-$ and positive outer buffer as in [the low-energy deletion theorem](core-low-casimir-spectral-deletion.md#fixed-buffer-and-physical-domain). The simultaneous [fixed-window improvement](core-fixed-window-color-deletion.md) supplies exponential low-tail control on a fixed physical spectral interval. All color projections commute with each other and $H_0$. The positive low block, its boundary source and its finite propagation remain the same after the distant upper cut, once the fixed buffers are disjoint. Alternatively, estimate both removed tails directly on $\operatorname{Ran}\Pi_{E_\star}$.

For the low block one may use that fixed-window result directly; the same weighted Sylvester proof (13)--(19), with the weight increasing toward smaller $\mathsf K$, is another way to use its already established positive gap. Decrease $E_\star$ below both block gaps. Thus the simultaneous ordinary retained operator is

$$
R=\mathbf1_{\{c_-Nd<C<c_4Nd\}},\qquad
D^{\rm win}=RLR,
\tag{24}
$$

and (21)--(23) hold with $Q,D^\downarrow$ replaced by $R,D^{\rm win}$. Endpoint conventions at the two cuts are immaterial if used consistently with the fixed buffers. This is an operator on the actual physical color window, not the trace of a fermion projection inserted into an uncompressed exponential.

Let an actual bounded source map on the same physical well domain satisfy

$$
\|\mathcal T_N\|\le M,\qquad
q_L[\mathcal T_Nv]\le e_N\|v\|^2,\qquad e_N=o(h).
\tag{25}
$$

Use the fixed spectral observation followed by the true window:
$\mathcal O_N=R\Pi_{E_\star}\mathcal T_N$. The spectral theorem and the simultaneous version of (21) give

$$
\boxed{
\begin{aligned}
0\le\mathcal T_N^*\mathcal T_N-\mathcal O_N^*\mathcal O_N
&\le\left(\frac{e_N}{E_\star}+\tau_NM^2\right)I,\\
q_{D^{\rm win}}[\mathcal O_Nv]
&\le(e_N+\tau_NM^2)\|v\|^2.
\end{aligned}
}
\tag{26}
$$

This preserves all cross columns of the original Gram matrix and spends no additive order-$h$ energy. No strong Hamiltonian estimate is assumed for the unobserved source.

If the input dimension is $m$ and $\mathcal T_N^*\mathcal T_N\ge aI$ for fixed $a>0$, normalize $\mathcal O_N$ by its own Gram square root. Min--max or scalar spectral Jensen on the resulting $m$ orthonormal columns yields, with $\delta_N=e_N/E_\star+\tau_NM^2<a$,

$$
\operatorname{Tr}e^{-\beta D^{\rm win}}
\ge m\exp\!\left[
-\frac{\beta(e_N+\tau_NM^2)}{a-\delta_N}\right].
\tag{27}
$$

At native time this is $m(1-o(1))$. Thus a strict limiting heat capacity below the captured column count, in particular below $256$ when all $256$ columns are captured, would exclude that source. The theorem replaces the previous one-sided color complement by a smaller genuine physical window on the well domain. It does not yet establish the required upper capacity.

The coarse high-energy tail argument in [the fixed-window deletion](core-fixed-window-color-deletion.md), equation (23), applies unchanged to the simultaneous window. More explicitly, the ordinary domain restriction gives $Z_{D^{\rm win}}(\beta)\le Z_L(\beta)$, while (23) above controls the low part. The ambient bounded-ball estimate gives $Z_L(s/h)\le e^{C_s/h}$ for fixed $s>0$. Thus, for any fixed $t>s$ with $\kappa=(t-s)E_\star-C_s>0$,

$$
Z_{D^{\rm win}}(t/h)\le Z_L(t/h)
\le e^{Ct\tau_N/h}Z_{D^{\rm win}}(t/h)+e^{-\kappa/h}.
\tag{28}
$$

At such a time the strict limiting capacity question is equivalent for the two full traces. This equivalence still supplies no upper bound for either trace.

## The retained Fock dimension

The narrower window by itself does not produce an extensive reduction of the Fock dimension. This can be checked directly on the actual full representation. In the normalized tracial state $\rho_{\rm tr}=I/2^{8d}$, the one-particle color norm and the zero-covariance Wick formula in [the thermal Casimir calculation](core-thermal-casimir-band.md#wick-mean-and-the-adjoint-channel) give

$$
\langle C\rangle_{\rm tr}=4Nd,\qquad
\langle\widehat C\rangle_{\rm tr}=4,\qquad
\operatorname{Var}_{\rm tr}(\widehat C)\le\frac{4128}{d}.
\tag{29}
$$

The variance uses that note's complete quasifree bound, which includes the tracial state. For any fixed allowed $c_-<4<c_4$, set $\Delta=\min\{4-c_-,c_4-4\}>0$. Chebyshev then proves

$$
\boxed{
\frac{\dim\operatorname{Ran}R}{2^{8d}}
\ge1-\frac{4128}{d\Delta^2},
\qquad
\frac1d\log\dim\operatorname{Ran}R\longrightarrow8\log2.
}
\tag{30}
$$

This is a finite-Fock dimension statement; it is not a lower bound for physical heat. It shows why replacing the retained physical problem by a bare color-band rank cannot close the capacity target. The kinetic constraint and the actual matrix interaction must remain in that target.

## Scope and remaining work

The useful new restrictions are the exact physical moment inequality (7), the explicit well threshold (1), and exponential spectral exclusion above every fixed threshold strictly larger than it. Their mechanism uses the physical kinetic/charge relation, so negative multiplication witnesses do not contradict them. The preceding joint-well vector has only the stated upper bound $\langle\widehat C\rangle\le8$; this does not place its mean above $c_\star$ or prove its removal by the new cut. The retained window still contains substantial finite color and does not reduce to a singlet or a low-dimensional Fock sector.

The result is conditional on an actual well-domain realization or actual supported source where the displayed bounds hold. Creating such a source from a broader packet requires its legitimate spatial cutoff and its full Gram and energy budget. This note does not prove that the original source is captured by that domain, estimate the heat of $D^{\rm win}$, or control exact full-space positive eigenvalues at increasing rank.

The focused [orbit-section calculation](core-joint-well-orbit-section.md) supplies a complementary kinetic result. It makes the earlier balanced well vector stabilizer invariant and gives its exact orbit derivative cost after color projection. A curvature-controlled thin tube around that orbit has actual physical gap $12/\eta_N^2$, and a single IMS observation bounds the low-energy source mass in its inner half by $\eta_N^2e_N/12+\pi^2h^2M^2/12$. The tube radius may shrink with rank; no adequate global cover of the well or strict heat capacity follows.

The unit entry was read in full. Accepted own-unit input consists of the actual charge inequality, Gauss angular kinetic bound, bounded Yukawa coefficient, color propagation and physical form-domain statements. The moment bound, upper physical block gap, arbitrary-coupling weighted transfer and resulting upper/two-sided heat and source comparisons are derived here. The Markdown style skill is applied. No external source, numerical spectral experiment, other research unit, forum, AGENTS2.md, shared metadata or commit is part of this note.
