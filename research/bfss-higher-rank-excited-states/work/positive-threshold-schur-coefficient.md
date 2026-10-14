# Positive threshold Schur coefficient

Date: 2026-10-14. Status: new finite-order annular expansion of the actual SU(3) binary Schur interaction, with an explicit energy-dependent coefficient. The calculation uses the previously constructed physical projection and complete complementary inverse. It has not been independently reviewed. The expansion below is on smooth, slowly varying annular profiles in a fixed finite child window; it is not an operator-norm expansion on arbitrary exterior $H^1$ data and does not establish analytic continuation at a threshold.

## Result

Use the fixed finite ordinary reducing sum with $\lambda_3>4$, a fixed color-conjugation sign, and the complete finite internal projection $\Pi_\Lambda$ of [global exterior Feshbach](global-exterior-feshbach.md). Retain every admitted eigenspace and multiplicity below its cutoff, including all lower open channels near the positive threshold of interest. Fix an energy set in a small complex neighborhood of a bounded real interval below the complementary gap. Write the actual reduced form as

$$
\mathfrak f_z=K_\Lambda-z+V_z.
\tag{1}
$$

Let $\mathcal A=\{x:1<|x|<2\}$ and let $F,G$ be smooth compactly supported profiles on $\mathcal A$ with values in the retained physical channel bundle. Put

$$
f_R(y)=R^{-9/2}F(y/R),\qquad
g_R(y)=R^{-9/2}G(y/R),\qquad
\eta=R^{-1/2}.
\tag{2}
$$

Angular dependence is restricted to the fixed ordinary sum throughout. The exact channel embedding, including its cutoff Gram normalization, is used when evaluating (1). There is a finite-order form $\mathcal C_3(z)$ on these profiles such that

$$
\boxed{
V_z[g_R,f_R]
=R^{-3}\mathcal C_3(z)[G,F]
+O(R^{-4})\,p(G)p(F).
}
\tag{3}
$$

Here $p$ is a fixed sufficiently strong smooth-profile norm. Constants depend on the fixed child window, finitely many of its Schwartz seminorms, the ordinary sum, the tube, and the bounded energy set. A finite-matrix differential form in the annular variable is allowed in $\mathcal C_3$; no assertion that the full $V_z$ is a multiplication potential is made.

Normalize the central color generator by

$$
q_0=\frac{\operatorname{diag}(1,1,-2)}{\sqrt6},
\qquad
C(y)=yq_0,\qquad
\omega=\sqrt{\frac32}.
$$

The actual separation of the two block centers is $d(y)=\omega|y|$. Set $d_0(x)=\omega|x|$. The coefficient has the explicit energy dependence

$$
\boxed{
\mathcal C_3(z)[G,F]-\mathcal C_3(w)[G,F]
=-48(z-w)
\int_{\mathcal A}d_0(x)^{-3}
\langle G(x),F(x)\rangle\,dx.
}
\tag{4}
$$

Equivalently, the first energy-dependent term is $-48z/d(y)^3$ times the identity on the whole admitted slow fiber. The statement is invariant under a unitary change of child eigenbasis and does not select one vector from a degenerate threshold.

The $R^{-5/2}$ and $R^{-7/2}$ coefficients vanish. Thus the old $O(R^{-5/2})$ estimate improves to $O(R^{-3})$ for the profiles (2), with the stronger finite-order remainder in (3). The affine coefficient (4) is not identically zero as a function of $z$. Its value at a particular physical threshold $z=\tau$ can still vanish after the energy-independent term is included.

## Physical block and energy derivative

Let $\mathcal I$ be the fixed isometric finite-window embedding, $P=\mathcal I\mathcal I^*$, and $Q=1-P$. Denote by

$$
L_Q=QHQ,\qquad b=QH\mathcal I,\qquad
\mathcal R_z=(L_Q-z)^{-1}
$$

