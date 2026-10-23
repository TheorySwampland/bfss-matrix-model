# SU(3) global fast return

Date: 2026-10-23. Batch: 086. The actual physical partition gives one global closed fast compression, with all binary, regular, coercive and core interfaces retained. Its inverse is uniformly bounded at an exterior onset proportional to the energy. This produces a numerical upper bound for an actual summand of the full physical resolvent. The noncommuting coherence and fast projections introduce an additional interface coupling; its return is controlled by the positive coherence form, including the complete binary child complement.

The research [entry](../ENTRY.md) was read fully and the current unit tree was clean. The exact connection construction is the existing [physical partition Feshbach assembly](su4-physical-partition-feshbach.md), applied here to the actual numerical SU(3) cover. The new work evaluates its global gap and physical return at the high-energy scale, and estimates the literal coherence interface inside the same global form. The numerical cover, gaps and preceding annular calculation are not re-audited. These deductions await independent review.

## Original physical partition

Let \(p=1+M\ge1\), choose

\[
R_0\ge2^{800}p,\qquad \gamma=2p,
\tag{1}
\]

and use the four original physical weights \(\chi_a\), \(a=c,b,r,e\), from [numerical physical cover](su3-numerical-physical-cover.md), with its radial core gluing moved to \(R_0\). The larger radius only decreases that radial derivative. The binary flag is intrinsic; it contains the three labeled incidences without multiplying the row count by an arbitrary chart cover. The weights obey

\[
\sum_a\chi_a^2=1,
\qquad
\left(\sum_a|d\chi_a|^2\right)^{1/2}\le2^{62}.
\tag{2}
\]

The ordinary shape derivative is \(O(\bar\rho^{-1})\). The fixed fast and potential gate derivatives in (2) have coercive support and are only bounded. They are not assigned a false inverse-radius estimate. No common-center representative replaces a physical weight.

Choose the padded binary and regular foot domains from that cover, with exterior radial boundary below \(\bar\rho=R_0/2\), unchanged fast width one, and the original strict slow-cone margins. The regular domain can use the conservative root gap \(\delta=2^{-54}\); the actual cover support has a larger margin. A coercive row uses \(\kappa^2/\rho^2>2^{-101}\) and \(\bar\rho>R_0/2\), which contains the support of the potential row with a strict margin. A core row is the full physical space inside \(\bar\rho<3R_0\). Each row has its actual minimal charge form domain, with zero extension. There is no artificial boundary condition on an unlocalized physical input.

Write

\[
\mathscr H=\bigoplus_a\mathcal H_a,\quad
\mathscr V=\bigoplus_a\mathcal V_a^0,\quad
Wu=(\chi_a u)_a,\quad
\Pi_\chi=WW^*.
\tag{3}
\]

Then \(W^*W=1\). The scalar product rule and core approximation put \(W D(H_3^{1/2})\) in \(\mathscr V\), and \(W^*\mathscr V\) in \(D(H_3^{1/2})\). Factors of \(\chi_a\chi_b\) have their original physical positions on intersections. The coordinate, density and Clifford unitaries for the different rows are all included.

## One positive global form

In ambient physical coordinates put

\[
\Gamma_j=[\Pi_\chi,\partial_j\Pi_\chi]
=\chi(\partial_j\chi)^*-(\partial_j\chi)\chi^*,
\qquad
\mathcal D_\chi=\operatorname{diag}(S_3)+\Lambda,
\quad \Lambda=\sum_j\sigma_j\Gamma_j,
\tag{4}
\]

where \([S_3,a]=\sum_j\sigma_j\partial_ja\) is the actual physical charge symbol. Equation (2) and its Clifford norm give the safe global bound

\[
\|\Lambda\|\le2^{66}.
\tag{5}
\]

For example, the two rank-one terms in \(\Gamma\), followed by the scalar Clifford estimate \(\|\sigma(d\chi_a)\|=|d\chi_a|/\sqrt2\), give \(\|\Lambda\|\le\sqrt2(\sum_a|d\chi_a|^2)^{1/2}\), smaller than (5). This bound is in the common physical coordinates and does not differentiate a chart pullback a second time.

The established exact identities are

\[
\mathcal D_\chi W=WS_3,
\qquad [\mathcal D_\chi,\Pi_\chi]=0.
\tag{6}
\]

