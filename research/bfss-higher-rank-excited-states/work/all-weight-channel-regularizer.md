# All-weight channel regularizer

Date: 2026-10-12. Status: a new extension of the completed high-type channel estimates to every finite polynomial center weight, together with a weighted slow-form consequence of moments of the full source charge orbit. The deduction has not been independently reviewed. It supplies analytic steps for a moment bootstrap, rather than asserting the completed bootstrap for an actual eigenfunction.

## Result

Use the notation of [high-type-channel-coercivity.md](high-type-channel-coercivity.md):

\[
A=H_2,\qquad K=A-\frac12\Delta_y,\qquad
r=\langle y\rangle,\qquad
P=P^{W_s}_{\kappa,\chi},\qquad \kappa_3\ge13,
\]

\[
J_0=(1+K)^{-1}P,\qquad
J_1=S_\alpha(1+K)^{-1}P.
\tag{1}
\]

Let \(\Pi_9\) project onto the original physical internal ordinary types \(\mu_2\ge9\). The existing results give

\[
T+V\le33A,\qquad |B|\le2\sqrt2A
\quad\text{on }\operatorname{Ran}\Pi_9,
\]

\[
A|_{\Pi_9}\ge4,\qquad
\Pi_9P=P,\qquad \Pi_9S_\alpha P=S_\alpha P.
\tag{2}
\]

The spectral lower bound is from [su2-global-occupation-bound.md](su2-global-occupation-bound.md). All other assertions in (2), including the physical angular support \(\mu_2\ge\kappa_3-4\), are proved in the coercivity note. The projection \(\Pi_9\) is independent of the center and commutes with every center weight.

Every weight conclusion in that note extends from \(|s|\le2\) to **every finite real \(s\)**. In particular, for a multiplier \(\mathcal C(B)^*\mathcal C(B)\le cV(B)\),

\[
\boxed{
r^{-s}\mathcal C J_\nu r^s,\qquad
r^{-s}\partial_{B_j}J_\nu r^s,\qquad
r^{-s}\partial_{y_j}J_\nu r^s
\text{ are bounded},\qquad s\in\mathbb R,\quad \nu=0,1.
}
\tag{3}
\]

The cutoff \(\kappa_3\ge13\) does not increase with the weight. Constants depend on the finite weight and the fixed sector; no estimate on their growth is asserted.

There is also an all-weight normalized-charge transfer on the internal spectral subspace \(G_4=\mathbf1_{[4,\infty)}(A)\). It uses center weights only and needs no internal-position commutator.

Finally, let \(L\) or \(L_+\) be either of the single global extractions in [high-superspin-first-moment.md](high-superspin-first-moment.md). Suppose the finite normalized-charge orbit \((\zeta_I)_I\) of an actual positive-energy eigenfunction satisfies, for some \(a\ge0\),

\[
\mathcal M_a^2:=\sum_I\|\langle X\rangle^a\zeta_I\|^2<\infty.
\tag{4}
\]

Then the unprojected coefficients obey

\[
\boxed{
\sum_I\left(\|r^aL\zeta_I\|^2+q_K[r^aL\zeta_I]\right)
\le C_{a,E}\mathcal M_a^2,
\qquad
\sum_I\int r^{2a}|B|\,|L\zeta_I|^2
\le C_{a,E}\mathcal M_a^2.
}
\tag{5}
\]

The same statement holds for \(L_+\). Membership in the slow form domain and the estimates are obtained uniformly through bounded weights before taking the limit.

## Derivative bound at every order

Fourier transform only the center. On \(G_g=\mathbf1_{[g,\infty)}(A)\), with \(g>0\), write

\[
D_0(p)=A+|p|^2/2,\qquad
S_\alpha(p)=Q_{\alpha,\mathrm{int}}+\sum_j\Gamma_{\alpha j}p_j,
\qquad S_\alpha(p)^2=D_0(p).
\]

