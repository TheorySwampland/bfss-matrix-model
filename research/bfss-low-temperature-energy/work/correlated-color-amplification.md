# Correlated color amplification

The actual regulated singlet Gibbs state has a uniformly extensive negative Yukawa expectation in a fixed low-temperature, small-mass region. This follows from two established variational bounds, without assuming a planar limit or a massless vacuum. For tensor color amplification, exact physical Gibbs marginals force an extensive loss of this Yukawa contribution even when the copies are arbitrarily correlated. A concrete correlated coupling nevertheless lowers the quartic energy at bounded entropy cost. Its rank scale, the possible cancellation of the complete energy error, and recovery of the target singlet constraint remain unresolved.

The full [entry](../ENTRY.md) and [problem](../input/problem.md) were read. The construction retains the prescribed rank-dependent coupling, scalar regulator, and all target bosonic and fermionic modes. The [product calculation](tensor-color-amplification.md) supplies the tensor coordinates and their unitary dilation. The new estimates below concern actual Gibbs states and their exact-marginal couplings.

All twenty-four numbered equations and the relative-entropy extension pass the [independent review](correlated-color-amplification-review.md), including separate checks of the imported Gibbs bound, support leakage, and correlated quartic construction.

## Extensive Gibbs Yukawa expectation

Let \(n\ge2\), \(d=n^2-1\), \(m,\beta>0\), and write, on the complete physical singlet Hilbert space,

\[
H_{n,m}=B_{n,m}+F_n,\qquad
B_{n,m}=T_n+V_n+\mathsf M_{n,m},\qquad
\rho=\frac{e^{-\beta H_{n,m}}}{Z_1},\qquad
\gamma_0=\frac{e^{-\beta B_{n,m}}}{Z_0}.
\tag{1}
\]

Both traces include the full fermion space followed by the exact singlet projection. The comparison \(B_{n,m}\) omits the Yukawa term but keeps the other three terms.

The scalar bosonic heat estimate in [bosonic-heat-bound.md](bosonic-heat-bound.md), equation (2), gives a numerical \(C\ge0\) such that

\[
\operatorname{Tr}_{L^2(\mathfrak h_n^9)}e^{-s(T_n+V_n)}
\le e^{Cn^2}s^{-\kappa_n},
\qquad
\kappa_n=\frac{27}{4}(n^2+n-2)\ge\frac{27}{4}n^2.
\tag{2}
\]

Put

\[
s_0=\exp\!\left(\frac{4(C+1)}{27}\right),\qquad
c_b=s_0^{-1}.
\quad
\inf\sigma(T_n+V_n)\ge c_bn^2,\qquad
\operatorname{Tr}e^{-\beta(T_n+V_n)}
\le e^{-\beta c_bn^2}\quad(\beta\ge s_0).
\tag{3}
\]

Indeed, (2) at \(s_0\) bounds the trace by \(e^{-n^2}\), which bounds the lowest eigenvalue below by \(n^2/s_0\). For \(\beta\ge s_0\), split the semigroup at \(s_0\) and use this spectral lower bound on the remaining factor. This proves both claims in (3).

Adding the positive mass term, enlarging the singlet trace to the full scalar tensor fermion space, and using its fermion dimension \(2^{8d}\) give the first inequality below. The actual smooth-frequency singlet trial in [smooth-frequency-bound.md](smooth-frequency-bound.md), equations (12) and (19), gives the second:

\[
\log Z_0\le8d\log2-\beta c_bn^2,\qquad
\log Z_1\ge-\beta\varepsilon(m)n^2,
\qquad
\varepsilon(m)=96m^{2/5}\log(1/m),\quad0<m\le e^{-1}.
\tag{4}
\]

The first trace comparison uses min–max for the positive mass perturbation. The second is a rank-uniform physical variational estimate; it does not use a planar ground-energy limit. The regulated Gibbs state has finite entropy and finite expectations of the positive bosonic terms and \(|F_n|\). Consequently the relative-entropy identity is finite and yields

\[
D(\rho\Vert\gamma_0)
=-\beta\langle F_n\rangle_\rho+\log Z_0-\log Z_1\ge0,
\qquad
-\frac{\langle F_n\rangle_\rho}{n^2}
\ge c_b-\varepsilon(m)-\frac{8\log2}{\beta}
\quad(\beta\ge s_0).
\tag{5}
\]

Choose \(\beta_0=32s_0\log2\), and choose \(m_0\le e^{-1}\) sufficiently small that \(\sup_{0<m\le m_0}\varepsilon(m)\le c_b/4\). Then

