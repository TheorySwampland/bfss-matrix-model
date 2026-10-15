# Binary source return dwell

Date: 2026-10-16. Batch: 049. Status: an exact source-specific return representation for the completed binary defect, an actual core dwell identity, and a finite feedback formula for normalization by the original incoming extractor. The required integrated energy-graph bound is not proved. The unit [ENTRY](../ENTRY.md) was read in full. No earlier certificate was rerun; the deduction awaits independent review.

## Result

Keep the same exact comparison $K_h$, binary wave operator $W_h$, five reconstructions, four retained histories, and terminal completion from [binary terminal channel completion](binary-terminal-channel-completion.md). Its full physical defect satisfies

$$
\|\mathcal F_h^\sharp(t)\|\le Ch^6R_t^{-3},
\qquad R_t=1+t.
\tag{1}
$$

The remaining target is

$$
\int_0^\infty
\|T_K\Pi W_h^*\mathcal F_h^\sharp(t)\|\,dt\le Ch^6,
\qquad
\mathscr F_KT_K\mathscr F_K^{-1}=ih\partial_E,
\tag{2}
$$

with the exact coarea half-density and a fixed smooth strictly open channel cutoff $\Pi$. The following calculation retains the actual physical source in (2). It identifies its full-boundary return term and proves that the actual core reflection satisfies

$$
\boxed{-ihR_i(E)^*\partial_E R_i(E)=P_i(E)^*P_i(E).}
\tag{3}
$$

Here $P_i$ is the physical interior impedance Poisson map. Thus the derivative contains the actual interior probability residence operator. Neither boundary unitarity nor the small norm in (1) estimates this operator on the returned source.

For the same binary source, when its support is separated from the chosen core interface, its exterior forcing of the core is exactly a time-transport derivative. The finite source reduction and its time integral move the remaining mixed energy graph to the prepared endpoint of that interval. They do not prove that it vanishes. Early interior forcing is retained explicitly. A separate calculation below shows precisely what normalization by the original incoming extractor removes, while retaining the correlated small residual.

## Complete boundary and core derivative