the associated closed complementary form operator, its form-dual coupling, and its inverse. These are exactly the objects in [global exterior Feshbach](global-exterior-feshbach.md#weighted-inverse-and-separated-annulus). In particular $L_Q$ is the complete physical compression, including the high internal ground-fast channel and the fast excited sector. With form pairings understood,

$$
V_z=\mathcal I^*H\mathcal I-K_\Lambda-b^*\mathcal R_zb,
\qquad
\partial_zV_z=-b^*\mathcal R_z^2b.
\tag{5}
$$

For real $E$ this says

$$
\partial_EV_E[g,f]
=-\langle\mathcal R_Ebg,\mathcal R_Ebf\rangle.
\tag{6}
$$

It is the norm of the actual complementary reconstruction. It supplies a useful interpretation and fixes the sign of (4); the coefficient is not obtained by inserting a frozen inverse into (5) without estimating its error.

## Fixed-space expansion

In a binary tube use $y=Rx$ and $Y=\eta t$, leaving the physical child coordinate $B$ unscaled. Flatten the positive slice density and fast measure unitarily. The covariant fast line then depends on $C(x)+\eta^2B$. Its limiting section at $\eta=0$ is the scalar-block oscillator vacuum $\chi_0(x)$.

The covariant section and every required finite parameter derivative have the fast moments established in [covariant fast moment](covariant-fast-moment.md). A local Kato unitary, chosen with the positive-overlap phase, identifies its line with the fixed projection

$$
P_0=|\chi_0(x)\rangle\langle\chi_0(x)|,\qquad Q_0=1-P_0.
$$

This unitary depends smoothly on $\eta^2B$. The exact fast cutoff and the internal cutoff change every finite coefficient below by zero: their differences on the finite child input are $O(R^{-N})$ in every required graph norm for any prescribed $N$. This is a use of fixed-window Schwartz decay, not a bound uniform over all child energies.

After this identification let $\widehat H_\eta$ denote the actual Hamiltonian on the larger annular product tube. The relevant block jets have the form

$$
\begin{aligned}
Q_0\widehat H_\eta Q_0
&=\eta^{-2}L+C_0+\eta C_1+\eta^2C_2+\cdots,\\
Q_0\widehat H_\eta P_0
&=\eta B_1+\eta^2B_2+\eta^3B_3+\cdots,\\
P_0\widehat H_\eta P_0-K_\eta
&=\eta^4A_4+\eta^6A_6+\cdots,
\end{aligned}
\tag{7}
$$

where $K_\eta=H_2-\eta^4\Delta_x/2$, and $L=Q_0H_f(C(x))Q_0$ is the positive scalar-center fast Hamiltonian. The coefficient operators in (7) include the intrinsic-slice metric, density, moving-frame terms, and the Kato transport. They are defined by the actual transformed operator, not by a choice of selected Yukawa or Born–Huang terms.

Only finite jets are used. On the fixed annulus $L\ge c>0$. Its inverse preserves the polynomial oscillator-word class that occurs when the jets act on $\chi_0$ times a Schwartz child vector. Each coefficient in (7) is therefore well-defined on that common class. The absence of an order-zero off-diagonal block follows from adapting to the covariant fast line: the $B$-linear perturbation of the frozen oscillator is included in the section, rather than left as a coupling to its orthogonal complement. The first remaining Hamiltonian coupling is the mixed slow-fast Yukawa term $B_1$ described below.

For clarity, the finite asymptotic use of (7) is stronger than a formal Taylor notation. Form a finite inverse parametrix on each source word using $L^{-1}$ and the displayed coefficients. Multiplication by the actual complementary block leaves a remainder of a prescribed finite order in $\eta$. All its child factors are finite polynomial/derivative words applied to $\Pi_\Lambda$; all its fast factors have the required oscillator moments. On the region where $|\eta^2B|$ is small, Taylor's formula and these moment bounds estimate the remainder. On its complement the Schwartz tail makes the remainder arbitrarily small after choosing sufficiently many moments. Insert the tube cutoffs only after this construction. Their commutators obey the same arbitrary-order estimates.

The actual fast complementary inverse has norm $O(\eta^2)$ by the established physical fast gap. Applying it to the residual proves the finite source expansion of that inverse. This argument does not claim that $C_0$ is a bounded perturbation of $L$, and does not use a Neumann series on the entire complementary Hilbert space. Taking finitely more source words controls the remainder and its pairings through order $\eta^8$. Smooth-profile seminorms account for derivatives in $x$. The following completion-of-square version needs only the first two reconstruction terms.

## Reflection selection

Let $\Gamma_tu(t)=u(-t)$ be fast-boson reflection. Extending the scaling parameter to signed nonzero $\eta$ gives the exact relation

$$
\widehat H_{-\eta}=\Gamma_t\widehat H_\eta\Gamma_t.
\tag{8}
$$

Indeed the physical substitution changes only $Y=\eta t$ to $Y=-\eta t$; $y=\eta^{-2}x$ is unchanged. The covariant scalar-block line, its Kato transport, and the even fast cutoff commute with $\Gamma_t$, and $\Gamma_t$ acts as $+1$ on that line. The child cutoff depends on $\eta^2B$ and also preserves this relation. Consequently the retained fast Schur form is an even function of signed $\eta$.

In jet notation,

$$
\Gamma_t B_j=(-1)^jB_j,\qquad
\Gamma_t C_j\Gamma_t=(-1)^jC_j,
\tag{9}
$$

and all odd retained coefficients vanish. In particular, the mixed $B_1$–$B_2$ contribution at order $\eta^5$ is zero, as are the terms with $C_1$ and the other mixed contributions at order $\eta^7$.

Evenness alone would not exclude $|\eta|^5$. It is the finite source expansion justified after (7), together with (8), that eliminates the odd powers. No analyticity in $\eta$ or convergence of the full radial series is asserted.

## Coefficient formula

Write $D_\eta=Q_0\widehat H_\eta Q_0$ and $B_\eta=Q_0\widehat H_\eta P_0$. For real $E$ below the fast gap and a retained test $f$, put

$$
v_{\mathrm{app}}
=\eta^3L^{-1}B_1f+\eta^4L^{-1}B_2f,
\qquad
r_E=B_\eta f-(D_\eta-E)v_{\mathrm{app}}.
$$

The exact square completion is

$$
\begin{aligned}
\mathfrak f^{\mathrm f}_E[f]
={}&\langle f,(P_0\widehat H_\eta P_0-E)f\rangle
-2\operatorname{Re}\langle B_\eta f,v_{\mathrm{app}}\rangle\\
&+\langle v_{\mathrm{app}},(D_\eta-E)v_{\mathrm{app}}\rangle
-\langle r_E,(D_\eta-E)^{-1}r_E\rangle.
\end{aligned}
\tag{10a}
$$

The first uncanceled residual is

$$
r_E=\eta^3[B_3-(C_0-E)L^{-1}B_1]f+O_{\mathrm{source}}(\eta^4).
$$

Its $L^2$ norm is $O(\eta^3)$ on the finite source class; the fast gap makes its complementary energy-dual norm $O(\eta^4)$. Thus the last line of (10a) contributes $O(\eta^8)$. A center second derivative entering the residual is understood as a form-dual term: its coefficient on $v_{\mathrm{app}}$ starts at $\eta^7$, while the complementary energy controls $\eta^2\nabla_x$, giving an even smaller $O(\eta^5)$ dual bound on fixed $H^1_x$ profiles. Finite source jets, the child moment estimates, and the physical gap therefore suffice without regularity assumptions on a general complementary vector. Polarization gives the mixed form statement. The bounded complex-energy version follows from the same residual identity with $(D_\eta-z)^{-1}$ and its uniform energy-dual bound; positivity is only needed to motivate the real formula.

For coefficient bookkeeping the corresponding finite source inverse expansion reads

$$
(Q_0\widehat H_\eta Q_0-z)^{-1}
=\eta^2L^{-1}
-\eta^4L^{-1}(C_0-z)L^{-1}
-\eta^5L^{-1}C_1L^{-1}
+O_{\mathrm{source}}(\eta^6).
\tag{10}
$$

Its Schur form has coefficient $\eta^4(A_4-B_1^*L^{-1}B_1)$. The established supersymmetric Schur comparison bounds the difference from $K_\eta-z$ by $O(\eta^5)$ on these finite-window profiles. Thus

$$
A_4=B_1^*L^{-1}B_1
\tag{11}
$$

on the stated source class, also by polarization. This is the already established supersymmetric cancellation, expressed at the level of its first jet.

Combining (7), (9), and (10) gives the next coefficient before the finite child compression:

$$
\boxed{
\begin{aligned}
C^{\mathrm f}_3(z)
={}&A_6
-B_1^*L^{-1}B_3-B_3^*L^{-1}B_1
-B_2^*L^{-1}B_2\\
&+B_1^*L^{-1}(C_0-z)L^{-1}B_1.
\end{aligned}}
\tag{12}
$$

All products in (12) are source-class forms. This gives a basis-independent specification of the energy-independent coefficient in terms of a finite jet of the actual slice Hamiltonian and the explicit fast reduced inverse. In particular it retains the internal derivatives and commutator terms in $C_0,B_2,B_3,A_6$.

To pass to the full physical finite-window form, eliminate the orthogonal high internal subspace after the fast complement. The previous global construction gives a fixed positive gap on that subspace, and the mixed low-to-high fast Schur block is $O(R^{-5/2})$ in its slow form graph. Therefore this second exact minimization changes the low form by $O(R^{-5})=O(\eta^{10})$. That existing bound already suffices to leave both the $\eta^6$ coefficient and the $O(\eta^8)$ remainder unchanged. There is no need to expand the high internal inverse, to replace it by $H_2^{-1}$, or to assert Schwartz bounds for its action on arbitrary sources.

The comparison between the annular inverse and the one global complementary inverse has arbitrary-order small error for inputs (2): their support stays a distance comparable with $R$ from every artificial annular boundary. This is precisely the separated-annulus and transverse-collar estimate in [global exterior Feshbach](global-exterior-feshbach.md). Thus

$$
\mathcal C_3(z)=
\Pi_\Lambda C^{\mathrm f}_3(z)\Pi_\Lambda
\tag{13}
$$

as an annular profile form, with the original ordinary and conjugation restrictions. Equations (9)–(13) prove (3). Notice that the retained lower open channels were never eliminated: the high internal inverse concerns only the complement of the chosen complete finite window.

## Explicit Schur metric

Only the last term of (12) depends on $z$. Hence

$$
\partial_z\mathcal C_3(z)
=-\Pi_\Lambda B_1^*L^{-2}B_1\Pi_\Lambda.
\tag{14}
$$

The leading coupling can be evaluated without knowing a child eigenfunction. At a given $x$, rotate its direction to the ninth spatial axis. Let $a,b=1,\ldots,4$ index the real cross-block color space $\mathfrak n$, let $q$ run through an orthonormal basis of $\mathfrak{su}(2)\oplus\mathfrak u(1)$, and put

$$
K_q=\operatorname{ad}(q)|_{\mathfrak n},
\qquad
G_{qq'}=-\operatorname{Tr}_{\mathfrak n}(K_qK_{q'}).
$$

