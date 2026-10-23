# Fermion monodromy and holonomy deletion

For a boson path whose fermion monodromy is sufficiently close to the identity, a Schur complement isolates the effect of one holonomy eigenangle in \(32(N-1)\) Majorana modes. The actual BFSS spin trace then gives an \(O(g)\) regularization of the outlier's squared antipodal factors and an additional \(O(gN)\) cost, at fixed path norm and fixed \(\tau\). The estimate includes the change of fermion evolution in a common periodic boson frame. It does not yet compare the boson path measures or prove an interacting pressure remainder.

The [entry](../ENTRY.md) was read in full. The Hamiltonian and canonical fermions are those of the [specified problem](../input/21-bfss-low-temperature-energy.md). The determinant identity used below is the finite-dimensional fermion trace identity, including products of quadratic exponentials, in [Klich, arXiv:1403.7824v2, equations (6) and (27)](https://arxiv.org/pdf/1403.7824). No positivity of the fermion factor on an individual path is assumed. The new deductions below have not undergone independent review.

## Exact fermion factor

Set \(d=N^2-1\), and let
\[
\mathcal H_1=\mathbb C^{16}\otimes\mathfrak{sl}_N(\mathbb C),
\qquad
R_U=1_{16}\otimes\operatorname{Ad}U.
\]
For a continuous boson path \(Y(t)\), let
\[
\widehat T_Y=\mathcal T_E
\exp\left[-\sqrt g\int_0^\tau F_N(Y(t))\,dt\right]
\]
be its actual finite-dimensional fermion evolution. Write \(T_Y\) for the corresponding complex orthogonal transformation on the Majorana one-particle space, with the product convention chosen so that the combined transformation of \(U_F\widehat T_Y\) is \(R_UT_Y\). Define the unnormalized fermion factor
\[
\mathcal W(U,Y)=\operatorname{Tr}_{\mathcal F}(U_F\widehat T_Y).
\]
The spin character identity gives
\[
\boxed{\quad
|\mathcal W(U,Y)|^2
=|\det(1+R_UT_Y)|.
\quad}
\tag{1}
\]
The square removes the lift's sign ambiguity. At \(Y=0\), this agrees with
\(\chi_F(U)=\det(1+\operatorname{Ad}U)^8\).

Suppose the one-particle evolution has generator \(A_g(t)\), including the factor \(\sqrt g\), and put
\[
M=\int_0^\tau\|A_g(t)\|\,dt.
\]
The integral equation for the evolution implies
\[
\|T_Y-1\|\le e^M-1.
\tag{2}
\]
If
\[
\gamma_U=s_{\min}(1+R_U)
=2\min_{a,b}\left|\cos\frac{\theta_a-\theta_b}{2}\right|,
\]
then \(\delta:=\|T_Y-1\|<\gamma_U\) gives
\[
\|(1+R_UT_Y)^{-1}\|
\le(\gamma_U-\delta)^{-1}.
\tag{3}
\]
In particular, a holonomy whose angle span is at most \(3\) has
\(\gamma_U\ge2\cos(3/2)>0\). The explicit condition
\[
M\le\log\left(1+\frac{\gamma_U}{2}\right)
\tag{4}
\]
gives the rank-independent inverse bound \(2/\gamma_U\). This is a condition on both the holonomy and the boson path.

## Single-angle Schur complement

Fix one color label \(i\). Let \(U_{\mathrm b}\) and \(U_{\mathrm c}\) be diagonal holonomies with identical differences between all angles whose labels differ from \(i\). A common shift of all angles can enforce determinant one without changing the adjoint actions. The subscripts denote an arbitrary angle and a replacement angle lying in the cluster.

Let \(S\subset\mathcal H_1\) be spanned by the root vectors \(e_{ij},e_{ji}\), \(j\ne i\), with all sixteen spinor components, and let \(Q=S^\perp\). Thus
\[
r:=\dim S=32(N-1).
\]
Both holonomies preserve this decomposition, and their restrictions to \(Q\) coincide:
\[
R_{\mathrm b}=R_{\mathrm b,S}\oplus R_Q,
\qquad
R_{\mathrm c}=R_{\mathrm c,S}\oplus R_Q.
\]
The same fixed monodromy \(T=T_Y\) is used in the two factors in this section. Assume
\[
\|T-1\|\le\delta<\gamma,
\qquad
s_{\min}(1+R_Q)\ge\gamma.
\tag{5}
\]
In block form, put
\[
D_Q=1+R_QT_{QQ}.
\]
Then \(\|D_Q^{-1}\|\le(\gamma-\delta)^{-1}\). The exact Schur identity is
\[
\begin{aligned}
\det(1+RT)
&=\det D_Q\,
\det\bigl[1+R_S(1+E)\bigr],\\
E&=T_{SS}-1-T_{SQ}D_Q^{-1}R_QT_{QS}.
\end{aligned}
\tag{6}
\]
All off-diagonal blocks of \(T\) have norm at most \(\delta\), so
\[
\boxed{\quad
\|E\|\le\epsilon
:=
\delta+\frac{\delta^2}{\gamma-\delta}
=\frac{\gamma\delta}{\gamma-\delta}.
\quad}
\tag{7}
\]
Neither \(D_Q\) nor \(E\) depends on which of the two holonomies is used.

Assume additionally
\[
s_{\min}(1+R_{\mathrm c,S})\ge\gamma_0>\epsilon.
\tag{8}
\]
For the arbitrary angle, singular-value perturbation gives
\[
\left|\det[1+R_{\mathrm b,S}(1+E)]\right|
\le\prod_{\lambda\in\operatorname{spec}R_{\mathrm b,S}}
\bigl(|1+\lambda|+\epsilon\bigr).
\tag{9}
\]
For the cluster angle, factoring out \(1+R_{\mathrm c,S}\) gives
\[
\left|\det[1+R_{\mathrm c,S}(1+E)]\right|
\ge
|\det(1+R_{\mathrm c,S})|
(1-\epsilon/\gamma_0)^r.
\tag{10}
\]
Indeed, the remaining factor is \(1+K\) with
\(\|K\|\le\epsilon/\gamma_0<1\), so every singular value is at least
\(1-\epsilon/\gamma_0\).

Cancel \(\det D_Q\) in (6) and use (1). Each charged root has sixteen spinor copies, and opposite roots have the same modulus. This proves the explicit estimate
\[
\boxed{
\frac{|\mathcal W(U_{\mathrm b},Y)|}
{|\mathcal W(U_{\mathrm c},Y)|}
\le
(1-\epsilon/\gamma_0)^{-16(N-1)}
\prod_{j\ne i}
\left[
\frac{|1+e^{i(\theta_i^{\mathrm b}-\theta_j)}|+\epsilon}
{|1+e^{i(\theta_i^{\mathrm c}-\theta_j)}|}
\right]^{16}.
}
\tag{11}
\]
The denominator is nonzero by (5) and (8). Equation (11) is valid even when the arbitrary holonomy is exactly antipodal to another eigenangle. For \(\epsilon\le\gamma_0/2\), its extra prefactor obeys
\[
(1-\epsilon/\gamma_0)^{-16(N-1)}
\le \exp\left[\frac{32(N-1)\epsilon}{\gamma_0}\right].
\tag{12}
\]
The remaining product retains the precise free antipodal structure, with only the outlier's factors regularized. At \(\delta=0\), it reduces to the exact free-character ratio. It has not been replaced by a global fermion-dimension estimate.

## Common periodic frame

The fermion estimate extends to the holonomy-dependent monodromy in a common periodic boson frame. This extension still does not compare the boson Gaussian measures.

Let \(Y(t)\) be one fixed periodic boson path. In this frame the full Majorana one-particle evolution has the form
\[
\dot E_U(t)=[K_U+A_g(t)]E_U(t),
\qquad E_U(0)=1,
\qquad e^{\tau K_U}=R_U,
\tag{13}
\]
where \(K_U\) is anti-Hermitian and \(A_g(t)\) is the Yukawa generator evaluated on the fixed path. The product convention can be chosen to give (13); reversing all adjoint signs changes none of the estimates.

Take real eigenangle lifts, and change only \(\theta_i\) by \(\eta\), up to a common scalar shift. Then
\[
D:=K_{\mathrm b}-K_{\mathrm c}
=\frac{i\eta}{\tau}\,
1_{16}\otimes\operatorname{ad}(P_i),
\qquad
\operatorname{rank}D=r=32(N-1),
\qquad
\|D\|_1=\frac{r|\eta|}{\tau}.
\tag{14}
\]
Here \(P_i\) is the rank-one color projection. The common scalar correction needed for \(SU(N)\) disappears under the adjoint action.

Put
\[
T_U(t)=e^{-tK_U}E_U(t),
\qquad
B_U(t)=e^{-tK_U}A_g(t)e^{tK_U},
\qquad
M=\int_0^\tau\|A_g(t)\|\,dt.
\]
Then \(\dot T_U=B_UT_U\), and
\(\|T_U(\tau)-1\|\le\delta:=e^M-1\).
The two \(K\)'s commute, and their exponentials are unitary. In particular,
\[
\|e^{tK_{\mathrm b}}-e^{tK_{\mathrm c}}\|_1
\le t\|D\|_1,
\]
and hence
\[
\|B_{\mathrm b}(t)-B_{\mathrm c}(t)\|_1
\le 2t\|D\|_1\|A_g(t)\|.
\tag{15}
\]
Duhamel's formula for the two interaction-picture evolutions gives
\[
\begin{aligned}
\|T_{\mathrm b}(\tau)-T_{\mathrm c}(\tau)\|_1
&\le e^M
\int_0^\tau\|B_{\mathrm b}(t)-B_{\mathrm c}(t)\|_1\,dt\\
&\le 2r|\eta|e^M M.
\end{aligned}
\tag{16}
\]
The exponential factor is \(e^M\), rather than \(e^{2M}\), because the left and right evolution pieces cover complementary time intervals.

Assume the bulk and replacement-angle hypotheses (5) and (8), with
\(\delta=e^M-1\), and put \(\gamma_{\mathrm c}=\min\{\gamma,\gamma_0\}\).
For the straight segment
\[
T_s=(1-s)T_{\mathrm c}(\tau)+sT_{\mathrm b}(\tau),
\qquad 0\le s\le1,
\]
one has \(\|T_s-1\|\le\delta\). Therefore
\[
\|(1+R_{\mathrm c}T_s)^{-1}\|
\le(\gamma_{\mathrm c}-\delta)^{-1}.
\]
Differentiating the determinant along this nonsingular segment yields
\[
\left|
\log\frac{|\det(1+R_{\mathrm c}T_{\mathrm b})|}
{|\det(1+R_{\mathrm c}T_{\mathrm c})|}
\right|
\le
\frac{\|T_{\mathrm b}-T_{\mathrm c}\|_1}
{\gamma_{\mathrm c}-\delta}.
\tag{17}
\]
The segment need not be complex orthogonal: it is used only to compare the two endpoint determinants.

Apply (11) first at the fixed monodromy \(T_{\mathrm b}\), and then use (16)–(17) at the good holonomy. The actual common-frame fermion factors satisfy
\[
\boxed{
\begin{aligned}
\frac{|\mathcal W_{\mathrm b}(Y)|}
{|\mathcal W_{\mathrm c}(Y)|}
&\le
\exp\left[
\frac{r|\eta|e^M M}{\gamma_{\mathrm c}-\delta}
\right]
(1-\epsilon/\gamma_0)^{-16(N-1)}
\\
&\quad\times
\prod_{j\ne i}
\left[
\frac{|1+e^{i(\theta_i^{\mathrm b}-\theta_j)}|+\epsilon}
{|1+e^{i(\theta_i^{\mathrm c}-\theta_j)}|}
\right]^{16},
\qquad
\epsilon=\frac{\gamma\delta}{\gamma-\delta}.
\end{aligned}
}
\tag{18}
\]
The factor \(1/2\) from the Majorana determinant square root has been included in the exponential. No inverse at the arbitrary, possibly antipodal holonomy is used.

For fixed positive \(\gamma,\gamma_0\), bounded \(|\eta|\), and sufficiently small \(M\), the generic estimate (18) has extra logarithmic cost \(O(NM)\). The BFSS spin trace improves both this cost and the root regularization, as follows.

## BFSS quadratic sensitivity

The physical Yukawa generator is a sum of matrices
\(\Gamma^I\otimes L_I(t)\). Its interaction-picture versions have the same form because the gauge generator acts only on color. Since \(\operatorname{tr}_{16}\Gamma^I=0\), every color-diagonal spin block of \(B_U(t)\) has zero trace. This identity is used in finite-coupling estimates below; no truncation of the actual determinant is made.

First sharpen the comparison of the two interaction-picture monodromies at the good holonomy. Set
\[
\Delta B_1=\int_0^\tau[B_{\mathrm b}(t)-B_{\mathrm c}(t)]\,dt,
\qquad
C_{\mathrm c}=(1+R_{\mathrm c})^{-1}R_{\mathrm c}.
\]
The matrix \(C_{\mathrm c}\) acts trivially on spin, so
\(\operatorname{Tr}(C_{\mathrm c}\Delta B_1)=0\).
Telescoping each \(n\)-fold Dyson product and using (15) with \(t\le\tau\) gives
\[
\begin{aligned}
\|T_{\mathrm b}-T_{\mathrm c}-\Delta B_1\|_1
&\le 2r|\eta|\sum_{n\ge2}\frac{nM^n}{n!}\\
&=2r|\eta|M\delta,
\qquad \delta=e^M-1.
\end{aligned}
\tag{19}
\]
On the determinant segment used in (17),
\[
\|(1+R_{\mathrm c}T_s)^{-1}R_{\mathrm c}-C_{\mathrm c}\|
\le\frac{\delta}{\gamma_{\mathrm c}(\gamma_{\mathrm c}-\delta)}.
\]
Subtract \(C_{\mathrm c}\) in the determinant derivative, and use the zero trace of the first-order term. Including the Majorana square root yields
\[
\boxed{
\left|
\log\frac{|\mathcal W(R_{\mathrm c},T_{\mathrm b})|}
{|\mathcal W(R_{\mathrm c},T_{\mathrm c})|}
\right|
\le
B(M):=
\frac{r|\eta|M\delta}{\gamma_{\mathrm c}}
\left(1+\frac{e^M}{\gamma_{\mathrm c}-\delta}\right).
}
\tag{20}
\]
Here \(\mathcal W(R,T)\) denotes the modulus determined by (1); no choice of an intermediate lift changes the ratio. The bound is \(O(NM^2)\).

Next sharpen the Schur determinant. For \(T=T_{\mathrm b}\), put
\[
E_1=\int_0^\tau B_{\mathrm b}(t)_{SS}\,dt,
\qquad
\rho:=\delta-M+\frac{\delta^2}{\gamma-\delta}.
\]
The Dyson remainder after its linear term has norm at most
\(e^M-1-M=\delta-M\). Equation (6) consequently gives
\[
\|E-E_1\|\le\rho,
\qquad
\rho=O(M^2),
\qquad
\|E\|\le\epsilon.
\tag{21}
\]
Every color-diagonal spin block of \(E_1\) has trace zero.

For the arbitrary angle, write \(A=1+R_{\mathrm b,S}\), and form the positive Gram matrix
\[
G=(A+R_{\mathrm b,S}E)(A+R_{\mathrm b,S}E)^\dagger.
\]
Decompose \(S\) into its \(2(N-1)\) color-root spaces, each of spin dimension \(16\). On one such space, let \(z\) be the corresponding holonomy eigenvalue. The diagonal block of \(A\) is \((1+z)1_{16}\). The trace-zero property of the corresponding block of \(E_1\), together with (21), gives
\[
\frac1{16}\operatorname{Tr}G_{zz}
\le |1+z|^2+2|1+z|\rho+\epsilon^2
\le |1+z|^2+\Lambda(M),
\qquad
\Lambda(M):=4\rho+\epsilon^2.
\tag{22}
\]
Fischer's determinant inequality for the positive Gram matrix, followed by the arithmetic–geometric mean bound in each \(16\)-dimensional block, implies
\[
|\det(A+R_{\mathrm b,S}E)|
\le
\prod_{z\in\operatorname{spec}_{\mathrm{color}}R_{\mathrm b,S}}
\bigl(|1+z|^2+\Lambda(M)\bigr)^8.
\tag{23}
\]
Here the product contains each color root once, without its sixteen spin copies. Opposite roots have equal moduli. After taking the further square root in (1), their combined contribution is
\(\bigl(|1+z|^2+\Lambda(M)\bigr)^8\) for each pair \(ij,ji\).

For the replacement angle, put
\[
C_S=(1+R_{\mathrm c,S})^{-1}R_{\mathrm c,S},
\qquad x=\epsilon/\gamma_0<1,
\qquad h(x)=-\log(1-x)-x.
\]
Again \(\operatorname{Tr}(C_SE_1)=0\), so the convergent matrix logarithm obeys
\[
\begin{aligned}
\left|\log\det(1+C_SE)\right|
&\le
\frac{r\rho}{\gamma_0}
+r\sum_{n\ge2}\frac{x^n}{n}\\
&=
r\left[\frac{\rho}{\gamma_0}+h(x)\right].
\end{aligned}
\tag{24}
\]
Thus the denominator's relative loss in the fermion modulus is at most
\[
\exp D(M),
\qquad
D(M):=\frac r2
\left[\frac{\rho}{\gamma_0}+h(\epsilon/\gamma_0)\right].
\tag{25}
\]
This also has logarithm \(O(NM^2)\).

Combining (20), (23), and (25) proves the sharper actual common-frame estimate
\[
\boxed{
\frac{|\mathcal W_{\mathrm b}(Y)|}
{|\mathcal W_{\mathrm c}(Y)|}
\le
e^{B(M)+D(M)}
\prod_{j\ne i}
\left[
\frac{|1+e^{i(\theta_i^{\mathrm b}-\theta_j)}|^2+\Lambda(M)}
{|1+e^{i(\theta_i^{\mathrm c}-\theta_j)}|^2}
\right]^8.
}
\tag{26}
\]
Its hypotheses are (5), (8), and the physical BFSS spin structure; explicitly,
\[
\delta=e^M-1<\gamma,
\qquad
\epsilon=\frac{\gamma\delta}{\gamma-\delta}<\gamma_0.
\tag{27}
\]
They include a fixed nonzero range of \(M\) independent of rank. For example, if
\(\underline\gamma=\min\{\gamma,\gamma_0\}\), the sufficient condition
\[
M\le\log\left(1+\frac{\underline\gamma}{4}\right)
\tag{28}
\]
gives \(\delta\le\underline\gamma/4\), \(\epsilon\le\underline\gamma/3<\gamma_0\).
For bounded \(|\eta|\) and fixed positive gap parameters,
\[
\Lambda(M)=O(M^2),
\qquad
B(M)+D(M)=O(NM^2).
\tag{29}
\]
Since \(A_g=\sqrt g\,A_1\), this is an \(O(g)\) root regularization and \(O(gN)\) additional cost at fixed \(\int\|A_1\|\). The bound retains the antipodal structure even at its exact zero. The Gram matrix in (22) is only a device for bounding the modulus of an exact fermion determinant; it does not define a replacement statistical measure.

## Coupled boson path

The determinant comparison also permits different boson paths in the two holonomy sectors. This is useful for a coupling of their Gaussian path measures. It requires no estimate on the density ratio of those measures.

Let \(A_{\mathrm b}(t)\) and \(A_{\mathrm c}(t)\) be the two interaction generators, each with the BFSS spin structure, and define
\[
a(t)=\max\{\|A_{\mathrm b}(t)\|,\|A_{\mathrm c}(t)\|\},
\qquad
M=\int_0^\tau a(t)\,dt,
\qquad
L=\int_0^\tau\|A_{\mathrm b}(t)-A_{\mathrm c}(t)\|_1\,dt.
\]
The generators may already be in their respective interaction pictures. Put
\(\Delta A_1=\int_0^\tau(A_{\mathrm b}-A_{\mathrm c})\,dt\).
Telescoping the Dyson products, with \(a(t)\) as the common operator-norm envelope, gives
\[
\boxed{
\|T_{\mathrm b}-T_{\mathrm c}\|_1\le e^M L,
\qquad
\|T_{\mathrm b}-T_{\mathrm c}-\Delta A_1\|_1
\le(e^M-1)L=\delta L.
}
\tag{29a}
\]
For example, the \(n\)-th Dyson difference is bounded by
\(LM^{n-1}/(n-1)!\): the sum over the position of the difference exhausts the possible positions of its time among the other \(n-1\) ordered times. Summing over \(n\ge1\) or \(n\ge2\) gives (29a).

The same spin trace cancellation
\(\operatorname{Tr}(C_{\mathrm c}\Delta A_1)=0\)
and determinant-segment argument therefore give
\[
\boxed{
\left|
\log\frac{|\mathcal W(R_{\mathrm c},T_{\mathrm b})|}
{|\mathcal W(R_{\mathrm c},T_{\mathrm c})|}
\right|
\le
B(M,L):=
\frac{L\delta}{2\gamma_{\mathrm c}}
\left(1+\frac{e^M}{\gamma_{\mathrm c}-\delta}\right).
}
\tag{29b}
\]
The single-angle Schur complement uses \(T_{\mathrm b}\), so its bounds \(\rho,\epsilon,\Lambda(M),D(M)\) remain valid with this common \(M\). Thus the coupled-path version of (26) is
\[
\boxed{
\frac{|\mathcal W(U_{\mathrm b},Y_{\mathrm b})|}
{|\mathcal W(U_{\mathrm c},Y_{\mathrm c})|}
\le
e^{B(M,L)+D(M)}
\prod_{j\ne i}
\left[
\frac{|1+e^{i(\theta_i^{\mathrm b}-\theta_j)}|^2+\Lambda(M)}
{|1+e^{i(\theta_i^{\mathrm c}-\theta_j)}|^2}
\right]^8.
}
\tag{29c}
\]
Its hypotheses are again (27), the good bulk and replacement-angle gaps, and the stated BFSS spin structure for both generators. For a coupling with \(M=O(\sqrt g)\) and \(L=O(N\sqrt g)\), this gives \(B(M,L)+D(M)=O(Ng)\) and \(\Lambda(M)=O(g)\). It is an exact conditional statement; construction of such a coupled small-field sector and control of its complement belong to the bosonic comparison.

In the oscillator variables \(Y_I\) of
\(H_N^{\mathrm{osc}}+\sqrt gF_N+gV_N\), the one-particle Yukawa generator is, up to a sign convention, \(\sqrt g\sum_I\Gamma^I\otimes\operatorname{ad}Y_I\). Therefore
\[
\|A_g(Y)\|\le2\sqrt g\sum_I\|Y_I\|_{\mathrm{op}}.
\tag{29d}
\]
For a Hermitian matrix \(D\),
\[
\|\operatorname{ad}D\|_1
=\sum_{a,b}|\lambda_a(D)-\lambda_b(D)|
\le2N\|D\|_1.
\]
The sixteen spin components give the exact useful estimate
\[
\|A_g(Y_{\mathrm b})-A_g(Y_{\mathrm c})\|_1
\le32N\sqrt g\sum_I\|Y_{\mathrm b,I}-Y_{\mathrm c,I}\|_1.
\tag{29e}
\]
Thus a coupling which changes each boson matrix by rank at most two has
\[
L\le64N\sqrt g
\int_0^\tau\sum_I
\|Y_{\mathrm b,I}(t)-Y_{\mathrm c,I}(t)\|_{\mathrm{op}}\,dt.
\tag{29f}
\]
This estimate is in the frame with no differing free gauge generator; if different free gauge generators are present, their interaction-picture difference is bounded separately by (15).

If both paths satisfy
\(\sup_{I,t}\|Y_I(t)\|_{\mathrm{op}}\le R\), then \(M\le18\tau R\sqrt g\).
Consequently the sufficient field-ball coupling interval is explicitly
\[
\boxed{
0\le g\le
\left[
\frac{\log(1+\underline\gamma/4)}
{18\tau R}
\right]^2,
\qquad
\underline\gamma=\min\{\gamma,\gamma_0\}>0.
}
\tag{29g}
\]
On the physical curve \(g=m^{-3}\), \(\tau=\beta m\), the same condition reads
\[
m\ge
\left[
\frac{18\beta R}{\log(1+\underline\gamma/4)}
\right]^2.
\tag{29h}
\]
These are rank-independent conditional domains for (29c), not domains of an expansion of the full partition function. The path cutoff \(R\) cannot be removed using this statement alone.

## Smooth commuting-path zero

Holonomy clustering alone cannot supply (3) over the full boson integration domain. There is an explicit zero at identity holonomy and every \(g>0\), already for \(N=2\).

Use oscillator-normalized coordinates \(y_I=\sqrt N\,Y_I\), with
\(y_I(t)=x_I(t)t^3\), \(t^3=\sigma_3/\sqrt2\). All nine boson matrices commute at every time, so the commutator quartic vanishes identically. With
\[
c_\alpha=\frac{\psi_\alpha^1+i\psi_\alpha^2}{\sqrt2},
\]
the prescribed Yukawa normalization gives
\[
F_2(y(t))=\sum_I x_I(t)c^\dagger\Gamma^I c.
\tag{30}
\]
The neutral color fermions contribute the factor \(2^8=256\).

Choose four disjoint smooth pulses, supported away from the endpoints of \([0,\tau]\), in directions \(1,2,1,2\). Choose their signs and integrated amplitudes so that the charged one-particle evolution is
\[
T_{\mathrm{ch}}
=e^{a\Gamma^1}e^{b\Gamma^2}
e^{-a\Gamma^1}e^{-b\Gamma^2}.
\tag{31}
\]
The span of two anticommuting gamma matrices decomposes into eight two-dimensional Clifford blocks. On each block, with \(A^2=B^2=1\) and \(AB=-BA\), direct multiplication gives
\[
\det M=1,\qquad
\operatorname{tr}M
=2-4\sinh^2a\,\sinh^2b,
\qquad
M=e^{aA}e^{bB}e^{-aA}e^{-bB}.
\tag{32}
\]
Consequently the actual number-conserving fermion trace at \(U=1\) is
\[
\boxed{\quad
\mathcal W(1,Y)
=256\left[4\bigl(1-\sinh^2a\,\sinh^2b\bigr)\right]^8.
\quad}
\tag{33}
\]
It vanishes at
\[
a=b=\operatorname{arsinh}1.
\tag{34}
\]
This is an exact time-ordered trace, not an absolute-value replacement.

For fixed \(g>0\), the required pulse amplitudes are finite and proportional to \(g^{-1/2}\). Smooth compactly supported pulses have finite oscillator Cameron–Martin action and obey the periodic boundary condition at identity holonomy. The example therefore lies in the support of the bosonic Gaussian path measure; it is not a discontinuous infinite-action path. Neighborhoods of it contain arbitrarily small fermion determinants, so a uniform fermion inverse bound fails on the full path space. The construction does not assert a positive measure for the exact zero set or a singularity of the integrated physical trace.

## Remaining construction

Equations (7)–(12) give the fixed-monodromy comparison, and (26) gives the stronger \(O(gN)\) cost and \(O(g)\) root regularization for the holonomy-dependent BFSS fermion monodromy in a common periodic boson frame. Two steps remain before they can enter a singlet pressure remainder:

* The [holonomy bridge coupling](holonomy-bridge-coupling.md) supplies an exact coupling of the normalized Gaussian boson measures and the resulting comparison on a coupled small-field sector. Its control of the Gaussian complement does not yet give the required interaction-weighted large-field estimate.
* The sector where \(\|T_Y-1\|\) is not small must be controlled with its actual fermion factor. Equation (33) shows why it cannot simply be assigned the same determinant-log resolvent bound. The full complex trace after boson and Haar integration also remains to be controlled.

The Haar integral is not replaced by a positive fermion path measure. No connected \(O(N^2)\) bound at nonzero coupling, fixed positive coupling interval, or uniform Taylor remainder follows from this note alone.
