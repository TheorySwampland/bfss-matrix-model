# Current Appell partition

Free-current Appell subtraction has an exact interpretation for ordered quadratic currents: it removes every closed free-current component and retains the open chains. Applied to the actual static source \(Z(u)=\omega_g(e^{uC/n})\), it also gives an exact finite-coupling cancellation in the second connected source numerator. The remainder has a planar \(O(n^2)\) prefactor under the retained Brownian majorant. No pathwise fermion trace is divided out.

The [entry](../ENTRY.md) was reread in full. This note combines the [full current Appell tensor bound](free-current-appell-bound.md) with the [Brownian current covariance](brownian-current-covariance.md) and the [Brownian numerator majorant](clustered-brownian-minor.md). The algebraic partition identities and their consequences below are new deductions and await independent review. They do not establish a uniform connected pressure expansion.

## Ordered source identity

Work in the positive doubled Fock space for a clustered holonomy, with vacuum \(\Omega\). Write
\[
d=n^2-1,\qquad p=9d,\qquad s=\sec(L/2),\qquad L<\pi,
\]
and let
\[
A_\ell=\sqrt{\frac2n}B_\ell,\qquad
L_\ell=\jmath_T(A_\ell),\qquad
Q=\frac Cn=\frac12\sum_{\ell=1}^{p}A_\ell^2.
\tag{1}
\]
For an ordered set of source positions \(S\), form the analytic row vector
\[
\Phi(z)=\langle\Omega|\prod_{j\in S}^{\mathrm{ord}}
e^{z_jL_{\ell_j}},\qquad
q(z)=\Phi(z)\Omega,\qquad
\Xi(z)=\frac{\Phi(z)}{q(z)}.
\tag{2}
\]
Here \(q(0)=1\), so the quotient exists near zero. Only its finite Taylor coefficients are needed. The use of row vectors makes the displayed source dependence holomorphic. Taking adjoints gives the equivalent vector formulation of the Appell bound, with the order reversed.

For \(A\subseteq S\), define squarefree derivatives at zero by
\[
M_A=\partial_A\Phi(0),\qquad
m_A=\partial_Aq(0)=M_A\Omega,\qquad
W_A=\partial_A\Xi(0).
\]
The empty coefficients are \(M_\varnothing=W_\varnothing=\langle\Omega|\) and \(m_\varnothing=1\). Differentiating \(\Phi=q\Xi\) gives
\[
\boxed{\quad
M_S=\sum_{A\subseteq S}m_AW_{S\setminus A}.
\quad}
\tag{3}
\]
The inverse is equally explicit. Put \(r_\varnothing=1\), and for nonempty \(A\) let
\[
r_A=
\sum_{\pi\in\Pi(A)}(-1)^{|\pi|}|\pi|!
\prod_{B\in\pi}m_B.
\]
Then
\[
W_S=\sum_{A\subseteq S}r_AM_{S\setminus A}.
\tag{4}
\]
Indeed \(r_A=\partial_A(q^{-1})(0)\), by the scalar geometric series for \((1+(q-1))^{-1}\). In particular,
\[
W_S\Omega=0\qquad(S\ne\varnothing).
\tag{5}
\]

Every \(L_{Ia}\) is a quadratic current. Spin(9) symmetry gives
\[
m_{\{j\}}=\omega_g(A_{\ell_j})=0.
\tag{6}
\]
It also gives \(m_A=0\) for \(|A|=3\): an invariant tensor of three spatial-vector indices does not exist for Spin(9). The holonomy acts only on color and preserves this symmetry.

## Closed component matching

In a free-vacuum Wick expansion of an ordered product of quadratic currents, each current has two fermionic half-edges. After the uncontracted creation legs are retained, every connected contraction component is either a closed cycle or an open chain. A self-contraction is included among the closed components; its current expectation is zero by (6).

Each Wick term has a unique subset \(A\) of source positions belonging to closed components. Its closed part contributes to \(m_A\); its complement consists only of open chains. The components are even, so separating a closed component introduces no fermionic interchange sign beyond its own Wick sign. Summing first over the unique subset \(A\) produces the convolution (3). Its unique inverse (4) therefore proves that \(W_S\) is exactly the sum of the open-chain terms.

