# SU(3) global charge return

Date: 2026-10-23. Batch: 087. The actual global retained charge return has a numerical \(O(p/R_0^2)\) bound in the complete energy-normalized retained form, with energy derivative \(O(p/R_0^3)\). The estimate includes the original conic connection, the bounded fixed-width cutoff terms, the full binary child, the regular interface and the retained physical core. Its new input is the graph estimate for the fixed-width connection on its actual coercive support. The global fast inverse and the coherence mass construction are unchanged.

The research [entry](../ENTRY.md) was read fully, and the unit tree was clean at the start of this batch. The common global operator and domains are those of [global fast return](su3-global-fast-return.md). The new localization input is [fixed collar graph](su3-fixed-collar-graph.md). The local charge coefficients below are the already evaluated [binary retained graph](su3-numerical-retained-graph.md) and [regular charge graph](su3-numerical-regular-charge-graph.md). No earlier coefficient calculation or certificate is rerun. These new deductions await independent review.

## Fixed global domain

Keep

\[
p=1+M\ge1,\qquad R_0\ge2^{800}p,\qquad \gamma=2p.
\tag{1}
\]

The original physical partition has row isometry \(W\), coherence projection \(\Pi_\chi=WW^*\), row charge

\[
\mathcal D_\chi=D_0+\Lambda,
\qquad D_0=\operatorname{diag}(S_3),
\tag{2}
\]

and positive form \(\|\mathcal D_\chi v\|^2+\gamma\|(1-\Pi_\chi)v\|^2\). All domains and physical multiplier positions are the established ones. On the binary and regular exterior rows, \(P\) is the actual fast projection. On the compact physical core \(P_c=1\); on the coercive exterior row \(P_e=0\). Write \(Q=1-P\), \(G=P\Pi_\chi P\), and \(E_\chi=Q\Pi_\chi P\). No child point projection or ordinary angular cutoff is inserted.

The single global complementary form compression is \(D_f\). Its accepted gap and inverse are

\[
D_f\ge a_0=2^{-66}R_0,\qquad
R_f(z)=(D_f-z)^{-1},\quad\operatorname{Re}z\le M.
\tag{3}
\]

The complete retained charge form and its normalized graph are

\[
q_P[f]=\|\mathcal D_\chi f\|^2,
\qquad
\|f\|_p^2=\|f\|^2+p^{-1}q_P[f],
\qquad f\in P\mathscr V.
\tag{4}
\]

Let \(A_P\) be the nonnegative self-adjoint operator associated with the closed form \(q_P\), and set \(D_p=(1+A_P/p)^{1/2}\). The dual norm is \(\|D_p^{-1}F\|\). This uses the actual retained closed form, including its connection and full core; it is not spectral calculus of a minimal first-order charge or an identification with a free product graph.

## Fixed-width connection on its physical support

Use the exact derivative split of the original normalized physical cover:

\[
\Lambda=\Lambda_{\rm ord}+\Lambda_{\rm fix}.
\tag{5}
\]

The ordinary part contains the slow shape derivatives and the radial core gluing. Its pointwise norm is at most \(2^{50}/R_0\). The fixed part contains the fast-gate and potential-gate derivatives, with their original normalization matrix. It is bounded but is supported where the physical potential is quadratic in the exterior radius.

For clarity, the companion construction uses the original \(\zeta=2^{-100}\), \(Q(X)=\kappa(X)^2/\rho^2\), and the smooth auxiliary multiplier

\[
\eta(X)=H(2\bar\rho/R_0-1)H(8Q(X)/\zeta-1).
\tag{6}
\]

It is one on the support of \(\Lambda_{\rm fix}\), vanishes unless \(\bar\rho>R_0/2\) and \(Q>\zeta/8\), and has \(|d\eta|\le2^{57}\). This is an estimate of an existing coefficient; it does not replace a physical partition row or introduce a discarded source. On its support,

\[
V-28\rho\ge2^{-105}\rho^2.
\tag{7}
\]

Applying the actual charge product rule to \(\eta v\), and using (7), proves the full physical graph bound

