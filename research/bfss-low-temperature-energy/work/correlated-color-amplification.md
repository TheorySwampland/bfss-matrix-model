# Correlated color amplification

The actual regulated singlet Gibbs state has a uniformly extensive negative Yukawa expectation in a fixed low-temperature, small-mass region. More strongly, the tensor color amplification below has a positive complete energy deficit of order \((kn)^2\), for every amplification factor and every coupling of the exact physical Gibbs marginals, in a specified fixed-mass low-temperature region. Its output entropy is no greater than the sum of the source entropies, so the same construction has an extensive free-entropy deficit. These statements use the original BFSS Hamiltonian and a fixed independent pure Gaussian auxiliary state.

Correlation can still improve this construction relative to the source product. An explicit quantum coupling uses all spatial covariance channels, preserves every actual Gibbs marginal, and gains a positive amount of energy at entropy cost at most \(\log2\). A finite-occupation susceptibility bounds that gain below. This constructive improvement and the complete deficit are compatible: the improvement cannot close the gap in the proved region. Target singlet recovery, other amplification maps, and the prescribed thermal limits remain outside the result.

The full [entry](../ENTRY.md) and [problem](../input/problem.md) were read. The construction retains the prescribed rank-dependent coupling, scalar regulator, and all target bosonic and fermionic modes. The [product calculation](tensor-color-amplification.md) supplies the tensor coordinates and their unitary dilation. The new estimates below concern actual Gibbs states and their exact-marginal couplings.

The [independent review](correlated-color-amplification-review.md) records the audits of the Gibbs bound, support leakage, correlated construction, and complete energy comparison.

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

For the normalized Pauli basis at \(k=2\), the exact coefficient is \(\mathcal C_2/\sqrt2=1/2\), so the lower bound is \(7c_bn^2/4\). This is a lower bound on the Yukawa difference alone. The complete energy comparison below controls the possible quartic compensation in its stated parameter region.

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

At fixed \(k\), the coefficient is \(O_k(n^4)\). Thus concentration of the bracket at \(o(n^{-2})\), if proved, would make every such correlated quartic correction \(o(n^2)\). The present finite Gibbs moment bounds do not establish this concentration, and the explicit improvement (23) does not establish an \(n^2\) gain. The complete comparison below instead controls the final energy using positivity of the surviving cross quartic and the actual Gibbs virial identity.

## A quantum coupling using every channel

Write \(\sigma=\rho^{\otimes l}\), and let \(E_\alpha\), \(1\le\alpha\le44\), be an orthonormal basis of real symmetric tracefree \(9\times9\) matrices. Put \(Q_\alpha=\operatorname{tr}(E_\alpha R)\), \(\delta C=C_{\rm rad}-c\), and define the centered cross interaction and its sandwiched operator by

\[
U=\sum_{\mu<\nu}L_{\mu\nu}
\left[72\delta C^\mu\delta C^\nu
-\sum_{\alpha=1}^{44}Q_\alpha^\mu Q_\alpha^\nu\right],
\qquad
D_0=\sqrt\sigma U\sqrt\sigma,
\qquad
\operatorname{Tr}_{\widehat\mu}D_0=0.
\tag{25}
\]

The last equality holds for every source site \(\mu\): a centered factor is traced out in every term. Fourth-radius moments of \(\rho\) imply \(U\sqrt\sigma\) is Hilbert–Schmidt, so \(D_0\) is self-adjoint trace class. Thus (25) is well defined for the actual untruncated Gibbs state.

For a bounded joint operator \(A\), let \(\mathcal E_\mu(A)\) be the conditional expectation onto site \(\mu\) with the product state on all other sites, lifted back to the joint space. Equivalently it is the partial trace of the sandwich by \(\sqrt{\rho^{\otimes(l-1)}}\) on those sites. It is a unital completely positive contraction. Define

\[
\begin{aligned}
A&=\operatorname{sign}D_0,\qquad a_0=\operatorname{Tr}\sigma A,\\
B&=\frac{A-\sum_\mu\mathcal E_\mu(A)+(l-1)a_0I}{2l},
\qquad \|B\|\le1,\qquad \mathcal E_\mu(B)=0,\\
\Omega_t&=\sqrt\sigma(I-tB)\sqrt\sigma,\qquad0\le t\le1.
\end{aligned}
\tag{26}
\]

Indeed \(\mathcal E_\mu\mathcal E_\nu(A)=a_0I\) for \(\mu\ne\nu\), which proves the vanishing conditional expectations. The norm estimate follows by the triangle inequality. Hence \(\Omega_t\) is a normalized positive state with every marginal exactly \(\rho\), and \(0\le\Omega_t\le2\sigma\). With the same fixed independent pure auxiliary state and dilation, denote its target output by \(\Sigma_t\), and the product output by \(\Sigma_{\rm prod}\).

