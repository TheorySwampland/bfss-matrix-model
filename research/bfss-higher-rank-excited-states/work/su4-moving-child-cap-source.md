# SU(4) moving child cap source

Date: 2026-10-25. Batch: 103. Status: a smooth shrinking child cap preserves the original outer form domains and has an exact transition-band commutator. The capped source and that commutator each have a selected regular response into a growing child observation, under explicit summation inequalities. The result applies to the complete same-field coarse source and retains its ground and complementary child equations. A source-side dyadic cap and a dyadic field cap are distinguished exactly. The unit [entry](../ENTRY.md) and current Next step 5 were read in full.

## Actual equation and cap

Use the unchanged coarse product and complete source:
\[
K=H_2+T_Y,\qquad T_Y=-\tfrac12\Delta_Y,\qquad
m=\langle Y\rangle,\quad r=\langle X_2\rangle,
\]
\[
(K-z)a=S_\zeta,\qquad a=J_o^*\zeta u,
\qquad
\|a\|_{\mathcal V^{\rm out}_{-1}}
+\|S_\zeta\|_{\mathcal Y_0}\le CN.
\]
As in [sublinear child interior source](su4-sublinear-child-interior-source.md), this is the entire original equation
\[
S_\zeta=J_o^*\zeta F-\Delta a-\mathcal M^*g
+J_o^*[H_4,\zeta]u,
\]
\[
F=Ar_a+I_{\rm phys}r_s,\qquad
r_a=M_d^{-1}(\xi-j^\sharp f),\qquad
r_s=\mathcal S_Af-jM_d^{-1}\xi.
\]
Every proper/probe column, metric, cut Gram, original gate/core current and independent old residual retains its existing placement.

Let \(G=\mathbf1_{\{0\}}(H_2)\). Choose a real smooth \(0\le\chi\le1\), equal to one near zero and supported below one. Fix \(\nu>0\) and a sufficiently small \(\varepsilon_0>0\), below the actual positive point gap and the threshold density window, including the fixed enlargement used below. Define the operator-valued multiplication in \(Y\)

\[
\boxed{
\varepsilon(m)=\varepsilon_0m^{-2\nu},\qquad
P_\nu(Y)=\chi\!\left(H_2/\varepsilon(m)\right)(1-G).
}
\tag{1}
\]

This is an auxiliary low continuous cap. It is not a spectral multiplier of \(K\), and it is not commuted through a physical child-position cutoff. The field in \(P_\nu a\) already contains the original \(J_o^*\zeta\).

For the outer spaces, \(\mathcal V_s^{\rm out}\) means
\(m^sv\in D((K+1)^{1/2})\), and
\(\mathcal Y_s^{\rm out}=(\mathcal V_{-s}^{\rm out})^*\).
Put
\[
0<\delta<\tfrac12,\qquad b=2-\delta,\qquad
\beta=1-\delta.
\]

## Exact cap current and domain

Let \(\ell=\log m\), \(Z=H_2/\varepsilon(m)\), and define
\[
A(Z)=Z\chi'(Z),\qquad B(Z)=Z^2\chi''(Z).
\]
Operator-norm differentiation of the bounded child spectral functions gives

\[
\begin{aligned}
\partial_{Y_j}P_\nu
&=2\nu(\partial_{Y_j}\ell)A(Z)(1-G),\\
\Delta_Y P_\nu
&=\left(2\nu(\Delta_Y\ell)A(Z)
+4\nu^2|d\ell|^2(A(Z)+B(Z))\right)(1-G).
\end{aligned}
\tag{2}
\]

The coefficient bounds \(|d\ell|\le Cm^{-1}\), \(|\Delta\ell|\le Cm^{-2}\) imply
\[
\|\partial_Y P_\nu\|\le C_\nu m^{-1},
\qquad
\|\partial_Y^2P_\nu\|\le C_\nu m^{-2}.
\]
All derivatives in (2) are supported in a child transition band
\(c\,\varepsilon(m)\le H_2\le C\,\varepsilon(m)\). They annihilate \(G\) exactly.

The cap commutes with the child charge and \(H_2\), but not with \(T_Y\). The complete commutator is

\[
\boxed{
C_\nu:=[K,P_\nu]
=-\sum_{j=1}^{18}(\partial_{Y_j}P_\nu)\partial_{Y_j}
-\tfrac12\Delta_Y P_\nu.
}
\tag{3}
\]