\[
\|\rho\eta v\|
\le2^{53}\|D_0v\|+2^{110}\|v\|.
\tag{8}
\]

No global unweighted kinetic estimate by the Hamiltonian is used. Equation (8) is valid for any row form vector, before a retained or complementary restriction. In particular it does not assign a moment to an arbitrary child continuum input.

Put

\[
N_0(v)^2=\|v\|^2+\|D_0v\|^2,
\qquad N_\chi(v)^2=\|v\|^2+\|\mathcal D_\chi v\|^2.
\tag{9}
\]

The evaluated fixed coefficient and (8) give \(\|\Lambda_{\rm fix}v\|\le2^{174}R_0^{-1}N_0(v)\). With the ordinary part this yields

\[
\boxed{
\|\Lambda v\|\le\epsilon_0N_0(v),
\qquad \epsilon_0=2^{175}/R_0,
\qquad
\tfrac12N_0(v)\le N_\chi(v)\le2N_0(v).
}
\tag{10}
\]

For the last comparison use the triangle inequality on the two-component graph vectors and \(\epsilon_0<1/2\). This is a global estimate on the original row domain. It retains the conic derivative and the fixed-width derivative; it does not assert that the latter is pointwise \(O(R_0^{-1})\).

## Complete charge blocks

Use the blocks of this same global charge,

\[
\mathcal D_\chi=
\begin{pmatrix}A&U\\B&C\end{pmatrix}
\quad\text{on }P\mathscr V\oplus Q\mathscr V.
\tag{11}
\]

Then

\[
b_\chi=U^*A+C^*B,
\qquad
\langle w,b_\chi f\rangle
=\langle\mathcal D_\chi w,\mathcal D_\chi f\rangle
\tag{12}
\]

is the literal retained-to-fast Hamiltonian charge column. The products in (12) are form maps. None requires an additional charge derivative of an unknown retained coefficient.

We first globalize only the already known diagonal-row blocks. At an annular scale \(L\), the binary estimates and the regular estimates at \(\delta=2^{-54}\) imply the sufficient common bounds

\[
\|B_{a,0}f_a\|
\le2^{130}(L^{-3/2}\|S_af_a\|+L^{-1}\|f_a\|),
\qquad
\|U_{a,0}w_a\|
\le2^{242}L^{-3/2}\|S_3w_a\|.
\tag{13}
\]

Here \(S_a\) is the complete binary child-plus-center or regular scalar charge on its actual retained minimal domain. The regular derivative row is \(2^8(\delta L)^{-3/2}\), its multiplier is \(2^{20}\delta^{-2}L^{-1}\), and its complementary leakage is \(2^{25}\delta^{-4}L^{-3/2}\). Thus (13) uses evaluated coefficients with their derivative powers preserved. The binary coefficients are smaller. The core and coercive diagonal off-diagonal blocks vanish for \(P_c=1\), \(P_e=0\).

Use the existing logarithmic scalar partition in each row's slow radius. Its inputs have \(2L\le r\le4L\), overlap two and squared derivative sum at most \(576/r^2\). The padded global domains have \(r>R_0/4\), so every active scale satisfies \(L>R_0/16\). These multipliers commute with their actual fast projections. For either first-order block \(T=B_{a,0}\) or \(U_{a,0}\),

\[
T v=\sum_j\beta_jT(\beta_jv).
\tag{14}
\]

The commutator sum vanishes because \(\sum_j\beta_jd\beta_j=0\). Pointwise Cauchy--Schwarz and the squared partition therefore bound \(\|Tv\|^2\) by \(\sum_j\|T(\beta_jv)\|^2\). There is no identification or averaging of annular inverses in this step.

The fine IMS correction is at most \(2^{13}R_0^{-2}\|f_a\|^2\). The physical correction, using \(|d_Xr|\le2\), is at most \(2^{15}R_0^{-2}\|w_a\|^2\). Combining (13)--(14), with the factor sixteen between the two radius scales, gives

\[
\boxed{
\begin{aligned}
\|B_0f\|&\le2^{140}\left(R_0^{-1}\|f\|+R_0^{-3/2}t(f)\right),\\
\|U_0w\|&\le2^{250}R_0^{-3/2}N_0(w),
\qquad Qw=w.
\end{aligned}}
\tag{15}
\]