The matrices \(\Gamma_{\alpha j}\) are bounded and commute with \(A\). All operators in this display commute strongly with \(A\). For \(\epsilon\ge0\), \(\theta>0\), and a multiindex \(\beta\) of length \(n\), differentiation of \(D_\epsilon(p)^{-\theta}\), where \(D_\epsilon=A+\epsilon+|p|^2/2\), gives a finite sum of terms

\[
c_{\beta,k,\gamma}\,p^\gamma D_\epsilon^{-\theta-k},
\qquad
\lceil n/2\rceil\le k\le n,
\qquad |\gamma|=2k-n.
\tag{6}
\]

At \(n=0\), the single term has \(k=0\). This follows inductively because a derivative either differentiates a momentum factor or adds one momentum factor and one inverse power of \(D_\epsilon\). Since \(|p|\le\sqrt2D_\epsilon^{1/2}\), functional calculus gives

\[
\|\partial_p^\beta D_\epsilon^{-\theta}\|
\le C_{\beta,\theta}
(g+\epsilon+|p|^2/2)^{-\theta-n/2}.
\tag{7}
\]

In particular the normalized signs \(s_\alpha(p)=S_\alpha(p)D_0(p)^{-1/2}\) satisfy

\[
\boxed{
\|\partial_p^\beta s_\alpha(p)G_g\|
\le C_\beta(g+|p|^2/2)^{-n/2}
\quad\text{for every }\beta.
}
\tag{8}
\]

Only zero or one derivative can land on the affine factor \(S_\alpha\); the identity \(|S_\alpha|=D_0^{1/2}\) and (7) bound the resulting terms. The derivatives in (7)–(8) are bounded operator-valued derivatives, uniform over the remaining internal spectrum.

Every finite Clifford word in the signs consequently has bounded derivatives of every finite order on \(G_g\). The Clifford implementation of each rotation is a fixed finite sum of such words with coefficients uniformly bounded over Spin(9). Multiplication by its Fourier symbol preserves \(H^N_p\) for every nonnegative integer \(N\), by the Hilbert-valued product rule. Interpolation gives every nonnegative real exponent, and adjoints give the negative exponents.

Ordinary simultaneous rotations are isometries of these center Sobolev spaces and commute with \(A\); color conjugation has the same property. Haar integration therefore proves

\[
\boxed{
\|(1+A)^{t/2}r^sPf\|
\le C_{g,\kappa,s}\|(1+A)^{t/2}r^sf\|,
\qquad s,t\in\mathbb R.
}
\tag{9}
\]

Use the usual completed energy and weight spaces for negative indices. The internal energy scale follows because every multiplier, its momentum derivatives, and the ordinary rotations commute with \(A\). For the present projector, \(P=PG_4\) by (2), so (9) applies to arbitrary input after the bounded spectral projection \(G_4\), which commutes with the center weight. For negative center weights, one may equivalently take adjoints of the positive-weight estimates, using \(P=P^*\) and \([P,A]=0\).

As in the two-derivative proof, the full projector is not identified with a pointwise momentum multiplier. Its ordinary rotation factor acts on momentum directions; it is retained as an isometry in the Haar integral.

## All-weight regularization and coercivity

Put \(D_1=1+A+|p|^2/2\), and define

\[
B_0(p)=D_1^{-1},\qquad B_1(p)=S_\alpha(p)D_1^{-1},
\]

\[
M_\nu(p)=(1+A)^{1/2}B_\nu(p),\qquad
N_{j,\nu}(p)=p_jB_\nu(p).
\]

Formula (6), now with \(\epsilon=1\), shows for every multiindex \(\beta\)

\[
\|\partial_p^\beta M_\nu(p)\|
+\|\partial_p^\beta N_{j,\nu}(p)\|
\le C_\beta(1+|p|^2/2)^{(\nu-1-|\beta|)/2}.
\tag{10}
\]

