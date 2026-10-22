# Fast singlet resonance and thermal suppression

This note gives an exact residual-U(1) singlet oscillator calculation. Its physical excitation gap does not imply a gap of comparable size for the Liouvillian acting on a neutral boson–fermion field. The inverse homological equation has a divergent cost as the mass is removed. Nevertheless, the canonical Gibbs weights give a uniform thermal-multiplier bound of order \(1/r\). These statements concern the frozen pair defined below; transferring the bound to the interacting BFSS Gibbs state remains a separate problem.

## Physical pair

Let \(a_+,a_-\) be bosonic annihilation operators and \(f_+,f_-\) fermionic annihilation operators, with the usual CCR and CAR and mutually commuting bosonic and fermionic algebras. Write

\[
N_b=N_{a+}+N_{a-},\qquad N_f=N_{f+}+N_{f-},\qquad
G=N_{a+}-N_{a-}+N_{f+}-N_{f-}.
\]

Fix \(r>0\), \(s\ge0\), and

\[
\Omega=\sqrt{r^2+s},\qquad
\delta=\Omega-r,\qquad \Sigma=\Omega+r.
\]

The Hilbert space is the physical subspace \(G=0\), and the Hamiltonian is

\[
H_f=\Omega(N_b+1)+r(N_f-1)=K+\delta,
\qquad K=\Omega N_b+rN_f.
\tag{1}
\]

The positive zero-point term \(E_0=\delta\) is retained in (1), including in the partition function below. The singlet excitation gap of \(K\) is \(2r\): its first possible excitation energies include \(2r,\Sigma,2\Omega\).

Define

\[
\begin{aligned}
R_+&=a_+^\dagger f_++a_-^\dagger f_-,&R_-&=R_+^\dagger,\\
C_+&=a_+^\dagger f_-^\dagger+a_-^\dagger f_+^\dagger,&C_-&=C_+^\dagger,\\
S_{\rm res}&=\frac{R_++R_-}{2\sqrt\Omega},&
S_{\rm ctr}&=\frac{C_++C_-}{2\sqrt\Omega},\qquad S=S_{\rm res}+S_{\rm ctr}.
\end{aligned}
\tag{2}
\]

Each summand commutes with \(G\), so every operator in (2) preserves the singlet space. Direct commutation gives

\[
[H_f,R_\pm]=\pm\delta R_\pm,\qquad
[H_f,C_\pm]=\pm\Sigma C_\pm.
\tag{3}
\]

The CAR also give \(R_\pm^2=C_\pm^2=0\) and

\[
\{R_+,R_-\}=N_b+N_f,\qquad
\{C_+,C_-\}=N_b+2-N_f.
\]

Consequently,

\[
\boxed{
S_{\rm res}^2=\frac{N_b+N_f}{4\Omega},\qquad
S_{\rm ctr}^2=\frac{N_b+2-N_f}{4\Omega}.}
\tag{4}
\]

The identities hold on the finite-particle core and as quadratic-form identities on their natural domains.

## Projected Gibbs trace

For \(\beta>0\), put \(q=e^{-\beta\Omega}\), \(y=e^{-\beta r}\), and \(D=1+y^2+2qy\). The four fermion occupation sectors have singlet boson occupations

| Fermion occupation \((N_{f+},N_{f-})\) | Boson occupation \((N_{a+},N_{a-})\) | Excitation weight |
| --- | --- | --- |
| \((0,0)\) | \((n,n)\) | \(q^{2n}\) |
| \((1,1)\) | \((n,n)\) | \(y^2q^{2n}\) |
| \((1,0)\) | \((n,n+1)\) | \(yq^{2n+1}\) |
| \((0,1)\) | \((n+1,n)\) | \(yq^{2n+1}\) |

Here \(n\ge0\). Summing gives

\[
\boxed{
Z_{\rm exc}=\operatorname{Tr}_{G=0}e^{-\beta K}
=\frac{1+y^2+2qy}{1-q^2},\qquad
Z_f=e^{-\beta\delta}Z_{\rm exc}.}
\tag{5}
\]

Only in normalized expectations does the common factor \(e^{-\beta\delta}\) cancel. In the canonical density \(\rho_f=Z_f^{-1}e^{-\beta H_f}\big|_{G=0}\), differentiation of (5) gives

