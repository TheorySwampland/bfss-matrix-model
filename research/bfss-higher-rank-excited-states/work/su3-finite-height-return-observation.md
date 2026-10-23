# SU(3) finite height return observation

Date: 2026-10-23. Batch: 081. The actual position capture admits two positive operator-norm exclusion tests that do not enumerate a local basis or construct a complete radiation map. One uses the original resolvent at a strictly positive imaginary part; the other uses finite-time local residence in the target energy band. A genuine physical regular-channel packet nevertheless forces an enormous resolution or observation time for either test at the present capture radius.

The research [entry](../ENTRY.md) was read in full. The accepted [physical capture](su3-numerical-physical-capture.md) and its [local spectral conversion](su3-local-physical-spectral-observation.md) supply

\[
H=H_3^{\mathrm{phys}},\qquad I=[1/2,1],\qquad
R=2^{6019},\qquad \kappa=2^{-18034},\qquad
\chi=\mathbf1_{B_R},
\tag{1}
\]

\[
H\psi=E\psi,\quad E\in I
\quad\Longrightarrow\quad
\|\chi\psi\|^2\ge\kappa\|\psi\|^2.
\tag{2}
\]

The [regular charge graph](su3-numerical-regular-charge-graph.md), equations (3)--(5), is the only asymptotic operator input used below. Its actual gauge reconstruction, full Clifford coefficient, exact density and fast cutoff remain in the trial packet. Neither the capture constants nor the lift estimates are rechecked. All new conclusions are conditional on those accepted inputs and await independent review.

## Finite height criterion

For every \(\eta>0\) and real \(E\), define the bounded positive operator on the full physical Hilbert space

\[
\begin{aligned}
B_\eta(E)
&=\eta\chi\operatorname{Im}(H-E-i\eta)^{-1}\chi\\
&=\chi\frac{\eta^2}{(H-E)^2+\eta^2}\chi.
\end{aligned}
\tag{3}
\]

The multiplier \(\chi\) is the physical position indicator. No Dirichlet eigenbasis, channel projection, or spectral removal occurs in (3). The exact criterion is

\[
\boxed{
\sup_{E\in I}\|B_\eta(E)\|<\kappa
\quad\Longrightarrow\quad
\sigma_{\mathrm{pp}}(H)\cap I=\varnothing.
}
\tag{4}
\]

Indeed, if \(H\psi=E_0\psi\), \(\|\psi\|=1\), and \(E_0\in I\), then the spectral theorem gives

\[
\frac{\eta^2}{(H-E_0)^2+\eta^2}\ge|\psi\rangle\langle\psi|.
\]

Consequently \(B_\eta(E_0)\ge|\chi\psi\rangle\langle\chi\psi|\), whose norm is \(\|\chi\psi\|^2\ge\kappa\). This proof uses the exact noncommuting position compression; it does not commute \(\chi\) through a function of \(H\). It applies to an eigenvector in any ordinary type and with either fermion parity. The 256-fold positive-energy Clifford multiplicity is not needed and gives no extra factor in this operator-norm argument.

There is no limit \(\eta\downarrow0\) in the sufficient test (4). An upper bound at one positive height would already exclude the entire band. Conversely, an unevaluated localized limiting absorption statement or a bound on the reduced resolvent with the unknown point projection removed does not verify (4).

The exact scalar derivative maximum gives

\[
\sup_{E\in\mathbb R}\|\partial_EB_\eta(E)\|
\le\frac{3\sqrt3}{8\eta}.
\tag{5}
\]

To see this, differentiate \(\eta^2/(x^2+\eta^2)\) and maximize \(2\eta^2|x|/(x^2+\eta^2)^2\) at \(|x|=\eta/\sqrt3\). Thus a grid in \(I\) of maximum spacing \(h\), including its endpoints, has the rigorous estimate

\[
\sup_{E\in I}\|B_\eta(E)\|
\le\max_j\|B_\eta(E_j)\|+
\frac{3\sqrt3}{16}\frac h\eta.
\tag{6}
\]

An actual norm evaluation error must be added to the right side. There is no local rank factor. A sparse energy sample without the last term is not a uniform certificate.

The full resolvent also has the operator-norm convergent time representation

\[
B_\eta(E)
=\frac\eta2\int_{\mathbb R}e^{-\eta|t|}e^{-itE}
\chi e^{itH}\chi\,dt.
\tag{7}
\]

Truncating it at \(|t|\le T\) changes its operator norm by at most \(e^{-\eta T}\). The zero eigenstate and every off-band spectral component remain in this formula. In particular the zero-energy contribution to (3) has norm at most \(4\eta^2\) for \(E\in I\); it is not silently removed. The time in (7) is Schrödinger time and has no finite spatial propagation property.

## Finite time criterion

Let \(G=\mathbf1_I(H)\), retaining the entire actual spectral subspace in \(I\), and define

\[
M_T=\frac1{2T}\int_{-T}^{T}
G e^{itH}\chi e^{-itH}G\,dt,\qquad T>0.
\tag{8}
\]

