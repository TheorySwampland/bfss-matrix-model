# Integrated pinned Yukawa susceptibility

Status: complete. Author readback, two independent full-message reviews, and scoped structural validation passed.

The fixed actual Gaussian label average of the Yukawa-removal relative entropy has an \(O(c^2N^2)\) integral over every fixed coefficient interval near \(1\). Consequently, for a countable rank chain whose squared removal coefficients are summable after the corner normalization, the relative-entropy remainders are summable at almost every single common coefficient. This includes the adjacent-rank chain. The prescribed coefficient \(1\) may belong to the exceptional set. Returning a selected coefficient to \(1\), using the presently established estimates, does not improve the physical-point \(O(cN^2)\) bound.

The [entry](../ENTRY.md), [problem](../input/problem.md), and [task](pinned-susceptibility-task18.md) were read. Inputs are the completed [physical cross-operator calculation](pinned-cross-operator-response18.md), [thermal fluctuation calculation](pinned-yukawa-fluctuation-subcheck18.md), and [Gaussian pinning theorem](../work/gaussian-pinned-gibbs.md). Only this message is authored here; frozen sources and canonical records are unchanged. The [independent decisive check](pinned-susceptibility-integrated-check18.md) passed all 24 numbered equations and both unnumbered qualifications.

## Fixed label family

Fix \(m,\kappa>0\), \(\beta\in[\beta_-,\beta_+]\Subset(0,\infty)\), and \(N>n\ge2\). On the original full-singlet Hilbert space, with all fermions retained, put

\[
\begin{gathered}
d=N^2-1,\qquad d_n=n^2-1,\qquad
c=\frac{3(N-n)d_n}{Nd}\in(0,4/9],\\
H_{j,\lambda}=T+V+M+\lambda F+U_j,\qquad
U_j=\kappa N^2\|Q-C_j\|_{\mathrm F}^2,\\
f_j(\lambda)=\log\operatorname{Tr}_{\rm phys}e^{-\beta H_{j,\lambda}},
\qquad
\Gamma_{j,\lambda}=e^{-\beta H_{j,\lambda}-f_j(\lambda)}.
\end{gathered}
\tag{1}
\]

The positive-probability labels \(p_j\), branches \(\rho_j\), and raw centers \(C_j=\epsilon j\) come from the actual Gibbs state at coefficient \(1\). They stay fixed while \(\lambda\) varies. In particular the weights are neither the pin partition-function law nor a newly conditioned law at \(\lambda\). The conclusions below apply to \(\epsilon=1/n\) and to the finer \(\epsilon=1/N\). More generally they require the same finite actual moment bounds used below.

Write \(E_j^{\rm pin}=\langle H_{j,1}\rangle_{\rho_j}\ge0\) and \(F_j=\langle F\rangle_{\rho_j}\). The completed instrument gives

\[
\begin{aligned}
\overline E_{\rm pin}:=\sum_jp_jE_j^{\rm pin}
&=E+e_\epsilon+\overline U=O_{m,I,\kappa}(d),\\
\overline U&\le\frac{225}{2}\kappa N^2\epsilon^2,\qquad
\sum_jp_j|F_j|\le\langle|F|\rangle_\rho=O_{m,I}(d),\\
c_2:=\sum_jp_j\|C_j\|_{\mathrm F}^2
&\le2C_Q+\frac{225}{2}\epsilon^2=O_{m,I}(1).
\end{aligned}
\tag{2}
\]

All constants may depend on the displayed fixed mass and compact temperature interval. No mass-removal uniformity is asserted.

## Uniform compact control

Choose \(L\ge1\) and restrict coefficients temporarily to \([-L,L]\). The actual CAR estimate, with a scalar Young inequality, gives

\[
\begin{gathered}
|F|\le\frac M2+\frac{32d}{m^2},\qquad
F^2\le\frac{64d}{m^2}M,\\
H_{j,\lambda}\ge
A_j^0-\frac{32L^2d}{m^2},\qquad
A_j^0:=T+V+\frac M2+U_j\ge0 .
\end{gathered}
\tag{3}
\]