\[
\boxed{
-\langle F_n\rangle_\rho\ge\frac{c_b}{2}n^2
\quad\text{for every }n\ge2,\ \beta\ge\beta_0,\ 0<m\le m_0.
}
\tag{6}
\]

All constants here are independent of rank, mass, and inverse temperature within the displayed region. The constant \(c_b\) is positive but has not been optimized.

More generally, for \(\beta\ge s_0\) and \(0<m\le e^{-1}\), any physical state \(\sigma\) with finite entropy and finite expectations of \(B_{n,m}\) and \(|F_n|\) obeys

\[
\begin{aligned}
D(\sigma\Vert\gamma_0)-D(\sigma\Vert\rho)
&=-\beta\langle F_n\rangle_\sigma+\log Z_0-\log Z_1,\\
-\frac{\langle F_n\rangle_\sigma}{n^2}
&\ge c_b-\varepsilon(m)-\frac{8\log2}{\beta}
-\frac{D(\sigma\Vert\rho)}{\beta n^2}.
\end{aligned}
\]

Thus an \(o(n^2)\) relative-entropy error does not remove the extensive negative Yukawa contribution. There is also an actual finite-occupation Gibbs version. Let \(P_{n,K}\) be the physical projection onto total bosonic occupation at most \(Kn^2\), let \(H_{n,m,K}=P_{n,K}H_{n,m}P_{n,K}\), and let \(\rho_K\) be its normalized Gibbs state. By [planar-variational-route.md](planar-variational-route.md), equation (2), at each fixed \(m,\beta>0\) there is a rank-uniform \(\delta_K\downarrow0\) with \(\log Z_1-\log Z_{1,K}\le\delta_Kn^2\). Since the original and compressed Hamiltonian expectations agree in \(\rho_K\), one has exactly \(D(\rho_K\Vert\rho)=\log Z_1-\log Z_{1,K}\). The preceding bound therefore gives, in the region of (6),

\[
-\frac{\langle F_n\rangle_{\rho_K}}{n^2}
\ge c_b-\varepsilon(m)-\frac{8\log2}{\beta}
-\frac{\delta_K}{\beta}
\ge\frac{c_b}{4}
\quad\text{if }\delta_K\le\frac{\beta c_b}{4}.
\tag{7}
\]

Here \(\langle F_n\rangle_{\rho_K}\) equals the compressed Yukawa expectation exactly. The required \(K=K(m,\beta)\) is uniform in rank; no uniform cutoff as \(m\downarrow0\) is asserted.

## Exact physical marginal

Fix \(k\ge2\), put \(M=kn\) and \(l=k^2\), and use Hilbert–Schmidt orthonormal Hermitian bases \(t_a\) of \(\mathfrak{su}(n)\) and \(s_\mu\) of \(\mathfrak u(k)\), with \(s_0=I_k/\sqrt k\). Use all target coordinates and all fermions in the basis

\[
T_{a\mu}=t_a\otimes s_\mu,\qquad
T_{0r}=\frac{I_n}{\sqrt n}\otimes s_r,\qquad
X_I=\frac1{\sqrt k}\sum_{\mu=0}^{l-1}A_I^\mu\otimes s_\mu
+\frac{I_n}{\sqrt n}\otimes B_I.
\tag{8}
\]

The bosonic map is a unitary \(L^2\) dilation. The fermion coefficients are assigned to this orthonormal target basis without rescaling and are combined by the full graded tensor product.

Let \(\Omega\) be any joint density matrix of these source copies and the auxiliary modes whose every source marginal is the actual physical state \(\rho\). If \(P_n^\mu\) is the exact rank-\(n\) singlet projection in copy \(\mu\), positivity and the marginal support imply

\[
\Omega=P\Omega P,\qquad
P=\left(\bigotimes_{\mu=0}^{l-1}P_n^\mu\right)\otimes I_{\rm aux}.
\tag{9}
\]

For example, \(\operatorname{Tr}\Omega(I-P_n^\mu)=0\) implies \((I-P_n^\mu)\sqrt\Omega=0\), and all these projections commute. Thus arbitrary correlations do not release any local Gauss constraint. In each copy the single-coordinate and single-fermion adjoint operators have zero singlet compression:

\[
P_nx_I^aP_n=0,\qquad P_n\psi_\alpha^aP_n=0.
\tag{10}
\]