This matching uses the prescribed current order. It does not permute individual fermion fields into a color-boundary order. It also applies when each source position has a fixed replica label, with the corresponding frame at that position. The replica label is fixed data, not an additional index summed in the current tensor norm.

The identity removes closed components made entirely of the exposed source currents. The remaining open legs are still evaluated against the complete residual evolution. It does not expand that evolution or discard components that join through it.

## Actual residual numerator

For an arbitrary residual vector \(x\), set
\[
N_S(x)=M_Sx,\qquad
\mathcal B_S(x)=W_Sx.
\]
Equation (3) becomes
\[
\boxed{\quad
N_S(x)=\sum_{A\subseteq S}m_A\mathcal B_{S\setminus A}(x).
\quad}
\tag{7}
\]
For the actual Brownian evolution, take
\(x=\widetilde{\mathcal U}_u\Omega\). Then \(N_S(x)\) is the original ordered current insertion numerator normalized only by the nonzero free twisted character. Both sides of (7) remain defined at zeros of its pathwise spin trace.

Let
\[
Z(z)=\mathbb E\,\Phi(z)\widetilde{\mathcal U}_u\Omega,
\qquad H(z)=\frac{Z(z)}{q(z)},
\qquad Z_0=H(0).
\]
Writing \(h_S=\mathbb E\,\mathcal B_S\), equation (7) gives \(\partial_SH(0)=h_S\). For \(|S|=k\ge1\), define
\[
\mathcal P_S=
\sum_{\pi\in\Pi(S)}
(-1)^{|\pi|-1}(|\pi|-1)!
Z_0^{k-|\pi|}
\prod_{B\in\pi}h_B.
\tag{8}
\]
Where \(Z_0\ne0\), the ordinary scalar cumulant identity proves
\[
\boxed{\quad
\mathcal P_S
=Z_0^k\left[\partial_S\log Z(0)-\partial_S\log q(0)\right].
\quad}
\tag{9}
\]
The polynomial (8) also exists when \(Z_0=0\); that continuation is not a claim that the logarithm exists there. In particular,
\[
\mathcal P_{ij}=Z_0h_{ij}-h_ih_j.
\tag{10}
\]
Thus Appell subtraction does not authorize dropping the product in a connected numerator. The subtraction is retained explicitly. For a single standard Brownian marginal, Spin(9) gives \(h_i=0\). Two correlated replicas instead have a generally nonzero current covariance, treated below.

## Covariance of two current blocks

The full tensor bound, including prescribed chronological order, is
\[
\|W_q\|_{\ell^2(\{1,\ldots,p\})^{\otimes q}\to\mathcal F}
\le a_q,
\qquad a_q=q!K^q,
\qquad K=40s.
\tag{11}
\]
The displayed norm denotes the vector synthesis map, or equivalently the norm of its row-vector analysis adjoint. Put
\[
\mathcal B^{(q)}(W)
=\bigl(W_{\ell_1\ldots\ell_q}
\widetilde{\mathcal U}_u(W)\Omega\bigr)_{\ell_1,\ldots,\ell_q}.
\]
The Brownian majorant gives
\[
\|\mathcal B^{(q)}(W)\|_{\ell^2}
\le a_q R_u^+(W),\qquad
\mathbb E(R_u^+)^2\le e^{\kappa du},
\qquad \kappa=15360s^2.
\tag{12}
\]

The coordinate Cameron–Martin derivative is the actual interior insertion
\[
D_{t,b}\mathcal B^{(q)}
=W_q\widetilde{\mathcal U}(u,t)
L_b\widetilde{\mathcal U}(t,0)\Omega.
\tag{13}
\]
Use (11) at the endpoint, condition on the two independent evolution segments, and use
\(\|\sum_bL_b^\dagger L_b\|\le7680s^2d\). The same conditional second-moment estimate as for the one-current covariance gives
\[
\boxed{\quad
\mathbb E\|D\mathcal B^{(q)}\|_{\mathrm{HS}}^2
\le a_q^2\,7680s^2ud\,e^{\kappa du}.
\quad}
\tag{14}
\]
In particular the additional insertion is retained inside the exact evolution, including its Itô drift.