The correction terms in \(B\) pair to zero with \(D_0\) by (25). Write \(\mathcal F_\beta(\omega)=S(\omega)-\beta\operatorname{Tr}(\omega H_{M,m})\) for target free entropy. Since only the cross quartic can change, the energy and entropy gains satisfy

\[
\boxed{
\begin{aligned}
G&=\frac{\|D_0\|_1}{2l}>0,\qquad
\langle H_{M,m}\rangle_{\Sigma_t}
=\langle H_{M,m}\rangle_{\Sigma_{\rm prod}}-tG,\\
lS(\rho)-S(\Omega_t)
&=D(\Omega_t\Vert\sigma)
\le\log\!\left(1+t^2\operatorname{Tr}\sigma B^2\right)
\le\log(1+t^2)\le t^2,\\
\mathcal F_\beta(\Sigma_t)-\mathcal F_\beta(\Sigma_{\rm prod})
&\ge\beta tG-t^2.
\end{aligned}}
\tag{27}
\]

For the entropy bound, scalar Jensen on the spectral measure of the relative modular operator gives \(D(\omega\Vert\sigma)\le\log\operatorname{Tr}(\omega^2\sigma^{-1})\). Here its right side is finite and equals \(\log(1+t^2\operatorname{Tr}\sigma B^2)\), because \(\operatorname{Tr}\sigma B=0\). The identity can also be checked in an eigenbasis of \(\sigma\); positivity and finite weighted Hilbert–Schmidt norms justify the infinite-dimensional limit. Finite marginal entropies and \(\Omega_t\le2\sigma\) make all entropies and energies above finite. At \(t=1\) the entropy cost is at most \(\log2\). Choosing \(t=\min\{\beta G/2,1\}\) proves a strictly positive free-entropy improvement over the product output.

Strict \(G>0\) follows from faithfulness of the untruncated \(\rho\) and the nonzero centered multiplication operator \(U\): at zero source coordinates, \(U=72c^2\sum_{\mu<\nu}L_{\mu\nu}>0\), and the same strict inequality holds in a gauge-invariant neighborhood. More explicitly, \(U\sqrt\sigma\) is Hilbert–Schmidt and \(\sqrt\sigma\) is injective. Thus \(D_0=0\) would imply \(U\sqrt\sigma=0\), placing the dense range of \(\sqrt\sigma\) in the closed kernel of \(U\). This would force \(U=0\), contradicting its value near the origin.

There is a quantitative finite-occupation version. Replace \(\rho\) by the actual Gibbs state \(\rho_K\) on \(Q_n\le Kn^2\), compress the local observables, and define \(c\) with this state. Let
\(a_{1/2}=\operatorname{Tr}(\sqrt\rho\,\delta C\sqrt\rho\,\delta C)\) and
\(b_{1/2}=\operatorname{Tr}(\sqrt\rho\,Q_\alpha\sqrt\rho\,Q_\alpha)\), the latter independent of \(\alpha\) by spatial irreducibility. With \(r_K=2Kn/d+9/n\), one has

\[
\boxed{
\begin{aligned}
0&\le\operatorname{tr}R\le r_KI,\qquad
\|U\|\le r_K^2\sum_{\mu<\nu}L_{\mu\nu},\\
\chi_{1/2}
&:=\operatorname{Tr}(\sqrt\sigma U\sqrt\sigma U)
=\left(\sum_{\mu<\nu}L_{\mu\nu}^2\right)
\left[5184a_{1/2}^2+44b_{1/2}^2\right],\\
G&\ge
\frac{\chi_{1/2}}
{2l\,r_K^2\sum_{\mu<\nu}L_{\mu\nu}}.
\end{aligned}}
\tag{28}
\]

The oscillator radius estimate gives the first bound. Compression preserves
\(0\le W(R^\mu,R^\nu)\le(\operatorname{tr}R^\mu)(\operatorname{tr}R^\nu)\).
Writing the centered pair in (25) as
\(W-8c(\operatorname{tr}R^\mu+\operatorname{tr}R^\nu)+72c^2\), and using \(9c\le r_K\), bounds it between \(-8r_K^2/9\) and \(r_K^2\). For the upper bound, the relevant scalar bilinear function attains its maximum at a corner of \([0,r_K]^2\). This proves the norm estimate even though compressed observables within one site need not commute. Distinct edges in the susceptibility leave a centered singleton; radial and tracefree spatial channels are orthogonal, and the latter form a \(44\)-dimensional irreducible representation. These facts give its displayed formula. Finally trace duality gives \(\chi_{1/2}\le\|D_0\|_1\|U\|\).