Both displayed terms are retained. In particular,

\[
\boxed{
P_\nu:\mathcal V_s^{\rm out}\to\mathcal V_s^{\rm out},
\qquad
P_\nu:\mathcal Y_s^{\rm out}\to\mathcal Y_s^{\rm out},
\qquad
C_\nu:\mathcal V_{-1}^{\rm out}\to L^2
}
\tag{4}
\]

are bounded for each fixed \(s\). For the first statement use
\(\partial_Y(P_\nu a)=P_\nu\partial_Ya+(\partial_YP_\nu)a\)
and charge commutation; duality gives the second. For the last,
\(m^{-1}\partial_Ya\) and \(m^{-2}a\) are controlled by the critical outer graph. No positive outer source weight follows from this raw estimate. The continuous transition-band support, rather than a positive raw weight, will control its selected response.

## Annular low cap on the complete source

Choose a bounded-overlap smooth outer partition
\(\sum_R\pi_R(Y)^2=1\), \(R=2^j\ge1\), with
\(|d^k\pi_R|\le C_kR^{-k}\). On its enlarged annulus set
\[
\varepsilon_R=\varepsilon_0R^{-2\nu}.
\]
A fixed enlargement \(c_\nu\varepsilon_R\) contains the entire child spectral support of \(P_\nu\) and its first two derivatives on that annulus. Choose a constant child cutoff
\[
\widetilde Q_R
=\widetilde\chi\!\left(H_2/(c_\nu\varepsilon_R)\right)(1-G)
\]
which is exactly one on this support. The choice of \(\varepsilon_0\) puts every such enlarged band inside the accepted continuous threshold window. Consequently, in each annular source slot,

\[
\widetilde Q_R P_\nu\pi_R^2F=P_\nu\pi_R^2F,
\qquad
\widetilde Q_R\pi_R^2C_\nu a=\pi_R^2C_\nu a.
\tag{5}
\]

These are identities on the actual spectral ranges. They replace no varying cap by a constant one.

For \(0\le h<1\), a source \(F\in\mathcal Y_{-h}^{\rm out}\) has a localized complete graph representation
\[
\pi_R^2F=f_{R,0}+D_2f_{R,1}
+\sum_{j=1}^{18}p_{Y_j}f_{R,j+1},
\qquad
\sum_R R^{-2h}\sum_k\|f_{R,k}\|^2
\le C\|F\|_{\mathcal Y_{-h}^{\rm out}}^2.
\]
Here \(D_2^2=H_2\). The representation is obtained by localizing the actual charge/momentum graph coefficients; it preserves their outer supports.

Multiplication by \(P_\nu\) leaves this estimate intact. The child charge commutes with \(P_\nu\). For each spectator term the exact order is
\[
P_\nu p_{Y_j}f
=p_{Y_j}(P_\nu f)+i(\partial_{Y_j}P_\nu)f.
\]
The extra zeroth-order coefficient is included and has size \(O(R^{-1})\). All resulting coefficients lie in the range of \(\widetilde Q_R\). Similarly, \(\pi_R^2C_\nu a\) is a Hilbert coefficient with
\[
\sum_R\|\pi_R^2C_\nu a\|^2
\le C_\nu\|a\|_{\mathcal V_{-1}^{\rm out}}^2.
\]
No child-position support is assigned to these coefficients.

## Selected source estimate

Let \(\psi_\theta\) be an actual smooth observation supported in
\(r\le Cm^\theta\), with bounded scaled derivatives. The tensor Cauchy factorization in [low child frontier return](su4-low-child-frontier-return.md), equations (6)–(9), applies to the constant envelope in (5). Its source estimate needs only the outer annular support of the Hilbert coefficients; it does not require a child frontier support.

Keep the fixed positive outer kinetic factor \(\kappa(T_Y)\), equal to one on every possible low-child on-shell outer energy. On an output annulus \(m\asymp R\), the child observation costs \(R^{b\theta}\). The continuous density contributes
\(\varepsilon_{R'}^{\beta/2}\), and the source outer trace costs \((R')^{1/2}\). Thus the complete weighted matrix is

