# Majorana frame control

For the normalized channel that averages conjugation by all sixteen adjoint Majorana species, no discrete step count \(q=o(n^2)\) produces a polynomial lower frame bound on the entire adjoint sector. At small degree there is an exact kernel. Above logarithmic degree, an explicit one-particle adjoint eigenvalue is smaller than every fixed power of \(n^{-1}\). This second obstruction comes from an exact occupation random walk and does not assume bounded-degree generation.

For the continuous Poisson semigroup, the same occupation calculation excludes times \(t/\log n\to\infty\) when \(t=o(n^2)\). The existing degree kernel excludes \(t=o(\log n)\). A polynomial lower frame, if it exists for this semigroup, must therefore occur at \(t=\Theta(\log n)\). That remaining regime is not settled here.

The [entry](../ENTRY.md) was reread in full. The degree and multiplicity estimates used below are proved in [charged creation comparison](charged-creation-comparison.md#degree-required-for-a-fermionic-frame). The occupation calculation, discrete obstruction, and continuous upper bound below are new deductions awaiting independent review.

## Channel convention

Put \(d=n^2-1\), \(L=8d\), and \(M=2L=16d\). Work on

\[
\mathcal F_n=\Lambda(\mathbb C^8\otimes\mathfrak{sl}_n\mathbb C),
\qquad \dim\mathcal F_n=2^L.
\]

The normalized real Majoranas satisfy \(\{\gamma_j,\gamma_k\}=2\delta_{jk}\). Let \(P_0\) be the gauge-singlet projector and define

\[
\Phi(A)=\frac1M\sum_{j=1}^M\gamma_jA\gamma_j,
\qquad M_q=\Phi^q(P_0),
\qquad \widetilde M_t=e^{t(\Phi-1)}(P_0).
\tag{1}
\]

These maps are positive, unital, trace preserving, and self-adjoint for the Hilbert–Schmidt inner product. They commute with orthogonal changes of the Majorana coordinates. In particular, both frame operators commute with the gauge group, the flavor \(\operatorname{Spin}(16)\) action, and its number-preserving \(U(8)\) subgroup. They also commute with fermion number: the number-rotation circle fixes \(P_0\), and covariance of the channel preserves that invariance.

For a Clifford monomial \(\gamma_S\) of degree \(k\),

\[
\Phi(\gamma_S)=(-1)^k\left(1-\frac{2k}{M}\right)\gamma_S.
\tag{2}
\]

The singlet projector is even. Its degree-\(k\) component is therefore multiplied by \(e^{-2tk/M}\) under the continuous semigroup.

There are also exact positive Kraus expansions. For a fixed subset \(S\), \(|S|=k\),

\[
M_q=\sum_{S\subset\{1,\ldots,M\}}w_q(S)\gamma_SP_0\gamma_S^*,
\qquad
w_q(S)=\frac{q!}{M^q}[z^q](\sinh z)^k(\cosh z)^{M-k}.
\tag{3}
\]

Thus \(w_q(S)=0\) unless \(k\le q\) and \(k\equiv q\pmod2\). For continuous time,

\[
\widetilde M_t
=\sum_S p_t^{|S|}(1-p_t)^{M-|S|}\gamma_SP_0\gamma_S^*,
\qquad p_t=\frac{1-e^{-2t/M}}2.
\tag{4}
\]

To prove (4), the conjugation maps \(A\mapsto\gamma_jA\gamma_j\) commute, even though the Majoranas anticommute. Exponentiating their sum consequently factors into independent two-point mixtures.

## One-particle eigenvalue

Choose the usual complex polarization, with occupation vacuum \(|0\rangle\) and one-particle projector \(P_1\). The one-particle sector is

\[
\mathcal F_n^{(1)}=\mathbb C^8\otimes V_{\rm ad}.
\]

It is irreducible under \(U(8)\times SU(n)\). Number preservation and the covariance above therefore imply

\[
M_q\big|_{\mathcal F_n^{(1)}}=\mu_q\,1,
\qquad
\widetilde M_t\big|_{\mathcal F_n^{(1)}}=\widetilde\mu(t)\,1.
\tag{5}
\]

These are actual eigenvalues, rather than compressed expectations. In particular, they bound the smallest eigenvalues on the full adjoint sector from above.

Define the vacuum return probability

\[
\nu_r=\langle0|\Phi^r(P_0)|0\rangle.
\]

The normalization is fixed by

\[
\Phi(|0\rangle\langle0|)=\frac1L P_1.
\]

Indeed each complex mode has two normalized Majoranas, and either one sends the vacuum to the same one-particle basis state up to phase. Self-adjointness of \(\Phi\), followed by (5), gives the exact identity

\[
\boxed{\mu_q=\nu_{q+1}.}
\tag{6}
\]

In particular \(\mu_0=\nu_1=0\), as required because \(P_0\) annihilates the adjoint sector. As another normalization check, the two-particle singlet multiplicity is \(\binom82=28\), and the formula below gives

\[
\mu_1=\nu_2=\frac1L+\frac{56}{L^2}
=\frac1{8d}+\frac7{8d^2}.
\tag{7}
\]

## Occupation generating function

Let

\[
s_{n,k}=\dim\left[\Lambda^k(\mathbb C^8\otimes\mathfrak{sl}_n\mathbb C)\right]^{SU(n)},
\qquad
Z_n(x)=\sum_{k=0}^L s_{n,k}x^k.
\tag{8}
\]

On a diagonal occupation projector, one channel step toggles one uniformly chosen complex mode. The two Majoranas of that mode have the same effect on the projector. Starting from the vacuum, the resulting occupation law is the simple random walk on the \(L\)-dimensional Boolean cube.

For a fixed occupation subset of size \(k\), its probability after \(r\) steps has exponential generating function

\[
\sum_{r\ge0}\Pr_r(S)\frac{t^r}{r!}
=\left(\sinh\frac tL\right)^k
\left(\cosh\frac tL\right)^{L-k}.
\]

Summing the diagonal entries of \(P_0\) over the occupation basis at degree \(k\) gives \(s_{n,k}\). Consequently

\[
\boxed{
F_n(t):=\sum_{r\ge0}\nu_r\frac{t^r}{r!}
=\left(\cosh\frac tL\right)^L
Z_n\!\left(\tanh\frac tL\right).
}
\tag{9}
\]

Every Taylor coefficient on the left is nonnegative. No assertion that \(P_0\) is diagonal in the occupation basis is used: only its diagonal entries enter the vacuum expectation against the diagonal random-walk state.

## Uniform invariant count

Write \(p_{\ge2}(k)\) for the number of partitions of \(k\) with no part equal to one, including \(p_{\ge2}(0)=1\). Then

\[
\boxed{s_{n,k}\le8^k p_{\ge2}(k).}
\tag{10}
\]

Here is the version of the trace-contraction argument needed for (10). Multilinear invariants of \(k\) traceless matrix slots are spanned by permutation trace contractions. A permutation with a singleton cycle contributes zero. Under permutation of the input slots, an orbit is specified by a cycle partition with parts at least two, giving \(p_{\ge2}(k)\) possible orbits. For an orbit with stabilizer \(H\subset S_k\), its permutation module is \(\operatorname{Ind}_H^{S_k}1\). After tensoring with \((\mathbb C^8)^{\otimes k}\) and selecting the combined alternating component, Frobenius reciprocity bounds its contribution by

\[
\dim\operatorname{Hom}_H
\left(\operatorname{sgn}|_H,(\mathbb C^8)^{\otimes k}\right)
\le8^k.
\]

Trace identities at small rank can only reduce the dimension. This proves (10) uniformly in \(n\), by the same invariant-spanning argument as the [adjoint-output count](charged-creation-comparison.md#degree-required-for-a-fermionic-frame), now without a distinguished output slot and with eight complex flavors.

For \(0\le x<1/8\), (10) gives

\[
Z_n(x)\le\sum_{k\ge0}p_{\ge2}(k)(8x)^k
=\prod_{j\ge2}\frac1{1-(8x)^j}.
\tag{11}
\]

In particular, when \(0\le x\le1/16\),

\[
Z_n(x)\le B_0:=\prod_{j\ge2}(1-2^{-j})^{-1}
\le e^{2/3}.
\tag{12}
\]

The last inequality follows from \(-\log(1-y)\le y/(1-y)\) and \((1-2^{-j})^{-1}\le4/3\) for \(j\ge2\).

## Discrete obstruction

Let \(r=q+1\), with \(1\le r\le L/256\). Nonnegative Taylor coefficients in (9) imply, for every \(t>0\),

\[
\nu_r\le r!\,t^{-r}F_n(t).
\]

Choose \(t=\sqrt{rL}\). Then \(\tanh(t/L)\le1/16\), while \(\log\cosh u\le u^2/2\). Equations (9) and (12) yield the explicit eigenvalue bound

\[
\boxed{
\mu_q=\nu_r
\le B_0\frac{r!e^{r/2}}{(rL)^{r/2}}
\le B_0\sqrt{2\pi r}\,e^{1/(12r)}
\left(\frac r{eL}\right)^{r/2}.
}
\tag{13}
\]

We now combine this estimate with the known degree kernel. Write \(m_0=\sum_k s_{n,k}\) and \(m_{\rm ad}\) for the total adjoint multiplicity. The [multiplicity and degree bounds](charged-creation-comparison.md) give

\[
\frac{m_{\rm ad}}{m_0}\ge\left(\frac1{10}-o(1)\right)n^2,
\qquad
t_{{\rm ad},\le q}\le\sum_{k=1}^q16^kp(k-1)
=\exp\{q\log16+O(\sqrt q+\log(q+1))\}.
\tag{14}
\]

The range of \(M_q\) is contained in the image of degree-at-most-\(q\) Clifford operators acting on singlets, by (3). Whenever \(t_{{\rm ad},\le q}m_0<m_{\rm ad}\), its adjoint restriction consequently has a nonzero kernel. This covers \(q=0\), every fixed \(q\) at sufficiently large rank, and every \(q\le c\log n\) for fixed \(0<c<2/\log16\).

Consider now any integer sequence \(q_n\ge0\) with \(q_n=o(n^2)\). Fix such a \(c\). At ranks with \(q_n\le c\log n\), the smallest adjoint eigenvalue is zero. At all remaining sufficiently large ranks, \(r_n=q_n+1\) lies between \(c\log n\) and \(L/256\). The function \(r\mapsto r\log(eL/r)\) is increasing for \(r<L\), so the logarithm of the right side of (13) is at most \(-c' (\log n)^2\), for some fixed \(c'>0\) and all sufficiently large ranks in this second case. The prefactor contributes only \(O(\log n)\).

Thus the statement holds along the whole sequence, without assuming that \(q_n\) stays on one side of the logarithmic threshold:

\[
\boxed{
\forall K>0,\qquad
n^K\lambda_{\min}\!\left(M_{q_n}\big|_{\rm ad}\right)\longrightarrow0
\quad\text{whenever }q_n=o(n^2).
}
\tag{15}
\]

In particular, no fixed \(K\) gives \(M_{q_n}|_{\rm ad}\ge n^{-K}1\) for all sufficiently large ranks in this regime. The conclusion concerns this normalized channel; it does not rule out differently weighted Clifford frames or a thermally restricted recovery map.

## Continuous time

Poissonization retains all lower degrees, so the discrete conclusion (15) does not pass directly to \(\widetilde M_t\). Equations (6) and (9) instead give the exact one-particle eigenvalue

\[
\widetilde\mu(t)=e^{-t}F_n'(t)
=a^L\left[xZ_n(x)+\frac{1-x^2}{L}Z_n'(x)\right],
\quad
x=\tanh(t/L),\quad a=e^{-t/L}\cosh(t/L)=\frac1{1+x}.
\tag{16}
\]

The count (10), and \(s_{n,1}=0\), imply \(Z_n(x)\le C\) and \(Z_n'(x)\le Cx\) uniformly in rank for \(0\le x\le1/32\). Since \(\log\cosh u\le u^2/2\),

\[
\boxed{
\lambda_{\min}\!\left(\widetilde M_t\big|_{\rm ad}\right)
\le\widetilde\mu(t)
\le C\frac tL\exp\!\left[-t+\frac{t^2}{2L}\right]
\quad\text{when }t/L\le\operatorname{arctanh}(1/32).
}
\tag{17}
\]

Therefore, among sequences \(t=o(n^2)\), a polynomial lower frame bound requires \(t=O(\log n)\).

There is a complementary obstruction at shorter times. Let \(K_q\) be the common adjoint kernel of all degree-at-most-\(q\) contractions. Its dimension is at least \(d(m_{\rm ad}-t_{{\rm ad},\le q}m_0)\). The Poisson expansion of the semigroup and trace preservation imply

\[
\operatorname{Tr}(P_{K_q}\widetilde M_t)
\le m_0\Pr\{\operatorname{Pois}(t)>q\}.
\]

Whenever the denominator is positive, this proves

\[
\lambda_{\min}\!\left(\widetilde M_t\big|_{\rm ad}\right)
\le
\frac{\Pr\{\operatorname{Pois}(t)>q\}}
{d(m_{\rm ad}/m_0-t_{{\rm ad},\le q})}.
\tag{18}
\]

Choosing \(q=\lfloor c\log n\rfloor\), \(c<2/\log16\), gives a denominator at least \((1/10-o(1))n^4\). If \(t=o(\log n)\), the Chernoff bound

\[
\Pr\{\operatorname{Pois}(t)\ge q+1\}
\le e^{-t}\left(\frac{et}{q+1}\right)^{q+1}
\]

is smaller than every fixed inverse power of \(n\). Thus a polynomial frame requires \(t=\Omega(\log n)\) as well. Trace preservation alone also requires any proposed exponent to satisfy \(K\ge4\), up to a constant prefactor.

Unlike the discrete small-degree frame, the continuous frame has no exact kernel at positive time. Because \(P_0\) commutes with fermion parity, complementary Clifford subsets give the same conjugation. Pairing them in (4), applying the arithmetic–geometric mean inequality to their weights, and using the complete Clifford twirl yields

\[
\boxed{
\widetilde M_t
\ge
\left[1-e^{-4t/M}\right]^{M/2}\frac{m_0}{2^L}\,1
\qquad(t>0).
}
\tag{19}
\]

This explicit lower bound is far smaller than a polynomial at \(t=o(M)\). It proves invertibility but supplies no acceptable polynomial conditioning in the remaining \(t=\Theta(\log n)\) window. Neither (18) nor (19) settles that window.

## Scope

The discrete obstruction uses an actual low-occupation adjoint eigenvalue, not a high-charge estimate or an assumption about where the effective Gibbs state concentrates. It rules out a uniform adjoint lower frame for the specified normalized discrete channel throughout the subquadratic step regime. The continuous semigroup is constrained to a logarithmic time window; its conditioning there, and the energy defect of any normalized recovery map, remain separate open questions. The complementary [singlet return calculation](majorana-singlet-return.md) treats repeated detection, its full-\(C\) energy and entropy cost, and its mean waiting time. No conclusion about the full BFSS charged heat trace follows from this frame obstruction alone.