At fixed \(k,K\), a lower bound \(a_{1/2}\gtrsim n^{-2}\) or \(b_{1/2}\gtrsim n^{-2}\) would give an \(n^2\) improvement at bounded entropy cost. No such actual Gibbs lower bound is asserted. Finite-occupation strictness requires \(U\ne0\) on that space. The output keeps the exact occupation window when the auxiliary state is the frequency-one vacuum.

## Complete energy deficit

Now require the auxiliary state to have the normalized real positive Gaussian wavefunction proportional to \(\exp[-k\sum_I\operatorname{Tr}B_I^2/(4\delta)]\), with \(\delta>0\), together with its invariant fermion vacuum, independently of the source copies. Its probability density has variance \(\delta/k\) per real coefficient. Thus the auxiliary state is pure and has the minimum Gaussian kinetic energy at the specified variance. Let \(\Omega\) be any source coupling whose \(l=k^2\) marginals are the actual untruncated rank-\(n\) Gibbs state \(\rho\), and let \(\Sigma\) be its dilated target output. Set
\(a=\mathcal Q_k/k\), \(b=\mathcal C_k/\sqrt k\),
\(E=\langle H_{n,m}\rangle_\rho\), and
\(\mathcal M=\langle\mathsf M_{n,m}\rangle_\rho\).
No extra joint moment hypothesis is required. Writing \(r_\mu^2=\sum_I\operatorname{Tr}(A_I^\mu)^2\), commuting-site Cauchy–Schwarz gives \(\langle r_\mu^2r_\nu^2\rangle_\Omega\le\sqrt{\langle r_\mu^4\rangle_\rho\langle r_\nu^4\rangle_\rho}<\infty\); the separate kinetic and mass expectations are fixed by the marginals. Thus the complete target form energy is finite and, including all auxiliary terms, equals

\[
\begin{aligned}
\langle H_{M,m}\rangle_\Sigma
={}&l\langle T_n+\mathsf M_{n,m}\rangle_\rho
+a\langle V_n\rangle_\rho+b\langle F_n\rangle_\rho\\
&+\sum_{\mu<\nu}L_{\mu\nu}\langle W(R^\mu,R^\nu)\rangle_\Omega\\
&+72d(l-1)c\delta+36(l-1)\delta^2\\
&+9(l-1)\left(\frac1{8n\delta}+\frac{nm^2\delta}{2}\right).
\end{aligned}
\tag{29}
\]

The source terms are (11) and (17). The mixed and pure auxiliary quartics follow by contracting its centered Gaussian second moments, as in the complete color contraction of [tensor-color-amplification.md](tensor-color-amplification.md), equations (11) and (21)–(22). Only a pair from one source copy can survive the local singlet projection, so these contractions remain valid for arbitrary source correlations. Every term in the last three lines of (29) is nonnegative: the spatial Gram matrices are positive semidefinite, and for two copies their entries commute, giving \(W(R^\mu,R^\nu)\ge0\).

The actual Gibbs virial identity and the scalar bosonic floor give

\[
2\langle T_n\rangle_\rho
=4\langle V_n\rangle_\rho+\langle F_n\rangle_\rho+2\mathcal M,
\qquad
E=3\langle V_n\rangle_\rho+\frac32\langle F_n\rangle_\rho+2\mathcal M,
\qquad
-\langle F_n\rangle_\rho\ge c_bn^2+\mathcal M-E.
\tag{30}
\]

A direct variational argument justifies the virial identity without differentiating an unbounded generator or a heat trace. Coordinate dilations preserve the physical singlet space and the entropy of \(\rho\). Their energy is the finite differentiable function
\(e^{2s}\langle T_n\rangle+e^{-4s}\langle V_n\rangle+e^{-s}\langle F_n\rangle+e^{-2s}\mathcal M\).
Gibbs relative entropy says this function is minimized at \(s=0\); its derivative there is zero. The common form domain is preserved by these dilations, and finiteness of the separate terms was established above.

The color coefficients obey

\[
1\le a\le k,\qquad b^2\le la,\qquad
\tau:=\frac{l+a}{2}-b
\ge\frac{(\sqrt l-\sqrt a)^2}{2}
\ge\frac l2\left(1-\frac1{\sqrt2}\right)^2
>\frac l{24}.
\tag{31}
\]

For \(b^2\le la\), use
\((\sum_\mu\operatorname{Tr}s_\mu^3)^2
\le(\sum_\mu\operatorname{Tr}s_\mu^2)(\sum_\mu\operatorname{Tr}s_\mu^4)
=l\mathcal Q_k\).
The final numerical inequality is equivalent to \(17>12\sqrt2\). Dropping the nonnegative terms in (29) and then using (30) gives

