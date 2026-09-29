# Quartic transport review

The theorem in [quartic transport bound](quartic-transport-bound.md) passes independent review. For every initial positive fermion density, including a pure state or the normalized singlet projection, it proves the normalized estimate

\[
\mathbb E_{\nu_\tau}V_B\le C\frac{N^2}{\omega^2},
\qquad N\ge2,\qquad |\tau|\le\frac{\sqrt\omega}{144},
\]

with a numerical constant independent of the density and rank. This closes the planar boundedness issue for the quartic term of the full mixed tilt. It does not imply the thermal limit or its low-temperature coefficient.

The subsequent [normalized quartic control](normalized-quartic-control.md) also passes review, including its final generalization to every initial density supported on fermion singlets. The general quadratic-in-tilt constant is \(2\cdot10^{11}\); the pure-vacuum constant is \(2\cdot10^8\), and the latter gives the stated strict variational energy improvement.

The current [entry](../ENTRY.md), [complete problem](../input/problem.md), and full source draft were read. Independent checks of the relative spin estimate and stochastic coupling agreed with the proof below. The full-Hermitian auxiliary space and the orientation of the normalized measure comparison are both essential details.

## Relative spin comparison

Use \(c_i=\sqrt2\psi_i\), so \(\{c_i,c_j\}=2\delta_{ij}\), and define \(q(k)=c^{\mathsf T}kc/4\). For a complex vector \(u\),

\[
c(u)^{\dagger}c(u)+c(u)c(u)^{\dagger}=2\|u\|^2\,1,
\]

so \(\|c(u)\|\le\sqrt2\|u\|\). An SVD of a complex matrix \(k\) then gives the safe bound \(\|q(k)\|\le\|k\|_1/2\). This estimate remains valid after nonunitary conjugation. A bound proved only for Hermitian \(k\) would not suffice at that step.

For skew \(h\), the exact CAR calculation gives

\[
[q(h),c_i]=-\sum_jh_{ij}c_j.
\]

Consequently,

\[
e^{sq(h_0)}q(k)e^{-sq(h_0)}
=q\left((e^{-sh_0})^{\mathsf T}ke^{-sh_0}\right)
=q(e^{sh_0}ke^{-sh_0}).
\tag{1}
\]

The last equality uses \(h_0^{\mathsf T}=-h_0\). This verifies the signs and the absence of a scalar term in equation (4) of the source.

Let \(\|h_0\|\le B\), \(\delta h=h-h_0\), \(a=|\tau|/2\), and \(\eta=-\operatorname{sgn}\tau\). The case \(\tau=0\) is immediate. Set

\[
U(s)=e^{s\eta q(h)}e^{-s\eta q(h_0)}.
\]

Direct differentiation gives the right-generator equation

\[
U'(s)=U(s)K(s),\qquad
K(s)=e^{s\eta q(h_0)}\eta q(\delta h)e^{-s\eta q(h_0)}.
\]

In particular, the conjugation involves only the bounded reference endpoint. The ideal property of trace norm and (1) give

\[
\|K(s)\|\le\frac12e^{2sB}\|\delta h\|_1.
\]

Both \(U'=UK\) and \((U^{-1})'=-KU^{-1}\) satisfy the same Grönwall estimate. Therefore

\[
\|U(a)\|,\ \|U(a)^{-1}\|
\le e^\gamma,
\qquad
\gamma=\frac{e^{|\tau|B}-1}{4B}\|\delta h\|_1.
\tag{2}
\]

Since \(e^{-\tau q(h)/2}=U(a)e^{-\tau q(h_0)/2}\), every vector's squared norm is multiplied by a factor between \(e^{-2\gamma}\) and \(e^{2\gamma}\). Equivalently,

\[
e^{-2\gamma}e^{-\tau q(h_0)}
\preceq e^{-\tau q(h)}
\preceq e^{2\gamma}e^{-\tau q(h_0)}.
\tag{3}
\]

Taking the trace against any fixed nonzero positive operator proves

\[
\boxed{
|\log w_\tau(h)-\log w_\tau(h_0)|
\le\frac{e^{|\tau|B}-1}{2B}\|h-h_0\|_1.}
\tag{4}
\]