In a mixed Yukawa monomial, a source copy occurring only once is therefore killed. The remaining possible mixed monomials have two entries in one source copy and one auxiliary entry; their color coefficient vanishes because
\(\operatorname{Tr}(s_\mu[s_\mu,s_r])=0\). A monomial with one source entry and two auxiliary entries has zero \(\operatorname{Tr}t_a\). The exact surviving compression is consequently

\[
\boxed{
PF_MP
=P\left[
\sum_{\mu=0}^{l-1}\frac{\operatorname{Tr}s_\mu^3}{\sqrt k}F_n^\mu
+\frac1{\sqrt n}F_k(B)
\right]P.
}
\tag{11}
\]

The identity holds on a common smooth core and in finite expectations under a finite second radius moment. No independence assumption was used. It also equals the local \(SU(n)^l\) Haar average of the matrix-valued linear multiplication expression \(F_M\), before compression.

For an independent centered auxiliary Gaussian and an auxiliary-color-invariant exterior fermion vacuum, the last expectation vanishes. Put \(\mathcal C_k=\sum_\mu\operatorname{Tr}s_\mu^3\); since \(|\mathcal C_k|\le k^2=l\), equations (6) and (11) give

\[
\boxed{
\langle F_M\rangle_\Omega-l\langle F_n\rangle_\rho
=\left(l-\frac{\mathcal C_k}{\sqrt k}\right)
(-\langle F_n\rangle_\rho)
\ge l\left(1-\frac1{\sqrt k}\right)\frac{c_b}{2}n^2.
}
\tag{12}
\]

For the normalized Pauli basis at \(k=2\), the exact coefficient is \(\mathcal C_2/\sqrt2=1/2\), so the lower bound is \(7c_bn^2/4\). This is a lower bound on the Yukawa difference alone. A negative quartic difference could compensate it.

Even arbitrary auxiliary correlations cannot produce an extensive auxiliary Yukawa term at fixed \(k\) under a bounded normalized auxiliary occupation. If \(Q_{\rm aux}\) is its frequency-one occupation operator with target kinetic mass \(M\), the pointwise fermion estimate and the oscillator radius bound give

\[
\left|\left\langle\frac1{\sqrt n}F_k(B)\right\rangle_\Omega\right|
\le\frac8n
\sqrt{(k^2-1)\left(\langle Q_{\rm aux}\rangle_\Omega
+\frac92(k^2-1)\right)}
=O_{A,k}(1)
\quad\text{if }\langle Q_{\rm aux}\rangle_\Omega\le AM^2.
\tag{13}
\]

This qualification only concerns the Yukawa term; an arbitrary auxiliary state can alter the other energy terms.

## Stability under support leakage

Let \(\mathcal E\) denote local \(SU(n)^l\) averaging and set \(D_F=F_M-\mathcal E F_M\). The exact averaged expression is the bracket in (11), including its auxiliary term. Write \(R_M^2=\sum_I\operatorname{Tr}X_I^2\). Local averaging preserves \(R_M^2\), and the original pointwise estimate \(F_M^2\le32M(M^2-1)R_M^2\) implies

\[
PD_FP=0,\qquad
D_F^2\le128M(M^2-1)R_M^2.
\tag{14}
\]

For the second inequality, apply the finite-dimensional matrix Kadison inequality to the pointwise fermion matrices being averaged, then use \((A-B)^2\le2A^2+2B^2\). This argument defines the average as a multiplication expression and avoids any assumption about equality of unbounded maximal domains.

For any density matrix \(\Omega\) with \(\langle R_M^2\rangle_\Omega<\infty\), put \(\delta=\operatorname{Tr}\Omega(I-P)\). The three blocks \(PD_F(I-P)\), \((I-P)D_FP\), and \((I-P)D_F(I-P)\), followed by weighted Hilbert–Schmidt Cauchy–Schwarz, give

\[
\boxed{
|\operatorname{Tr}\Omega D_F|
\le3\sqrt{128M(M^2-1)\langle R_M^2\rangle_\Omega\,\delta},
\qquad
\delta\le\sum_\mu\operatorname{Tr}\Omega(I-P_n^\mu).
}
\tag{15}
\]

One can first insert the radius cutoff \(\mathbf1_{\{R_M^2\le L\}}\), which commutes with \(P\) and every local group action, and then pass to the limit using the same weighted Hilbert–Schmidt bound. In particular \(\langle R_M^2\rangle_\Omega\le AM\) makes the right side \(O_A(M^2\sqrt\delta)\), without a hard occupation cutoff. If each source marginal approaches \(\rho\) in trace norm, its contribution to the last sum is at most half that trace distance. Replacing the marginal expectations of the unbounded \(F_n^\mu\) by those of \(\rho\) still needs a separate moment or tail estimate.