\[
\begin{aligned}
\Delta E&:=\langle H_{M,m}\rangle_\Sigma-lE\\
&\ge-\frac{l-a}{3}E+\frac{2(l-a)}3\mathcal M
+\tau(-\langle F_n\rangle_\rho),\\
E\le\frac{c_b}{16}n^2
&\quad\Longrightarrow\quad
\Delta E
\ge\frac{15}{16}\tau c_bn^2-\frac{l c_b}{48}n^2
\ge\frac{7l c_b}{384}n^2
\ge\frac{c_b}{64}M^2.
\end{aligned}
\tag{32}
\]

This bound is uniform in \(n\ge2\), \(k\ge2\), the orthonormal tensor basis, the source coupling, and the positive auxiliary variance.

The required actual Gibbs energy condition holds in an explicit rank-uniform region. The fixed-mass oscillator bound and convex pressure secant, recorded in [gibbs-correlation-bound.md](gibbs-correlation-bound.md), equations (20)–(22), give

\[
\begin{aligned}
P_m&=\max\left\{0,\frac{32}{m^2}+8\log2
-9\log\!\left[2\sinh\left(\frac{m}{2\sqrt2}\right)\right]\right\},\\
\frac{E}{n^2}
&\le2\varepsilon(m)+\frac{2P_m}{\beta},
\qquad\beta\ge2,\quad0<m\le e^{-1}.
\end{aligned}
\tag{33}
\]

Indeed \(p_{n,m}(1)\le P_m\), nonnegativity of \(H_{n,m}\) makes pressure decreasing in \(\beta\), and the actual singlet trial gives \(p_{n,m}(\beta)\ge-\beta\varepsilon(m)\). The backward secant between \(\beta/2\) and \(\beta\) proves (33), with no rank limit or temperature-derivative exchange.

For fixed \(m>0\) satisfying \(\varepsilon(m)\le c_b/64\), take
\(\beta\ge\beta_*(m):=\max\{2,64P_m/c_b\}\).
Then (33) gives \(E/n^2\le c_b/16\). Subadditivity and the pure auxiliary state give \(S(\Sigma)=S(\Omega)\le lS(\rho)\). Thus the actual energy and free-entropy comparisons are

\[
\boxed{
\begin{aligned}
\langle H_{M,m}\rangle_\Sigma-l\langle H_{n,m}\rangle_\rho
&\ge\frac{c_b}{64}M^2,\\
S(\Sigma)-\beta\langle H_{M,m}\rangle_\Sigma
&\le l\log Z_{n,m}(\beta)-\frac{\beta c_b}{64}M^2,\\
n,k&\ge2,\quad0<m\le e^{-1},\quad
\varepsilon(m)\le\frac{c_b}{64},\quad
\beta\ge\max\{2,64P_m/c_b\}.
\end{aligned}}
\tag{34}
\]

The threshold is allowed to depend on mass and is independent of both ranks. No inference about uniformity as \(m\downarrow0\) is made.

For the normalized Pauli doubling there is a larger sufficient region. Here \(a=1\), \(b=1/2\), and (30) gives

\[
\boxed{
\begin{aligned}
\Delta E&\ge-E+2\mathcal M-2\langle F_n\rangle_\rho
\ge2c_bn^2-3E+4\mathcal M
\ge\frac{c_b}{2}n^2,\\
&\hspace{1em}
0<m\le e^{-1},\quad
\varepsilon(m)\le\frac{c_b}{8},\quad
\beta\ge\max\{2,8P_m/c_b\}.
\end{aligned}}
\tag{35}
\]

The last parameter choice ensures \(E\le c_bn^2/2\). The corresponding free-entropy deficit is at least \(\beta c_bn^2/2\).

Equations (34)–(35) control the complete error for the specified exact-marginal coupling class, including the positive constructions above. Their virial step uses the untruncated actual Gibbs state; a finite-occupation compression is not dilation invariant, so these complete deficit statements are not asserted for \(\rho_K\). They do not bound the true rank-\(M\) Gibbs pressure: these outputs are ambient states and have not undergone a controlled target singlet recovery. A target gauge twirl preserves the energy deficit but can increase entropy and does not impose singlet support. A recovery operation could also change the source marginals. Other amplification maps, approximate physical marginals, auxiliary states outside the stated class, and parameters outside the proved region require separate estimates. The construction therefore supplies both a rigorous improvement over the independent product and a rigorous limit on that improvement, without establishing or disproving a planar thermal limit.