They cancel both ordered physical partition-current families globally. The closed nonnegative form

\[
\mathfrak h_\chi[v]
=\|\mathcal D_\chi v\|^2+\gamma\|(1-\Pi_\chi)v\|^2,
\qquad D(\mathfrak h_\chi)=\mathscr V,
\tag{7}
\]

has an associated self-adjoint operator \(\mathbb H_\chi\). The coherent projection reduces the form, and

\[
\mathbb H_\chi\simeq H_3^{\rm phys}\oplus H_\perp,
\qquad H_\perp\ge\gamma.
\tag{8}
\]

The auxiliary summand is kept positive. No self-adjoint first-order Dirichlet charge is postulated, and no independently chosen annular inverse appears in (7).

On the binary row let \(P_b\) be the original outer fast-vacuum projection with its complete SU(2) child. On the regular row use the original three-root fast projection \(P_r\), retaining the whole scalar Clifford space. Take \(P_c=1\), \(P_e=0\), and define

\[
P=\bigoplus_aP_a,\qquad Q=1-P.
\tag{9}
\]

These projections preserve \(\mathscr V\). In particular the whole physical core is retained. No positive child branch, high angular type, macro momentum or finite child point projection is removed.

## Numerical global gap

For \(w\in Q\mathscr V\), let \(q_0[w]=\sum_a\|S_3w_a\|^2\). The accepted [binary complementary gap](su3-numerical-binary-complement-gap.md), equation (7), and [regular complementary gap](su3-numerical-regular-charge-graph.md), equation (6), hold on these entire padded row domains. The slow foot radius is at least \(\bar\rho/2\) there. With the conservative regular value \(\delta=2^{-54}\), these give a lower bound stronger than \(2^{-60}\bar\rho\) on every fast-complement channel row.

On the coercive row, the literal potential condition gives \(V\ge2^{-102}\rho^2\). The full Yukawa norm is at most \(28\rho\), and the kinetic form is nonnegative. At (1), therefore, \(q_0\ge2^{-103}\rho^2\) on that row, which is again stronger than the same linear-radius lower bound. The core row has no \(Q\) component. Consequently

\[
q_0[w]\ge2^{-60}\|\bar\rho^{1/2}w\|^2
\ge2^{-64}R_0\|w\|^2.
\tag{10}
\]

All inequalities here concern the actual complete row forms, not frozen oscillators. The connection remains in the square:

\[
\mathfrak h_\chi[w]
\ge\tfrac12q_0[w]-2^{132}\|w\|^2.
\tag{11}
\]

The enormous but fixed onset (1) absorbs the last term. A useful simultaneous conclusion is

\[
\boxed{
\mathfrak h_\chi[w]\ge2^{-64}\|\bar\rho^{1/2}w\|^2,
\qquad
\mathfrak h_\chi[w]\ge a_0\|w\|^2,
\quad a_0=2^{-66}R_0.
}
\tag{12}
\]

For the Hilbert bound, (11) gives \((2^{-65}R_0-2^{132})\|w\|^2\ge2^{-66}R_0\|w\|^2\). The weighted version follows directly from the first bound in (10) and \(\bar\rho>R_0/2\) on every complementary row. Both statements use (1) with ample margin.

Let \(D_f\) be the self-adjoint operator associated with this one closed compression of (7) to \(Q\mathscr V\). The global fast inverse is

\[
R_f(z)=(D_f-z)^{-1},\qquad \operatorname{Re}z\le M.
\tag{13}
\]

It contains every matrix connection inside the fast block and every binary/regular overlap. Spectral calculus gives

\[
\boxed{
\|R_f(z)\|\le2^{67}R_0^{-1},\qquad
\|\partial_zR_f(z)\|\le2^{134}R_0^{-2}.
}
\tag{14}
\]

The same global inverse has the weighted form bound

\[
\boxed{
\|\bar\rho^{1/2}Q R_f(z)Q\bar\rho^{1/2}\|\le2^{65}.
}
\tag{15}
\]

The source in (15) is interpreted in the actual complementary form dual. The proof is the coercivity of \(D_f-\operatorname{Re}z\) in (12), followed by the complex coercive-form identity. It does not commute \(\bar\rho\) through \(P\). Equivalently, let \(A:w\mapsto\bar\rho^{1/2}w\) on the complementary form domain; (15) is the bound for \(A R_f(z)A^*\), whose adjoint source includes the required \(Q\).