The trace convention is $\operatorname{Tr}(q^2)=1$, with the real bracket represented on Hermitian matrices by $[q,a]/i$. In the scalar-center fiber, with $\theta_s,\theta_f$ the slow and fast Clifford generators satisfying $\{\theta,\theta\}=\delta$, the leading coupling is

$$
B_1=Q_0W_1J_0,\qquad
W_1=-i\sum_{\substack{i=1,\ldots,8\\q,a,b,\mu,\nu}}
(K_q)_{ab}\,t_i^a
\theta_{s,\mu}^{q}\gamma^i_{\mu\nu}\theta_{f,\nu}^{b}.
\tag{15}
$$

Here $J_0f=\chi_0f$. An overall sign of $W_1$ depends on bracket convention and drops out of (14). At this order there is no longitudinal kinetic term: in the adapted scalar-center slice the gauge-spin square starts at $\eta^4$, its internal transverse cross term at $\eta^3$, and differentiation of the covariant line in $B$ starts at $\eta^2$. Thus (15) is the complete $B_1$.

Every term $W_1J_0f$ has one boson excitation and one fermion excitation. The boson and fermion excitation energies are each $d_0$, so

$$
LW_1J_0=2d_0W_1J_0,\qquad
B_1^*L^{-2}B_1=(4d_0^2)^{-1}J_0^*W_1^2J_0.
\tag{16}
$$

