# The main connection current in an actual internal refinement

## Result and scope

The complete new internal connection has a vanishing total internal Euler current on the actual filtered test coefficient. Consequently its new-free current equals the negative of its remaining stopped Euler current, up to $o(X_L)$. The part in every fixed remaining-stopped ball also vanishes. The full mixed connection therefore transfers to a precise remaining-stopped tail. If the entire retained output has no remaining stopped direction, this closes its new-free connection current.

The inherited current admits a different useful reduction. A second output energy filter has an exact bounded commutator with the new-free dilation. Weighted estimates, rather than graph approximation alone, allow this filter to be inserted in the current. The complete nonisometric source then vanishes, leaving a single Hermitian connection in its exact weighted commutator form. This form retains the weight mismatch of the inherited connection.

A logarithmically wide identity-to-refinement scalar column has an arbitrarily small scalar-connection budget. Its outer transition radius is exponential in the inverse small parameter. This controls that scalar completion only; it supplies no small coefficient for the full principal internal connection.

The remaining-stopped tail and the inherited weighted commutator are not proved to vanish or to have an absorbable sign. The main spectral question remains open. This is a sixty-sixth-batch forward derivation, pending independent review. The current entry was reread in full. Accepted inputs are the [new-free physical test](stopped-new-free-current.md), [old-free current bridge](stopped-two-scale-current.md), [internal refinement](stopped-internal-tail-current.md), [ordered compatible transport](stopped-compatible-range-transport.md), and [total Euler transport](stopped-free-clifford-transport.md). They are used at the interfaces stated below, without an independent audit.

## Actual coefficient and first test

Work on the complete finite orthogonal sum of canonical patterns. All formulas include the original gates, phases, relative variables, scalar stop/core/split columns and mixed kernels. Write, with inner product linear in its second argument,

$$
\begin{aligned}
\eta&=F\Psi,\qquad Q_\alpha\Psi=q\Psi\Gamma_\alpha,\qquad q>0,\\
(T_\alpha+B_\alpha)\eta&=q\eta\Gamma_\alpha+e_\alpha,
\qquad T_\alpha=S_\alpha+D_{z,\alpha},\\
B_\alpha&=B_{{\rm aux},\alpha}+HB_{0,\alpha}H^*,\\
\zeta&=(R^2+|z|^2)^{1/2},\qquad
h=h_L(\zeta)=\frac{L\zeta}{L+\zeta},\qquad w=\sqrt h,\\
X_L&=\|w\eta\|^2\longrightarrow\infty,\qquad
\xi_L=\frac{w\eta}{\sqrt{X_L}},\qquad
\delta_{\alpha,L}=(T_\alpha-q\Gamma_\alpha^R)\xi_L\longrightarrow0 .
\end{aligned}
\tag{1}
$$

Here $z$ comprises the old free coordinates. The stopped input radius is $r=(R_0^2+|y|^2)^{1/2}$, and $\Omega$ is the old total radius. The actual coefficient and its local old-free derivatives satisfy the accepted cone
$|y|^2\le 5NR_0^2+|z|^2/15$.
All sixteen charges are retained; $\operatorname{av}_\alpha=16^{-1}\sum_\alpha$ and $\nu=1/2$.

Let $G$ be the complete actual internal refinement, independent of $z$. Its output has newly free coordinates $u$ and remaining stopped coordinates $s$. The internal output radius includes both. Write