\[
\boxed{
a_{R,R'}\le
C\varepsilon_0^{\beta/2}
R^{b\theta-t}(R')^{1/2+h-\nu\beta}.
}
\tag{6}
\]

This holds for all pairs of outer annuli. Each charge or spectator endpoint is included by the local source representation above and the complete endpoint argument of the cited factorization.

If
\[
b\theta<t,\qquad \nu\beta>\tfrac12+h,
\]
the two factors in (6) decay separately on dyadic radii. Their row and column sums converge, with uniformly vanishing tails. This proves the resonant selected estimate.

For the complementary outer factor, first fix a child cutoff \(\Xi_0(H_2)\) equal to one on the whole range of \(P_\nu\) and its derivatives. The exact remaining order is
\[
(K-z)^{-1}\Xi_0(H_2)(1-\kappa(T_Y))P_\nu F.
\]
The factor \(\kappa\) is left of \(P_\nu\); they have not been commuted. Its joint spectral denominator is gapped. In the complete graph representation, the outer Fourier multiplier and its first \(p_Y\) derivatives are bounded uniformly. The Hilbert-valued fractional Sobolev multiplier argument from [low child interior response](su4-low-child-interior-response.md) therefore gives
\[
(K-z)^{-1}\Xi_0(1-\kappa):
\mathcal Y_{-h}^{\rm out}\to\mathcal V_{-h}^{\rm out},
\qquad 0\le h<1,
\]
uniformly and norm continuously. If \(h<t\), the output observation maps this into \(\mathcal V_{-t}^{\rm out}\). This gapped part is treated globally before the annular sum.

Consequently the full source theorem is

\[
\boxed{
\begin{gathered}
0\le h<t<1,\quad t>\tfrac12,\quad
b\theta<t,\quad \nu\beta>\tfrac12+h\\
\Longrightarrow\quad
\psi_\theta(K-z)^{-1}_\pm P_\nu:
\mathcal Y_{-h}^{\rm out}\longrightarrow
\mathcal V_{-t}^{\rm out}
\quad\text{bounded and norm continuous on each selected side}.
\end{gathered}
}
\tag{7}
\]

The raw source may have a negative outer weight. The shrinking continuous spectral band is essential.

For \(C_\nu a\), use (5) directly instead of applying a second \(P_\nu\). The same proof at \(h=0\) gives

\[
\boxed{
\nu\beta>\tfrac12,\quad b\theta<t,\quad \tfrac12<t<1
\quad\Longrightarrow\quad
\psi_\theta(K-z)^{-1}_\pm C_\nu:
\mathcal V_{-1}^{\rm out}\longrightarrow
\mathcal V_{-t}^{\rm out}
\quad\text{bounded and norm continuous}.
}
\tag{8}
\]

The derivatives of the cap were not discarded or declared positive-weight sources.

For completeness, norm continuity of each fixed pair of annular blocks does not require a child-position bound on the source. With the positive compact outer momentum factor present, its localized outer time kernel decays with every inverse power of time once time exceeds a fixed multiple of the two outer radii. The child low-band evolution and charge factors remain bounded. The actual time integral between those fixed outer annuli is therefore norm integrable, on either selected side. The vanishing matrix tails in (6) pass this continuity to the full resonant sum. The global gapped term is already norm continuous.

## Whole same-field and complementary equation

The cap is bounded on the nonreal physical form core. The exact field equations are

\[
\boxed{
\begin{aligned}
(K-z)P_\nu a&=P_\nu S_\zeta+C_\nu a,\\
(K-z)(1-P_\nu)a&=(1-P_\nu)S_\zeta-C_\nu a.
\end{aligned}
}
\tag{9}
\]

The cap currents cancel on addition. On the actual nonreal cores, form uniqueness gives
\[
P_\nu a=(K-z)^{-1}P_\nu S_\zeta
+(K-z)^{-1}C_\nu a.
\]
Equations (7)–(8), with \(h=0\), prove the separate selected range of both terms and hence

\[
\boxed{
\|\psi_\theta P_\nu a\|_{\mathcal V_{-t}^{\rm out}}
\le C\left(
\|S_\zeta\|_{\mathcal Y_0}
+\|a\|_{\mathcal V_{-1}^{\rm out}}\right)
\le CN.
}
\tag{10}
\]

This is a consequence for the complete original source, including every current in \(S_\zeta\). It is not obtained by estimating only its positive part.

The ground and other child branches remain explicit. Since \(P_\nu G=0\), put \(B_\nu=1-G-P_\nu=1-\chi(H_2/\varepsilon(m))\). Then
\[
a=Ga+P_\nu a+B_\nu a,
\]
\[
(K-z)Ga=GS_\zeta,\qquad
(K-z)B_\nu a=B_\nu S_\zeta-C_\nu a.
\]
The ground contribution acquires no cap current. The complement contains the entire positive point spectrum and the continuous child energies above the moving threshold. Its lower threshold tends to zero and is not a fixed high-child gap. No selected inverse for that whole complementary source is asserted.

The original \(q\) may use the adjacent identities \(qP_\nu=P_\nu\) and \(qG=G\). It is not commuted through \(\zeta\), \(\psi_\theta\), or another physical cut. In particular the observed field is \(\psi_\theta P_\nu a\), not \(P_\nu\psi_\theta a\).

Strong convergence of the actual \(a\) in its critical outer graph and of the entire \(S_\zeta\) in \(\mathcal Y_0\), on one selected side, gives strong convergence of both response terms and (10). Bounded weak convergence in those input spaces gives the corresponding weak regular limits. The complementary equation in (9) retains its inherited nonreal realization until its own source estimate is supplied.

## Dyadic source and field placement

For constant dyadic caps
\[
Q_R=\chi(H_2/\varepsilon_R)(1-G),\qquad
\varepsilon_R=\varepsilon_0R^{-2\nu},
\]
define the operator-valued outer multiplier
\[
P_{\rm d}=\sum_R\pi_R^2Q_R.
\]
It is not identified with the smooth cap \(P_\nu\). Each \(Q_R\) commutes with \(K\) and with the outer partition, but the full \(P_{\rm d}\) satisfies

\[
\boxed{
[K,P_{\rm d}]
=\sum_R Q_R[T_Y,\pi_R^2]=:C_{\rm d}.
}
\tag{11}
\]

On any fixed outer annulus, subtract one neighboring \(Q_{R_0}\) in the derivative of this sum, using \(\sum_Rd(\pi_R^2)=0\). The differences \(Q_R-Q_{R_0}\) are supported in a fixed enlargement of the transition band \(H_2\asymp\varepsilon_{R_0}\). Thus the same \(m^{-1}\), \(m^{-2}\) derivative bounds and envelope construction apply to \(P_{\rm d}\), and (7)–(8) hold with \(P_{\rm d},C_{\rm d}\).

Source-side splitting alone introduces no field-cap current:
\[
a=\sum_R(K-z)^{-1}Q_R\pi_R^2S_\zeta
+\sum_R(K-z)^{-1}(1-Q_R)\pi_R^2S_\zeta.
\]
Both sums are the original nonreal source reconstruction. Their first sum is \((K-z)^{-1}P_{\rm d}S_\zeta\). It differs from a dyadically capped field by the exact controlled companion

\[
\boxed{
P_{\rm d}a-(K-z)^{-1}P_{\rm d}S_\zeta
=(K-z)^{-1}C_{\rm d}a.
}
\tag{12}
\]

The equality is not obtained by commuting the outer partition through propagation. If a physical child/outer cutoff is present inside \(S_\zeta\), it stays there before the constant child cap is applied.

## Intermediate-current budget

For the actual auxiliary source at \(r\asymp m^\alpha\), the child derivative of its spatial cut has size \(m^{-\alpha}\). Acting on the supplied critical graph, its complete current has the established placement
\(\mathcal Y_{\alpha-1}^{\rm out}\). Set \(h=1-\alpha\) in (7). Whenever \(1-\alpha<t\), the precise sufficient cap condition is

\[
\boxed{
\nu(1-\delta)>\tfrac32-\alpha,\qquad
(2-\delta)\theta<t.
}
\tag{13}
\]

This records the actual \(m^{1-\alpha}\) source loss. It does not treat the intermediate current as a weight-zero current. There is no upper restriction \(\nu<\alpha\) in this source theorem; such a restriction belongs to a different finite-propagation scaling argument.

The advance here is the selected control of the exact moving-cap sources and their reconstruction companions. The broad complementary child band, the other collision-row products and their complete equations remain principal. Neither a small mixed-weight operator norm nor closure of the full joined inverse is inferred from the cap decomposition.