For two standard marginal Brownian motions with correlation \(\rho\), center each tensor by its actual marginal mean:
\[
\widehat{\mathcal B}^{(q)}
=\mathcal B^{(q)}-\mathbb E\mathcal B^{(q)}.
\]
Free Appell subtraction alone does not give this centering for \(q\ge2\). Gaussian covariance interpolation between correlation zero and \(\rho\), followed by Cauchy–Schwarz and (14), proves the nuclear-norm bound
\[
\boxed{\quad
\left\|
\mathbb E\left[
\widehat{\mathcal B}^{(q)}(W^0)
\otimes\widehat{\mathcal B}^{(r)}(W^1)
\right]\right\|_1
\le
|\rho|\,a_qa_r\,7680s^2ud\,e^{\kappa du}.
\quad}
\tag{15}
\]
The same estimate holds with conjugation on the second tensor. It controls contraction against any operator of norm at most one between the two tensor spaces, without an additional dimension factor. At \(q=r=1\), the sharper endpoint constant in the current-covariance note improves the numerical coefficient.

For example, two singleton current loops do not contribute a product of independent one-point expectations: both marginal means vanish. Their correlated contribution is exactly an integral of an additional cross-contraction,
\[
\mathbb E_\rho[J_i(W^0)J_j(W^1)]
=\rho\int_0^1d\theta\int_0^u dt\sum_b
\mathbb E_{\theta\rho}
\left[(D_{t,b}J_i)(D_{t,b}J_j)\right].
\tag{16}
\]
This is a finite-coupling identity for the full currents, not a vanishing assertion for a conditioned current. Equation (15) is its extension to arbitrary two Appell blocks.

## Second physical source numerator

There is a direct endpoint application to the actual static source
\[
Z(u)=\omega_g(e^{uQ}),\qquad Q=C/n.
\]
Because \(Q\) commutes with its exponential,
\[
Z^{(k)}(u)
=\omega_g(Q^ke^{uQ})
=\mathbb E\,\omega_g(Q^k\mathcal U_u).
\tag{17}
\]
All currents in \(Q^k\) are therefore genuine endpoint insertions. Equation (1) makes their order a sequence of adjacent equal-label pairs.

Write
\[
\mu=\omega_g(Q),\qquad \mu_2=\omega_g(Q^2),\qquad
m_{ab}=\omega_g(A_aA_b),
\]
and let \(b^{(q)}=\mathbb E\mathcal B^{(q)}\). Define
\[
r=\frac12\sum_a b^{(2)}_{aa},\qquad
t=\frac14\sum_{a,b}b^{(4)}_{aabb},\qquad
\zeta=\sum_{a,b}m_{ab}b^{(2)}_{ab}+t.
\tag{18}
\]
Using (7), with the one- and three-current free moments zero, gives exactly
\[
Z'=\mu Z+r,\qquad
Z''=\mu_2Z+2\mu r+\zeta.
\tag{19}
\]
For the second identity, the six two-element subsets of the ordered slots \((a,a,b,b)\) give two within-pair terms and four cross-pair terms. The first two sum to \(2\mu r\); the other four give the first term in \(\zeta\).