This is a relative bound even for a rank-deficient initial density. It does not use operator monotonicity of the exponential, nor does it require that the density commute with either quadratic fermion operator. The continuous value at \(B=0\) is \(|\tau|/2\).

For a Hermitian color matrix \(A\),

\[
\|\operatorname{ad}A\|\le2\|A\|,
\quad
\|\operatorname{ad}A\|_1
=\sum_{i,j}|\lambda_i(A)-\lambda_j(A)|
\le2N\|A\|_1.
\]

The scalar mode contributes zero, so the same trace norm applies on the traceless subspace. The spin factor has \(\|\Gamma^I\|=1\) and \(\|\Gamma^I\|_1=16\). Thus \(\|h(Y)\|\le18R\) on \(\max_I\|Y_I\|\le R\), while

\[
\|h(X)-h(Y)\|_1\le32N\sum_I\|X_I-Y_I\|_1.
\]

These facts reproduce exactly the source constant

\[
L_R=16\frac{e^{18R|\tau|}-1}{18R}.
\tag{5}
\]

## Majorant and normalization

The full-Hermitian Gaussian splits orthogonally into its traceless part and an independent scalar coordinate of variance \((2N\omega)^{-1}\) in the basis vector \(1/\sqrt N\). Both the Yukawa term and quartic commutator potential ignore that coordinate. Adding nine such coordinates therefore preserves their normalized expectations exactly.

Let \(f=\log w_\tau\), \(A_R=\{X:\max_I\|X_I\|\le R\}\), and \(d_1(X,Y)=\sum_I\|X_I-Y_I\|_1\). Equation (4) gives

\[
f(X)\le f(Y)+NL_Rd_1(X,Y)
\qquad(Y\in A_R),
\]

for arbitrary \(X\), not just for points inside \(A_R\). Hence the finite infimum

\[
\Phi(X)=\inf_{Y\in A_R}\{f(Y)+NL_Rd_1(X,Y)\}
\]

obeys \(\Phi\ge f\) globally. For \(X\in A_R\), the choice \(Y=X\) proves equality. The triangle inequality gives global Lipschitz constant \(NL_R\) in \(d_1\). Since the initial density is normalized, \(f(0)=0\), and therefore \(\Phi(0)=0\). Linear growth makes \(\widetilde Z=\int e^\Phi d\mu_\omega\) finite.

Write \(d\widetilde\nu=\widetilde Z^{-1}e^\Phi d\mu_\omega\). Once \(\widetilde\nu(A_R)\ge1/2\) is established, the correct normalization comparison is

\[
Z_\tau=\int e^f d\mu_\omega
\ge\int_{A_R}e^\Phi d\mu_\omega
=\widetilde Z\,\widetilde\nu(A_R)
\ge\frac12\widetilde Z.
\]

Together with \(f\le\Phi\), this gives

\[
\boxed{\frac{d\nu_\tau}{d\widetilde\nu}
=\frac{\widetilde Z}{Z_\tau}e^{f-\Phi}\le2.}
\tag{6}
\]

The two inequalities have compatible orientations. A lower bound only by the unperturbed normalization would not give (6).

## Coupling proof

On the full real Hilbert space of Hermitian matrices, nuclear-norm duality gives \(\|\nabla_I\Phi\|\le NL\) almost everywhere. Mollify with a smooth probability kernel supported where \(d_1(Y,0)\le\varepsilon\). Then

\[
\sup_X|\Phi_\varepsilon(X)-\Phi(X)|\le NL\varepsilon,
\qquad
\|\nabla_I\Phi_\varepsilon\|\le NL.
\tag{7}
\]

The mollified gradient is globally Lipschitz; all constants in its higher derivatives may depend on fixed \(N\) and \(\varepsilon\). Such dependence is harmless because the displacement bound uses only \(NL\).

For a smooth potential, run the source's Langevin diffusion and an Ornstein–Uhlenbeck diffusion with the same Hilbert–Schmidt Brownian motion:

\[
\begin{aligned}
dX_I&=\left[-2\omega X_I+N^{-1}\nabla_I\Phi_\varepsilon(X)\right]dt
+\sqrt{2/N}\,dB_I,\\
dG_I&=-2\omega G_I\,dt+\sqrt{2/N}\,dB_I.
\end{aligned}
\]