In the first line, \(t(f)^2\) is the sum of the squared complete retained charges on the two channel rows. The local extraction graph bound two, the same dyadic identity and IMS imply

\[
t(f)\le4N_0(f)\le8\sqrt p\,\|f\|_p.
\tag{16}
\]

The physical core is included in \(N_0(f)\) but has no contribution to \(t(f)\) in (15). No child spectral resolution or conic-domain product inverse occurs in (14)--(16).

Now restore the actual connection blocks:

\[
B=B_0+Q\Lambda P,
\qquad U=U_0+P\Lambda Q.
\tag{17}
\]

Equations (10), (15)--(16), and (1) give

\[
\|Bf\|\le2^{177}\sqrt p\,R_0^{-1}\|f\|_p.
\tag{18}
\]

For example, the diagonal part is at most \(2^{141}R_0^{-1}\|f\|_p\), while the complete connection part is at most \(2^{176}\sqrt p R_0^{-1}\|f\|_p\). The larger connection term is kept.

For a complementary form vector, (10), the gap and \(D_f\ge\|\mathcal D_\chi Q\cdot\|^2\) give \(N_0(w)\le3\|D_f^{1/2}w\|\). The second line of (15) is then at most \(2^{252}R_0^{-3/2}\|D_f^{1/2}w\|\). Since \(R_0^{-1/2}\le2^{-400}\), it is smaller than the connection contribution. Consequently

\[
\boxed{
\|UD_f^{-1/2}\|\le2^{178}R_0^{-1},
\qquad
\|CD_f^{-1/2}\|\le1,
\qquad
\|Af\|\le\sqrt p\,\|f\|_p.
}
\tag{19}
\]

The middle inequality follows directly from the actual fast charge form; the last follows from (4). These are bounds for one global charge and one global fast form, with all overlap connections retained.

## Actual global return and source

Equations (12), (18)--(19) prove

\[
\boxed{
\mathcal W_\chi=D_f^{-1/2}b_\chi D_p^{-1},
\qquad
\|\mathcal W_\chi\|\le2^{180}\sqrt p\,R_0^{-1}.
}
\tag{20}
\]

Both terms in (12) are present. The actual global retained charge kernel is

\[
\mathcal K_\chi(z)=b_\chi^*R_f(z)b_\chi,
\qquad
D_p^{-1}\mathcal K_\chi(z)D_p^{-1}
=\mathcal W_\chi^*(1-zD_f^{-1})^{-1}\mathcal W_\chi.
\tag{21}
\]

Let \(\alpha=M/a_0<1/2\). Spectral calculus for the same \(D_f\) gives, for every integer \(k\ge0\),

\[
\|\partial_z^k\mathcal K_\chi(z)\|_{p\to p^*}
\le k!\,2^{361+67k}\,pR_0^{-k-2},
\qquad\operatorname{Re}z\le M.
\tag{22}
\]

Indeed the sharper coefficient is \(2^{360}pR_0^{-2}k!a_0^{-k}(1-\alpha)^{-k-1}\). In particular the following simple envelopes suffice:

\[
\boxed{
\begin{aligned}
\|\mathcal K_\chi(z)\|_{p\to p^*}&\le2^{370}pR_0^{-2},\\
\|\partial_z\mathcal K_\chi(z)\|_{p\to p^*}&\le2^{440}pR_0^{-3},\\
\|\mathcal K_\chi(z)-\mathcal K_\chi(w)\|_{p\to p^*}
&\le2^{440}|z-w|pR_0^{-3}.
\end{aligned}}
\tag{23}
\]

There is no bound on the imaginary parts in (22)--(23). The whole parent energy window is treated in one fixed graph; no changing child-channel list or threshold-spacing denominator is introduced.

For a complete complementary Hilbert source, the actual charge reinjection satisfies

\[
\boxed{
\begin{aligned}
\|b_\chi^*R_f(z)s_Q\|_{p,*}
&\le2^{220}\sqrt p\,R_0^{-3/2}\|s_Q\|,\\
\|\partial_z(b_\chi^*R_f(z))s_Q\|_{p,*}
&\le2^{290}\sqrt p\,R_0^{-5/2}\|s_Q\|.
\end{aligned}}
\tag{24}
\]

