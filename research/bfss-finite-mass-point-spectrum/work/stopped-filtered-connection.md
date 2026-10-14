# Filtering the finite scalar connection

## Result and boundary

Three operations on the actual fifty-first-batch construction can be carried through a smooth stopped-energy filter.

First, on one fixed real output family $G_c$, the filter defect of its canonical finite scalar connection is a common all-sixteen-charge coboundary, modulo a strong five-halves source. Its coefficient correction has two radius powers. This uses the actual compatible finite-copy column, with its existing three-halves defect, and the complete retained correction $B^c$.

Second, the literal bare collar has a strong filtered sandwich in the precise order
$P\,r_c(b_A)f(H^\star_{s,A})E^c_{A,\mathrm{coll}}$.
The proof uses the flat zero of the original angular profile and finite propagation of a canonical stopped charge. A spatial support assertion for a spectral projection is unnecessary and is not made.

Third, the actual bounded-band auxiliary module permits one-sided passage to a common finest-leaf energy window. The discarded high-leaf-energy component already has the required center half-moment. The window must include zero, even when the original stopped band is positive.

These results do not yet glue the selected $d=c$ row in different $G_c$ families. In particular, equality of their original stopped filters would require equality of their stopped/free kinetic markings, which can fail. A common finest-leaf window avoids this particular obstruction to moment transfer, but still requires an actual common retained-product construction and charge-compatible comparison of the selected rows.

This is a fifty-second-batch forward derivation. The entry was reread in full. The accepted [actual partial connection](stopped-partial-connection.md), [refined transport](stopped-refined-transport.md), and [bounded auxiliary module](stopped-common-refinement.md) are inputs, not subjects of a new independent review.

## One fixed actual copy column

Fix the original first-cut output $c$ and its unchanged refined analysis
$G_c=F_cP_c$. On its direct sum of fine outputs $A$, put

$$
u^c=G_cw,\qquad
R_A=(r_d(b_A))_d,\qquad
R_A^*R_A=1.
\tag{1}
$$

The index $d$ is the finite physical first-cut index. It is not a count of decorated terminal trees. The scalar extensions from the accepted construction obey their canonical derivative budgets. The actual synthesized copy coefficient is

$$
Z_d^c=G_cP_d^*\widehat\chi_d
     =r_d(b_A)u^c+e_d^c,
\qquad
\|\Omega_A^{3/2}e^c\|_{\ell^2(A,d)}<\infty.
\tag{2}
$$

The bare coefficient has the established ordinary charge graph and forcing

$$
\mathcal Q_\alpha^cu^c=g_\alpha^c,\qquad
\mathcal Q_\alpha^c=T_{A,\alpha}+B_\alpha^c-q\Gamma_\alpha^R,
\qquad
\|\Omega_Ag^c\|_{\rm rms}<\infty.
\tag{3}
$$

Here $g^c=G_cf+E^c(w)$, with the literal collar retained in $E^c(w)$. Equation (3) does not assign weight five-halves to that bare source.

There are two useful canonical stopped decompositions on a fine output:

| Choice | Stopped charge and square | Free-center radius |
| --- | --- | --- |
| Fine | $S_{A,\alpha}$, $H_{s,A}=S_{A,\alpha}^2$ | $\zeta_A=(R_0^2+\lvert z_A\rvert^2)^{1/2}$, using every fine free center |
| Original marking | $S_{A,\alpha}^{(c)}=S_{A,\alpha}+D_{\mathrm{new},c,\alpha}$, $H_{s,A}^{(c)}=H_{s,A}+H_{\mathrm{new},c}$ | $\zeta_A^{(c)}=(R_0^2+\lvert z_{\mathrm{old},c}\rvert^2)^{1/2}$ |

The second choice treats centers released inside an original stopped factor as stopped coordinates. It is an operator on the fine $A$ space, not the original terminal operator $H_{s,c}$. Write $(S^\star,H^\star,\zeta^\star)$ for either consistent choice. The associated free-center weight commutes strongly with its stopped charge and filter. The total canonical charge commutes with $f(H^\star)$ for all sixteen charge labels.

## A two-power filter sandwich