## Actual physical fast return

The direct fast contribution to the physical resolvent is the single global operator

\[
\mathcal B_f(z)=W^*Q R_f(z)QW.
\tag{16}
\]

It obeys

\[
\boxed{
\|\mathcal B_f(z)\|\le2^{67}R_0^{-1},\qquad
\|\bar\rho^{1/2}\mathcal B_f(z)\bar\rho^{1/2}\|\le2^{65}.
}
\tag{17}
\]

The physical radius commutes with \(W\); it need not commute with a row fast projection. Thus the second estimate follows from precisely the ordered operator in (15).

For \(z=E+i\zeta\), \(0\le E\le M\), \(\zeta>0\), positivity and the exact resolvent identity give

\[
\boxed{
0\le\zeta\operatorname{Im}\mathcal B_f(E+i\zeta)
=\zeta^2W^*Q R_f(E-i\zeta)R_f(E+i\zeta)QW
\le2^{134}\frac{\zeta^2}{R_0^2}\,1.
}
\tag{18}
\]

This estimate holds after compression by any physical observation of norm at most one, and for every actual physical source, including coherent core and conic-interface columns. It is a global upper estimate, with no source normalization chosen to suppress a component.

At the completed observation scale \(R_0=2^{4830}p\), for example, take the physical height \(\zeta=2^{-19500}\sqrt M\,p^{-5}\). This is below the necessary height ceiling already obtained in [linear energy capture](su3-linear-energy-capture.md). Then (18) is at most \(2^{-48526}Mp^{-12}\), strictly below one quarter of the captured margin \(2^{-14672}p^{-4}\). This comparison pays only the explicit fast summand (16); no bound is assigned to the retained summand below.

## Coherence interface

The retained coherence Gram and its literal mixed fast map are

\[
G=P\Pi_\chi P\big|_{P\mathscr H},\qquad
E_\chi=Q\Pi_\chi P.
\tag{19}
\]

The \(b,a\) entry of \(E_\chi\) is \(Q_b\chi_b\chi_a P_a\), with the physical multiplier inside the receiving fast projection. The denominator of the actual cover depends on fast variables, so it cannot generally be moved outside \(Q_b\). On the binary-to-regular interface the leading map retains the whole inner SU(2) complement. The companion [coherence mass interface](su3-coherence-mass-interface.md) evaluates that actual map and its energy-graph scale. It is not an \(R^{-3/2}\) vacuum-section mismatch.

Two projection identities give the exact positive relation

\[
\boxed{
0\le G\le1,\qquad
E_\chi^*E_\chi=G-G^2\le1-G.
}
\tag{20}
\]

In particular \(\|E_\chi\|\le1/2\), but no inverse or gap of \(G\) is inferred. The retained contribution of the auxiliary positive form in (7) is \(\gamma(1-G)\), and its mixed column is \(-\gamma E_\chi\).

Put

\[
\vartheta_0=\frac{\gamma}{a_0-M}
\le2^{68}\frac p{R_0}\le2^{-732}.
\tag{21}
\]

For \(m[f]=\langle f,(1-G)f\rangle\), (14) and (20) prove the actual interface-return bound

\[
\boxed{
|\langle u,\gamma^2E_\chi^*R_f(z)E_\chi v\rangle|
\le\vartheta_0\gamma\,m[u]^{1/2}m[v]^{1/2}.
}
\tag{22}
\]

For real \(E\le M\), this return is positive and is subtracted in the Schur form. Equation (22) shows that it uses at most the fraction \(\vartheta_0\) of the genuine positive coherence penalty. No polar inverse of the Gram, compatibility assumption between independently constructed responses, or child spectral deletion is used.

The actual source leg is likewise explicit:

\[
|\langle f,\gamma E_\chi^*R_f(z)s_Q\rangle|
\le\frac{\gamma}{a_0-M}m[f]^{1/2}\|s_Q\|.
\tag{23}
\]

It is applied to the coherent original sum of the source columns. Orthogonality of different physical cutoff sources is not assumed.

## Charge cross term and retained equation

On the retained row space write