Consequently,
\[
\boxed{\quad
ZZ''-(Z')^2
=(\mu_2-\mu^2)Z^2+Z\zeta-r^2.
\quad}
\tag{20}
\]
The terms \(2\mu Zr\) cancel exactly. Equation (20) retains the disconnected subtraction \(r^2\); it is valid at every finite \(u\ge0\), including any zero of \(Z\) as a numerator identity.

Let \(\overline R=\mathbb E R_u^+\). The endpoint two-particle estimate gives
\[
\|m\|_{\mathrm{op}}\le\alpha,
\qquad \alpha=32s^2,
\qquad \|m\|_{\mathrm{HS}}\le\alpha\sqrt p.
\]
Indeed \(m\) factors through the two endpoint synthesis maps, each of norm at most \(\sqrt\alpha\). Equations (11)–(12), and the norms \(\sqrt p\) and \(p\) of the two adjacent-pair contraction tensors, give
\[
\begin{aligned}
|Z|&\le\overline R,\\
|r|&\le K^2\sqrt p\,\overline R,\\
|\zeta|&\le
\left(2\alpha K^2\sqrt p+6pK^4\right)\overline R.
\end{aligned}
\]
Since \(\overline R^2\le e^{\kappa du}\), the actual connected numerator correction obeys
\[
\boxed{\quad
|Z\zeta-r^2|
\le
\left(2\alpha K^2\sqrt p+7pK^4\right)e^{\kappa du}
\le
\left(6\alpha K^2+63K^4\right)d\,e^{\kappa du}.
\quad}
\tag{21}
\]
Thus the correction in (20) has a planar rank prefactor under the retained positive Brownian majorant. This bound neither expands the residual determinant nor replaces it by an independent model. At \(u=0\), all nonempty Appell numerator means vanish, so the correction itself is exactly zero; the displayed absolute bound is not optimized for that endpoint.

## One residual at every source order

The static physical source also has an exact scalar Appell formulation with one residual evolution at every derivative order. Define polynomials in the single operator \(Q\) by
\[
\frac{e^{vQ}}{Z(v)}
=\sum_{k\ge0}\frac{v^k}{k!}\,P_k(Q)
\tag{22}
\]
near \(v=0\), where \(Z(0)=1\). This is a local source expansion only; no expansion of the finite-\(u\) residual is made. If \(\mu_j=\omega_g(Q^j)\), the exact recurrence is
\[
P_0=I,\qquad
P_k=Q^k-\sum_{j=1}^k\binom{k}{j}\mu_jP_{k-j}.
\]
In particular,
\[
P_1=Q-\mu,\qquad
P_2=Q^2-2\mu Q+2\mu^2-\mu_2.
\]
Their actual numerators
\[
h_k(u)=\mathbb E\,\omega_g(P_k(Q)\mathcal U_u)
\]
obey
\[
\boxed{\quad
\frac{Z(u+v)}{Z(v)}
=\sum_{k\ge0}\frac{v^k}{k!}h_k(u),
\qquad h_0(u)=Z(u).
\quad}
\tag{23}
\]
The second-order quantities in (18) are exactly \(h_1=r\) and \(h_2=\zeta\). Thus, writing \(\kappa_k(u)=\partial_u^k\log Z(u)\) wherever the logarithm exists,
\[
\boxed{\quad
Z(u)^k\,[\kappa_k(u)-\kappa_k(0)]
=\sum_{\pi\in\Pi([k])}
(-1)^{|\pi|-1}(|\pi|-1)!
Z(u)^{k-|\pi|}
\prod_{B\in\pi}h_{|B|}(u).
\quad}
\tag{24}
\]
The right side again defines an entire numerator through zeros of \(Z(u)\). For example the third-order expression is
\(Z^2h_3-3Zh_1h_2+2h_1^3\).

Each individual \(h_k\) in (23) uses one global Brownian vector. Products appear only in the explicit connected subtraction (24). This supplies an exact starting point for a signed regrouping without first assigning a separate full-length positive Brownian weight to every source vertex. No bound for that higher-order regrouping is inferred from (24).

## Remaining extension

Equations (3)–(10) identify the internal free-current partition and preserve the connected scalar subtraction. Equation (15) controls an actual additional covariance edge between two arbitrary endpoint Appell blocks. Equation (21) gives a finite-coupling planar bound for the second connected physical source numerator.

The exponential majorant still contains \(du\). Dividing (21) by \(Z(u)^2\) requires a suitable lower or relative bound on the integrated trace; none is proved here. For higher physical derivatives, merely contracting the \(2k\)-current Appell tensor with \(k\) adjacent equal-label pairs costs \(p^{k/2}\). The connected partition and the contraction topology must be combined before that norm is taken.

Finally, the ordered tensor bound applies to endpoint current blocks. Brownian differentiation produces currents interleaved with evolution segments. The one additional interior insertion used in (13) is controlled by conditional second moments. A general forest requires compatible estimates for the placement and product of all its residual evolution weights. The exact identities above do not replace that remaining argument.