For the second inequality use \(\|F(X)\|^2\le32NdR^2\) and \(M=Nm^2R^2/2\). For the last inequality apply Young directly to \(|\lambda|\sqrt{32Nd}\,R\). Thus these are physical closed forms on the common form domain of \(T+V+M+U_j\), including for \(|\lambda|>1\). Positivity of the supersymmetric physical Hamiltonian outside \([-1,1]\) is not needed.

Here are explicit convenient envelopes. Define

\[
\begin{gathered}
C_L=\frac{32L^2}{m^2},\qquad
Z_L=8\log2+\beta_+ C_L+
9\left[-\log\left(2\sinh\frac{\beta_-m}{4\sqrt2}\right)\right]_+,\\
b_j=E_j^{\rm pin}+(L+1)|F_j|,\qquad
a_j=\left(\frac{2Z_L}{\beta_-}+C_L\right)d+2b_j,\qquad
\mathcal A_L=\sum_jp_ja_j=O_{m,I,\kappa,L}(d).
\end{gathered}
\tag{4}
\]

The ambient oscillator comparison from (3) bounds both \(f_j(\lambda;\beta)\) and \(f_j(\lambda;\beta/2)\) above by \(Z_Ld\). A trial with the original branch gives \(f_j(\lambda;\beta)\ge-\beta b_j\), since its entropy is nonnegative. Convexity in inverse temperature therefore gives

\[
\begin{aligned}
\langle H_{j,\lambda}\rangle_{\Gamma_{j,\lambda}}
&\le\frac2\beta
 [f_j(\lambda;\beta/2)-f_j(\lambda;\beta)]
 \le\frac{2Z_Ld}{\beta}+2b_j,\\
\sup_{|\lambda|\le L}\langle A_j^0\rangle_{\Gamma_{j,\lambda}}
&\le a_j,\qquad
\sup_{|\lambda|\le L}|f_j(\lambda)|\le Z_Ld+\beta_+b_j .
\end{aligned}
\tag{5}
\]

The lower bound \(H_{j,\lambda}\ge-C_Ld\) also controls the negative part of its energy. Each reference has finite energy and entropy by the heat trace at \(\beta/2\), and their weighted absolute energies and entropies are finite uniformly on this coefficient interval. In particular,

\[
\begin{aligned}
\sup_{|\lambda|\le L}\sum_jp_j\langle|F|\rangle_{\Gamma_{j,\lambda}}
&\le\mathcal A_L+\frac{32d}{m^2},\\
\sup_{|\lambda|\le L}\sum_jp_j\langle F^2\rangle_{\Gamma_{j,\lambda}}
&\le\frac{128d}{m^2}\mathcal A_L,\\
\sup_{|\lambda|\le L}\sum_jp_j\langle\|Q\|_{\mathrm F}^2\rangle_{\Gamma_{j,\lambda}}
&\le\frac{2\mathcal A_L}{\kappa N^2}+2c_2 .
\end{aligned}
\tag{6}
\]

The last line follows from \(\|Q\|^2\le2\|Q-C_j\|^2+2\|C_j\|^2\). It supplies the needed actual-label-averaged fourth radial moment at every coefficient used. These bounds retain the original label law, including its rare bins.

For each fixed label, the common form domain, local relative form bounds, and a heat trace at a smaller inverse temperature justify the completed Duhamel formula

\[
f_j'(\lambda)=-\beta\langle F\rangle_{\Gamma_{j,\lambda}},
\qquad
f_j''(\lambda)=\beta^2
\operatorname{Cov}_{\rm KM,\Gamma_{j,\lambda}}(F,F)\ge0 .
\tag{7}
\]

