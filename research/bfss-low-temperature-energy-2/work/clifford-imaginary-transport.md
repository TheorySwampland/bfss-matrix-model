# Clifford imaginary transport

Clifford degree controls imaginary-time transport under the actual full effective operator \(C\). A degree-\(q\) polynomial obeys a uniform analytic bound for \(|t|<1/(1908n)\). This gives exponentially small energy leakage for CAR recovery frames and removes the exponent restriction in the earlier polynomial-capture criterion: any inverse-polynomial actual Gibbs capture is sufficient. More generally, subexponential capture is sufficient for a suitably normalized frame whose degree is subquadratic.

The estimate does not establish that capture bound. At small source, the linear-CAR capture numerator is within a constant factor of the singlet partition function. Consequently deriving capture merely by replacing its Gibbs weight with the free weight would restate the still-open charge comparison.

The [entry](../ENTRY.md) was reread in full. The proof uses the spectral-band lemma and exact filtered-frame construction of [thermal energy frame](thermal-energy-frame.md), and the covariant count in [charged creation comparison](charged-creation-comparison.md#degree-required-for-a-fermionic-frame). These new deductions await independent review.

## Degree and nested commutator

Let \(A\) be any complex Clifford polynomial of degree at most \(q\) in the normalized \(16d\) real Majoranas, with \(d=n^2-1\). No bound on the sum of its coefficient magnitudes is imposed.

For each gamma direction, every Majorana changes a half gauge Casimir by at most
\(D_{\mathrm h}=18n-20\), or leaves it unchanged. It changes the full gauge Casimir by at most \(D_{\mathrm g}=34n-36\). Spectral bands add under products and are preserved under linear combinations. Therefore \(A\) has bandwidth at most \(qD_{\mathrm h}\) with respect to each half Casimir, and at most \(qD_{\mathrm g}\) with respect to \(G^2\).

Applying the operator-norm spectral-band lemma to
\(C_I=2(C_++C_-)-G^2\) gives

\[
\|[C_I,A]\|
\le q(4D_{\mathrm h}+D_{\mathrm g})\|A\|
=q(106n-116)\|A\|.
\]

Summing the nine directions proves

\[
\boxed{\|[C,A]\|\le954nq\,\|A\|.}
\tag{1}
\]

The Clifford expansion of \(C\) consists of a scalar and a homogeneous degree-four part. The scalar commutes with \(A\). In a commutator of a degree-four monomial with a degree-\(k\) monomial, only odd contraction counts survive, so the resulting degree is at most \(k+2\). Thus

\[
\deg(\operatorname{ad}_C^j A)\le q+2j.
\]

Iterating (1) yields

\[
\boxed{
\|\operatorname{ad}_C^k A\|
\le(954n)^k\prod_{j=0}^{k-1}(q+2j)\,\|A\|.
}
\tag{2}
\]

The empty product is one. The estimate remains valid if a commutator vanishes or its actual degree is smaller.

## Imaginary-time norm

Summing the finite-dimensional exponential series with (2), and using the rising-factorial generating function, gives

\[
\begin{aligned}
\|e^{tC}Ae^{-tC}\|
&\le\sum_{k\ge0}\frac{(954n|t|)^k}{k!}
  \prod_{j=0}^{k-1}(q+2j)\,\|A\|\\
&=(1-1908n|t|)^{-q/2}\|A\|.
\end{aligned}
\]

Consequently

\[
\boxed{
\|e^{tC}Ae^{-tC}\|
\le(1-1908n|t|)^{-q/2}\|A\|,
\qquad |t|<\frac1{1908n}.
}
\tag{3}
\]

The statement holds for real \(t\); for complex \(t\), \(|t|\) may be replaced by \(|\operatorname{Re}t|\), because the remaining conjugation is unitary. The same bound holds after restriction to any gauge sectors connected by \(A\).

For example, if \(P_{\ge E+\Delta}\) and \(P_{\le E}\) are spectral projectors of \(C\), then for \(0<t<1/(1908n)\),

\[
\|P_{\ge E+\Delta} A P_{\le E}\|
\le e^{-t\Delta}(1-1908nt)^{-q/2}\|A\|.
\tag{4}
\]

The analogous bound holds for a downward energy transition. Choosing \(t=1/(3816n)\) gives the convenient form

\[
\boxed{
\|P_{\ge E+\Delta} A P_{\le E}\|
\le 2^{q/2}e^{-\Delta/(3816n)}\|A\|.
}
\tag{5}
\]

This is an exponential energy-tail estimate for the full \(C\), independent of the source or the state.

## Normalized covariant frame

The same estimate holds directly in the restricted norm of a projected covariant frame. Global norms of the polynomial representatives, or sums of their component norms, are unnecessary.

Let \(T_j:A_{\mathrm{ad}}\to A_0\) be induced by a gauge-adjoint covariant tuple \(O_{j,a}\) of Clifford degree at most \(q\): under \(\mathcal F_{\mathrm{ad}}\simeq V_{\mathrm{ad}}\otimes A_{\mathrm{ad}}\), the map \(P_0O_{j,a}P_{\mathrm{ad}}\) is the contraction of the adjoint carrier component \(a\) with \(T_j\).

For every gamma direction, its two half Casimirs are invariant under the complete gauge group. Hence the central gauge-isotypic projectors satisfy

\[
[P_\lambda,C_+]=[P_\lambda,C_-]=[P_\lambda,G^2]=0,
\qquad \lambda=0,\mathrm{ad}.
\tag{6}
\]

Each half Casimir acts on an isotypic space as the identity on its gauge carrier tensor a multiplicity-space operator. Consequently projection and passage to multiplicity spaces preserve the degree-\(q\) spectral bands established above.

Stack any finite family of these maps:

\[
B=\begin{pmatrix}T_1\\ \vdots\\T_r\end{pmatrix}
:A_{\mathrm{ad}}\longrightarrow A_0\otimes\mathbb C^r,
\qquad
\mathcal L(B)=(C_0\otimes1)B-BC_{\mathrm{ad}}.
\tag{7}
\]

To apply the spectral-band lemma directly to its restricted norm, place \(B\) in the off-diagonal block on
\((A_0\otimes\mathbb C^r)\oplus A_{\mathrm{ad}}\). Place the corresponding singlet and adjoint half Casimirs in the diagonal blocks. Each rectangular block has the same \(qD_{\mathrm h}\) bandwidth, so the full stack does also. The analogous statement holds for \(G^2\). The proof of (1) thus gives
\(\|\mathcal L(B)\|\le954nq\|B\|\), with no factor depending on \(r\), \(d\), or a polynomial representative's norm.

Furthermore, since the gauge projectors commute with \(C\),
\[
P_0\operatorname{ad}_C^k(O_{j,a})P_{\mathrm{ad}}
\]
induces the corresponding component of \(\mathcal L^k(B)\). It is still a projected polynomial of degree at most \(q+2k\). Repeating the restricted-norm estimate therefore proves

\[
\|\mathcal L^k(B)\|
\le(954n)^k\prod_{j=0}^{k-1}(q+2j)\,\|B\|.
\tag{7a}
\]

Summing this series yields the stronger frame version of (3):

\[
\boxed{
\|e^{-t(C_0\otimes1)}B e^{tC_{\mathrm{ad}}}\|
\le(1-1908n|t|)^{-q/2}\|B\|,
\qquad |t|<\frac1{1908n}.
}
\tag{8}
\]

In particular, the sole normalization needed below is \(B^\dagger B\le I\), equivalently \(\|B\|\le1\). Any nonzero raw stack can be divided by its actual restricted norm without changing its degree. Arbitrary linear combinations of its polynomial components are also allowed. Nonlinear polar normalization, inverse-Gram multiplication, and arbitrary spectral filtering are not presumed to preserve the degree bound. The output filters below are applied after the transport estimate for the original polynomial stack.

For the linear CAR family,
\(B=(S_1^\dagger,\ldots,S_{16}^\dagger)^{\mathsf T}/4\) has \(B^\dagger B\le I\), and (8) holds with \(q=1\) and \(r=16\).

## Exponential filtered capture

Let

\[
\rho_a=\frac{e^{aC_{\mathrm{ad}}}}{z_{\mathrm{ad}}(a)},
\qquad p(a)=\operatorname{Tr}\rho_a B^\dagger B.
\tag{9}
\]

Use the energy-bin construction of [thermal energy frame](thermal-energy-frame.md#actual-gibbs-frame-criterion): an input bin has lower endpoint \(E_b\), width at most \(w\), and projector \(P_b\); its output filter retains \(C_0\ge E_b-\Delta\). Denote the support of the resulting frame in that bin by \(R_b\).

Equation (8), with \(t=1/(3816n)\), gives

\[
\left\|
1_{(-\infty,E_b-\Delta)}(C_0\otimes1)\,B P_b
\right\|^2
\le 2^q e^{-\Delta/(1908n)}.
\tag{10}
\]

Taking the Gibbs-weighted trace and summing the input bins introduces no bin-count factor: their probabilities sum to one. The retained Gibbs weight therefore satisfies

\[
\boxed{
\operatorname{Tr}\rho_a\sum_bR_b
\ge p(a)-2^q e^{-\Delta/(1908n)}.
}
\tag{11}
\]

The same polar-isometry and min–max proof as in the earlier frame theorem now yields

\[
\boxed{
\log\frac{z_{\mathrm{ad}}(a)}{z_0(a)}
\le
\log(rB_{\mathrm{bin}})+a(w+\Delta)
-\log\!\left[p(a)-2^q e^{-\Delta/(1908n)}\right],
}
\tag{12}
\]

whenever the bracket is positive. Here
\(B_{\mathrm{bin}}\le1+240nd/w\). The good support need not commute with \(C_{\mathrm{ad}}\) inside its bin, and no positive Gram eigenvalue is bounded below.

Set \(a=u/n\), \(w=n\), and choose

\[
\Delta=1908n\log\frac{2^{q+1}}{p(u/n)}.
\tag{13}
\]

Then at least half the unfiltered capture is retained. In particular,

\[
\boxed{
\begin{aligned}
\log\frac{z_{\mathrm{ad}}(u/n)}{z_0(u/n)}
\le{}&
\log\!\left[2r(1+240d)\right]+u\\
&+1908u\left[(q+1)\log2-\log p(u/n)\right]
-\log p(u/n).
\end{aligned}
}
\tag{14}
\]

Thus \(\log r+q-\log p(u/n)=o(n^2)\) is sufficient for a subplanar same-source upper comparison, uniformly on a compact source interval if these bounds are uniform there.

For a family spanning all gauge-adjoint Clifford covariants of degree at most \(q\), the established count gives

\[
r\le t_{\mathrm{ad},\le q}
\le\sum_{k=1}^q16^k p_{\mathrm{part}}(k-1),
\qquad
\log r\le q\log16+O(\sqrt q+\log(q+1)).
\tag{15}
\]

Here \(p_{\mathrm{part}}\) is the ordinary partition number. Normalize the stack by its actual restricted operator norm so that \(B^\dagger B\le I\); its effect is included in the actual probability \(p\). For such a frame, the sufficient condition reduces to

\[
\boxed{q-\log p(u/n)=o(n^2).}
\tag{16}
\]

This criterion does not assert that the covariants span the entire adjoint multiplicity space, or that their thermal capture satisfies (16).

For the linear family, \(q=1\), \(r=16\), so every inverse-polynomial lower bound on actual capture is sufficient, with no restriction that its exponent be less than four. More generally, \(-\log p(u/n)=o(n^2)\) suffices.

## Directional trace relation

There is an exact small-source relation for the linear capture numerator. Put
\[
A_{\mathrm{CAR}}=\frac1{16}\sum_\alpha S_\alpha S_\alpha^\dagger,
\qquad
N(a)=\operatorname{Tr}_{A_{\mathrm{ad}}}
A_{\mathrm{CAR}}e^{aC_{\mathrm{ad}}}
=z_{\mathrm{ad}}(a)p(a).
\]

Suppose \(a=u/n\) and \(0\le u<1/954\). Apply (3) to one Majorana at time \(a/2\). The transported operator
\(K=e^{aC/2}\gamma e^{-aC/2}\) and its inverse have norm at most
\((1-954u)^{-1/2}\), since \(\gamma^2=I\). Consequently

\[
(1-954u)e^{aC}
\le\gamma e^{aC}\gamma
\le(1-954u)^{-1}e^{aC}.
\tag{17}
\]

Indeed conjugating this inequality by \(e^{-aC/2}\) gives the corresponding bounds on \(K^\dagger K\). Compress (17) to singlets. For each normalized color component, \(\gamma_{\alpha a}P_0\) is the isometric copy of \(S_\alpha\), so

\[
(1-954u)e^{aC_0}
\le S_\alpha^\dagger e^{aC_{\mathrm{ad}}}S_\alpha
\le(1-954u)^{-1}e^{aC_0}.
\tag{18}
\]

Averaging and tracing proves

\[
\boxed{
(1-954u)z_0(u/n)
\le z_{\mathrm{ad}}(u/n)p(u/n)
\le(1-954u)^{-1}z_0(u/n).
}
\tag{19}
\]

This controls the numerator at actual source. It does not bound the charged denominator. To display the remaining issue, define
\[
h_\lambda(u)=\log\frac{z_\lambda(u/n)}{m_\lambda}.
\]

Since \(p(0)=m_0/m_{\mathrm{ad}}\), equation (19) says

\[
\frac{p(u/n)}{p(0)}
=\xi_n(u)\exp\!\left[h_0(u)-h_{\mathrm{ad}}(u)\right],
\qquad
1-954u\le\xi_n(u)\le(1-954u)^{-1}.
\tag{20}
\]

Thus a proposed bootstrap that replaces the capture by its free value, without a new control on (20), is circular. The numerator transport and the energy-tail estimate are proved; the required finite-source coverage remains a distinct problem.

## Scope

The unconditional advance is operator-norm imaginary transport for bounded Clifford degree and exponentially small full-\(C\) energy leakage. It strengthens the existing recovery criterion from a restricted polynomial capture scale to arbitrary polynomial capture, and to subexponential capture for subquadratic-degree normalized covariant frames.

No lower bound on the actual finite-source capture is inferred from the free fraction, a free variance, or a special recurrence state. Establishing that coverage, or constructing another normalized family satisfying (16), remains necessary for the full same-source charged upper comparison.