$$
\begin{aligned}
T'_\alpha&=S'_\alpha+D_{u,\alpha}+D'_{z,\alpha},\\
E_{G,\alpha}&=(T'_\alpha+U_\alpha)G-GT_\alpha,\qquad
D'_{z,\alpha}G=GD_{z,\alpha},\\
D&=I-G^*G,\qquad
Df\in\mathcal R_{3/2}^{(r)},\qquad
E_{G,\alpha}f\in\mathcal R_{5/2}^{(r)},\qquad
U_\alpha Gf\in\mathcal R_1^{(r)} .
\end{aligned}
\tag{2}
$$

The notation $\mathcal R_\sigma^{(r)}$ includes the accepted ordered radial bounds and quasilocality, with the appropriate input and output radii. It does not assert strict spatial support after a smooth canonical filter.

Fix $f=f(H_s)$, real, smooth, compactly supported, $0\le f\le1$, equal to one on $[0,E]$ for $E>q^2$. Assume actual internal escape, independently of any current estimate:

$$
\begin{aligned}
&\|\mathbf1_{\{r\le A\}}\xi_L\|\longrightarrow0
\quad\text{for every fixed }A,\\
&K=Gf,\qquad \phi=K\eta,\qquad
\rho_L=\frac{w\phi}{\sqrt{X_L}}=K\xi_L,\\
&\|\rho_L\|\longrightarrow1,\qquad
(T'_\alpha-q\Gamma_\alpha^R)\rho_L\longrightarrow0 .
\end{aligned}
\tag{3}
$$

The last line is the accepted canonical Weyl conclusion. It is not a physical point-state assertion. The physical point state is always $\Psi$.

Set $A_u=A_{u,0}=-i(u\cdot\nabla_u+d_u/2)$. At fixed $L$, first insert smooth outer cutoffs in the free coordinates. For a physical energy cutoff $b_{\rm ph}$ equal to one on $\Psi$, the actual bounded symmetric test is

$$
b_{\rm ph}F^*K^*A_{u,L,R}KF b_{\rm ph},
\qquad A_{u,L}=hA_u=wA_uw.
\tag{4}
$$

The filter $f$ commutes with each $T_\alpha$. Hence the equation evaluated by this test is exactly

$$
(T'_\alpha+U_\alpha)\phi
=q\phi\Gamma_\alpha+E_{G,\alpha}f\eta+Ke_\alpha-KB_\alpha\eta .
\tag{5}
$$

In particular the last input in (5) is the full $\eta$. Define

$$
\begin{aligned}
\mathcal J_{U,u,L}
&=-2q\,\operatorname{av}_\alpha
 \operatorname{Im}\langle U_\alpha\phi\Gamma_\alpha,hA_u\phi\rangle,\\
\mathcal J_{B,K,u,L}
&=-2q\,\operatorname{av}_\alpha
 \operatorname{Im}\langle KB_\alpha\eta\Gamma_\alpha,hA_u\phi\rangle .
\end{aligned}
\tag{6}
$$

The preceding batch proves that both complete source currents on the right side of (5) are $o(X_L)$ and that

$$
\frac{\mathcal V_{u,L}}2+
 \mathcal J_{U,u,L}+\mathcal J_{B,K,u,L}=o(X_L).
\tag{7}
$$

It also proves
$\mathcal V_{z,L}+\mathcal V_{u,L}
\ge\nu\|\sqrt h\,\nabla_u\phi\|^2+
\nu(2-\kappa_1^2)\|\sqrt h\,\nabla_z\phi\|^2-C\|\Psi\|^2$
for a fixed $\kappa_1<1$. This uses radial quasilocality after $f$, with no spatial test partition. The present note treats the two main currents in (7).

## Exact Hermitian form

Because $U_\alpha$ is Hermitian and independent of the old free coordinates, it commutes with $w$. At finite outer cutoff, symmetry gives

$$
\begin{aligned}
\frac{\mathcal J_{U,u,L}}{X_L}
&=q\,\operatorname{av}_\alpha
 \operatorname{Re}\langle\rho_L\Gamma_\alpha,
              i[U_\alpha,A_u]\rho_L\rangle,\\
\mathcal J_{B,K,u,L}
&=q\,\operatorname{av}_\alpha
 \operatorname{Re}\langle\eta\Gamma_\alpha,
              i[B_\alpha,K^*hA_uK]\eta\rangle .
\end{aligned}
\tag{8}
$$

These commutators are weak forms defined by their displayed current pairings and cutoff limits. Equation (8) does not require a separately bounded derivative of $U_\alpha$ or $B_\alpha$.

There is a useful precise form for a general Hermitian correction $C_\alpha$. Put
$\widetilde C_{\alpha,L}=wC_\alpha w^{-1}$.
For an internal symmetric test $A$ commuting with $w$,

$$
\begin{aligned}
\mathfrak D_{C_\alpha,w}(A)
&:=i(\widetilde C_{\alpha,L}^{\,*}A
                 -A\widetilde C_{\alpha,L})\\
&=w^{-1}i[C_\alpha,wAw]w^{-1},\\
-2\operatorname{Im}
 \langle\widetilde C_{\alpha,L}\rho\Gamma_\alpha,A\rho\rangle
&=\operatorname{Re}
 \langle\rho\Gamma_\alpha,\mathfrak D_{C_\alpha,w}(A)\rho\rangle .
\end{aligned}
\tag{9}
$$

For $U_\alpha$, (9) reduces to $i[U_\alpha,A]$. For the inherited correction it generally does not. If one formally separates the skew-adjoint part of $\widetilde C_{\alpha,L}$, it is
$\tfrac12w^{-1}[h,C_\alpha]w^{-1}$.
No separate uniform estimate on the resulting pieces is needed or asserted here. The whole form (9) is retained.

## Inserting an output energy filter in a growing current

Let

$$
H'_{\rm int}=H'_s+H_u,\qquad
k=k(H'_{\rm int}),\qquad
0\le k\le1,\qquad k=1\text{ on }[0,E'],\qquad E'>q^2,
\tag{10}
$$

where $k$ is smooth and compactly supported. It excludes the old free energy $H_z$, and therefore commutes with $w$. Since $A_u$ differentiates only the new free variables and $i[H_u,A_u]=2H_u$, joint functional calculus gives the exact bounded commutator

$$
i[k,A_u]=2H_uk'(H'_{\rm int}),\qquad
kA_uk=A_uk^2+[k,A_u]k
       =\frac12\{k^2,A_u\}.
\tag{11}
$$

The total canonical Weyl property in (3) and
$H'_{\rm int}\le H'_{\rm int}+H_z$ give

$$
\begin{aligned}
\|(k^2-1)\rho_L\|
+\|\nabla_u(k^2-1)\rho_L\|&\longrightarrow0,\\
\|[k,A_u]k\rho_L\|&\longrightarrow0,\\
\|r^{-1}A_u(k^2-1)\rho_L\|&\longrightarrow0 .
\end{aligned}
\tag{12}
$$

For the last line use $|u|\le r$ and the positive radius floor. The spectral support of $k'$ lies strictly above $q^2$, which proves the second line.

Consequently, for any actual source family $b_L$ satisfying
$\sup_L(\|b_L\|+\|rb_L\|)<\infty$,

$$
\begin{aligned}
&\langle b_L\Gamma_\alpha,kA_uk\rho_L\rangle
 -\langle b_L\Gamma_\alpha,A_u\rho_L\rangle\\
&\quad=
 \langle rb_L\Gamma_\alpha,
          r^{-1}A_u(k^2-1)\rho_L\rangle
 +\langle b_L\Gamma_\alpha,[k,A_u]k\rho_L\rangle
 \longrightarrow0 .
\end{aligned}
\tag{13}
$$

This is a weighted current comparison. It does not follow merely from $\rho_L-k\rho_L\to0$ in a canonical graph.

The accepted estimates in the preceding batch supply the hypothesis of (13) for

$$
b_L=U_\alpha\rho_L,\qquad
b_L=K\mathcal B_{\alpha,L}\xi_L,\qquad
\mathcal B_{\alpha,L}=wB_\alpha w^{-1},
\tag{14}
$$

and for the two source terms of (5) after normalization. Thus $kA_uk$ can be inserted into (6) at a cost $o(X_L)$. This comparison concerns the test $K=Gf$. It does not compare the growing currents of $K$ with those of the different unfiltered coefficient $G\eta$.

## Complete inherited compression

Let

$$
\begin{aligned}
D_K&=I-K^*K=(1-f^2)+fDf,\qquad 0\le D_K\le I,\\
C_{K,\alpha}&=U_\alpha+KB_\alpha K^*,\\
(T'_\alpha+C_{K,\alpha})\phi
&=q\phi\Gamma_\alpha+
 E_{G,\alpha}f\eta+Ke_\alpha-KB_\alpha D_K\eta .
\end{aligned}
\tag{15}
$$

All operators in (15) have their original orders. In particular
$KB_\alpha K^*\phi+KB_\alpha D_K\eta=KB_\alpha\eta$.
The correction $C_{K,\alpha}$ is Hermitian. The exact physical test with the second filter is

$$
\boxed{
b_{\rm ph}F^*K^*kA_{u,L,R}kKF b_{\rm ph}.
}
\tag{16}
$$

Here $k$ supplies a bounded output internal graph even before any limiting argument.

The nonisometric-source estimate of the preceding batch extends to this $K$. The needed facts are
$\|D_K\xi_L\|\to0$, $[D_K,\zeta]=0$, and the uniform radial bound
$\|rD_Kr^{-1}\|\le C$.
The first follows from (2)--(3) and the vanishing off-band input. The other two follow from internality and the ordered smooth-filter bounds.

For completeness, set
$W=\sqrt{h_L(\Omega)}$ and $m_L=W/w$ on the input. Monotonicity of $h_L$ gives

$$
m_L^2\le\frac{\Omega}{\zeta}
 \le C(1+r/\zeta),\qquad
\|(r/\zeta)D_K\xi_L\|\le C,\qquad
\|m_LD_K\xi_L\|\le C\|D_K\xi_L\|^{1/2}.
\tag{17}
$$

The middle bound uses the actual cone on $\xi_L$, not a support claim for $D_K\xi_L$. The last bound is the Cauchy--Schwarz interpolation
$\|m v\|^2\le C(\|v\|^2+\|v\|\|(r/\zeta)v\|)$.

The accepted old connection bound is
$\|\Omega WB_\alpha W^{-1}\|\le C$.
The exact factorization

$$
\begin{aligned}
r\,kK\mathcal B_{\alpha,L}D_K\xi_L
={}&
 \bigl[r\,kK(w/W)\Omega^{-1}\bigr]
 \bigl[\Omega WB_\alpha W^{-1}\bigr]
 m_LD_K\xi_L,\\
\|r\,kK\mathcal B_{\alpha,L}D_K\xi_L\|
&\le C_k\|D_K\xi_L\|^{1/2}
\end{aligned}
\tag{18}
$$

uses only fixed radial weights for $kK$. The first bracket is bounded because $r/\Omega\le1$ on the input, $w/W\le1$, and the intervening internal maps have the accepted first-weight bounds. No commutation of $B_\alpha$ with $w$ is assumed.

Since $\|r^{-1}A_uk\rho_L\|\le C_k$, (18) proves

$$
\frac{|\mathcal J_{-KB D_K,k,L}|}{X_L}
 \le C_k\|D_K\xi_L\|^{1/2}\longrightarrow0 .
\tag{19}
$$

Equations (13), (15) and (19) replace the inherited main current by the current of the genuine Hermitian compression $KB_\alpha K^*$ in this particular physical test. Together with (7), the exact remaining normal form is

$$
\boxed{
\frac{\mathcal V_{u,L}}{2X_L}
+q\,\operatorname{av}_\alpha\operatorname{Re}
 \langle\rho_L\Gamma_\alpha,
 \mathfrak D_{C_{K,\alpha},w}(kA_uk)\rho_L\rangle
\longrightarrow0 .
}
\tag{20}
$$

The virial in (20) is the original one in (7); no comparison of unbounded principal operators is implicit. It is enough that the main current comparison was proved by (13). This reduction removes the nonisometric-source term from the principal obstruction while retaining the full connection and its weight mismatch. A sign or small norm for the form in (20) is still required.

## Total internal Euler cancellation for the full new connection

The new connection $U_\alpha$ has a stronger synthesized estimate than the separate bound $U_\alpha Gf\in\mathcal R_1^{(r)}$. Choose a smooth compact input filter $d=d(H_s)$ with $d=1$ on the support of $f$. Then

$$
\boxed{
d(H_s)G^*U_\alpha Gf(H_s)\in\mathcal R_{5/2}^{(r)}.
}
\tag{21}
$$

The scope of (21) matters. Regard the actual $G$ alone as a complete root analysis of the canonical internal product, with initial prefix $I$ and initial internal connection $U_0=0$. Equation (13) of the ordered compatible-transport note applies with the internal Hamiltonian and internal radius. Its proof uses the same bounded internal modules at every prefix, the own-slice and diagonal connection terms, and radial quasilocality. The complete stop/core/split column is retained. Old free coordinates are spectators throughout. This is the internal-root specialization of that accepted operator estimate.

The old correction $B_\alpha$ is not part of this zero-initial-connection analysis. It remains in $KB_\alpha\eta$. In particular (21) is not a statement that an arbitrary auxiliary return with nonzero initial connection makes that inherited connection strongly decaying.

Let $A_{\rm int}$ be total input internal Euler and let

$$
A'_{\rm int}=A_u+A'_s,\qquad
A'_s=-i(s\cdot\nabla_s+d_s/2).
\tag{22}
$$

For the internal BFSS product the accepted radial graph argument and Euler transport give

$$
\|r^{-1}A_{\rm int}f\|\le C_f,\qquad
[A_{\rm int},f]\text{ bounded},\qquad
X_A:=A'_{\rm int}G-GA_{\rm int}\text{ bounded}.
\tag{23}
$$

For clarity, the first bound is the internal specialization of the radial Ward/filter proof, equations (6)--(8) of the Euler-transport note. It bounds the weighted radial derivative, without asserting ordinary internal gradient control. The last bound is the actual Euler row of its equation (9). Subtracting the old free Euler from the total row is exact because $G$ is independent of $z$. It introduces no additional row.

Put $v_L=f\xi_L$, so $\rho_L=Gv_L$. The following decomposition is exact on the common radial core and extends to the test coefficients in weighted pairings:

$$
\begin{aligned}
\langle U_\alpha Gv_L\Gamma_\alpha,A'_{\rm int}Gv_L\rangle
={}&
 \langle dG^*U_\alpha Gf\xi_L\Gamma_\alpha,
                   A_{\rm int}f\xi_L\rangle\\
&+\langle G^*U_\alpha Gf\xi_L\Gamma_\alpha,
                   (1-d)[A_{\rm int},f]\xi_L\rangle\\
&+\langle U_\alpha Gf\xi_L\Gamma_\alpha,
                   X_Af\xi_L\rangle .
\end{aligned}
\tag{24}
$$

Indeed $A'_{\rm int}G=GA_{\rm int}+X_A$. Split the first resulting pairing with $d+(1-d)$ and use
$(1-d)A_{\rm int}f=(1-d)[A_{\rm int},f]$.
No dilation is commuted through $U_\alpha$.

Internal escape and the ordered decaying modules give

$$
\|r\,dG^*U_\alpha Gf\xi_L\|\longrightarrow0,\qquad
\|U_\alpha Gf\xi_L\|\longrightarrow0 .
\tag{25}
$$

For example split the input at a fixed radius $A$. The compact-radius piece tends to zero by (3); the complementary operator norm is bounded by a negative power of $A$. The ordered version of (21) is used for the first expression, whose remaining decay is $r^{-3/2}$ after multiplication by $r$. Equation (2) gives the second. No global bound on $rU_\alpha$ or $rU_\alpha G$ is inferred.

The first line of (24) is bounded by
$\|r\,dG^*U_\alpha Gf\xi_L\|\,
 \|r^{-1}A_{\rm int}f\xi_L\|$.
The other two lines vanish by (23), (25) and boundedness of $G$. Hence

$$
\boxed{
\frac{\mathcal J_{U,{\rm int},L}}{X_L}
:=-2q\,\operatorname{av}_\alpha\operatorname{Im}
 \langle U_\alpha\rho_L\Gamma_\alpha,A'_{\rm int}\rho_L\rangle
\longrightarrow0 .
}
\tag{26}
$$

This is a current identity for the actual physical test
$b_{\rm ph}F^*K^*hA'_{\rm int}KF b_{\rm ph}$,
with outer cutoffs understood. Its local stopped coefficients have a canonical graph bound, making each cutoff test bounded. Equation (24) provides the uniform weighted limit for the full current. It is not a replacement of $\rho_L$ by a nearby vector in a growing test.

The pairing with $A'_{\rm int}$ is well-defined by (23) and the radial bounds of $G$:
$r^{-1}A'_{\rm int}\rho_L$ is bounded. The canonical Weyl property bounds $\nabla_u\rho_L$, and hence $r^{-1}A_u\rho_L$. Their difference bounds $r^{-1}A'_s\rho_L$. Thus the three Euler currents can also be split directly as weighted pairings. Equations (22) and (26) imply

$$
\boxed{
\mathcal J_{U,u,L}
=-\mathcal J_{U,s,L}+o(X_L),\qquad
\mathcal J_{U,s,L}
=-2qX_L\,\operatorname{av}_\alpha\operatorname{Im}
 \langle U_\alpha\rho_L\Gamma_\alpha,A'_s\rho_L\rangle .
}
\tag{27}
$$

This cancellation concerns the full $U_\alpha$, including every scalar, fast and mixed kernel.

## Localization of the surviving stopped current

Choose a real cutoff $\chi_J(s)$ equal to one for $|s|\le J$ and zero for $|s|\ge2J$, blockwise on the remaining stopped coordinates. Define the symmetric local Euler operator and its tail by

$$
A'_{s,J}=\frac12\{\chi_J,A'_s\},\qquad
A'_{s,{\rm tail},J}=A'_s-A'_{s,J}.
\tag{28}
$$

At each fixed $J$ the stopped potential is bounded on the support of the coefficients. Local canonical Dirac regularity, together with
$(T'_\alpha)^2=H'_s+H_u+H_z$ on the physical canonical product, gives

$$
\|A'_{s,J}\rho_L\|
 \le C_J\bigl(\|T'_\alpha\rho_L\|+\|\rho_L\|\bigr)
 \le C_J .
\tag{29}
$$

One can obtain (29) by first applying a slightly larger stopped cutoff, using the nonnegative factor decomposition to bound its stopped charge graph, and then subtracting the bounded local potential. The free variables are spectators. Thus no global ordinary stopped-gradient bound is used.

Since $U_\alpha\rho_L\to0$ by (25), every fixed-$J$ local stopped current is $o(X_L)$. Combining (27)--(29) gives the new principal transfer:

$$
\boxed{
\begin{aligned}
\mathcal J_{U,u,L}
&=-\mathcal J_{U,s,{\rm tail},J,L}+o_J(X_L),\\
\mathcal J_{U,s,{\rm tail},J,L}
&=-2qX_L\,\operatorname{av}_\alpha\operatorname{Im}
 \langle U_\alpha\rho_L\Gamma_\alpha,
             A'_{s,{\rm tail},J}\rho_L\rangle .
\end{aligned}
}
\tag{30}
$$

Every kernel of $U_\alpha$ stays in the first factor. The tail is a marking of the second factor only; it is not a projection of the connection onto selected output rows. Its pairing is defined by the weighted Euler bounds above.

If the entire retained output has no remaining stopped variable, then $A'_s=0$, and (27) proves $\mathcal J_{U,u,L}=o(X_L)$. Selecting a fully free row from a larger coupled output does not give this conclusion for that row: mixed kernels can connect it to other rows.

For general output, (30) isolates the remaining-stopped tail of the complete connection. It cannot be bounded merely by tail mass. In particular internal escape of the input neither proves that this tail vanishes nor supplies its sign. It is the term that must be carried into a further stopped refinement, together with the inherited correction.

## A small scalar completion budget

There is a separate way to make the scalar identity-to-refinement connection small. Fix $J\ge R_0$ and $0<\delta\le1$, and choose

$$
\theta_{\delta,J}(r)
=\Theta\!\left(\delta\log(r/J)\right),\qquad
a=\cos\theta_{\delta,J},\quad b=\sin\theta_{\delta,J},\quad
V=\binom a b ,
\tag{31}
$$

where $\Theta$ is smooth, equal to $0$ to the left of $0$ and $\pi/2$ to the right of a fixed positive constant. Then
$V^*V=I$,
$|r\nabla\theta_{\delta,J}|\le C\delta$,
$a=1$ for $r\le J$, and $b=1$ only after a radius at most $J\exp(C/\delta)$.

On the two identical input copies let
$L_\alpha=[S_{\alpha,{\rm copy}},V]$ and set

$$
\begin{aligned}
C_{{\rm sc},\alpha}
&=L_\alpha V^*+VL_\alpha^*,\qquad
V^*L_\alpha=0,\qquad C_{{\rm sc},\alpha}V=L_\alpha,\\
C_{{\rm sc},\alpha}
&=\begin{pmatrix}
0&i\,c_\alpha(d\theta_{\delta,J})\\
-i\,c_\alpha(d\theta_{\delta,J})&0
\end{pmatrix},
\qquad \|rC_{{\rm sc},\alpha}\|\le C\delta .
\end{aligned}
\tag{32}
$$

The potential commutes with the scalar column. Equation (32) is the full Hermitian scalar completion, not one off-diagonal term.

Put $\widetilde G=\operatorname{diag}(I,G)$ and define the actual complete column and correction by

$$
\begin{aligned}
G_{\delta,J}&=\widetilde G V=\binom{aI}{Gb},\\
U_{\delta,J,\alpha}
&=\operatorname{diag}(0,U_\alpha)
       -\widetilde G C_{{\rm sc},\alpha}\widetilde G^*,\\
D_{\delta,J}&=I-G_{\delta,J}^*G_{\delta,J}=bDb,\\
E_{\delta,J,\alpha}
&=\binom{0}{E_{G,\alpha}b}
  +\widetilde G C_{{\rm sc},\alpha}
               \operatorname{diag}(0,D)V .
\end{aligned}
\tag{33}
$$

Direct expansion gives
$(T_{\delta,J,\alpha}+U_{\delta,J,\alpha})G_{\delta,J}
-G_{\delta,J}T_\alpha=E_{\delta,J,\alpha}$.
Thus the full physical source remains

$$
E_{\delta,J,\alpha}\eta+G_{\delta,J}e_\alpha
       -G_{\delta,J}B_\alpha D_{\delta,J}\eta .
\tag{34}
$$

The original internal frames have not changed. The extra scalar part
$U_{{\rm sc},\alpha}^{\rm out}
=-\widetilde G C_{{\rm sc},\alpha}\widetilde G^*$
satisfies the global bound

$$
\|rU_{{\rm sc},\alpha}^{\rm out}\|
 \le C\delta .
\tag{35}
$$

Indeed the actual $\widetilde G$ has fixed first radial-weight bounds, and (32) supplies the small multiplier. Equation (35) does not require or imply a corresponding global bound for $rU_\alpha$.

For an admissible actual normalized coefficient $\rho$ and the new-free test, (35) gives

$$
\begin{aligned}
\frac{|\mathcal J_{{\rm sc},u,L}|}{X_L}
&\le Cq\delta\,\|\rho\|
 \bigl(\|\nabla_u\rho\|+R_0^{-1}\|\rho\|\bigr)\\
&\le\epsilon\nu\|\nabla_u\rho\|^2
 +C\epsilon^{-1}\delta^2q^2\|\rho\|^2
 +Cq\delta R_0^{-1}\|\rho\|^2 .
\end{aligned}
\tag{36}
$$

The safe global floor $R_0$ suffices. No strict-support assertion for a filtered coefficient is used. If an output filter is needed to make the test graph immediate, take $\rho=G_{\delta,J}f\xi_L$ and test with $kA_uk$ instead. Then the same proof bounds the current by
$Cq\delta\|\rho\|(\|\nabla_u k\rho\|+R_0^{-1}\|k\rho\|)$,
using the first radial-weight bound of $k$. This version is the physical test (16) with $K=G_{\delta,J}f$.

The associated capture estimate is uniform in the large outer transition radius. If $d=1$ on $\operatorname{supp}f$, then

$$
\begin{aligned}
D_{\delta,J}f
&=bDd\,bf+bD[b,d]f,\\
\|D_{\delta,J}f\|
&\le C_fJ^{-3/2}+C_f\delta/J .
\end{aligned}
\tag{37}
$$

The first term uses the left radial weight of $Dd$ and the support $b=0$ for $r\le J$. The second uses finite propagation for the smooth spectral filter and
$\|\nabla b\|_\infty\le C\delta/J$.
This is a bounded commutator estimate, not an assertion that $bf$ has compact support.

For each fixed $\delta,J$, this is a legitimate complete actual scalar column. Equation (36) gives an arbitrarily small kinetic coefficient and an arbitrarily small normalized remainder by choosing $\epsilon$, then $\delta$. The price is the radius $J\exp(C/\delta)$, not a polynomial transition width. None of (31)--(37) makes the original principal $U_\alpha$ small.

## Source order and remaining task

The original unfiltered refinement identity is still

$$
\begin{aligned}
F'&=GF,\qquad B'_\alpha=U_\alpha+GB_\alpha G^*,\\
e'_\alpha&=E_{G,\alpha}\eta+Ge_\alpha-GB_\alpha D\eta .
\end{aligned}
\tag{38}
$$

All of (21)--(30) is a result for the actual test factor $K=Gf$. It does not discard the high internal-energy part of the source in (38). The separate output-filtered test of the preceding batch controls the original full $-GB_\alpha D\eta$ term; its other source terms keep their original order.

The original compatibility source
$M_I^{1/2}P(s-B_0\chi)+[T_I,M_I^{1/2}]P\chi$
retains the full $\chi$. The angular orders
$P\kappa_{\rm ang}F_c^*$ and $F_c\kappa_{\rm ang}P$
are unchanged. No canonical filter is commuted through them.

The limiting convention is to remove outer test cutoffs at fixed $L$ and fixed internal filters or scalar-column parameters, using the displayed weighted pairings. Then take $L\to\infty$ along the actual internally escaping family. The stopped cutoff $J$ in (30) is fixed during this limit. To make the scalar construction small, take the $L$ limit first at fixed $\delta,J$, then the desired $J\to\infty$ capture limit, then $\delta\downarrow0$. No estimate is obtained by exchanging an unproved tail limit with these steps.

The new exact usable principal structure is (20) and (30). The entire new internal connection has been reduced to its surviving stopped marking, with bounded stopped pieces removed. The inherited connection has been assembled into a Hermitian weighted commutator after a proved current comparison and removal of the complete nonisometric source. A uniform tail bound or an appropriate cancellation with that inherited commutator is still needed to close the new-free current descent. The finite-mass accumulation question is not resolved.

## Sixty-seventh-batch continuation

The [sixty-seventh-batch complete forest](stopped-tail-current-closure.md) changes the auxiliary stopping and completion rule and makes the entire new connection current arbitrarily small, including stopped tails and all original copied-discard feedback. Its parameter-dependent physical tests preserve the full inherited weighted current, which remains the unresolved obstruction.