The oscillator covariance is

$$
\langle t_i^at_j^c\rangle_f
=\frac{\delta_{ij}\delta_{ac}}{2d_0}.
$$

Write $J=K_{q_0}/\omega$ on the fast color space. The fast Clifford covariance has scalar part $\delta_{bd}\delta_{\nu\rho}/2$ and imaginary part proportional to $J_{bd}(\gamma^9)_{\nu\rho}$. Its imaginary contribution to (16) vanishes because

$$
\operatorname{Tr}_{\mathfrak n}(K_qK_{q'}J)=0
\quad\text{for every }q,q'.
\tag{17}
$$

For example the three internal generators act as the realification of the normalized fundamental SU(2) representation, while $J$ is its commuting complex structure. A product of two internal generators has scalar and traceless internal parts, both with zero trace after multiplication by $J$; the cases involving $q_0$ are immediate from $J^2=-I$ and the zero trace of an internal generator.

Since each $(\gamma^i)^2=I$, the remaining contraction gives

$$
\begin{aligned}
J_0^*W_1^2J_0
&=\frac{1}{4d_0}
\sum_{i=1}^8\sum_{\mu=1}^{16}\sum_{q,q'}
G_{qq'}\theta_{s,\mu}^{q}\theta_{s,\mu}^{q'}\\
&=\frac{16}{d_0}\operatorname{Tr}G\,I.
\end{aligned}
\tag{18}
$$

The second equality uses the symmetry of $G$ and the slow Clifford relation, so it holds on the complete slow Clifford space before any ordinary or color-sign projection. For the stated orthonormal basis,

$$
G=\operatorname{diag}(2,2,2,6),\qquad
\operatorname{Tr}G=12.
\tag{19}
$$

Equations (16), (18), and (19) yield

$$
\boxed{B_1^*L^{-2}B_1=\frac{48}{d_0^3}I.}
\tag{20}
$$

This proves (4). The exact four-dimensional color calculation, including (17), is reproduced by [threshold-yukawa-metric.py](threshold-yukawa-metric.py). The [recorded execution output](threshold-yukawa-metric-output.txt) is $G=\operatorname{diag}(2,2,2,6)$, $J^2=-I$, a zero matrix in (17), and $4\operatorname{Tr}G=48$.

The leading reconstructed fast vector is $-\eta^3L^{-1}B_1F$. Its squared norm is therefore $\eta^6$ times the positive scalar form (20), in agreement with the full-resolvent identity (6). Higher internal reconstruction and artificial-boundary effects have the smaller orders already controlled above.

## Child moment and continuation scope

For the fixed finite projection, each coefficient in (12) is a finite combination of child polynomial/derivative matrix elements. A useful basis-free bookkeeping bound is

$$
M_{\Lambda,N}
=\max_{|\alpha|+|\beta|\le N}
\|B^\alpha\partial_B^\beta\Pi_\Lambda\|<\infty.
\tag{21}
$$

A sufficiently large finite $N$, fixed by the jet order and its residual, controls (12), its finite-profile bound, and (3). Finiteness follows from the proved Schwartz regularity of every admitted positive child eigenfunction and finite rank of $\Pi_\Lambda$. It does not follow merely from the energy cutoff $\Lambda$: no numerical bound in terms of $\Lambda$ alone, and no uniformity over growing child windows or angular labels, is supplied here. The energy-independent part of (12) has not been evaluated to numerical child matrix elements.

The calculation determines the first possible radial coefficient, excludes the first two half-integer errors, and evaluates a nonzero part of that coefficient exactly. It does not show that the on-threshold matrix

$$
\Pi_{\{\tau\}}\mathcal C_3(\tau)\Pi_{\{\tau\}}
$$

is nonzero or zero. In particular the explicit $-\tau$ term can cancel against part of the internal-energy term in $C_0$, and further cancellations among the other terms of (12) remain possible.

Nor does the finite expansion prove a polyhomogeneous expansion to all orders. At subsequent orders the high internal inverse contributes, and a complete conormal germ would require control of its coefficient expansion, radial derivatives, and the outgoing response of all retained channels. The still relevant exact object is the compact-source tail response

$$
S^*\,[I+G^0_\Lambda(z)V_z]^{-1}G^0_\Lambda(z)\,S,
\qquad z=\tau-\kappa^2/2,
\tag{22}
$$

identified in [positive threshold indicial form](positive-threshold-indicial-form.md). Equations (3)–(4) give actual BFSS information about its interaction; they do not continue (22) across $\kappa=0$. The weighted physical eigenpole decomposition in [positive threshold weighted resolvent](positive-threshold-weighted-resolvent.md) remains the established resolvent conclusion.