Let $f\in C_c^\infty(\mathbb R)$ be real and set

$$
\mathcal F=f(H^\star),\qquad
K_f=R_A^*\mathcal F R_A-\mathcal F.
\tag{4}
$$

The filter acts identically on the finite copy index. The exact unit-column identity gives

$$
\boxed{
K_f=-\frac12\sum_d
[r_d(b_A),[r_d(b_A),\mathcal F]].
}
\tag{5}
$$

In particular this error has two radius powers, not merely the one power of an individual first commutator:

$$
\boxed{
\|\Omega_A^{p+2}K_f\Omega_A^{-p}\|
\le C_{N,f,p},
\qquad p=0,1.
}
\tag{6}
$$

The same argument shows that $\mathcal F$ preserves every fixed radius-weight space used below.

Here is the needed weighted functional-calculus argument. A canonical stopped charge is a first-order operator with bounded constant Clifford principal symbol and a multiplication potential. For a real scalar multiplier $m=r_d(b_A)$,

$$
\|\,\Omega_A[S^\star_\alpha,m]\,\|\le P_N,
\qquad
[m,[S^\star_\alpha,m]]=0.
\tag{7}
$$

Its wave has finite propagation. Also, for each fixed real $p$, commuting integer powers of the Lipschitz radius with the wave, followed by interpolation and duality, gives

$$
\|\Omega_A^p e^{itS^\star_\alpha}\Omega_A^{-p}\|
\le C_{N,p}(1+|t|/R_0)^{M_p}.
\tag{8}
$$

For an integer power the commutator loses one radius power, so its Duhamel recurrence terminates after finitely many steps. The multiplication potential does not enter this recurrence. Thus only polynomial growth in $t$ is used.

Put $g(s)=f(s^2)$. In the twice-commuted Duhamel formula for
$[m,[m,e^{itS^\star_\alpha}]]$, the term involving
$[m,[S^\star_\alpha,m]]$ vanishes by (7). Every remaining term is an ordered time integral of two factors $[S^\star_\alpha,m]$, separated by waves. Each factor supplies one inverse radius. Equations (7)--(8) therefore imply

$$
\|\Omega_A^{p+2}[m,[m,e^{itS^\star_\alpha}]]
          \Omega_A^{-p}\|