This estimate requires only \(A\ge0\), not its gap: use \((1+A)^{1/2}\le D_1^{1/2}\), \(|S_\alpha|\le D_1^{1/2}\), and \(|p|\le\sqrt2D_1^{1/2}\). The product rule, interpolation, and adjoints therefore make these Fourier multipliers bounded on every finite center-weight space. Composing them with (9), through \(J_\nu=B_\nu P\), gives

\[
\boxed{
\|r^s(1+A)^{1/2}J_\nu f\|
+\sum_j\|r^s\partial_{y_j}J_\nu f\|
\le C_s\|r^sf\|,
\qquad s\in\mathbb R.
}
\tag{11}
\]

This also holds with an equal additional internal energy graph weight on both sides. The center derivative is the composition \(N_{j,\nu}P\); no commutation of the projector with momentum is used.

For every finite real \(s\), the entire output \(r^sJ_\nu f\) lies in \(\operatorname{Ran}\Pi_9\). Thus (2) gives exactly the same weighted coercivity constants as before:

\[
\begin{aligned}
\|r^s\mathcal C J_\nu f\|^2
&\le33c\,\|r^sA^{1/2}J_\nu f\|^2,\\
\|r^s\nabla_BJ_\nu f\|^2
&\le66\,\|r^sA^{1/2}J_\nu f\|^2,\\
\||B|^{1/2}r^sJ_\nu f\|^2
&\le2\sqrt2\,\|r^sA^{1/2}J_\nu f\|^2.
\end{aligned}
\tag{12}
\]

Apply (11) to the right sides. Replacing \(s\) by \(-s\) and the input by \(r^sf\) proves (3). Adjoints give the corresponding bounded maps

\[
r^sJ_\nu\mathcal C^*r^{-s},\qquad
r^sJ_\nu\partial_{B_j}^*r^{-s},\qquad
r^sJ_\nu\partial_{y_j}^*r^{-s}.
\tag{13}
\]

They have the same form-dual meaning for ambient tensor-valued sources as in the original coercivity note. Domains follow first on dense finite-energy inputs, then by the weighted bounds and closedness. Higher momentum derivatives do not introduce a new angular cutoff: no coercivity estimate is applied to an individually differentiated Clifford word or Haar integrand.

## All-weight normalized mismatch

Fix \(E>0\), put \(m=\sqrt E\), and let \(\sigma=\pm1\). On \(G_g\), define

\[
\mathcal M_\sigma(p)
=(1-\sigma s_\alpha(p))
\bigl(D_0(p)^{1/2}+m\bigr)^{-1}.
\tag{14}
\]

The Stieltjes identity used in [weighted-normalized-charge-transfer.md](weighted-normalized-charge-transfer.md), equation (13), is

\[
\bigl(D_0^{1/2}+m\bigr)^{-1}
=\frac1\pi\int_0^\infty
\frac{\sqrt t}{t+m^2}(D_0+t)^{-1}\,dt.
\]

Differentiate the resolvent by (6). Its derivative of order \(n\) is bounded by \(C_n(g+|p|^2/2+t)^{-1-n/2}\). The scalar factor is at most \(t^{-1/2}\), and

\[
\int_0^\infty
t^{-1/2}(d+t)^{-1-n/2}\,dt
=C_n d^{-(n+1)/2}.
\]

Thus differentiation under the integral is justified in norm, and (8) gives

\[
\boxed{
\|\partial_p^\beta\mathcal M_\sigma(p)G_g\|
\le C_\beta(g+|p|^2/2)^{-(1+|\beta|)/2}.
}
\tag{15}
\]

In particular every sign, every finite sign word, and \(\mathcal M_\sigma\) preserve every finite center-weight space on \(G_g\), in every internal energy graph scale. Negative weights follow from adjoints. These are center-weight statements; no internal-coordinate commutator is needed.

For the actual global extraction on the finite source charge orbit, write