The logarithmic-mean bound gives \(\operatorname{Cov}_{\rm KM}(F,F)\le\operatorname{Var}(F)\le\langle F^2\rangle\). Thus (4)–(6) supply summable compact envelopes for \(p_jf_j\), \(p_jf_j'\), and \(p_jf_j''\). Taking a slightly larger compact interval at its endpoints, dominated differentiation proves that the absolutely convergent weighted pressure

\[
\begin{gathered}
\Phi(\lambda):=\sum_jp_jf_j(\lambda)
\quad\hbox{is even, convex, and }C^2,\\
|\Phi'(\lambda)|\le S_Ld,\qquad
0\le\Phi''(\lambda)\le K_Ld^2,\\
S_L:=\beta_+\left(\frac{\mathcal A_L}{d}+\frac{32}{m^2}\right),
\qquad K_L:=\frac{128\beta_+^2\mathcal A_L}{m^2d}.
\end{gathered}
\tag{8}
\]

Evenness follows from bosonic inversion at each fixed center. The quantities \(S_L,K_L\) have uniform upper bounds for the stated ranks and resolutions. In particular \(0\le\Phi'(\lambda)\le S_Ld\) on \([0,L]\). The pointwise curvature bound furnished here is \(O(d^2)\), not \(O(d)\).

## Integrated remainder

For \(\lambda,\lambda-c\in[-L,L]\), finite form energy in (5)–(6) makes each reference cross entropy finite. The exact Gibbs identity can therefore be summed before any cancellation of infinite terms:

\[
\begin{aligned}
B_c(\lambda)
&:=\sum_jp_jD(\Gamma_{j,\lambda}\Vert\Gamma_{j,\lambda-c})\\
&=\Phi(\lambda-c)-\Phi(\lambda)+c\Phi'(\lambda)\\
&=\int_{\lambda-c}^{\lambda}
(t-\lambda+c)\Phi''(t)\,dt
=\int_0^c(c-s)\Phi''(\lambda-s)\,ds .
\end{aligned}
\tag{9}
\]

This compares genuine pinned physical Gibbs states. Applying any fixed channel separately to each pair gives a smaller averaged divergence and hence inherits every upper bound below. The resulting states remain the true marginal references.

If \(0\le a-c<a<b\le L\), put \(r=b-a\), \(q_c=\min(c,r)\), and \(\omega(c,r)=cq_c-q_c^2/2\). Tonelli applied to the nonnegative integrand in (9) proves

\[
\boxed{
\int_a^b B_c(\lambda)\,d\lambda
\le\omega(c,r)[\Phi'(b)-\Phi'(a-c)]
\le S_Ld\,\omega(c,r)
\le\frac{S_L}{2}c^2d .}
\tag{10}
\]

Indeed, for fixed \(t\), integrating the triangular kernel over a window of length \(r\) gives at most the area under its first \(q_c\) units, namely \(\omega(c,r)\). This is the optimal window constant from a bound on the total curvature mass: a measure concentrated at \(t=a\), or smooth approximations, approaches equality. For an interval crossing zero, the slope bound \(S_Ld\) can be replaced by \(2S_Ld\). The unintegrated bounds available from the same data are

\[
0\le B_c(\lambda)
\le\min\left\{cS_Ld,\ \frac{K_L}{2}c^2d^2\right\},
\qquad 0\le\lambda-c<\lambda\le L .
\tag{11}
\]

The first bound uses the total positive slope range. The second is the genuine, but insufficient, rank-dependent quadratic estimate; analyticity has not supplied a rank-uniform quadratic coefficient.

For a window \(J=[a,b]\) of length \(r>0\) satisfying (10), and any \(q>0\), the quantitative exceptional-set and selection bounds are

\[
\begin{gathered}
\left|\left\{\lambda\in J:
\frac{B_c(\lambda)}d>q\right\}\right|
\le\min\left\{r,\frac{S_L\omega(c,r)}q\right\},\\
\min_{\lambda\in J}\frac{B_c(\lambda)}d
\le\frac{S_L\omega(c,r)}r.
\end{gathered}
\tag{12}
\]

More generally, outside a set of length at most \(\eta r\), the right side in the second line can be divided by \(\eta\), for \(0<\eta<1\). If \(r\ge c\), the selected-point bound is \(S_Lc^2/(2r)\). If \(r<c\), it is \(S_L(c-r/2)\), which has first-order size. The exact slope span in (10) can replace \(S_Ld\) throughout.

## Common coefficient along a rank chain

Consider a fixed countable collection of pairs \((N_\ell,n_\ell)\), with their own original coefficient-\(1\) Gaussian laws \(p_{\ell,j}\), at the same \(m,\beta,\kappa\). Let \(d_\ell=N_\ell^2-1\), \(d_{n_\ell}=n_\ell^2-1\), and \(c_\ell=3(N_\ell-n_\ell)d_{n_\ell}/(N_\ell d_\ell)\). The compact envelopes above have one uniform constant \(S_*\). Choose one fixed interval \(J=[a,b]\) containing \(1\) such that \(a>4/9\), and choose \(L>b\). For example \(J=[3/4,5/4]\) works for every pair.

If

\[
\mathcal W:=\sum_\ell
c_\ell^2\frac{d_\ell}{d_{n_\ell}}<\infty,
\qquad
c_\ell^2\frac{d_\ell}{d_{n_\ell}}
=9\left(\frac{N_\ell-n_\ell}{N_\ell}\right)^2
\frac{d_{n_\ell}}{d_\ell}
\le9\left(\frac{N_\ell-n_\ell}{N_\ell}\right)^2,
\tag{13}
\]

then a second use of Tonelli gives the substantive common-parameter conclusion

\[
\boxed{
\int_J\sum_\ell\frac{B_{c_\ell}^{(\ell)}(\lambda)}{d_{n_\ell}}
\,d\lambda
\le\frac{S_*}{2}\mathcal W<\infty,
\qquad
\sum_\ell\frac{B_{c_\ell}^{(\ell)}(\lambda)}{d_{n_\ell}}<\infty
\quad\hbox{for almost every single }\lambda\in J.}
\tag{14}
\]

For any tail index \(r_0\), its sum \(\mathcal T_{r_0}(\lambda)\) has the explicit bounds

\[
\|\mathcal T_{r_0}\|_{L^1(J)}
\le\frac{S_*}{2}\sum_{\ell\ge r_0}
c_\ell^2\frac{d_\ell}{d_{n_\ell}},
\qquad
|\{\mathcal T_{r_0}>q\}|
\le\frac{S_*}{2q}\sum_{\ell\ge r_0}
c_\ell^2\frac{d_\ell}{d_{n_\ell}} .
\tag{15}
\]

Thus the tails tend to zero both in \(L^1(J)\) and almost everywhere. For all adjacent pairs \(n=N-1\), starting at \(N=3\), one has \(c=3(N-2)/(N^2-1)\) and \(c^2d/d_n\sim9/N^2\), so (13) holds. This concerns the family of remainders attached to those pairs; it does not construct a new Gibbs law or a new sequence of conditional instruments at the selected coefficient.

The common coefficient in (14) need not equal \(1\). Also (14) does not include the separate first-order free-energy changes \(\Phi(\lambda)-\Phi(\lambda-c)\), the quartic interaction, or the complete charged rank defect. None of those terms has acquired summability from this argument.

The same common coefficient can be chosen so that the reverse deletion divergences are summable as well. Their triangular kernel is \(\lambda-t\) on \([\lambda-c,\lambda]\), which has the same integrated bound. The sum of the forward and reverse divergences is \(c[\Phi'(\lambda)-\Phi'(\lambda-c)]\); its integral over \(J\) is at most \(S_Ld\,c\min(c,|J|)\), and hence at most \(S_Ldc^2\). Tonelli applies to this nonnegative symmetric sum. No comparable-rank assumption is needed in (13)–(15).

## Deletion in the nearby model

The additive step in the task removes the original unit-coefficient cross operator. At a starting coefficient \(\lambda>0\), deleting the nearby model's own complete Yukawa cross operator removes \(\lambda\mathcal C_Y\). The exact physical compression therefore changes the coefficient to \((1-c)\lambda\), and its genuine remainder is

\[
\widetilde B_c(\lambda)
=\sum_jp_jD(\Gamma_{j,\lambda}\Vert\Gamma_{j,(1-c)\lambda})
=\Phi((1-c)\lambda)-\Phi(\lambda)+c\lambda\Phi'(\lambda).
\]

For a fixed positive interval \(J=[a,b]\), the function
\(u\mapsto\Phi(\lambda-u)-\Phi(\lambda)+u\Phi'(\lambda)\)
is nondecreasing for \(u\ge0\), by convexity. Hence
\(0\le\widetilde B_c(\lambda)=B_{c\lambda}(\lambda)\le B_{bc}(\lambda)\).
All these arguments lie in \([-L,L]\) when \(L>b\). Applying (10), with the crossing-zero constant when necessary, gives

\[
\int_J\widetilde B_c(\lambda)\,d\lambda
\le\frac{b^2c^2}{2}
[\Phi'(b)-\Phi'(a-bc)]
\le S_Lb^2c^2d .
\]

For the common choice \(J=[3/4,5/4]\), \(a-bc>0\) for every allowed \(c\), so the last constant improves to \(S_Lb^2/2\). Thus the exceptional-set and common-coefficient chain conclusions also hold for genuine deletion in each nearby model, with the extra fixed factor \(b^2\). The actual \(p_j\) remain the coefficient-\(1\) label law throughout. This qualification is necessary when using the almost-everywhere statement for a family of models.

## Return to the physical coefficient

Write the weighted two-reference divergence for arbitrary coefficients as

\[
\mathscr D(u\Vert v):=\sum_jp_jD(\Gamma_{j,u}\Vert\Gamma_{j,v})
=\Phi(v)-\Phi(u)+(u-v)\Phi'(u).
\tag{16}
\]

It has the exact identities

\[
\begin{aligned}
\mathscr D(u\Vert v)+\mathscr D(v\Vert u)
&=(u-v)[\Phi'(u)-\Phi'(v)],\\
\mathscr D(u\Vert w)
&=\mathscr D(u\Vert v)+\mathscr D(v\Vert w)
 +(v-w)[\Phi'(u)-\Phi'(v)] .
\end{aligned}
\tag{17}
\]

The last term in the second line is indispensable. In particular, if \(a<1\) is a selected coefficient and \(w=a-c\), it is \(c[\Phi'(1)-\Phi'(a)]\ge0\). A relative-entropy triangle inequality would incorrectly discard it. For coefficients between \(0\) and \(L\), each direction of the return divergence obeys

\[
0\le\mathscr D(1\Vert a),\mathscr D(a\Vert1)
\le\min\left\{|1-a|S_Ld,\
\frac{K_L}{2}|1-a|^2d^2\right\}.
\tag{18}
\]

An exact translation identity makes the effect on the desired remainder especially clear. For \(u<v\),

\[
B_c(v)-B_c(u)
=c[\Phi'(v)-\Phi'(u)]
-\int_u^v[\Phi'(s)-\Phi'(s-c)]\,ds .
\tag{19}
\]

Consequently a selected \(a<1\) only gives

\[
B_c(1)\le B_c(a)+c[\Phi'(1)-\Phi'(a)]
\le B_c(a)+c\min\{S_Ld,\ K_Ld^2(1-a)\}.
\tag{20}
\]

The slope change can have order \(d\) inside an arbitrarily small rank-dependent neighborhood. The first-order \(cd\) allowance is therefore not removed by selecting \(a\) just below \(1\).

Selecting above \(1\) avoids this particular sign issue but has a quantified tradeoff. Equation (19) gives, for \(0\le h\le r\) with \(1+r\le L\),

\[
B_c(1)\le B_c(1+h)+hS_Ld,\qquad
B_c(1)\le
\left(\frac{\omega(c,r)}r+\frac r2\right)S_Ld .
\tag{21}
\]

For the second inequality integrate the first over \(h\in[0,r]\) and use (10) on \([1,1+r]\). For every \(0<r\le c\) this equals the already known bound \(cS_Ld\); for \(r\ge c\) its optimum is at \(r=c\). Equivalently, comparison of the nonnegative kernels gives \(B_c(1)\le B_{c+r}(1+h)\) for \(0\le h\le r\), when the enlarged interval lies in the controlled coefficient domain; enlarging the removal interval also has an \(O(cd)\) optimized cost.

This tradeoff also prevents a generic return argument from preserving the adjacent-rank summability in (14). For comparable ranks, the available per-step window budgets have orders \(c_\ell^2/r_\ell\) and \(r_\ell\) after normalization. If both series were summable, Cauchy–Schwarz would force

\[
\sum_\ell c_\ell
\le
\left(\sum_\ell\frac{c_\ell^2}{r_\ell}\right)^{1/2}
\left(\sum_\ell r_\ell\right)^{1/2}<\infty .
\tag{22}
\]

This is impossible for adjacent ranks, where \(c_\ell\) has harmonic order. Equation (22) identifies the limitation of these upper-bound budgets; it is not a lower bound on the actual BFSS return cost.

This finite-rank return issue is distinct from extending an eventual pressure limit. If a future complete argument proved convergence of normalized physical pressures \(P_N(\lambda)\) on a dense good set and supplied one uniform Lipschitz constant \(C\), then
\[
\limsup_{N,M\to\infty}|P_N(1)-P_M(1)|
\le2C|\lambda-1|
\]
for every good \(\lambda\). Taking such coefficients to \(1\) would prove the Cauchy property at \(1\), using two endpoint errors rather than a return cost at every rank-chain step. The present divergence theorem proves neither the needed pressure convergence on the good set nor the missing complete rank comparison. It does not rule out this future extension method.

## Boundary of the available estimate

A finite-state example verifies that convexity, evenness, compact pressure and energy bounds, and fixed-rank analyticity cannot themselves remove the exceptional physical point. At inverse temperature one, define

\[
\phi_d(\lambda)=
\log\!\bigl(2\cosh(d(\lambda-1))\bigr)
+\log\!\bigl(2\cosh(d(\lambda+1))\bigr)-2d .
\tag{23}
\]

This is the logarithmic partition function of four affine energies
\(2d-d[(\lambda-1)s+(\lambda+1)t]\), \(s,t\in\{-1,1\}\). They are nonnegative for \(|\lambda|\le1\). The pressure is even and analytic, its compact normalized pressure and energy are bounded, \(|\phi_d'|\le2d\), and \(0\le\phi_d''\le2d^2\). Nevertheless, for \(0<c<1\) and \(dc\to\infty\),

\[
\phi_d(1-c)-\phi_d(1)+c\phi_d'(1)
=cd-\log2+o(1).
\tag{24}
\]

Taking \(d=N^2-1\) and the adjacent-rank \(c=3(N-2)/(N^2-1)\) makes the normalized remainder at \(1\) have harmonic order, whereas its coefficient integral has summable order \(N^{-2}\). A coefficient a few multiples of \(c\) away from \(1\) can have an exponentially small remainder, and returning to \(1\) restores the missing first-order contribution.

This example refutes only the generic inference from the established bounds. It is not a BFSS counterexample and says nothing against a future model-specific \(O(d)\) upper susceptibility theorem. The retained pin supplies the compact moment control (6), but neither that control nor the previously proved lower susceptibility inequality supplies such an upper theorem. The strongest new conclusion established here is the integrated, exceptional-set, and common-coefficient summability result (10)–(15), with the physical-point return obstruction quantified in (17)–(22). The original thermal limit and coefficient remain unproved.

## Parent synthesis check

Lacia separately read the complete 14-equation [parent synthesis](pinned-susceptibility-response18.md) and independently checked its assigned equations (6)–(12). They pass: the fixed-label compact envelopes justify the finite Bregman identity; the signed-interval factor in its integrated bound is correct; genuine multiplicative deletion is dominated by the additive \(bc\) step; the exact corner-normalized square weight and common-coefficient Tonelli argument require no comparable-rank hypothesis; the symmetric return identity retains both allowed scales. Its dense-good-set pressure caveat correctly distinguishes a future two-endpoint extension from an unsupported free finite-rank return. This audit does not certify the separate pin-strength and Clifford claims in its equations (13)–(14).