This positive bounded operator satisfies \(0\le M_T\le1\). Its integral is defined strongly, or equivalently by its bounded quadratic form. Since \(G\psi=\psi\) on every target eigenspace, (2) proves the separate exact sufficient test

\[
\boxed{
\|M_T\|<\kappa
\quad\Longrightarrow\quad
\sigma_{\mathrm{pp}}(H)\cap I=\varnothing.
}
\tag{9}
\]

The finite-band projection in (8) removes the zero eigenspace but does not remove any unknown positive point state in the target. It is an operator definition, not an explicit spectral decomposition or a numerical construction supplied here.

For a concrete sufficient kernel estimate, define

\[
C_I(t)=\chi e^{-itH}G\chi,\qquad b(t)=\|C_I(t)\|.
\tag{10}
\]

The map \(A_Tu(t)=(2T)^{-1/2}\chi e^{-itH}Gu\) has \(A_T^*A_T=M_T\). Its other product has the exact operator-valued integral kernel

\[
(A_TA_T^*f)(t)
=\frac1{2T}\int_{-T}^{T}C_I(t-s)f(s)\,ds.
\tag{11}
\]

The scalar Schur estimate therefore gives

\[
\boxed{
\|M_T\|\le\frac1{2T}
\int_{-2T}^{2T}b(\tau)\,d\tau.
}
\tag{12}
\]

In particular, an established full-band local-return estimate \(\int_{\mathbb R}b(t)\,dt\le L\) would imply \(\|M_T\|\le L/(2T)\). The estimate must apply to the original \(G\), including every child continuum and any possible point state. Applying a local-decay theorem only after projection onto a previously selected radiation space does not give (12) for this \(G\). No such full-band kernel bound is established in this note.

## Actual regular packet

The size of \(R\) obstructs a short-time or moderate-height implementation even though neither criterion counts local modes. Put

\[
E_0=3/4,\qquad q_0=\sqrt{E_0},\qquad
\varepsilon=2^{69}/R=2^{-5950}.
\tag{13}
\]

There is a unit physical vector \(u\in D(Q)\), for one actual self-adjoint charge \(Q\) with \(Q^2=H\), such that

\[
\chi u=u,\qquad \|(Q-q_0)u\|\le\varepsilon.
\tag{14}
\]

Here is its explicit construction from the accepted lift. Use the Cartan cube of side \(\ell=R/64\) centered at \(A_*=\operatorname{diag}(v,-v,0)\), \(|A_*|=R/2\). The geometric inequalities in the local spectral observation give \(R/4<|A|<3R/4\) and all three root distances at least \(|A|/4\). Together with the actual fast support \(|Y|\le3/4\), the reconstructed state lies strictly in \(B_R\). The cube and its nonidentity Weyl translates are disjoint, so the associated-bundle reconstruction is an isometry into the gauge-singlet space; it does not lose the trial vector under averaging.

Let \(b\) be the real normalized product of the first Dirichlet sine mode on that cube. Let \(|p|=\sqrt{2E_0}\), and choose a unit slow Clifford vector \(v_p\) satisfying \(S_f(p)v_p=q_0v_p\), where \(S_f^2=-\Delta_A/2\). Define

\[
f(A)=b(A)e^{ip\cdot A}v_p,\qquad u=Jf.
\tag{15}
\]

Extension by zero places \(f\) in the slow first-order form domain. The accepted lift extends to this domain. The free charge gives

\[
\|(S_f-q_0)f\|=\frac{3\pi}{\ell}<\frac{2^{10}}R,
\qquad
\|f\|_{\mathcal V_f}^2
=1+E_0+\frac{9\pi^2}{\ell^2}<4.
\tag{16}
\]

For the regularity ratio \(1/4\), the accepted constant is \(C_{1/4}=2^{64}\). Apply its lift bound with annular onset \(R/4\); the error is at most \((4C_{1/4}/R)\|f\|_{\mathcal V_f}<2^{67}/R\). Isometry of \(J\), (16), and the triangle inequality imply (14), with the deliberately larger value (13).

The plane-wave polarization concerns one slow Clifford vector used to exhibit a physical trial state. Neither exclusion criterion is restricted to that vector. The construction retains the exact fast vacuum section, density, orbit reconstruction and all terms already present in the accepted charge lift. It uses no claim that the second charge application has an \(L^2\) residual; \((H-E_0)u\) is not estimated.

## Resolution obstruction

The spectral theorem for the actual charge and (14) imply that at least \(3/4\) of the spectral mass of \(u\) lies in \(|Q-q_0|\le2\varepsilon\). Since \(H=Q^2\), at least the same fraction of its Hamiltonian spectral measure lies in

\[
[E_0-\delta,E_0+\delta],\qquad \delta=5\varepsilon.
\tag{17}
\]

Indeed \(|q^2-q_0^2|\le4q_0\varepsilon+4\varepsilon^2\le5\varepsilon\) on that charge interval. The much larger interval \([E_0-2\delta,E_0+2\delta]\) is still contained in \(I\).