\[
c_\alpha=E^{-1/2}Q_\alpha,\qquad
f_I=L\zeta_I,\qquad
F_{\alpha,I}=S_\alpha f_I-LQ_\alpha\zeta_I.
\]

The original physical support of \(f_I\) and \(LQ_\alpha\zeta_I\) lies in \(\Pi_9\). Hence both belong to \(G_4\). Since \(S_\alpha\) commutes with \(A\),

\[
G_4F_{\alpha,I}=F_{\alpha,I}.
\tag{16}
\]

The defect need not retain each original internal angular type; its internal energy support is the fact required here. For a source sign component \(\zeta_\sigma=(1+\sigma c_\alpha)\zeta/2\), the exact mismatch identity is

\[
(s_\alpha-\sigma)L\zeta_\sigma
=\mathcal M_\sigma F_\alpha\zeta_\sigma.
\tag{17}
\]

Consequently, if \(r^bF_{\alpha,I}\in L^2\) for every charge index and orbit vector, at any finite exponent \(b\), then finite-word telescoping and the exact ordinary-rotation/color covariance of \(L\) give

\[
\boxed{r^b(P-1)L\zeta_I\in L^2.}
\tag{18}
\]

The proof is the global Haar argument of the weighted transfer note, now using (15) at exponent \(b\). All errors remain in \(G_4\); ordinary rotations preserve the radial center weight. In a bootstrap, a defect weight \(b=a+1\) therefore gives a projection error of that same weight. There is no need to sum nonlocal dyadic projection errors or to control internal position in this step.

## Weighted slow form

The global extraction theorem already proves, for every physical source charge-domain vector \(\phi\),

\[
L\phi\in D(S_\alpha),\qquad
\|L\phi\|^2+q_K[L\phi]
\le C\bigl(\|\phi\|^2+q_3[\phi]\bigr).
\tag{19}
\]

Indeed \(S_\alpha L\phi=LQ_\alpha\phi+F_\alpha\phi\), \(L\) is bounded on \(L^2\), and the existing global bound \(\|rF_\alpha\phi\|^2\le C(q_3[\phi]+\|\phi\|^2)\) controls its unweighted defect. This is the “One global extraction” result of [high-superspin-first-moment.md](high-superspin-first-moment.md), derived there from the full charge-domain theorem in [weighted-covariant-charge-defect.md](weighted-covariant-charge-defect.md).

To use (19) with a center weight, it is essential to choose a source weight that is constant on the contracted fast fiber. The ambient weight \(\langle X\rangle^a\) does not have that property.

Let \(\tau\) be the fixed tube cutoff defining \(L\). On a slightly larger fixed tube, the intrinsic center radius \(|y(X)|\) is a smooth homogeneous function, comparable with \(|X|\), with bounded first derivatives. Choose a smooth invariant cutoff \(\vartheta\) equal to one on the support of \(\tau\), supported inside that larger tube and outside a fixed inner ball, with \(|\nabla\vartheta|\le C\langle X\rangle^{-1}\) there. Define globally

\[
\widetilde r(X)^2
=1+|X|^2+\vartheta(X)\bigl(|y(X)|^2-|X|^2\bigr).
\tag{20}
\]

The last term extends by zero outside the tube. It is smooth because the cutoff vanishes before the coordinate boundary. Convexity of the displayed combination and the tube comparison give

\[
c\langle X\rangle\le\widetilde r(X)\le C\langle X\rangle,
\qquad |\nabla\widetilde r|\le C,
\qquad \widetilde r=r\text{ on }\operatorname{supp}\tau.
\tag{21}
\]

All choices may be gauge-, ordinary-rotation-, and color-conjugation-invariant. The same construction can cover the supports of both \(\tau\) and its fixed enlarged cutoff \(\tau_+\), by choosing the transition farther out within the uniform tube. No assertion that this multiplier commutes with superspin is needed.

