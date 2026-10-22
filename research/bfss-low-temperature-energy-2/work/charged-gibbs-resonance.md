# Charged Gibbs resonance under a small interaction

The canonical thermal multiplier estimate for a free neutral fast pair does not follow from a small relative interaction bound when the slow charge sector is unrestricted. This note gives an exact joint physical Gibbs counterexample. Its interaction satisfies \(\lvert V\rvert\le\varepsilon K\) with arbitrarily small \(\varepsilon\), with no additive form error. The Hamiltonian remains positive, and the positive zero-point term is retained.

The construction uses the oscillator and source from [fast singlet resonance](fast-singlet-resonance.md), but places the pair in a joint singlet space with a three-state charged slow system. It makes the charge-floor issue in [thermal reset](fast-thermal-reset.md#charge-compatible-reset) explicit; the [charge-preserving reset theorem](charge-preserving-gibbs-reset.md) controls the surplus above that floor while retaining the actual charge distribution. This is an obstruction to a proposed abstract inference, not a counterexample to BFSS or its target coefficient.

## Joint physical model

Take the full two-boson/two-fermion pair before imposing its own singlet condition:

\[
K=\Omega N_b+rN_f,\qquad
H_f=K+\delta,\qquad
\Omega=\sqrt{r^2+s},\quad
\delta=\Omega-r,\quad\Sigma=\Omega+r.
\tag{1}
\]

Here \(r,s>0\), and \(G=N_{a+}-N_{a-}+N_{f+}-N_{f-}\). The slow Hilbert space has basis \(\lvert-1\rangle,\lvert0\rangle,\lvert+1\rangle\), with

\[
Q_{\rm slow}\lvert q\rangle=q\lvert q\rangle,\qquad
H_{\rm slow}=M\lvert0\rangle\langle0\rvert.
\tag{2}
\]

Thus the slow Hamiltonian is nonnegative. For \(0\le\varepsilon<1\), define

\[
V=\varepsilon r\,GQ_{\rm slow},\qquad
H=H_f+H_{\rm slow}+V,\qquad
\mathcal H_{\rm phys}=\ker(G+Q_{\rm slow}).
\tag{3}
\]

Since \(\lvert G\rvert\le N_b+N_f\le K/r\) and \(\|Q_{\rm slow}\|\le1\),

\[
\boxed{\lvert V\rvert\le\varepsilon K,\qquad
H\ge(1-\varepsilon)K+\delta\ge0.}
\tag{4}
\]

These are operator inequalities on the full tensor space, hence also on the physical subspace. In its slow charge sectors \(q=\pm1\), the interaction is the scalar \(-\varepsilon r\); in its sector \(q=0\), it vanishes.

Let \(S=S_{\rm res}+S_{\rm ctr}\), with

\[
\begin{aligned}
S_{\rm res}
&=\frac{a_+^\dagger f_++a_-^\dagger f_-+
f_+^\dagger a_++f_-^\dagger a_-}{2\sqrt\Omega},\\
S_{\rm ctr}
&=\frac{a_+^\dagger f_-^\dagger+a_-^\dagger f_+^\dagger+
f_-a_++f_+a_-}{2\sqrt\Omega}.
\end{aligned}
\tag{5}
\]

All these fields preserve the joint constraint. They commute with \(G\), \(Q_{\rm slow}\), \(H_{\rm slow}\), and \(V\). Consequently their exact full Liouvillian frequencies remain \(\pm\delta\) and \(\pm\Sigma\). No approximation to \(\operatorname{ad}H\) is being made.

## Exact canonical trace

Write \(q_b=e^{-\beta\Omega}\), \(y=e^{-\beta r}\). The pair excitation traces in charge zero and charge one are

\[
Z_0=\frac{1+y^2+2q_by}{1-q_b^2},\qquad
Z_1=Z_{-1}
=\frac{(q_b+y)(1+q_by)}{1-q_b^2}.
\tag{6}
\]

The numerator of \(Z_1\) sums the four fermion occupation sectors:
\(q_b+q_by^2+y+q_b^2y\).
The projected partition function of (3) is exactly

\[
\boxed{
Z_{\rm phys}
=e^{-\beta\delta}
\left(e^{-\beta M}Z_0+2e^{\beta\varepsilon r}Z_1\right).}
\tag{7}
\]

The leading \(e^{-\beta\delta}\) retains the positive ground-energy shift. It cancels only when normalized expectations are formed.

Let \(p_1\) denote the combined Gibbs probability of the two charged slow sectors. Then

\[
p_1=
\frac{2e^{\beta\varepsilon r}Z_1}
{e^{-\beta M}Z_0+2e^{\beta\varepsilon r}Z_1}.
\tag{8}
\]

In either charged pair sector, differentiation of (6) yields

\[
\begin{aligned}
A_1
&:=\langle N_b+N_f\rangle_{\lvert G\rvert=1}
=1+\frac{2q_by}{1+q_by}+\frac{2q_b^2}{1-q_b^2},\\
B_1
&:=\langle N_b+2-N_f\rangle_{\lvert G\rvert=1}
=2+\frac{q_b-y}{q_b+y}+\frac{2q_b^2}{1-q_b^2}.
\end{aligned}
\tag{9}
\]

The corresponding \(A_0,B_0\) are the charge-zero expressions in the preceding note. In the full physical Gibbs state,

\[
A=(1-p_1)A_0+p_1A_1,\qquad
B=(1-p_1)B_0+p_1B_1.
\tag{10}
\]

For the actual thermal norm
\(\|U\|_+^2=\tfrac12\operatorname{Tr}\rho_{\rm phys}(U^\dagger U+UU^\dagger)\),
the square identities and Liouvillian spectral orthogonality prove

\[
\|S_{\rm res}\|_+^2=\frac A{4\Omega},\qquad
\|S_{\rm ctr}\|_+^2=\frac B{4\Omega},
\]

and, with \(w=A/(A+B)\),

\[
\boxed{
\frac{\|g_\beta(\operatorname{ad}H)S\|_+^2}{\|S\|_+^2}
=w g_\beta(\delta)^2+(1-w)g_\beta(\Sigma)^2,}
\qquad
g_\beta(\omega)=\frac{\tanh(\beta\omega/2)}{\omega}.
\tag{11}
\]

Here \(g_\beta(0)=\beta/2\). These expectations come from the actual partition function (7).

## Large-frequency failure

Fix \(\beta,s>0\), take \(M=2r\), and let \(r\to\infty\). The parameter \(\varepsilon\) may be any fixed number in \([0,1)\), or may tend to zero while remaining below one. Then

\[
\delta=\frac{s}{\Omega+r}\longrightarrow0,\qquad
\frac{q_b}{y}=e^{-\beta\delta}\longrightarrow1,\qquad
p_1\longrightarrow1.
\tag{12}
\]

Indeed \(Z_0\to1\), \(Z_1\sim2e^{-\beta r}\), and the neutral sector has weight \(e^{-2\beta r}\), whereas the combined charged-sector weight is asymptotic to \(4e^{-\beta(1-\varepsilon)r}\). Equations (9)–(10) give

\[
A\longrightarrow1,\qquad B\longrightarrow2,\qquad
w\longrightarrow\frac13.
\tag{13}
\]

Therefore

\[
\boxed{
\lim_{r\to\infty}
\frac{\|g_\beta(\operatorname{ad}H)S\|_+}{\|S\|_+}
=\frac{\beta}{2\sqrt3}>0.}
\tag{14}
\]

No universal \(C/r\) estimate holds over this class, even at fixed positive temperature and positive regulator, with the two-sided form bound (4), no additive error, and an arbitrarily small nonzero interaction.

The four dominant physical states consist of two charge sectors, each containing a bosonic carrier of energy \(\Omega+\delta-\varepsilon r\) and a fermionic carrier of energy \(r+\delta-\varepsilon r\). Their energy difference is \(\delta\). The joint charge constraint makes these charged doublets cheaper than the neutral slow state. Their common energy of order \(r\) does not suppress them relative to other physical states.

## Finite-dimensional realization

Truncate each boson to occupations \(0,1,2\), keep both fermions, compress the creation and annihilation operators to this space, and impose the same joint constraint. The unconstrained tensor dimension is \(3^2\cdot2^2\cdot3=108\).

The compressed ladder operators still obey \([N_a,a^\dagger]=a^\dagger\) and \([N_a,a]=-a\). Thus the source retains its exact frequencies \(\pm\delta,\pm\Sigma\), and (4) remains valid. The four dominant physical states and every source matrix element leaving them are unchanged, because acting once on a state with at most one boson never exceeds occupation two. Every other physical state has a gap of order \(r\) above this doublet, so its Gibbs contribution vanishes in (12). Consequently (13)–(14) also hold in this finite model; the infinite-oscillator trace (7) is replaced by its finite sum.

## Missing comparison

The bare slow Gibbs character is

\[
\chi_{\rm slow}(\theta)=e^{-\beta M}+2\cos\theta.
\tag{15}
\]

It is negative near \(\theta=\pi\), and its charge traces satisfy \(c_{\pm1}=1>c_0=e^{-\beta M}\). Thus the character positivity condition used for the preceding joint free-fast estimate is absent here.

Resetting the fast factor to the neutral vacuum while preserving a charged slow state violates the physical constraint. Resetting each charged sector to its own ground instead leaves the nearly degenerate boson–fermion doublet and cannot remove its thermal Liouvillian weight. A lower energy comparison, even the stronger two-sided bound (4), supplies neither the necessary charge redistribution estimate nor a gap above the charged-sector floor.

The example does not show failure for the actual BFSS charge distribution. It shows that an interacting \(1/r\) multiplier proof must use additional structure ruling out this charge selection, or retain its low-frequency contribution explicitly.

## Positive-character example with an additive allowance

A separate exact model shows why small individual couplings plus an extensive additive form error do not replace a reset estimate. Return to the fast pair's own neutral subspace \(G=0\). Let \(N=N_b+N_f\), and add \(m\) neutral two-state systems with occupation \(n_j\in\{0,1\}\). Put

\[
H_{\rm slow}=h\sum_{j=1}^m(1-n_j),\qquad
V=-\lambda\min(N,2)\sum_{j=1}^m n_j,\qquad
\lambda m=2r,\quad h>0.
\tag{16}
\]

The bare slow sector has a unique neutral ground and positive constant Gibbs character \((1+e^{-\beta h})^m\). Every interaction term has norm at most \(2\lambda=4r/m\), while

\[
|V|\le4r\,1\le\varepsilon K+4r\,1
\tag{17}
\]

for every \(\varepsilon\ge0\). This is an additive-error example; it does not satisfy the no-additive-error hypothesis (4).

Neutrality makes \(N\) even. Thus \(\min(N,2)\) is zero on the fast vacuum and two on every fast excited state. With \(u=e^{-\beta h}\), the exact slow trace is \((1+u)^m\) over the fast vacuum and \((u+e^{2\beta\lambda})^m\) over every fast excitation. Therefore

\[
Z=e^{-\beta\delta}(1+u)^m
\left[1+\kappa(Z_0-1)\right],\qquad
\kappa=\left(\frac{u+e^{2\beta\lambda}}{u+1}\right)^m,
\tag{18}
\]

where \(Z_0\) is the neutral fast trace in (6). Again the positive ground shift is retained. An additional scalar \(4r\) can be included to make this Hamiltonian nonnegative; it changes neither its canonical density nor its Liouvillian.

Fix \(\beta,s,h>0\), let \(r\to\infty\), take \(m=\lceil r^2\rceil\), and set \(\lambda=2r/m\). Each interaction term then tends to zero in norm, but

\[
\log\kappa=\frac{4\beta r}{1+u}+O(1),\qquad
Z_0-1\sim4e^{-2\beta r}.
\tag{19}
\]

Since \(u<1\), their product \(\kappa(Z_0-1)\) diverges. The actual Gibbs state is supported asymptotically on the neutral \(N=2\) fast shell. Its four states become equally weighted because their splittings are multiples of \(\delta\to0\). On this shell,

\[
A=\langle N_b+N_f\rangle\longrightarrow2,\qquad
B=\langle N_b+2-N_f\rangle\longrightarrow2.
\tag{20}
\]

The resonant source preserves \(N\), so it commutes with \(V\) and still has exact frequencies \(\pm\delta\). The counterrotating source changes \(N\) by two. Since the full Hamiltonian is diagonal in occupations, these two sets of matrix elements remain orthogonal in the thermal norm even when their Liouvillian frequencies happen to coincide. Consequently,

\[
\boxed{
\liminf_{r\to\infty}
\frac{\|g_\beta(\operatorname{ad}H)S\|_+}{\|S\|_+}
\ge\frac{\beta}{2\sqrt2}.}
\tag{21}
\]

Thus positive bare slow character alone does not preserve the free multiplier estimate under interactions with an uncontrolled additive energy allowance. The charged model (3) and this neutral model isolate different missing hypotheses: physical charge redistribution in the first case, and an interaction/reset cost small compared with the relevant excitation energy in the second.