If \(\eta\ge\delta\), evaluating (3) in the vector \(u=\chi u\) at \(E_0\) gives

\[
\|B_\eta(E_0)\|
\ge\frac34\frac{\eta^2}{\delta^2+\eta^2}\ge\frac38.
\tag{18}
\]

If \(0<\eta\le\delta\), average the same expectation over \(E\in[E_0-2\delta,E_0+2\delta]\). For each \(\lambda\in[E_0-\delta,E_0+\delta]\), this integration contains \([\lambda-\delta,\lambda+\delta]\), so

\[
\int_{E_0-2\delta}^{E_0+2\delta}
\frac{\eta^2\,dE}{(\lambda-E)^2+\eta^2}
\ge2\eta\arctan(\delta/\eta)\ge\frac\pi2\eta.
\]

Positivity and the \(3/4\) mass lower bound prove

\[
\boxed{
\sup_{E\in I}\|B_\eta(E)\|
\ge\frac{3\pi}{32}\frac\eta\delta,
\qquad 0<\eta\le\delta.
}
\tag{19}
\]

Thus a passing test (4) necessarily has

\[
\boxed{
\eta<\frac{160}{3\pi}\,\varepsilon\kappa
<2^{-23979}.
}
\tag{20}
\]

This is a lower bound on the observed positive operator caused by actual low-energy physical continuum-like packets. It does not posit an eigenstate, assume asymptotic completeness, or replace the full Hamiltonian by the free Cartan operator. The full charge comparison (14) supplies its quantitative link to \(H\).

Combining (20) with the elementary truncation estimate after (7), a direct time-integral implementation at error \(\kappa/4\) has the sufficient truncation requirement \(T\ge\eta^{-1}\log(4/\kappa)\). This concerns that certified Laplace-tail bound, not an impossibility theorem for every resolvent algorithm. The actual dynamical obstruction below does not depend on a time-integral implementation.

## Residence obstruction

Write \(D=Q-q_0\). Because \(D\) is self-adjoint and commutes with its square, the spectral theorem gives for every real \(t\)

\[
\begin{aligned}
\|(e^{-itH}-e^{-itE_0})u\|
&\le\|(e^{-2iq_0tD}-1)u\|
+\|(e^{-itD^2}-1)u\|\\
&\le(2|t|+\sqrt{2|t|})\varepsilon.
\end{aligned}
\tag{21}
\]

For the second term use \(2(1-\cos x)\le2|x|\) and integrate against the charge spectral measure. Only \(\|Du\|\) is used. Equation (21) therefore remains valid without \(u\in D(H)\).

For \(G=\mathbf1_I(H)\), any real charge spectral value outside \(q^2\in I\) has \(|q-q_0|>1/8\). Hence

\[
\|(1-G)u\|\le8\varepsilon.
\]

The unit vector \(v=Gu/\|Gu\|\) consequently obeys \(\|v-u\|\le16\varepsilon\). Put

\[
t_0=\frac1{32\varepsilon}.
\tag{22}
\]

Since \(\varepsilon\le2^{-10}\), (21) gives, for \(|t|\le t_0\),

\[
\|e^{-itH}v-e^{-itE_0}u\|
\le16\varepsilon+\frac1{16}+\frac{\sqrt\varepsilon}{4}
<\frac18.
\]

The exact support \(\chi u=u\) then implies \(\|\chi e^{-itH}v\|\ge7/8\), and in particular its square exceeds \(3/4\). Insert this one actual band-limited physical vector in (8):

\[
\boxed{
\|M_T\|\ge\frac34\min\left\{1,\frac1{32\varepsilon T}\right\},
\qquad T>0.
}
\tag{23}
\]

Every passing finite-time criterion (9) must therefore satisfy

\[
\boxed{
T>\frac3{128\varepsilon\kappa}>2^{23978}.
}
\tag{24}
\]

This lower bound concerns the original unitary BFSS dynamics and the actual position observation, through the stated accepted charge-lift input. It is independent of local mode counting and holds even if a full basis-free operator evaluation were available. The long residence comes from a low-energy packet whose slow envelope occupies a substantial regular part of the current enormous observation ball.

## Consequence

The positive tests (4) and (9) eliminate the requirement to enumerate the at least \(2^{108162}\) low-energy Dirichlet modes in the preceding observation. Their errors and their exact thresholds contain no observation rank. They also identify a new actual object that can be attacked without constructing wave operators: a full physical localized resolvent norm at finite height, or the full-band return kernel in (10).

The actual packet bounds (20) and (24) show that this change alone does not make the present large-radius capture practical. A uniform analytic kernel estimate, a genuinely smaller-radius point-state observation with a usable capture constant, or a point-adapted subtraction with a proved error on every target eigenspace is still needed. Merely replacing a Hilbert--Schmidt norm by an operator norm or changing coordinates cannot remove the continuum residence demonstrated above. The assertions concern one fixed band at rank three; no positive eigenvalue is constructed and the original all-rank unbounded point-spectrum question remains unresolved.