\[
\begin{aligned}
\langle N_b\rangle&=\frac{2q^2}{1-q^2}+\frac{2qy}{D},\\
\langle N_f\rangle&=\frac{2y^2+2qy}{D}.
\end{aligned}
\]

The combinations needed in (4) simplify to

\[
\boxed{
A:=\langle N_b+N_f\rangle
=\frac{2(q+y)^2}{(1-q^2)D},\qquad
B:=\langle N_b+2-N_f\rangle
=\frac{2(1+qy)^2}{(1-q^2)D}.}
\tag{6}
\]

Use the thermal operator norm from [the covariance note](radial-fermion-covariance.md#thermal-gap-gain),

\[
(U,V)_+=\frac12\operatorname{Tr}\rho_f(U^\dagger V+VU^\dagger),\qquad
\mathcal L_f=[H_f,\cdot].
\tag{7}
\]

The Liouvillian is self-adjoint in this operator Hilbert space. The resonant and counterrotating fields are orthogonal, since their spectral supports \(\{\delta,-\delta\}\) and \(\{\Sigma,-\Sigma\}\) are disjoint. Thus

\[
\|S_{\rm res}\|_+^2=\frac{A}{4\Omega},\qquad
\|S_{\rm ctr}\|_+^2=\frac{B}{4\Omega},\qquad
\|S\|_+^2=\frac{A+B}{4\Omega}.
\tag{8}
\]

With \(x=\beta\delta/2\) and \(z=\beta\Sigma/2\), the fractional resonant weight is exactly

\[
\boxed{
w:=\frac{\|S_{\rm res}\|_+^2}{\|S\|_+^2}
=\frac{(q+y)^2}{(q+y)^2+(1+qy)^2}
=\frac{\cosh^2x}{\cosh^2x+\cosh^2z}.}
\tag{9}
\]

## Failure of a literal Liouvillian gap

At fixed \(\beta,r>0\), mass removal gives

\[
\delta=\frac{s}{\Omega+r}\longrightarrow0,\qquad
w\longrightarrow w_0=\frac1{1+\cosh^2(\beta r)}>0.
\tag{10}
\]

Even the unnormalized resonant weight has a nonzero limit:

\[
\lim_{s\downarrow0}\|S_{\rm res}\|_+^2
=\frac{2e^{-2\beta r}}
{r(1-e^{-2\beta r})(1+3e^{-2\beta r})}.
\tag{11}
\]

For example, \(R_+\) maps the physical state with no bosons and two occupied fermions, of excitation energy \(2r\), into the physical one-boson/one-fermion sector, of excitation energy \(\Sigma\). Their difference is \(\delta\). These are transitions between excited states; a gap above the vacuum does not bound their energy differences away from zero.

For \(s>0\), the least-norm inverse on the spectral support of \(S\) is

\[
\mathcal L_f^{-1}S
=\frac{R_+-R_-}{2\sqrt\Omega\,\delta}
+\frac{C_+-C_-}{2\sqrt\Omega\,\Sigma}.
\]

Equations (8)–(9) prove

\[
\boxed{
\frac{\|\mathcal L_f^{-1}S\|_+^2}{\|S\|_+^2}
=\frac{w}{\delta^2}+\frac{1-w}{\Sigma^2},\qquad
\lim_{s\downarrow0}\delta\,
\frac{\|\mathcal L_f^{-1}S\|_+}{\|S\|_+}
=\frac1{\sqrt{1+\cosh^2(\beta r)}}.}
\tag{12}
\]

At \(s=0\), \(S_{\rm res}\) lies in the nonzero kernel of \(\mathcal L_f\), so the equation \(\mathcal L_f U=S\) has no solution in this thermal operator Hilbert space. A claimed Liouvillian gap comparable to \(r\) for this field is therefore false, including after residual-charge projection.

## Surviving thermal multiplier estimate

Let

\[
g_\beta(\omega)=\frac{\tanh(\beta\omega/2)}{\omega},\qquad g_\beta(0)=\frac\beta2.
\]

Evenness and (3) give the exact formula

\[
\frac{\|g_\beta(\mathcal L_f)S\|_+^2}{\|S\|_+^2}
=w g_\beta(\delta)^2+(1-w)g_\beta(\Sigma)^2.
\tag{13}
\]

To bound it uniformly, put \(a=\Omega/r\ge1\), \(t=\beta r/2>0\), and let \(F(a,t)\) denote \(r^2\) times the right-hand side of (13). Then

\[
F(a,t)=
\frac{\sinh^2((a-1)t)/(a-1)^2+\sinh^2((a+1)t)/(a+1)^2}
{\cosh^2((a-1)t)+\cosh^2((a+1)t)},
\tag{14}
\]

where the first numerator term is \(t^2\) at \(a=1\). For fixed \(t\), the multiplier \(h(u)=\tanh(ut)/u\) decreases on \(u\ge0\). Also

\[
w(a)=\left[1+
\left(\frac{\cosh((a+1)t)}{\cosh((a-1)t)}\right)^2\right]^{-1}
\]

decreases in \(a\), because the logarithmic derivative of the ratio of coshes is \(t[\tanh((a+1)t)-\tanh((a-1)t)]>0\). In the weighted average

\[
F(a,t)=w(a)h(a-1)^2+(1-w(a))h(a+1)^2,
\]

both entries decrease and the weight on the larger entry decreases. Hence

\[
F(a,t)\le F(1,t)
=\frac14+\frac{t^2-\frac12}{1+\cosh^2(2t)}.
\tag{15}
\]

For \(t^2\le1/2\), (15) is at most \(1/4\). Otherwise the positive-term expansion of \(\cosh^2(2t)\) gives

\[
\begin{aligned}
1+\cosh^2(2t)-20(t^2-\tfrac12)
&\ge12-16t^2+\frac{16}{3}t^4\\
&=\frac{16}{3}(t^2-\tfrac32)^2\ge0.
\end{aligned}
\]

Thus the convenient explicit result is

\[
\boxed{
\|g_\beta(\mathcal L_f)S\|_+
\le\frac{\sqrt{3/10}}r\,\|S\|_+,
\qquad \beta,r>0,\quad s\ge0.}
\tag{16}
\]

The optimal constant can also be characterized. Let \(v_*>\sqrt2\) be the unique solution

\[
v_*-\frac2{v_*}=\frac{3+\cosh(2v_*)}{\sinh(2v_*)}.
\tag{17}
\]

The left-hand side increases strictly from zero, and the right-hand side decreases strictly to one. Differentiating (15), with \(v=2t\), shows that its unique maximum occurs at this solution. Consequently

\[
C_*^2=\frac14\left(1+\frac{v_*^2-2}{1+\cosh^2v_*}\right),\qquad
v_*\simeq2.065338139,\qquad C_*\simeq0.532167928.
\tag{18}
\]

The sharp supremum is reached at \(s=0,\beta r=v_*\), or approached as \(s\downarrow0\) if positive mass is required. In particular, the constant \(1/2\) is insufficient.

## Scope of the gain

At zero mass the resonant fraction behaves as \(w_0\sim4e^{-2\beta r}\) when \(\beta r\to\infty\). This canonical suppression compensates for \(g_\beta(0)=\beta/2\) and yields (16), although the inverse-Liouvillian cost in (12) diverges.

The Gibbs weighting is essential. In the stationary physical pure state with no bosons and both fermions occupied, \(A=2\) and \(B=0\), so the norm ratio in (13) is \(g_\beta(\delta)\). It tends to \(\beta/2\) as \(s\downarrow0\), and no constant independent of \(\beta r\) can bound it by \(C/r\). The singlet constraint and the fast Hamiltonian alone therefore do not establish (16) for an arbitrary interacting marginal.

For the full BFSS application, a thermal estimate replacing the exact canonical weight (9), together with control of the moving-slice and interaction remainder, is still needed. This note proves the frozen physical-pair estimate and identifies the precise distinction between a false literal spectral-gap premise and a valid Gibbs-weighted multiplier bound. The trace in (5) projects this pair's own charge to zero. The next extension addresses joint Cartan projection under an explicit condition on the rest of the system.

## Conditional joint Cartan extension

Now leave this pair's charge unrestricted before imposing a joint constraint. Let its Cartan charge vector be \(G\alpha\), with fixed nonzero root vector \(\alpha\). Let a decoupled rest Hamiltonian \(H_{\rm rest}\) commute with its Cartan charge vector \(Q_{\rm rest}\), and assume its charge traces

\[
c_\gamma=\operatorname{Tr}_{Q_{\rm rest}=\gamma}e^{-\beta H_{\rm rest}}
\]

are finite and satisfy

\[
\boxed{0\le c_\gamma\le c_0,\qquad c_0>0.}
\tag{19}
\]

Project the canonical Gibbs state of \(H_f+H_{\rm rest}\) onto \(G\alpha+Q_{\rm rest}=0\). Tracing out the rest gives pair occupation weights proportional to

\[
e^{-\beta\delta}q^{N_b}y^{N_f}c_{-G\alpha}.
\tag{20}
\]

The pair vacuum contributes \(e^{-\beta\delta}c_0\) to the denominator. Thus the positive ground shift is still retained, and (19) yields

\[
\begin{aligned}
A_{\rm joint}
&:=\langle N_b+N_f\rangle_{\rm joint}\\
&\le\operatorname{Tr}_{\text{full pair}}
  (N_b+N_f)q^{N_b}y^{N_f}\\
&=\frac{(1+y)^2}{(1-q)^2}
  \left(\frac{2q}{1-q}+\frac{2y}{1+y}\right)\\
&\le\frac{4y(1+y)}{(1-y)^3},
\end{aligned}
\tag{21}
\]

where \(q\le y\) was used in the last step. The neutral operators in (2) preserve the joint constraint, and their Liouvillian frequencies remain (3) because the two Hamiltonians are decoupled. Hence (8) and (13) continue to hold with the joint expectations, although the exact weights (6)–(9) need not hold. Since

\[
A_{\rm joint}+B_{\rm joint}=2\langle N_b+1\rangle_{\rm joint}\ge2,
\]

the resonant fraction obeys

\[
w_{\rm joint}
\le\min\left\{1,\frac{2y(1+y)}{(1-y)^3}\right\}.
\tag{22}
\]

Put \(z=\beta r\). The bounds \(g_\beta(\delta)\le\beta/2\) and \(g_\beta(\Sigma)\le1/(2r)\) imply

\[
r^2\frac{\|g_\beta(\mathcal L_f)S\|_{+,{\rm joint}}^2}
{\|S\|_{+,{\rm joint}}^2}
\le\frac{z^2w_{\rm joint}}4+\frac14.
\tag{23}
\]

For \(z\le2\), this is at most \(5/4\). For \(z\ge2\), \(y\le e^{-2}<1/7\), so

\[
\frac{2(1+y)}{(1-y)^3}
\le\frac{98}{27}<4,\qquad
\frac{z^2w_{\rm joint}}4\le z^2e^{-z}\le4e^{-2}<1.
\]

Consequently the following weaker but rank-independent constant suffices:

\[
\boxed{
\|g_\beta(\mathcal L_f)S\|_{+,{\rm joint}}
\le\frac{\sqrt5}{2r}\|S\|_{+,{\rm joint}}.}
\tag{24}
\]

A useful sufficient condition for (19) is pointwise nonnegativity of the rest Gibbs character on the Cartan torus:

\[
\chi_{\rm rest}(\theta)
=\operatorname{Tr}(e^{-\beta H_{\rm rest}}e^{i\theta\cdot Q_{\rm rest}})
\ge0.
\tag{25}
\]

Indeed, normalized Haar integration gives \(c_0=\int\chi_{\rm rest}\), while
\(\lvert c_\gamma\rvert=\lvert\int\chi_{\rm rest}e^{-i\theta\cdot\gamma}\rvert\le c_0\).
The nonnegativity of the coefficients themselves follows from their definition as charge traces.

For any finite collection of independent balanced root pairs of the form (1), every rest factor has character

\[
e^{-\beta\delta_j}
\frac{|1+y_j e^{i\alpha_j\cdot\theta}|^2}
{|1-q_j e^{i\alpha_j\cdot\theta}|^2}\ge0.
\tag{26}
\]

Their product therefore satisfies (25), even though all roots share one joint Cartan projection. Formula (24) applies to an individual pair inside that projected free fast ensemble. More generally a decoupled additional sector can be included if its character also obeys (25). No positivity of this character is asserted for an arbitrary charged slow sector or an interacting BFSS marginal; neither decoupling nor (19) follows merely from gauge invariance.