\le C_{N,p}|t|^2(1+|t|)^{M_p'}.
\tag{9}
$$

Integrate against the Schwartz function $\widehat g(t)/(2\pi)$ and use (5). The finite first-cut sum has its polynomial derivative budget. This proves (6) without counting terminal labels, differentiating a spectral-gap cutoff twice, or estimating an individual kernel of the spectral projection.

For example, any actual critical Hilbert source $h$ satisfies

$$
\|\Omega_A^{5/2}K_fh\|
\le C_{N,f}R_0^{-1/2}\|\Omega_Ah\|.
\tag{10}
$$

Thus inserting a smooth filter into a contracted scalar sandwich costs a strong source when it acts on a source of weight one.

## The connection defect is a common coboundary

Use the canonical finite-column connection on this fixed output family:

$$
L_\alpha=T_{A,\alpha}^{\rm cop}R_A-R_AT_{A,\alpha},
\qquad
C_\alpha=L_\alpha R_A^*+R_AL_\alpha^*.
\tag{11}
$$

The real unit-column identities give

$$
R_A^*L_\alpha=L_\alpha^*R_A=0,\qquad
C_\alpha R_A=L_\alpha,\qquad
R_A^*C_\alpha=L_\alpha^*.
\tag{12}
$$

Since $\mathcal F$ commutes with the canonical charges, the entire contracted connection/filter commutator is

$$
\boxed{
R_A^*[\mathcal F,C_\alpha]R_A
=R_A^*\mathcal FL_\alpha-L_\alpha^*\mathcal FR_A
=[T_{A,\alpha},K_f].
}
\tag{13}
$$

Keeping both terms in $C_\alpha$ is essential to (13). Estimating only one normal component of the filtered column would leave an unnecessary term of weight two.

Set

$$
k_f^c=K_fu^c.
\tag{14}
$$

It is the same coefficient for all sixteen charges and has $\Omega_A^2k_f^c\in L^2$. It belongs to the ordinary charge graph: from (13), the commutator $[T_{A,\alpha},K_f]$ is a sum of bounded critical scalar rows and weighted-bounded filters. The original ordinary graph of $u^c$ therefore suffices.

Use the complete equation (3), rather than omitting $B^c$:

$$
\begin{aligned}
[T_{A,\alpha},K_f]u^c
&=\mathcal Q_\alpha^ck_f^c+h_{\alpha,f}^c,\\
h_{\alpha,f}^c
&=-K_fg_\alpha^c-[B_\alpha^c,K_f]u^c.
\end{aligned}
\tag{15}
$$

Every term in $h_f^c$ is strong. Equation (10) handles $K_fg^c$. For $B_\alpha^cK_fu^c$, use the accepted critical weighted bound
$\|\Omega_A^{5/2}B_\alpha^c\Omega_A^{-3/2}\|\le P_N$
and (6). For $K_fB_\alpha^cu^c$, use (10) and the original one-power bound on $B^cu^c$. Hence

$$
\boxed{
\|\Omega_A^{3/2}k_f^c\|
+\|\Omega_A^{5/2}h_f^c\|_{\rm rms}<\infty.
}
\tag{16}
$$

The actual coefficient (2) may replace $R_Au^c$ in (13). Indeed,
$R_A^*[\mathcal F,C_\alpha]e^c$ is strong because $C_\alpha$ is critical and $\mathcal F$ preserves fixed radius weights. Thus

$$
\boxed{
R_A^*[\mathcal F,C_\alpha]Z^c
=\mathcal Q_\alpha^ck_f^c+\widetilde h_{\alpha,f}^c,
\qquad
\Omega_A^{5/2}\widetilde h_f^c\in L^2.
}
\tag{17}
$$

This is an actual compatible-copy statement. Its connection is the canonical scalar connection (11). The accepted fifty-first-batch selected-row normal form compares the original selected $d=c$ row with the corresponding canonical derivative. Equation (17) does not assert a separate strong comparison for every original partial-kernel row $d\ne c$.

On any consistently chosen fine stopped band $P=\mathbf1_I(H^\star)$, the common correction can be made before projection. In particular
$P(T_{A,\alpha}-q\Gamma_\alpha^R)k_f^c
=(T_{A,\alpha}-q\Gamma_\alpha^R)Pk_f^c$.
The retained $B^ck_f^c$ is already strong. Consequently (17) produces the same admissible common coefficient correction and strong band numerators after that projection. This does not move the original terminal projector through $F_c$.

## The literal collar after a smooth filter

Separate the original transported bare forcing as

$$
E^c_{A,\alpha}
=E^c_{A,\mathrm{coll},\alpha}
+E^c_{A,\mathrm{str},\alpha},
\qquad
\|\Omega_AE^c_{A,\mathrm{coll}}\|_{\rm rms}<\infty,
\qquad
\|\Omega_A^{5/2}E^c_{A,\mathrm{str}}\|_{\rm rms}<\infty.
\tag{18}
$$

The collar term is the literal initial row
$\sigma_cJ_c^*[T_{\mathrm{slice},\alpha},\vartheta_c]
U_c\zeta_c\kappa_cw$,
with its actual suffix and $F_c$ applied. Every compact fast gate remains present. Put $m_A^c=r_c(b_A)$.

For either fine canonical marking specified after (3),

$$
\boxed{
\|(\zeta^\star)^{5/2}m_A^cf(H^\star)
        E^c_{A,\mathrm{coll}}\|_{\ell^2(A),{\rm rms}}
\le C_{N,\delta,f}R_0^{-1/2}
\|\zeta^\star E^c_{A,\mathrm{coll}}\|_{\ell^2(A),{\rm rms}}.
}
\tag{19}
$$

This is stronger than the unfiltered support cancellation in the accepted selected-row proof. The derivation preserves the order of its scalar multiplier and filter.

Let $b_0$ be the first retained ancestor in the literal collar row. The actual radially localized input has $r\ge R_c$, and the original fast gate has $|t_c|\le2$. Therefore
$B_0^2=r^2-|t_c|^2\ge R_c^2-4$.
At the accepted large floor the radial collar derivative, supported below $B_0=R_c/2$, vanishes. On the remaining angular derivative support,

$$
q_h(b_0):=
\frac{16n^{3/2}g_h((b_0)_e)}{|b_0|}
\le1.
\tag{20}
$$

The original finite scalar factor is

$$
r_c=\omega_e\prod_{i<h}u_0(t_i)\,w_+(t_h),
\qquad
w_+(t)=\sin a(\log_2t)
\quad\hbox{near }t=1.
\tag{21}
$$

The original profile $a$ is flat at this endpoint. For each fixed integer $M$,
$0\le w_+(t)\le C_M(t-1)_+^M$ near $1$.
The grouped square root has already produced the sine in (21); it causes no loss of flatness. The normalized decoration column is separate and introduces no division by this vanishing scalar.

Let $Z_A^c$ be the closure of the fine output points reachable from this collar through the actual suffix and auxiliary gates. The sum of the removed fast-coordinate lengths is at most $2N$. After the ordinary gauge identifications,

$$
|b_A-b_0|\le2N.
\tag{22}
$$

The inherited moving-radius condition bounds the marked ancestor radius below by $c_N\delta\Omega$ on this kernel. Ordered gaps are Lipschitz. If $Z_A^c(t)$ is the radius-$v_N|t|$ wave neighborhood in the coordinates moved by $S^\star$, while the selected free coordinates are fixed, (20)--(22) give

$$
\boxed{
|m_A^c(x)|\le
C_{N,\delta,M}(1+|t|)^M(\zeta^\star(x))^{-M},
\qquad x\in Z_A^c(t).
}
\tag{23}
$$

For a displacement small relative to the marked radius, use the Lipschitz gap/radius ratio and the flatness in (21). For a larger displacement, $(1+|t|)/\zeta^\star$ has a fixed positive lower bound and $|m_A^c|\le1$ proves the same inequality. The bounded-radius part changes only the constant.

The wave of the canonical stopped charge propagates at speed at most $v_N$. This follows from the local energy argument using
$\|[S^\star,\phi]\|\le v_N\operatorname{Lip}(\phi)$;
the multiplication potential adds no speed. Fourier functional calculus and (23), with $M=2$, therefore give

$$
\|(\zeta^\star)^2m_A^cf(H^\star)\mathbf1_{Z_A^c}\|
\le C_{N,\delta}
\int_{\mathbb R}(1+|t|)^2|\widehat{f(\,\cdot\,^2)}(t)|\,dt.
\tag{24}
$$

Apply this to $(\zeta^\star)^{1/2}E_{\mathrm{coll}}$ and use
$\|(\zeta^\star)^{1/2}E_{\mathrm{coll}}\|
\le R_0^{-1/2}\|\zeta^\star E_{\mathrm{coll}}\|$.
This proves (19). The strong term in (18) is preserved by the smooth filter, so $m_A^cf(H^\star)E_A^c$ is strong as well. Only the wave evolution was assigned a spatial support, never the filtered vector.

If $P=\mathbf1_I(H^\star)$, $I\subset(0,b)$, and $f=1$ on $I$, the source

$$
h_\alpha=P\,m_A^cf(H^\star)E^c_{A,\alpha}
\tag{25}
$$

has exactly the two stopped-band numerator norms:

$$
\begin{aligned}
\|(\zeta^\star)^{5/2}F_h\|
&\le(\sqrt b+q)
\|(\zeta^\star)^{5/2}m_A^cf(H^\star)E_A^c\|_{\rm rms},\\
\|(\zeta^\star)^{3/2}G_h\|_{\ell^2}
&\le C_NR_0^{-1}
\|(\zeta^\star)^{5/2}m_A^cf(H^\star)E_A^c\|_{\rm rms}.
\end{aligned}
\tag{26}
$$

The exact boundaries of this consequence are

$$
\begin{aligned}
m_A^cPE
&=P\,m_A^cf(H^\star)E
  +[m_A^c,P]f(H^\star)E,\\
Pm_A^cu
&=Pm_A^cf(H^\star)u
  +P[m_A^c,1-f(H^\star)]u.
\end{aligned}
\tag{27}
$$

No strong estimate for the sharp commutator in the first line has been established. The smooth coefficient commutator in the second line has its ordinary one-power gain, which is sufficient for a coefficient half-moment comparison but does not alone give the required strong charge source.

## One-sided passage to a finest-leaf window

There is an actual auxiliary-module way to avoid demanding equality of the original stopped filters. Let

$$
\mathcal B=\operatorname{Ran}P_I(H_{s,c}),\qquad
I\subset(0,b),\qquad
U=F_c\kappa_c|_{\mathcal B}.
\tag{28}
$$

The accepted bounded-module recurrence gives, on the unchanged fine outputs,

$$
Q_\alpha U=UR_\alpha+g_\alpha,\qquad
R_\alpha^2=E,\quad 0\le E\le b,\qquad
\|(\Omega_Ag_\alpha)_\alpha\|_{\mathrm{op,rms}}\le G_N.
\tag{29}
$$

The canonical $Q_\alpha$ includes all descendants of an original stopped factor and the new centers released within it. Its complete correction was retained in the module recurrence and is included in the actual one-power $g_\alpha$ in (29). On each actual refined product,

$$
Q_\alpha^2=H_{\mathrm{leaf}}+K_c,\qquad
H_{\mathrm{leaf}}\ge0,\quad K_c\ge0,\quad
[H_{\mathrm{leaf}},K_c]=0.
\tag{30}
$$

Choose $0\le f\le1$ smooth, equal to one on $[0,b+\epsilon]$ and zero above $b+2\epsilon$, and put $h=1-f$. Let $\zeta_A$ use all fine free centers. Then

$$
\boxed{
\|\zeta_A^{1/2}h(H_{\mathrm{leaf}})
F_c\kappa_cP_I(H_{s,c})\|
\le C_{N,b,\epsilon}R_0^{-1/2}.
}
\tag{31}
$$

For the proof, let $W_T$ be bounded smooth truncations of $\zeta_A^{1/2}$, with
$\|[Q_\alpha,W_T]\|\le P_NR_0^{-1/2}$, and define
$Y_T=W_Th(H_{\mathrm{leaf}})U$.
Both $W_T$ and $h(H_{\mathrm{leaf}})$ commute with $H_{\mathrm{leaf}}$; the latter also commutes with each $Q_\alpha$. Its range has leaf energy at least $b+\epsilon$. Consequently

$$
\sqrt{b+\epsilon}\,\|Y_T\|
\le\|(Q_\alpha Y_T)_\alpha\|_{\mathrm{op,rms}}
\le\sqrt b\,\|Y_T\|
+R_0^{-1/2}(G_N+P_N\|U\|).
\tag{32}
$$

The second inequality uses
$Q_\alpha Y_T=Y_TR_\alpha+
W_Th(H_{\mathrm{leaf}})g_\alpha+
[Q_\alpha,W_T]h(H_{\mathrm{leaf}})U$.
Although $\Omega_A$ need not commute with the filter, the commuting center weight is enough:
$W_T\le\zeta_A^{1/2}$,
$[\zeta_A,h(H_{\mathrm{leaf}})]=0$, and
$\|\zeta_A^{1/2}g\|\le R_0^{-1/2}\|\Omega_Ag\|$.
Subtract the two spectral square roots, then pass to the monotone weight limit. This proves (31) without an input moment or a child point-spectrum hypothesis.

The accepted reconstruction identity
$\kappa_c^2=D_c+\kappa_cF_c^*F_c\kappa_c$,
with $\Omega_c^{3/2}D_cP_I$ bounded, now gives

$$
\boxed{
\|\zeta_c^{1/2}\kappa_c^2P_Iv\|
\le C_N
\|\zeta_A^{1/2}f(H_{\mathrm{leaf}})
F_c\kappa_cP_Iv\|
+C_{N,b,\epsilon}\|v\|.
}
\tag{33}
$$

Here $\zeta_c$ is the original free-center radius. It is fiberwise constant for the auxiliary operation, and it is bounded by the fine center radius after the fixed Jacobi identification. Thus the high-leaf-energy part of the actual module can be discarded for this half-moment question. The order is always $F_c\kappa_cP_I$; no multiplier is moved through the original sharp filter.

## Why the stopped marking still matters

Full-charge gluing and stopped-filter gluing have distinct algebraic requirements. Suppose a genuine common retained space and a pointwise isometry $V$ into its copies are available, with the same full Clifford principal symbol. Put

$$
L_\alpha=T_\alpha^\oplus V-VT_\alpha,\qquad
A_\alpha=V^*L_\alpha,\qquad
\mathcal C_\alpha
=L_\alpha V^*+VL_\alpha^*-VA_\alpha V^*.
\tag{34}
$$

The operator $A_\alpha=V^*T_\alpha^\oplus V-T_\alpha$ is self-adjoint on the common core. Hence $\mathcal C_\alpha V=L_\alpha$, and
$(T_\alpha^\oplus-\mathcal C_\alpha)V=VT_\alpha$.
When the scalar range connection is the real unit column above, $A_\alpha=0$ and this reduces to (11).

For a stopped Hamiltonian the principal condition is stronger. If $\pi_{s,c}$ is the orthogonal projection onto the coordinates marked stopped in output family $c$, then

$$
\sigma_2(H_s^\oplus V-VH_s)_c(x,\xi)
=\kappa\bigl(|\pi_{s,c}\xi|^2-|\pi_s\xi|^2\bigr)V_c(x).
\tag{35}
$$

A multiplication connection cannot remove this second-order principal symbol. For an explicit example, place three equal-rank scalar clusters in the center plane $z_1+z_2+z_3=0$. The cuts $1|23$ and $12|3$ mark the stopped center directions $a=(0,1,-1)/\sqrt2$ and $b=(1,-1,0)/\sqrt2$, respectively. Their kinetic symbols are $\kappa(a\cdot\xi)^2$ and $\kappa(b\cdot\xi)^2$. At $\xi=a$ the difference is $3\kappa/4=3/8$ in the canonical normalization. This limits pointwise frame gluing; it does not exclude a more general comparison.

On a truly common fine product this obstacle has the one-sided alternative used in (31): each originally marked stopped Hamiltonian has the form
$H_{\mathrm{leaf}}+K_c$ with $K_c\ge0$ commuting with $H_{\mathrm{leaf}}$. A common upper leaf-energy window is therefore natural. The actual module argument proves the corresponding half-moment transfer despite the controlled forcing of the real auxiliary maps. It does not construct a common product or a common isometry for distinct $G_c$.

## Remaining selected-row problem

The original source still selects $d=c$ in a different real family $G_c$ for each $c$. The accepted fifty-first-batch normal form and (17) now control a smooth-filter exchange for the canonical scalar connection within any one fixed family. The newly exposed bare collar is strong in the order (25), and (33) permits widening to a common upper finest-leaf window at the level of the actual moment question.

What remains is an actual common retained-product comparison that carries those different selected rows, their coefficient reconstructions and their charge equations to that common window. Such a comparison must retain the partial relative integration and every original map. Alternatively one could estimate the explicit sharp commutator in (27) in the original order. Neither step follows from copied reconstruction alone. No full stopped-band moment theorem or answer to the original point-spectrum question is asserted here.

## Source use

The derivation uses this unit's accepted [partial connection](stopped-partial-connection.md), [refined transport](stopped-refined-transport.md), [common refinement](stopped-common-refinement.md), [first-cut source](stopped-first-cut-source.md), [resonant transport](stopped-resonant-transport.md), [stopped-band propagation](stopped-band-propagation.md), and original scalar profile in [tree localization](tree-localization.md). No external literature, webpage or forum was consulted, and no numerical or symbolic research calculation was run. Only this new note was written in this batch.

## Fifty-third-batch continuation

The [actual adjoint theorem](stopped-common-leaf-transport.md) proves the weighted canonical graph needed to return both the scalar and smooth-filter common corrections to the original coefficient space, with a five-halves source and the original sharp projection left in place. A fixed finer family supplies unfiltered compatible reconstruction. Its general transition charge and common filtered-module estimates remain explicit; full selected-row gluing is not claimed.