For \(a\ge0\), take smooth bounded functions \(w_{a,M}(t)\uparrow t^a\), with \(w_{a,M}(t)\le t^a\) and \(|w_{a,M}'(t)|\le C_at^{a-1}\) for \(t\ge1\). One explicit choice is \(w_{a,M}(t)=t^a(1+t/M)^{-a}\), with the constant function one when \(a=0\). The physical charge Leibniz rule gives

\[
Q_\alpha(w_{a,M}(\widetilde r)\zeta_I)
=w_{a,M}(\widetilde r)Q_\alpha\zeta_I
+[Q_\alpha,w_{a,M}(\widetilde r)]\zeta_I,
\]

\[
\|[Q_\alpha,w_{a,M}(\widetilde r)]\zeta_I\|
\le\frac1{\sqrt2}\|\nabla w_{a,M}(\widetilde r)\,\zeta_I\|
\le C_a\|\langle X\rangle^{a-1}\zeta_I\|.
\tag{22}
\]

Every \(Q_\alpha\zeta_I\) is \(\sqrt E\) times another normalized-charge orbit vector, up to sign. Since \(\langle X\rangle\ge1\), the assumed orbit moment (4) therefore gives

\[
\sup_M\sum_I
\left(
\|w_{a,M}(\widetilde r)\zeta_I\|^2
+q_3[w_{a,M}(\widetilde r)\zeta_I]
\right)
\le C_{a,E}\mathcal M_a^2.
\tag{23}
\]

Bounded Lipschitz weights preserve the physical charge domain, so this use of the Leibniz rule is legitimate before taking a limit. Dominated convergence in the two terms of (22) also proves convergence in the charge graph norm to \(\widetilde r^a\zeta_I\); alternatively, the uniform bound and closedness suffice for domain membership.

By (21), this source weight is exactly the center weight at every point contributing to the fast contraction. The section, exact density, and cutoff thus give the exact identity

\[
\boxed{
w_{a,M}(r)L\zeta_I
=L\bigl(w_{a,M}(\widetilde r)\zeta_I\bigr).
}
\tag{24}
\]

Apply (19) to the right side and use (23). This proves uniform slow graph bounds for the boundedly weighted coefficients. Passage to the graph limit yields

\[
r^aL\zeta_I=L(\widetilde r^a\zeta_I)\in D(K^{1/2})
\]

and the first inequality in (5). This step uses source moments for the whole charge orbit, not an unproved separate weighted kinetic expectation of the source.

The original unweighted coefficients have support in \(\Pi_9\) by exact ordinary covariance and the physical angular estimate. The center weight commutes with \(\Pi_9\), so the boundedly weighted coefficients and their limit do too. Hence

\[
\begin{aligned}
\int w_{a,M}(r)^2|B|\,|L\zeta_I|^2
&\le2\sqrt2\,
\|A^{1/2}w_{a,M}(r)L\zeta_I\|^2\\
&\le2\sqrt2\,q_K[w_{a,M}(r)L\zeta_I].
\end{aligned}
\tag{25}
\]

Use the uniform bound and monotone convergence to prove the second inequality in (5). The same argument gives weighted separate internal kinetic and quartic bounds through \(T+V\le33A\). It applies without change to \(L_+\), with its fixed enlarged cutoff.

## Bootstrap use

At a prospective bootstrap step, a source orbit moment of order \(a\) in the \(L^2\)-weight convention gives the weighted slow form and weighted internal first moment in (5). Any subsequently established defect bound with weight \(a+1\) transfers the exact superspin projection with that weight by (18). Any subsequently established distributional residual decomposition with weight \(a+3/2\) can use the all-weight dual bounds (3) and (13), without increasing the superspin cutoff.

This note does not itself improve the weight of the actual fast complement or prove an all-order Fourier shell-division estimate. Those estimates, the residual bookkeeping, and reconstruction must be supplied before concluding all polynomial moments of an actual eigenfunction. No growth control in the moment order, exponential decay, threshold statement, or eigenvalue absence follows from the results recorded here alone.