Use the complete interface, physical conormal, and current coordinates of [stationary reverse port return](stationary-reverse-port-return.md#exact-exterior-return). For the exterior-source formulas below, explicitly assume the source and its local reconstruction lie outside the chosen interface and vanish on a neighborhood of it. The captured boxes eventually satisfy this at each fixed $h$ and each fixed valid interface. It need not hold at early times for an enlarged $h$-dependent stationary interface. The general interior/exterior forcing is retained below. At every finite time the actual physical output cutoffs have compact support; all collar and gluing terms remain.

Choose the positive elliptic impedance $Z$ independent of $E$ on the interval under consideration. It may depend on $h$. For the outward core conormal $N_i=h^2\partial_{n_i}/2$, put

$$
\mathcal W=\frac{2}{ih}N_i u,
\qquad
a_\pm=\frac12\left(Z^{1/2}f\pm Z^{-1/2}\mathcal W\right).
\tag{4}
$$

The actual core solution is $u=P_i(E)a_-$ and $a_+=R_i(E)a_-$. The bounded core impedance problem is invertible at every real energy, including an interior Dirichlet eigenvalue; the preceding construction proves $R_i^*R_i=R_iR_i^*=I$. This gives differentiable maps at fixed $h$. It supplies no uniform estimate for $P_i$.

Fix $a=a_-$ and differentiate the physical equation. With $u=P_i a$ and $v=\partial_Eu$,

$$
(H-E)v=u,
\qquad a_-(v)=0,
\qquad a_+(v)=R_i'a.
\tag{5}
$$

Use the inner product conjugate-linear in its first entry. Green's identity is

$$
\|u\|^2
=\langle N_i u,\gamma v\rangle-\langle\gamma u,N_i v\rangle
=-ih\langle R_i a,R_i'a\rangle.
\tag{6}
$$

The last equality follows by inserting
$f=Z^{-1/2}(a_++a_-)$ and $\mathcal W=Z^{1/2}(a_+-a_-)$ into both terms; the incoming derivatives are zero and their mixed terms cancel. Polarization proves (3). In particular,

$$
R_i'=\frac{i}{h}R_iP_i^*P_i,
\qquad
\|R_i'\|=h^{-1}\|P_i\|^2.
\tag{7}
$$

The positivity in (3) concerns a closed bounded core with this fixed impedance. No positivity statement for a reference-subtracted global scattering delay is needed. An energy-dependent impedance would add its boundary-coordinate derivative; freezing $Z$ avoids suppressing that term.

## Actual exterior source

Let $q$ be a physical source supported outside the interface. Let $R_D^+(E)$ be the actual outgoing exterior Dirichlet inverse, including every retained and complementary channel, and write

$$
w_q=R_D^+(E)q,
\qquad
g_q=N_e w_q,
\qquad
\rho_q=\operatorname{Out}(w_q).
\tag{8}
$$

Use the same unit-current normalization as the return construction. With its exact outgoing Dirichlet-to-Neumann map $\Lambda_e^+$ and radiation map $O$, define

$$
\begin{aligned}
D&=Z^{-1/2}\frac{2i}{h}\Lambda_e^+Z^{-1/2},
&R_e&=(I+D)^{-1}(I-D),\\
\mathcal J_Eq&=-(I+D)^{-1}Z^{-1/2}\frac{2i}{h}g_q,
&d_Eq&=\rho_q+OZ^{-1/2}\mathcal J_Eq,\\
T_{\rm out}&=2OZ^{-1/2}(I+D)^{-1}.
\end{aligned}
\tag{9}
$$

The conormal source is an actual exterior resolvent response. It is not a freely chosen boundary forcing. Substitution into the full Cauchy coordinates gives

$$
a_-=R_ea_++\mathcal J_Eq,
\qquad
\beta_q=T_{\rm out}a_++d_Eq.
\tag{10}
$$

Because the source is outside the core, $a_+=R_i a_-$. Therefore, on a regular nonthreshold patch of the actual matching problem,

$$
\begin{aligned}
\mathcal M&=I-R_eR_i,
&a_q&=\mathcal M^{-1}\mathcal J_Eq,\\
\mathcal Q&=T_{\rm out}R_i\mathcal M^{-1},
&\boxed{\beta_q=d_Eq+\mathcal Q\mathcal J_Eq.}
\end{aligned}
\tag{11}
$$

These identities use the full boundary space. The high-boundary elliptic reduction may be applied afterward. No norm-contractive Neumann expansion is used.

The usual fixed-$h$ stationary identification of the actual outgoing wave operator gives, almost everywhere on this nonthreshold patch,

$$
\mathscr F_KW_h^*q=c_h\,\beta_q.
\tag{12}
$$

Here $c_h$ is the fixed free spectral-to-radiation normalization in the chosen current convention, with any fixed angular phase included. It is independent of $E$ after the exact channel coarea normalization. Equation (12) can equivalently be read as the Green/Abelian representation of the actual wave-operator transform on compact sources. It is an identity at fixed $h$; it does not assert an energy-derivative bound or a uniform stationary limit. Restriction to the binary output and multiplication by $\Pi$ are understood. Other outgoing channels remain in the matching solve.

At a genuine matching kernel, the corresponding physical field has zero open radiation. Thus the radiation product in (11) annihilates its nonradiating point-state pole. Any extension through such a point must preserve that cancellation in the whole product. An estimate of the separate inverse factors in (11) is not valid there. In particular a matching kernel alone is not a counterexample to (2), since $W_h^*$ annihilates genuine point states.

## Differentiated return

Differentiating (11) on a regular patch gives the exact formula

$$
\begin{aligned}
\partial_E\beta_q={}&\partial_E(d_Eq)
+(T_{\rm out}R_i)'\mathcal M^{-1}\mathcal J_Eq
+\mathcal Q\partial_E(\mathcal J_Eq)\\
&+\mathcal Q(R_eR_i)'\mathcal M^{-1}\mathcal J_Eq.
\end{aligned}
\tag{13}
$$

For an energy-dependent source, both displayed source derivatives include its derivative. When $q=q(t)$ is the time-dependent physical vector evaluated at a fixed birth time, it is held fixed in this spectral differentiation.

Group just the two terms containing $R_i'$. The resolvent identity
$I+R_i(I-R_eR_i)^{-1}R_e=(I-R_iR_e)^{-1}$ and (7) give

$$
\boxed{
(\partial_E\beta_q)_{\rm core}
=\frac{i}{h}\mathcal Q P_i^*P_i a_q
=\frac{i}{h}\mathcal Q P_i^*P_i\mathcal M^{-1}\mathcal J_Eq.
}
\tag{14}
$$

This is a source-specific actual interior term. It vanishes precisely when the produced interior field $P_i a_q$ is orthogonal to the range of $P_i\mathcal Q^*$, in the sense of the displayed product. Injectivity of $P_i$ does not prove it nonzero after the final radiation map. Conversely, the exterior source construction gives no such orthogonality by itself. No nonzero BFSS value of (14) is claimed here.

On a regular patch the crude bound for this particular term is

$$
\|(\partial_E\beta_q)_{\rm core}\|
\le h^{-1}\|T_{\rm out}\|\,\|\mathcal M^{-1}\|^2
\|P_i\|^2\,\|\mathcal J_Eq\|.
\tag{15}
$$

It retains the actual small source. If separately proved bounds were $\|\mathcal M^{-1}\|\le Ch^{-a}$ and $\|P_i\|\le Ch^{-b}$, its explicit additional derivative loss would be $h^{-1-2a-2b}$ before the already specified spectral/current normalization. Such bounds have not been proved here; no finite numerical reconstruction order is inferred from unspecified constants. The exact source-range form (14), including its kernel cancellations, is preferable to (15).

## Same completed binary source

Write the physically localized and glued first four columns as

$$
v_{\rm loc}(t)=\sum_{i=0}^3J_i(t)u_i(t),
\qquad b_4(t)=r_3(t)u_3(t).
\tag{16}
$$

The complete triangular identities, with their actual localization defects, give

$$
\begin{aligned}
q(t)&=(H-ih\partial_t)v_{\rm loc}(t)
=\sum_{i=0}^3\mathcal E_i u_i+F_4b_4+\mathcal F_{\rm loc},\\
\mathcal F_h^\sharp(t)&=q(t)-W_hb_4(t).
\end{aligned}
\tag{17}
$$

When the support in (17) is outside the chosen interface, (12) evaluates exactly the source in (2):

$$
\boxed{
\mathscr F_K\Pi W_h^*\mathcal F_h^\sharp(t)
=\Pi(E)\left[c_h\{d_Eq(t)+\mathcal Q\mathcal J_Eq(t)\}
-\mathscr F_Kb_4(t)\right].
}
\tag{18}
$$

The known retained-source graph controls the last term and the derivative of $\Pi$ is explicit. The small norm of the complete difference in (18) is not substituted for an estimate of its derivative. In particular $q$ contains $F_4b_4$ of order $h^5R_t^{-2}$, whose cancellation with $W_hb_4$ was essential to (1).

There is a further exact relation on this source under the same separation assumption. Since $v_{\rm loc}$ vanishes near the complete inner interface, its value and conormal there are zero. The exterior resolvent identity gives

$$
R_D^+(E)q(t)
=v_{\rm loc}(t)+(E-ih\partial_t)R_D^+(E)v_{\rm loc}(t).
\tag{19}
$$

Consequently

$$
\boxed{
\mathcal J_Eq(t)=(E-ih\partial_t)\mathcal J_Ev_{\rm loc}(t),
\qquad
a_q(t)=(E-ih\partial_t)a_v(t),
\quad a_v=\mathcal M^{-1}\mathcal J_Ev_{\rm loc}.
}
\tag{20}
$$

This tests the actual source correlation. It gives temporal exactness, not a factorization $\mathcal J_Eq=\mathcal M a$ with an independently controlled local $a$. The displayed $a_v$ still contains the complete core return.

For any finite $S$, (20) yields

$$
\int_0^S e^{itE/h}a_q(t)\,dt
=-ih\left[e^{iSE/h}a_v(S)-a_v(0)\right].
\tag{21}
$$

The same identity holds after multiplication by the fixed-$E$ dwell factors in (14). It preserves both endpoints. Even if a terminal limit is justified, the initial response of $J_0(0)f_h$ remains. Equation (21) is an oscillatory vector cancellation and cannot bound the integral of graph norms in (2). Neither (20) nor the explicit subtraction of $b_4$ in (18) establishes the orthogonality required to kill (14).

If separation starts only at $t_0>0$, (19)--(21) are used from $t_0$, retaining that endpoint and the entire earlier interval. For a general time split the actual source by restriction as $q_i=q|_{\Omega_i}$ and $q_e=q|_{\Omega_e}$. Let $\mathcal L_iq_i$ solve the inhomogeneous core equation with zero incoming impedance coordinate, and set $s_iq_i=a_+(\mathcal L_iq_i)$. The exact equations become

$$
\begin{aligned}
a_+&=R_i a_-+s_iq_i,
&a_-&=R_ea_++\mathcal J_Eq_e,\\
\mathcal M a_-&=\mathcal J_Eq_e+R_es_iq_i,
&\beta_q&=d_Eq_e+\mathcal Q(\mathcal J_Eq_e+R_es_iq_i)
+T_{\rm out}s_iq_i.
\end{aligned}
\tag{21*}
$$

This restriction of the source introduces no artificial interface source. It retains the true early interior forcing and its energy derivative. If $v_{\rm loc}$ itself crosses the interface, (19) additionally has the term $-P_e^+\gamma v_{\rm loc}$, and its conormal includes $N_ev_{\rm loc}-\Lambda_e^+\gamma v_{\rm loc}$. Those physical boundary rows cannot be set to zero. Enlarging the stationary interface therefore cannot establish (18)--(20) for the whole original time interval without this correction.

## Complete incoming port test

There is a useful exact bypass if the actual conormal source belongs to the complete incoming-port range with a controlled coefficient. Let $V_e\alpha$ be the zero-Dirichlet homogeneous exterior solution with arbitrary incoming amplitude $\alpha$ in **all** open channels, and let $G_e\alpha=N_eV_e\alpha$. Set

$$
L_e=(I+D)^{-1}Z^{-1/2}\frac{2i}{h},
\qquad
T_{\rm in}=-L_eG_e.
\tag{21a}
$$

The full exterior/core scattering identity is

$$
\mathcal Q T_{\rm in}=S_{\rm gl}-S_{\rm imp}.
\tag{21b}
$$

The complete exterior scattering block is contractive and the actual global scattering matrix is unitary, so the norm of the right side is at most two. Therefore an exact factorization $\mathcal J_Eq=T_{\rm in}\alpha_q$ with a controlled $\alpha_q$ bounds this return amplitude without estimating $\mathcal M^{-1}$. This would be a pointwise amplitude statement; unitarity alone still does not bound $\partial_E S_{\rm gl}$ for the graph target (2).

Since $L_e$ is invertible between the full trace spaces, the required exact range condition is

$$
N_eR_D^+(E)q=G_e\alpha_q.
\tag{21c}
$$

It must use the complete incoming channel space, not a selected detector port. Projection onto the closure of the complete range is necessary but, if that range is not closed, is insufficient for exact membership with a controlled coefficient. Even for a finite range, its smallest nonzero singular value can depend on $h$.

The actual resolvent jump gives a precise test of (21c). The difference $R_D^+q-R_D^-q$ is a homogeneous zero-Dirichlet exterior solution. With the same incoming convention put $\alpha_q^{\rm jump}=-\operatorname{In}(R_D^-q)$. Exterior uniqueness then gives

$$
\begin{aligned}
R_D^+q-R_D^-q&=V_e\alpha_q^{\rm jump},\\
\mathcal J_Eq
&=T_{\rm in}\alpha_q^{\rm jump}-L_eN_eR_D^-q.
\end{aligned}
\tag{21d}
$$

The second term is a physical advanced response; its closed and complementary parts have not been deleted. If $P_G$ projects onto $\overline{\operatorname{Ran}G_e}$ and $Q_G=I-P_G$, the common remainder is exactly

$$
\boxed{
Q_GN_eR_D^+q
=Q_GN_eR_D^-q
=Q_GN_e\frac{R_D^++R_D^-}{2}q.
}
\tag{21e}
$$

Thus the component orthogonal to the closure of the complete incoming range is the shared principal-value conormal response. A small incoming open-channel carrier or a small jump does not estimate this shared term. Applying the actual source identity (19) on both sides gives

$$
Q_GN_eR_D^\pm q(t)
=(E-ih\partial_t)Q_GN_eR_D^\pm v_{\rm loc}(t).
\tag{21f}
$$

The same temporal correlation survives; it is not zero by that identity. The finite binary filters and the actual Sylvester remainders have not been shown to make (21e) vanish. Nor has this calculation proved a nonzero value of (21e) for the particular BFSS source. An arbitrarily accurate finite-order approximation to the range condition would retain its exact remainder before applying the uncontrolled return map.

There is a stronger exact test using the actual compact support. Suppose the complement of $\operatorname{supp}q$ has a component meeting a collar of $\Sigma$ and the region outside a sufficiently large ball. If (21c) holds, then

$$
w=R_D^+q-V_e\alpha_q
\tag{21g}
$$

has zero value and conormal at $\Sigma$. It solves the actual homogeneous physical equation on that component. Physical elliptic Cauchy uniqueness therefore makes $w$ zero there, including near infinity. But its incoming amplitude is $-\alpha_q$, since $R_D^+q$ is outgoing. Hence $\alpha_q=0$, and (21c) gives $N_eR_D^+q=0$. This uses all incoming channels and does not depend on their number, a rank count, or a selected port. In particular,

$$
\boxed{
\mathcal J_Eq\in\operatorname{Ran}T_{\rm in}
\quad\Longleftrightarrow\quad
\mathcal J_Eq=0
\qquad\text{for such a compact nonseparating source.}
}
\tag{21h}
$$

For the source in (17), this geometry holds whenever its captured boxes are separated from the chosen interface as stipulated above. Every actual reconstructed column is multiplied by its physical output cutoff and extended by zero, as in [binary Sylvester locality](binary-sylvester-locality.md#physical-localization). At each fixed time only boundedly many compact time boxes contribute. Their support lies in narrow binary cones: the child radius is fixed first and the outer speed afterward, making the child-to-outer ratio smaller than a fixed small constant. A commuting equilateral three-point shape has all three pair distances comparable, so its radial ray avoids every such binary cone. Gauge, rotation and permutation symmetrization preserve this separation of shape ratios. The ray connects a source-free collar of the inner interface to the full region beyond the compact source support; outside a large ball that complement is connected. Applying the local full Hamiltonian to $v_{\rm loc}$ does not enlarge its support. Cauchy uniqueness is applied to the original physical elliptic equation along this source-free component, not just to a truncated channel equation.

Consequently the proposed exact complete-port factorization for the same exterior $q(t)$ would require **zero** core forcing, not merely a small incoming carrier. It is impossible if that actual forcing is nonzero. This argument does not prove its nonzero value at the chosen energy. It shows what an exact factorization would entail, while retaining the full closed and complementary response. The temporal identity (20) supplies no proof of the zero-forcing condition. The initial preparation obeys this exterior argument only if its support is outside the chosen valid interface; otherwise (21*) applies.

One actual nonfactorization statement can be made without an early-source assumption. Fix $h$ and take a sufficiently late local reconstruction

$$
e_s=v_{\rm loc}(s)=v_h^\sharp(s)-W_hu_4(s)
\tag{21i}
$$

whose compact support is outside the interface. Integrating the already proved defect bound (1) from $s$ to infinity gives

$$
\|W_h^*v_h^\sharp(s)-e^{-isK_h/h}a_{\rm out}\|
\le Ch^5R_s^{-2},
\qquad
\|W_h^*e_s\|\ge1-Ch,
\tag{21j}
$$

where the second estimate uses $a_{\rm out}=f_h+O(h)$, normalized $f_h$, and $\|u_4(s)\|\le Ch^4$. If the exact complete-port factorization held for $e_s$ at almost every energy on its actual channel spectral support, (21g)--(21h) would make the exterior field zero near infinity and its core forcing zero there. The full radiating response, and hence $W_h^*e_s$, would vanish; a nonradiating homogeneous eigenfield ambiguity does not change that conclusion. Thus factorization fails on a set of energies of positive measure for this actual late reconstruction. This does not select the requested energy and does not prove nonfactorization for the particular smaller defect $\mathcal F_h^\sharp$ or $q(t)$ in (17). No quantitative lower bound for the distance to the incoming range, or for approximate preimages, follows.

## Finite source graph identity

The same endpoint appears directly in the finite dynamical reduction. On a common smooth energy core put

$$
B_i=W_h^*J_i,\quad C_i=[T_K,B_i],\quad
d_i=[T_K,r_i],\quad D_i=W_h^*\mathcal E_i,
\qquad 0\le i\le3,
\tag{22}
$$

and $B_4=W_h^*F_4$, $C_4=[T_K,B_4]$. Write $\mathcal R_K(B)=KB-BK-ih\dot B$. Exact intertwining and $[T_K,K]=ih$ give

$$
[T_K,D_i]=\mathcal R_K(C_i)-C_{i+1}r_i-B_{i+1}d_i.
\tag{23}
$$

Using $(K-ih\partial_t)u_{i+1}=-r_i u_i$, all intermediate mixed terms telescope:

$$
\boxed{
\sum_{i=0}^3[T_K,D_i]u_i+C_4b_4
=(K-ih\partial_t)\sum_{i=0}^3C_i u_i
-\sum_{i=0}^3B_{i+1}d_i u_i.
}
\tag{24}
$$

The retained commutators satisfy the actual captured bounds from [binary on-shell tail derivative](binary-on-shell-tail-derivative.md), $d_i=O(h^3R_t^{-2})$. Their contribution is controlled. The interaction-picture integral of the first term on the right of (24) is its exact finite-time boundary, including $C_0(0)f_h$. There is no algebraic cancellation of this initial mixed graph. Formula (24) is first a quadratic-form identity; a strong graph estimate or a boundary limit must not be assumed in order to prove it. The separate physical collar defects in (17) retain their own terms.

There is a convenient identity that includes those defects without separate bookkeeping. Let

$$
z(t)=e^{itK/h}W_h^*v_h^\sharp(t).
\tag{24a}
$$

Then $z'=(i/h)e^{itK/h}W_h^*\mathcal F_h^\sharp$ and, for every finite $S$,

$$
\frac{i}{h}\int_0^S e^{itK/h}(T_K-t)\Pi W_h^*\mathcal F_h^\sharp(t)\,dt
=T_K\Pi z(S)-T_K\Pi W_h^*J_0(0)f_h.
\tag{24b}
$$

This is initially a weak identity on the common energy core. The proved norm asymptotic $z(S)\to a_{\rm out}$ makes the upper boundary converge weakly by testing against $T_K\varphi$; no output graph bound is assumed. Writing $a_{\rm out}=A_{\rm out}f_h$, its limiting endpoint contains

$$
\Pi\bigl([T_K,A_{\rm out}]-[T_K,W_h^*J_0(0)]\bigr)f_h.
\tag{24c}
$$

The other two terms are $\Pi(A_{\rm out}-W_h^*J_0(0))T_Kf_h$ and $[T_K,\Pi](A_{\rm out}-W_h^*J_0(0))f_h$. The first is $O(h^5)$ on the stated input graph; the second is $O(h^6)$. The known retained commutator does not bound the matched difference in (24c). Weak endpoint convergence is weaker than the absolute integrated graph statement (2).

## Original incoming normalization

The stationary compact-jet calculation has a related exact cancellation. For this separate identity choose a matching interface enclosing the compact jet, rather than the inner interface used to put $q$ in the exterior above. In one fixed differentiable physical source chart put $P=H-E$, $f=\chi P_5$, and

$$
r=\chi P P_5,
\qquad j_\chi=[H,\chi]P_5,
\qquad
r=Pf-j_\chi,
\qquad
U=f-Rr=Rj_\chi.
\tag{25}
$$

The last equality uses the specified actual inverse and its consistent kernel normalization where defined. The field has the retained collar source $PU=j_\chi$; it is homogeneous only inside the collar. A fixed-width cutoff generally makes $j_\chi$ much larger than the small residual $r$.

That large collar source is nevertheless correlated with $r$. Write the actual finite matching reduction, including its inhomogeneous high-boundary lift, as

$$
Rr=K_{\rm reg}r+\Psi M^{-1}b_r.
\tag{26}
$$

Here $M$ is the finite matching matrix, distinct from the full-boundary $\mathcal M$ above. If $x_f$ is the finite trace/pole coordinate of the compact $f$, the forced reduction gives

$$
b_{Pf}=Mx_f,
\qquad K_{\rm reg}(Pf)+\Psi x_f=f,
\qquad b_{j_\chi}=Mx_f-b_r.
\tag{27}
$$

At a matching kernel this leaves the overlap of the small actual residual, rather than an independent large collar forcing. It does not make that overlap zero. A nonzero overlap can obstruct a finite unnormalized boundary value; a meromorphic cancellation after normalization does not retrospectively solve that forced problem at the pole.

Retain the original incoming extractor $G=\Gamma_{2,h}\mathcal C_-$, including its actual energy derivative. Set

$$
\begin{aligned}
V&=f-K_{\rm reg}r,&B&=GV,&v&=VB^{-1},\\
T&=G\Psi,&\eta&=b_rB^{-1},&L&=\Psi-vT.
\end{aligned}
\tag{28}
$$

On a patch where the displayed matrices and $A=GU$ are invertible, an exact finite-dimensional identity gives

$$
\boxed{
\widehat U=UA^{-1}=v-L\widehat M^{-1}\eta,
\qquad
\widehat M=M-\eta T,
\qquad Gv=I,\quad GL=0.
}
\tag{29}
$$

Indeed $A=(I-TM^{-1}\eta)B$ and
$M^{-1}\eta(I-TM^{-1}\eta)^{-1}=(M-\eta T)^{-1}\eta$.
Also

$$
\det\widehat M=\det M\,\frac{\det A}{\det B}.
\tag{30}
$$

Thus normalization removes only the physical component seen by $G$ and replaces the matching denominator by the source-dependent $\widehat M$. It does not remove every complementary Cauchy response. The invertibility and size of $B$ are actual source conditions, not consequences of the notation.

For a complete physical section pair $\mathcal C_\Sigma$, put
$L_\Sigma=\mathcal C_\Sigma L$ and $X=\widehat M^{-1}\eta$. Its normalized difference and derivative are exactly

$$
\begin{aligned}
\Delta_\Sigma&=\mathcal C_\Sigma(\widehat U-v)=-L_\Sigma X,\\
\Delta_\Sigma'&=-L_\Sigma'X
-L_\Sigma\widehat M^{-1}(\eta'-\widehat M'X).
\end{aligned}
\tag{31}
$$

This is sharper than estimating two large normalized columns separately or replacing the last term by an unrestricted inverse-square norm. It retains both the actual source response $X$ and its differentiated residual $\eta'-\widehat M'X$. All derivatives in (31) include $G'$, the source normalization, and the physical section convention. For example

$$
\eta'=b_r'B^{-1}-\eta B'B^{-1},
\quad B'=G'V+GV',
\quad T'=G'\Psi+G\Psi'.
\tag{32}
$$

In an energy-dependent source frame these are covariant derivatives with its connection. Changing or renormalizing that frame does not eliminate the differentiated source. A vector in $\ker M\cap\ker T$ remains in $\ker\widehat M$, but this is a statement about the complete physical matching and its kernel normalization. The projected wave-operator transform annihilates true point states, as already noted after (12).

## Scope

The new actual information is the dwell identity (3), the source-specific radiation and core derivative (11), (14), (18), the exact temporal correlation (20), the complete-port principal-value remainder (21e), the full finite-history endpoint identity (24), and the normalized finite feedback formula (29)--(31). No arbitrary replacement source is introduced. No global/moving spectral-filter annihilation is used.

The actual outgoing binary source has not been shown orthogonal to the core term in (14), nor has a nonzero value of that term been proved. The existing finite construction and source normalization do not by themselves provide its bound. Consequently (2), its proposed $O(h^4)$ energy derivative, and the sharp-energy global incoming coefficient remain unproved by this calculation. A finite polynomial loss cannot yet be assigned, because the actual source-range return/dwell budget has not been bounded.