For a source only in the actual energy dual, replace the first right side by \(2^{181}\sqrt p R_0^{-1}\|D_f^{-1/2}s_Q\|\), and the second by \(2^{248}\sqrt p R_0^{-2}\|D_f^{-1/2}s_Q\|\). These follow by factoring through \(D_f^{-1/2}\); they do not promote a form source to \(L^2\). A varying physical source retains its additional derivative column. The original coherent source sum and all its cross Grams remain intact.

At \(R_0=2^{4830}p\), equations (23) become

\[
\|\mathcal K_\chi(z)\|_{p\to p^*}\le2^{-9290}p^{-1},
\qquad
\|\partial_z\mathcal K_\chi(z)\|_{p\to p^*}\le2^{-14050}p^{-2}.
\tag{25}
\]

These estimates concern the actual complete global kernel, including the full physical core in its retained input. They are not annular estimates summed after applying different inverses.

## Positive retained principal

The genuine retained coherence form is \(m[f]=\langle f,(1-G)f\rangle\). Keep it inside the positive principal

\[
\mathfrak a_{\rm ret}[f]=q_P[f]+\gamma m[f]
\quad\text{on }P\mathscr V.
\tag{26}
\]

It contains the complete inner-child overlap and the full compact physical core. The Gram is not replaced by an identity or divided by a polar inverse. The actual Schur form remains

\[
\mathcal S(z)
=q_P-z+\gamma(1-G)
-(b_\chi-\gamma E_\chi)^*R_f(z)(b_\chi-\gamma E_\chi).
\tag{27}
\]

The previously evaluated coherence parameter is \(\vartheta_0=\gamma/(a_0-M)\le2^{68}p/R_0\). Retain the exact identity \(E_\chi^*E_\chi=G-G^2\le1-G\). For real \(E\le M\), the pure mass return is bounded by \(\vartheta_0\gamma m[f]\), while the two charge/mass cross terms are bounded more sharply now by

\[
\frac\gamma4m[f]+4\vartheta_0\mathcal K_\chi(M)[f].
\tag{28}
\]

This is the same Young estimate as in global fast return, with the newly estimated actual charge kernel left in place. The real resolvents are ordered, so \(\mathcal K_\chi(E)\le\mathcal K_\chi(M)\). Substitution of (23) in (27)--(28) proves the global form comparison

\[
\boxed{
\mathcal S(E)[f]
\ge\left(1-\frac{2^{372}}{R_0^2}\right)q_P[f]
-\left(E+\frac{2^{372}p}{R_0^2}\right)\|f\|^2
+\frac\gamma2m[f],
\qquad E\le M.
}
\tag{29}
\]

The low-energy range and all admitted positive point branches remain in this inequality. It compares the actual globally joined retained operator with its complete positive retained principal, with a numerical relative charge loss. No product-cone inverse is used.

The corresponding source is still

\[
j(z)=PW s-(b_\chi-\gamma E_\chi)^*R_f(z)QWs.
\tag{30}
\]

Equation (24) estimates its charge leg; the genuine coherence source leg stays as evaluated in global fast return. The full-core input has \(P_c=1\), so no large-radius gap is assigned to compact physical states.

## Remaining inverse

This batch estimates \(b_\chi^*R_fb_\chi\) itself, its energy dependence and its original-source reinjection on one global domain. The conic and fixed-width interfaces have been paid in the proof, and their retained connection remains in \(q_P\). Equation (29) is an actual joined principal comparison, rather than an assumption that local kernel smallness implies a global inverse.

The positive principal (26) is still a coupled retained operator with the full physical core. A lower form comparison to it does not supply an outgoing inverse through its continuous spectrum, a bound at the small height required by the capture margin, or control of its positive point branches. The missing high-energy upper step is now the propagation and core-return estimate for that explicit retained principal and its small return perturbation. No point-spectrum exclusion or all-rank conclusion follows from (23) or (29) alone.