## Correlated quartic energy

The quartic term admits an explicit description on the exact support (9). Define the commuting bosonic multiplication matrices

\[
R_{IJ}^\mu=\frac{\operatorname{Tr}A_I^\mu A_J^\mu}{d},
\qquad
W(R,S)=\operatorname{tr}R\,\operatorname{tr}S-\operatorname{tr}(RS),
\qquad
P_nx_I^ax_J^bP_n=\delta_{ab}R_{IJ}P_n.
\tag{16}
\]

Here \(\operatorname{tr}\) denotes the nine-dimensional spatial trace. The last identity is the local color Haar average, since the adjoint representation has only its metric as an invariant two-tensor. Any quartic monomial with a singleton source copy vanishes after compression. For the portion \(V_{\rm copy}\) involving only source coordinates, the remaining same-copy and two-copy terms are

\[
\boxed{
PV_{\rm copy}P
=P\left[
\sum_\mu\frac{\operatorname{Tr}s_\mu^4}{k}V_n^\mu
+\sum_{\mu<\nu}L_{\mu\nu}W(R^\mu,R^\nu)
\right]P,
\quad
L_{\mu\nu}=\frac d k(dp_{\mu\nu}+q_{\mu\nu}),
}
\tag{17}
\]

where \(p_{\mu\nu}=\operatorname{Tr}(s_\mu^2s_\nu^2)\) and \(q_{\mu\nu}=\operatorname{Tr}(s_\mu s_\nu s_\mu s_\nu)\). To check the coefficient, the ordered color contraction is
\(\sum_{a,b}\|[t_a\otimes s_\mu,t_b\otimes s_\nu]\|_{\rm HS}^2=(2d/n)(dp_{\mu\nu}+q_{\mu\nu})\).
The target quartic coefficient is \(M/2\), and the four bosonic dilations contribute \(k^{-2}\). Summing the spatial pairs gives exactly \(W\) in (17). Cauchy–Schwarz yields \(|q_{\mu\nu}|\le p_{\mu\nu}\), so \(L_{\mu\nu}\ge0\). Completeness of the \(s_\mu\) basis gives

\[
\sum_{\mu<\nu}L_{\mu\nu}
=\frac d2\left(k^2d+1-\frac{n^2\mathcal Q_k}{k}\right),
\qquad
\mathcal Q_k=\sum_\mu\operatorname{Tr}s_\mu^4.
\quad
\sum_{\mu<\nu}L_{\mu\nu}=\frac32d^2\quad(k=2\text{, Pauli basis}).
\tag{18}
\]

For an independent fixed centered Gaussian auxiliary state and its invariant fermion vacuum, all auxiliary and mixed quartic expectations depend only on the fixed source covariance. Thus the difference between correlated and product outputs with the same source marginals is precisely the difference of the cross terms in (17). All quadratic terms, same-copy quartic terms, and Yukawa expectations remain fixed.

## A coupling of actual Gibbs marginals

There is a concrete strictly improving coupling for each fixed \(n,m,\beta\). With \(R=R^\mu\), define

\[
C_{\rm rad}=\frac{\operatorname{tr}R}{9},\quad
c=\operatorname{Tr}\rho C_{\rm rad},\quad
D=\sqrt\rho(C_{\rm rad}-c)\sqrt\rho,\quad
B=\frac{\operatorname{sign}D-\operatorname{Tr}(\rho\operatorname{sign}D)I}{2},
\quad
\tau_\pm=\sqrt\rho(I\pm B)\sqrt\rho.
\tag{19}
\]

The operator \(D\) is self-adjoint trace class with zero trace. Moreover \(\|B\|\le1\), \(\operatorname{Tr}\rho B=0\), and \(\tau_\pm\) are normalized density matrices with \(0\le\tau_\pm\le2\rho\). They are physical, even, and spatially invariant, because \(C_{\rm rad}\) and \(\rho\) share these symmetries. Their average is \(\rho\), and

\[
\frac{\tau_++\tau_-}{2}=\rho,\qquad
\langle R\rangle_{\tau_\pm}=(c\pm\eta)I_9,\qquad
\eta=\frac12\|D\|_1>0,\qquad
\eta\le\frac12\sqrt{\operatorname{Var}_\rho(C_{\rm rad})}.
\tag{20}
\]