Take \(X_0\) in the Gibbs law proportional to \(e^{\Phi_\varepsilon}d\mu_\omega\), and set \(G_0=X_0\). The first generator is \(N^{-1}[\Delta+\nabla\log p_\varepsilon\cdot\nabla]\). Its adjoint annihilates \(p_\varepsilon\); integration by parts and the globally Lipschitz drift justify the invariant initial law. The linear Gaussian confinement gives finite moments and no explosion.

The common noise cancels from the difference, giving the exact pathwise formula

\[
X_I(t)-G_I(t)
=\frac1N\int_0^te^{-2\omega(t-s)}
\nabla_I\Phi_\varepsilon(X_s)\,ds.
\]

Therefore

\[
\max_I\|X_I(t)-G_I(t)\|
\le\frac{L}{2\omega}(1-e^{-2\omega t}).
\tag{8}
\]

The law of \(X_t\) stays fixed, while the explicit Ornstein–Uhlenbeck formula gives \(G_t\Rightarrow\mu_\omega\). Joint tightness and a weak subsequence as \(t\to\infty\) supply a coupling of the two desired marginals supported on the closed set where the distance is at most \(L/(2\omega)\). This avoids any ergodic-convergence requirement for the nonlinear diffusion and does not assume convexity of \(\Phi\).

Equation (7) makes the mollified Gibbs laws converge in total variation. Tightness and closedness of the same displacement constraint pass the coupling to the nonsmooth limit. This completes the proof of source equation (11), including its exact constant.

Using the full-Hermitian space at this step matters. On the traceless subspace, the dual of the restricted nuclear norm is half the spectral diameter, and the traceless gradient can have operator norm larger by \(2(1-1/N)\). The source avoids that issue by adding the independent centers before forming \(\Phi\). Its auxiliary majorant need not remain center-independent.

## Tail and moment

For a unit complex vector \(v\), the full-Hermitian Gaussian satisfies \(\operatorname{Var}(v^*G_Iv)=1/(2N\omega)\). A \(1/4\)-net of the complex unit sphere has cardinality at most \(9^{2N}\), and

\[
\|G_I\|\le2\max_{v\text{ in the net}}|v^*G_Iv|.
\]

The two scalar Gaussian tails, net cardinality, and nine spatial matrices give exactly

\[
\mathbb P(M(G)>s)
\le18\exp\left[-N\left(\frac{\omega s^2}{4}-2\log9\right)\right],
\qquad M(G)=\max_I\|G_I\|.
\tag{9}
\]

At \(s=6/\sqrt\omega\), the largest right side for \(N\ge2\) is below \(0.002\), as asserted.

For \(R=8/\sqrt\omega\) and \(|\tau|\le\sqrt\omega/144\), equation (5) gives the slightly sharper estimate

\[
L_R\le\frac{e-1}{9}\sqrt\omega<\sqrt\omega.
\]

The source's larger bound \(e\sqrt\omega/9\) is also valid. The coupling displacement is thus at most \(1/(2\sqrt\omega)\). In particular,

\[
\widetilde\nu(A_R)
\ge1-18\exp\left[-N\left(\frac{225}{16}-2\log9\right)\right]
>\frac12,
\tag{10}
\]

which proves the premise of (6). For any nonnegative increasing function \(a\),

\[
\mathbb E_{\nu_\tau}a(M)
\le2\mathbb E_{\mu_\omega}a\left(M(G)+\frac1{2\sqrt\omega}\right).
\tag{11}
\]

The exponential-moment statement can be made precise as

\[
\sup_{N\ge2,\ \rho_*,\ |\tau|\le\sqrt\omega/144}
\mathbb E_{\nu_\tau}e^{q\sqrt\omega M}<\infty
\qquad\text{for each fixed }q\ge0.
\tag{12}
\]

All fixed polynomial moments of \(\sqrt\omega M\) are also uniformly bounded. This does not assert finiteness for arbitrary coefficients of \(\omega M^2\) in the exponent. Operator-norm moments of the original traceless matrices follow from \(\|X-\operatorname{Tr}(X)1/N\|\le2\|X\|\); the commutator potential itself needs no such factor because it ignores the center exactly.

Finally,