\[
q_P[f]=\|\mathcal D_\chi f\|^2,
\qquad
\langle w,b_\chi f\rangle
=\langle\mathcal D_\chi w,\mathcal D_\chi f\rangle,
\quad w\in Q\mathscr V.
\tag{24}
\]

Thus the full mixed column of (7) is \(b=b_\chi-\gamma E_\chi\). Both \(q_P\) and \(b_\chi\) contain the original retained and mixed partition connections. Let \(D_{f,0}\) be the fast compression of the charge square alone. The proof of (12) also applies to \(D_{f,0}\), and \(D_f\ge D_{f,0}\). Positivity of the full charge square gives

\[
\|D_{f,0}^{-1/2}b_\chi f\|^2\le q_P[f],
\qquad
\|(D_f-M)^{-1/2}b_\chi f\|^2\le2q_P[f].
\tag{25}
\]

These are form-dual statements. They do not differentiate an arbitrary retained source.

Factor the complex resolvent through \((D_f-M)^{-1/2}\). Its middle factor has norm at most one for \(\operatorname{Re}z\le M\). Cauchy--Schwarz, (20), and Young's inequality therefore bound the sum of the two mixed charge/coherence returns by

\[
\boxed{
\gamma\bigl|
\langle b_\chi f,R_f(z)E_\chi f\rangle
+\langle E_\chi f,R_f(z)b_\chi f\rangle
\bigr|
\le\frac\gamma4m[f]+8\vartheta_0q_P[f].
}
\tag{26}
\]

The absolute value could also be placed on each term separately. Thus the full interface, including its two charge cross terms, is controlled inside the positive retained form. It is not claimed to be a critically decaying perturbation of an unrestricted product Hamiltonian.

The exact global retained Schur form and source are

\[
\begin{aligned}
\mathcal S(z)
&=q_P-z+\gamma(1-G)
-(b_\chi-\gamma E_\chi)^*R_f(z)(b_\chi-\gamma E_\chi),\\
j(z)&=PW s-(b_\chi-\gamma E_\chi)^*R_f(z)QWs.
\end{aligned}
\tag{27}
\]

As usual the star on a form column indicates its fixed form adjoint; reflection is used for the analytic dressed maps. For real \(E\le M\), (22) and (26) give the useful lower comparison

\[
\mathcal S(E)[f]
\ge q_P[f]-E\|f\|^2
-\langle b_\chi f,R_f(E)b_\chi f\rangle
-8\vartheta_0q_P[f]
+\frac\gamma2m[f].
\tag{28}
\]

In particular the auxiliary coherence coupling has not destroyed the positive principal. The unresolved return in (28) is the literal global charge return \(b_\chi^*R_fb_\chi\), including its conic and binary/regular connection terms.

## Exact physical decomposition

Let

\[
\mathcal D(z)=\binom{1}{-R_f(z)(b_\chi-\gamma E_\chi)},
\qquad
D_{\rm phys}(z)=W^*\mathcal D(z),
\qquad X^\sharp(z)=X(\bar z)^*.
\tag{29}
\]

The single global block factorization gives, for nonreal \(z\),

\[
\boxed{
(H_3-z)^{-1}
=D_{\rm phys}(z)\mathcal S(z)^{-1}D_{\rm phys}^{\sharp}(z)
+\mathcal B_f(z).
}
\tag{30}
\]

The dressed physical Gram \(\mathcal D^\sharp\Pi_\chi\mathcal D\) remains in this formula. It is not replaced by the identity or by a diagonal family of independently cut source penalties. Equations (17)--(18) bound the second term of (30) globally, while (22)--(28) control the actual coherence-interface part of the first term's operator and source.

This construction joins the physical rows through one common domain and one fast inverse. It preserves the conic boundary currents in \(\Lambda\), the complete binary child, the regular interfaces, the coercive branch and the full compact core. The preceding annular Schur estimate is an input about the local charge blocks; it is not used to identify \(\mathcal S\) with a free tensor product.

The remaining global upper problem is the retained charge propagation and core return in the first term of (30). In particular the small annular return coefficient does not estimate the conic connection in \(b_\chi\), its interactions through this single global inverse, or the inverse of \(\mathcal S\) on point branches. Those terms are now explicitly located rather than deleted. No global positive-point exclusion or all-rank conclusion is obtained.