The shift follows by cyclicity from
\(\operatorname{Tr}DB=\|D\|_1/2\). The strict inequality \(\eta>0\) follows from faithfulness of the finite-temperature physical Gibbs state and the fact that the radial multiplication operator is not scalar on the singlet space. All needed moments of \(\tau_\pm\) are finite since \(\tau_\pm\le2\rho\).

For even \(l=k^2\), choose a label vector \(z\in\{-1,1\}^l\) uniformly among those with exactly \(l/2\) plus signs, and prepare the state \(\bigotimes_\mu\tau_{z_\mu}\). Average these states to obtain \(\Omega_{\rm bal}\). Every marginal is exactly \(\rho\), and distinct labels satisfy \(\mathbb E z_\mu z_\nu=-1/(l-1)\). The classical preparation channel and monotonicity of relative entropy give

\[
0\le lS(\rho)-S(\Omega_{\rm bal})
=D(\Omega_{\rm bal}\Vert\rho^{\otimes l})
\le l\log2-\log\binom l{l/2}.
\tag{21}
\]

For odd \(l\), use the uniform distribution over the two nearest balanced label counts. Its one-site marginal is still fair, its pair correlation is \(-1/l\), and the entropy bound is \(l\log2-\log\!\left[2\binom l{(l-1)/2}\right]\). These are finite constants at fixed amplification factor \(k\).

For distinct copies the conditional state is a product, so (20) gives
\(\langle W(R^\mu,R^\nu)\rangle=72[c^2+\eta^2\mathbb E z_\mu z_\nu]\).
Consequently the full quartic difference from the uncorrelated source product is

\[
\boxed{
\Delta V
=-\frac{72\eta^2}{l-1}\sum_{\mu<\nu}L_{\mu\nu}
\quad(l\text{ even}),\qquad
\Delta V
=-\frac{72\eta^2}{l}\sum_{\mu<\nu}L_{\mu\nu}
\quad(l\text{ odd}).
}
\tag{22}
\]

For Pauli doubling, append the same pure auxiliary state to both source couplings and apply the unitary tensor dilation (8). Denote the resulting ambient states by \(\Sigma_{\rm bal}\) and \(\Sigma_{\rm prod}\). Then

\[
\boxed{
\langle H_{2n,m}\rangle_{\Sigma_{\rm bal}}
=\langle H_{2n,m}\rangle_{\Sigma_{\rm prod}}-36d^2\eta^2,
\qquad
S(\Sigma_{\rm bal})\ge4S(\rho)-\log(8/3).
}
\tag{23}
\]

This is a strict energy improvement for actual Gibbs inputs, with exact marginals and a bounded entropy loss. The same construction applies to the finite Gibbs state \(\rho_K\) when its compressed radial observable is non-scalar. With a frequency-one auxiliary vacuum, it retains the exact occupation window \(Q_M\le KM^2\) from the product construction. The strictness assertion in (20) above uses the untruncated faithful Gibbs state; it is not an assertion about a one-dimensional cutoff space.

## Remaining fluctuation scale

The size of \(\eta\) has not been bounded below uniformly in rank. Keep the same fixed independent auxiliary state as in the preceding construction, and set \(Q=R-C_{\rm rad}I_9\). Spatial invariance gives \(\langle Q\rangle_\rho=0\), and
\(W(R^\mu,R^\nu)=72C_{\rm rad}^\mu C_{\rm rad}^\nu-\operatorname{tr}(Q^\mu Q^\nu)\).
For every quantum coupling of the same physical marginals, ordinary Cauchy–Schwarz therefore gives

\[
\boxed{
|\Delta V|
\le\left(\sum_{\mu<\nu}L_{\mu\nu}\right)
\left[
72\operatorname{Var}_\rho(C_{\rm rad})
+\left\langle\operatorname{tr}Q^2\right\rangle_\rho
\right].
}
\tag{24}
\]

At fixed \(k\), the coefficient is \(O_k(n^4)\). Thus concentration of the bracket at \(o(n^{-2})\), if proved, would make every such correlated quartic correction \(o(n^2)\). The present finite Gibbs moment bounds do not establish this concentration, and the explicit improvement (23) does not establish an \(n^2\) gain. Equation (6) proves an extensive Yukawa loss for the specified amplification, while (22) identifies a possible compensating quartic gain with an unresolved scale. Neither statement bounds the sign of the complete amplification error or performs the target \(SU(kn)\) singlet recovery. A global pressure or energy limit still requires those further steps.