\[
\|[X_I,X_J]\|_{\rm HS}^2
\le4N\|X_I\|^2\|X_J\|^2,
\qquad
V_B=\frac N2\sum_{I<J}\|[X_I,X_J]\|_{\rm HS}^2
\le72N^2M^4.
\tag{13}
\]

There are 36 unordered spatial pairs, so the coefficient 72 is correct. Equations (11) and (13) prove the stated normalized planar bound for the exact original measure. The proof is uniform over all initial positive densities and needs neither a pointwise Hessian bound nor a complex zero-free normalization disk.

## Pure-vacuum increment

The full note [normalized quartic control](normalized-quartic-control.md) was read after its construction. Its determinant convention, local Hessian, Gaussian Poisson identity, numerical constant, and strict-energy corollary all pass independent checks. This section treats the fixed gauge-invariant Gaussian vacuum and its sharper constant. The singlet Ward argument below supplies the general mixed-density result.

For an explicit determinant convention, put \(P=(1+iK)/2\) and \(h_0=1-2P=-iK\). In the Fock basis adapted to this pure vacuum, \(q(h_0)=\sum_j a_j^{\dagger}a_j-n/2\); its Gibbs state tends to the vacuum as inverse temperature tends to infinity. The squared trace-product identity in [Klich, equation (37)](https://arxiv.org/html/1403.7824v2#S4), followed by normalization, gives

\[
\left(\frac{\operatorname{Tr}(e^{-\beta q(h_0)}e^{-\tau q(h)})}
{\operatorname{Tr}e^{-\beta q(h_0)}}\right)^2
=\det(1-n_\beta+n_\beta e^{-\tau h}),
\qquad n_\beta=(1+e^{\beta h_0})^{-1}.
\]

Taking \(\beta\to\infty\), so \(n_\beta\to P\), proves

\[
w_\tau^2=\det(1-P+Pe^{-\tau h})
=\det_{\operatorname{ran}P}(Pe^{-\tau h}P).
\tag{14}
\]

The compression is strictly positive for real \(\tau\), as is the vacuum expectation. Thus its real logarithm is exactly one half the compressed trace logarithm, with no scalar correction or sign choice left over. This derivation from the trace-product identity makes the convention explicit; direct reliance on a thermal covariance label in equations (38)–(39) of the same source can obscure it.

Write \(C(h)=Pe^{-\tau h}P|_{\operatorname{ran}P}\) and \(b=|\tau|\|h\|\). Compression gives \(\|C^{-1}\|\le e^b\). Duhamel differentiation and Schatten inequalities yield

\[
\|DC(h)[k]\|_2\le|\tau|e^b\|k\|_2,
\qquad
\|D^2C(h)[k,\ell]\|_1
\le\tau^2e^b\|k\|_2\|\ell\|_2.
\]

The second derivative has two simplex orderings, each of volume \(1/2\), so its coefficient is one. Differentiating the trace logarithm proves

\[
\begin{aligned}
|D^2f_\tau(h)[k,\ell]|
&\le\frac{\tau^2}{2}(e^{2b}+e^{4b})\|k\|_2\|\ell\|_2\\
&\le\tau^2e^{4b}\|k\|_2\|\ell\|_2.
\end{aligned}
\tag{15}
\]

At the origin \(Df_\tau(0)[k]=-(\tau/2)\operatorname{Tr}(Pk)\). This is zero for the actual BFSS matrix-coordinate directions because each adjoint-color generator has zero trace. It is not asserted to vanish for an arbitrary one-particle perturbation. With the physical traceless radius \(r\), spin orthogonality and the adjoint Casimir give

\[
\|h(X)\|_2^2=32Nr^2,
\quad \|h(\delta X)\|_2^2\le32N\|\delta X\|_{\rm HS}^2,
\quad \|h(X)\|\le18M.
\]

Integration of (15) along the segment from zero to \(X\) therefore gives the exact claimed score estimate

\[
\boxed{\|\nabla f_\tau(X)\|_2
\le32N\tau^2r\,e^{72|\tau|M}.}
\tag{16}
\]

The added center components of the gradient vanish. The exponential dependence on \(M\) is retained until averaging, so this estimate is consistent with the previously proved failure of a global constant spatial-Hessian bound.

For \(\mathcal L=(2N\omega)^{-1}\Delta-x\cdot\nabla\), set \(Q=V_B/4+Nr^2/\omega\). The exact identities

\[
\Delta V_B=16N^2r^2,\quad x\cdot\nabla V_B=4V_B,
\quad \Delta r^2=18d
\]

give \(-\mathcal LQ=V_B-9d/\omega^2\). The value \(18d\), rather than \(18N^2\), remains correct on the enlarged space because \(r\) is the traceless radius. Gaussian integration by parts against the actual weight proves

\[
\mathbb E_{\nu_\tau}V_B-\frac{9d}{\omega^2}
=\frac1{2N\omega}
\mathbb E_{\nu_\tau}(\nabla Q\cdot\nabla f_\tau).
\tag{17}
\]

At each fixed rank the matrix exponential and its derivatives have at most linear-exponential growth in the spatial radius, so Gaussian decay justifies this integration directly.

The gradient of the quartic is \(N\sum_J[X_J,[X_J,X_I]]\) in the \(I\)-th matrix. Since there are eight nonzero terms, \(\|\nabla V_B\|_2\le32NM^2r\); the source uses the safe larger constant 36. Thus

\[
\|\nabla Q\|_2\le N(9M^2+2/\omega)r,
\qquad r^2\le9NM^2.
\]

Putting \(u=\sqrt\omega M\) and \(|\tau|\le\sqrt\omega/144\), equations (16)–(17) give

\[
\left|\mathbb E_{\nu_\tau}V_B-\frac{9d}{\omega^2}\right|
\le\frac{144N^2\tau^2}{\omega^3}
\mathbb E_{\nu_\tau}\left[u^2(9u^2+2)e^{u/2}\right].
\tag{18}
\]

The source's weakened transport tail is valid:

\[
\mathbb P_{\nu_\tau}(u>s)
\le36e^{-(s-1/2)^2/4},\qquad s\ge7.
\]

Indeed, if \(v\ge6\) and \(N\ge2\), then \(N(v^2/4-2\log9)\ge v^2/4\), so (9) gives the required Gaussian tail after shifting by \(1/2\) and using (6).

To verify the explicit constant without numerical quadrature, let \(A(s)=s^2(9s^2+2)e^{s/2}\). For \(s\ge7\),

\[
A'(s)=e^{s/2}\left(\frac92s^4+36s^3+s^2+4s\right)
\le10s^4e^{s/2}.
\]

Also \(s/2-(s-1/2)^2/4\le17/16-s^2/8\). Layer cake, including the threshold term \(A(7)\), therefore gives

\[
\begin{aligned}
\mathbb E A(u)
&\le A(7)+360e^{17/16}\int_0^\infty s^4e^{-s^2/8}\,ds\\
&<21707\cdot34+360\cdot3\cdot121\\
&=868718<10^6.
\end{aligned}
\]

Here the integral is exactly \(48\sqrt{2\pi}<121\). Since \(N^2\le4d/3\), equation (18) proves

\[
\boxed{\left|\mathbb E_{\nu_\tau}V_B-\frac{9d}{\omega^2}\right|
\le\frac{2\cdot10^8}{\omega^3}\,d\tau^2.}
\tag{19}
\]

Finally, the already established pure-state estimates give a kinetic increment at most \(30(1+e)d\tau^2\), a regulator increment at most \(18dm^2\tau^2/\omega^2\), and Yukawa energy at most \(-2d\tau/\omega\) for \(0<\tau\le\sqrt\omega/5000\). The regulator coefficient follows from \(\omega-4\tau^2\ge\omega/2\) on that interval. Therefore, with

\[
C_{m,\omega}=30(1+e)+\frac{18m^2}{\omega^2}
+\frac{2\cdot10^8}{\omega^3},
\]

the claimed upper bound \(d c_m(\omega)-2d\tau/\omega+C_{m,\omega}d\tau^2\) follows. Choosing a positive rank-independent \(\tau\le\min\{\sqrt\omega/5000,1/(\omega C_{m,\omega})\}\) gives the strict improvement by \(d\tau/\omega\). All constants and signs in this corollary check. The improvement is relative to the positive oscillator reference energy; no vanishing energy density or thermal equation of state follows from it.

## General singlet increment

The subsequently added equations (W1)–(W6) in [normalized quartic control](normalized-quartic-control.md#singlet-score) pass a separate independent audit. Here the initial density is any positive unit-trace operator supported on fermion singlets; it need not be Gaussian. Let \(G_a\) be the Hermitian gauge generators, \(B(v)=D_vF\), and \(K_a(v)=[G_a,B(v)]\). Gauge covariance and \(C_A=2N\) give

\[
\sum_a[G_a,K_a(v)]=2NB(v),
\qquad G_a\rho_*=\rho_*G_a=0.
\tag{20}
\]

The support condition, rather than mere commutation of \(\rho_*\) with the gauge generators, is what removes the boundary terms in the Ward argument.

To check the color-array estimate precisely, for an operator-valued color matrix \(A=(A_{ij})\), define

\[
\mathcal R(A)^2=\left\|\sum_{i,j}A_{ij}^{\dagger}A_{ij}\right\|
=\|\operatorname{Tr}_{\mathbb C^N}A^{\dagger}A\|.
\]

For an ordinary color matrix \(V\), applying \(D\) separately to the vectors \(Ve_j\otimes\psi\) proves \(\mathcal R(DV)\le\|D\|\|V\|_{\rm HS}\). The partial-transpose identity from [quartic tilt review](quartic-tilt-review.md#bounded-insertion) gives

\[
\mathcal R(VD)=\mathcal R((VD)^{\mathsf T})
=\mathcal R(D^{\mathsf T}V^{\mathsf T})
\le\|D^{\mathsf T}\|\|V\|_{\rm HS}.
\]

Using \(D_I=\sum_at^a\otimes B_{Ia}\), \(V_I=\sum_av_I^at^a\), and \(b=10(N-1)\), gauge covariance gives

\[
\sum_at^a\otimes K_a(v)=\sum_I[V_I,D_I].
\]

The triangle inequality and spatial Cauchy–Schwarz therefore yield

\[
\left\|\sum_aK_a(v)^{\dagger}K_a(v)\right\|^{1/2}
\le2b\sum_I\|V_I\|_{\rm HS}
\le6b|v|=60(N-1)|v|.
\tag{21}
\]

Every \(K_a(v)\) is anti-Hermitian, so the corresponding row norm has the same bound. No extra rank factor is introduced by the color trace.

The completely bounded estimate on homogeneous quadratic Clifford operators is also valid. For a real contraction \(T\), enlarge the Majorana space by independent auxiliary Majoranas and complete the contraction to an orthogonal transformation. Conjugation by its Clifford unitary and normalized partial trace over the auxiliary factor give a unital completely positive map. Explicitly its action is

\[
\Phi_T(c_ic_j)=\delta_{ij}1
+\sum_{a<b}(T_{ia}T_{jb}-T_{ib}T_{ja})c_ac_b.
\]

Thus on antisymmetric homogeneous degree-two expressions it is exactly the exterior-square action of \(T\), with no scalar term. Complete positivity makes this map contractive at every matrix amplification. For arbitrary real \(T\), scaling gives the degree-two bound \(\|T\|^2\).

For complex \(S\), set \(T_\theta=\operatorname{Re}(e^{i\theta}S)\). Its real operator norm is at most \(\|S\|\). The exact Fourier extraction is

\[
\Lambda^2S
=4\int_0^{2\pi}e^{-2i\theta}\Lambda^2T_\theta\,\frac{d\theta}{2\pi}.
\tag{22}
\]

The minus sign is correct for this definition of \(T_\theta\): its coefficient of \(e^{i\theta}\) is \(S/2\). Normalize each \(T_\theta\) by \(\|S\|\), apply the completely positive construction, and integrate. This supplies a linear extension whose completely bounded norm is at most \(4\|S\|^2\), and hence the same bound for the restricted quadratic subspace. Rectangular row and column arrays are included by matrix amplification. There is no such assertion about conjugation on all Clifford degrees.

Since \(e^{sF}ce^{-sF}=e^{-sh}c\), the result gives

\[
\|\operatorname{Ad}_{e^{sF}}\|_{{\rm cb},\,\mathrm{degree}\,2}
\le4e^{2|s|\|h\|}.
\tag{23}
\]

For the normalization step, let \(E_s=e^{-s\tau F}\). Duhamel differentiation, followed by (20), expresses \(D_vw_\tau\) as \(-\tau/(2N)\) times the integral with insertion \([G_a,K_a(v)]\). Moving \(G_a\) out to the two ends, where it annihilates the initial density, and using

\[
[G_a,E_s]=-\tau\int_0^sE_uK_a(x)E_{s-u}\,du
\]

produces precisely the two positive integrals inside the overall coefficient \(-\tau^2/(2N)\) in source equation (W4). Each integration triangle has area \(1/2\).

Define the actual normalized positive midpoint density \(\rho_{\tau,x}=E_{1/2}\rho_*E_{1/2}/w_\tau\). For \(a+b+c=1\), direct multiplication and one cyclic trace permutation verify

\[
\frac{\operatorname{Tr}(\rho_*E_aKE_bLE_c)}{w_\tau}
=\operatorname{Tr}\left[
\rho_{\tau,x}\operatorname{Ad}_{E_{a-1/2}}(K)
\operatorname{Ad}_{E_{a+b-1/2}}(L)\right].
\tag{24}
\]

Both conjugation parameters have modulus at most \(1/2\). Equation (23) bounds each amplified row or column by \(4e^{|\tau|\|h\|}\) times its original norm. Operator row-column Cauchy–Schwarz and (21) then bound each summed normalized integrand by

\[
16e^{2|\tau|\|h\|}[60(N-1)]^2r|v|.
\]

Multiplying by the total simplex area one and \(\tau^2/(2N)\) gives

\[
\boxed{\|\nabla f_\tau\|_2
\le28800N\tau^2r\,e^{2|\tau|\|h\|}
\le28800N\tau^2r\,e^{36|\tau|M}.}
\tag{25}
\]

This verifies the Ward signs, the factor \(2N\), the midpoint normalization, and the prefactor 28800. The argument does not replace the projected trace by a full trace or use Gaussian factorization of the initial density.

The score prefactor in (25) is \(28800/32=900\) times that in (16), while its exponential is smaller. The same Poisson and moment proof therefore multiplies the sharp intermediate pure constant \(192\cdot10^6\) by 900. Since

\[
900\cdot192\cdot10^6=1.728\cdot10^{11}<2\cdot10^{11},
\]

the final general theorem follows exactly as stated:

\[
\boxed{
\left|\mathbb E_{\nu_\tau}V_B-\frac{9d}{\omega^2}\right|
\le\frac{2\cdot10^{11}}{\omega^3}\,d\tau^2,
\qquad |\tau|\le\frac{\sqrt\omega}{144}.}
\tag{26}
\]

The new theorem closes the normalized quartic increment for the full fermion-singlet mixture as well as for pure singlet inputs. The separately established explicit linear Yukawa gain, and hence the strict total-energy improvement proved above, is attached to the specified pure Gaussian vacuum. No mixed-state linear gain is inferred merely from (26).

The final mixed-state corollaries (M1)–(M2) also pass. The kinetic identity contributes \(-\tau\omega L_N'/4\), and the Yukawa term contributes \(-L_N'\). The positive regulator increment is exactly \(m^2\tau L_N'/(4\omega)\), bounded by \(60m^2d\tau^2/\omega^2\). Combining these with (26) yields exactly the displayed coefficient

\[
C^{\rm mix}_{m,\omega}
=30(1+e)+\frac{60m^2}{\omega^2}
+\frac{2\cdot10^{11}}{\omega^3}
\]

and the retained negative factor \(-(1+\tau\omega/4)L_N'\). The Gram bound supplies both \(S(\rho_\tau)\ge\log M_N-60\tau^2d/\omega\) and \(\|\rho_\tau\|\le e^{60\tau^2d/\omega}/M_N\). If \(B=c_m+C^{\rm mix}_{m,\omega}\tau^2\), positivity of the singlet Hamiltonian gives spectral weight at least \(1-B/u\) below \(du\) for every \(u>B\). Bounding this weight by the spectral rank times \(\|\rho_\tau\|\) proves

\[
\operatorname{rank}\mathbf1_{[0,du]}(H_{N,m})
\ge(1-B/u)M_Ne^{-60\tau^2d/\omega}.
\]

No commutation of the trial density with the Hamiltonian, and no uniform Rayleigh bound on each tilted vector, is needed for this argument. The corollary preserves an exponential count at its stated positive threshold.
