# A quantum oscillator heat interface with the full Clifford trace

There is a uniform local quantum heat bound which retains the actual transverse oscillator and every fermion mode. It has a negative N² exponent on a fixed translated Dirichlet tube at the stated large-radius scale. It does not yet provide a global physical heat bound: a fixed tube around a nonzero center is generally not gauge invariant, and an equivariant covering or orbit-saturated construction, with its full cost, is still required.

The result below is for an unprojected full-Clifford local Dirichlet block of the actual Hamiltonian. It makes no commuting assumption on its center and no lower bound assumption on individual oscillator frequencies.

This is a sixty-seventh-batch derivation, pending independent review. The full-Clifford normalization and coefficient norm are accepted from [the interacting phase calculation](core-interacting-phase-coercivity.md). The curvature, affine oscillator, and localized heat estimates are derived below. They complement [the actual Casimir resolution](core-casimir-band-heat.md), which has a different localization cost. No existing physical localization is assumed to supply the translated tube used here.

## Normalization and local domain

Use

$$
d=N^2-1,\quad h=d^{-1},\quad \delta=(Nd)^{-1/2},
\quad \beta=td,
\qquad \mathscr H=-h^2\Delta+2U+2\Phi,
\tag{1}
$$

$$
U(y)=\frac d{2N}\sum_{i<j}\|[y_i,y_j]\|_{\rm HS}^2,
\qquad A_y=\sum_i\operatorname{ad}_{y_i}\otimes\gamma^i.
\tag{2}
$$

The supplied full-Clifford normalization is

$$
\operatorname{Tr}_{\mathcal F}e^{-2\beta\Phi(y)}
=\prod_{j=1}^{8d}2\cosh(\beta\delta\nu_j(y)),
\qquad \|\Phi(z)\|\le4\sqrt2|z|,
\tag{3}
$$

where the nonnegative list $\nu_j$ contains one member of each signed pair in the spectrum of $A_y$, including zero pairs. Thus every fermion multiplicity, parity, and Spin(9) type remains in (3).

Fix an arbitrary center y, a radius η>0, and a constant M. Let

$$
T_zv=(z_iv)_{i=1}^9,\qquad
\tau(z)=\|T_z\|=\left\|\sum_i z_i^2\right\|^{1/2},
$$

$$
\Omega_{y,\eta,M}
=y+\left\{z:|z|<\eta,\quad \tau(z)<M\eta/\sqrt N\right\}.
\tag{4}
$$

Use the full-Fock Friedrichs Dirichlet realization of the actual expression (1) on this bounded open set. No boundary regularity beyond the Dirichlet form construction is needed. Both conditions on the displacement z are invariant under simultaneous color and Spin(9) rotations, so the family of tubes and estimates is covariant. A single tube with fixed nonzero y is generally not an invariant physical domain.

The final estimate, for every 0<ε<1, is

$$
\boxed{\begin{aligned}
\operatorname{Tr}e^{-\beta\mathscr H_{\Omega_{y,\eta,M}}}
\le\exp\Bigg\{d\bigg[\frac{\eta^2}{t}-\log2\bigg]
+td\bigg[C_*U(y)^{1/4}+12\varepsilon|y|
+\frac{2M^2\eta^4}{\varepsilon}+8\sqrt2\eta\bigg]\Bigg\},
\end{aligned}}
\tag{5}
$$

where one may take

$$
C_*=9^{3/4}8^{1/4}+8\sqrt2<21.
\tag{6}
$$

All zero and arbitrarily small frequencies are included in (5). The proof consists of an actual affine-oscillator comparison, a finite-dimensional curvature estimate, and a Gaussian-weighted Mehler estimate.

## Actual affine oscillator comparison

Write

$$
B(y)=([y_i,y_j])_{i<j},
\qquad (L_yz)_{ij}=[y_i,z_j]+[z_i,y_j].
$$

The quadratic identity and Euler identity are exact:

$$
B(y+z)=B(y)+L_yz+B(z),
\qquad L_yy=2B(y).
$$

Consequently

$$
B(y+z)=L_y(z+y/2)+B(z).
\tag{7}
$$

No commutativity of y has been used. The affine shift is essential away from the commuting locus.

For a Hermitian tuple z,

$$
\begin{aligned}
\|B(z)\|^2
&=\operatorname{Tr}\left(\sum_i z_i^2\right)^2
-\sum_{i,j}\operatorname{Tr}(z_iz_jz_iz_j)\\
&\le2\operatorname{Tr}\left(\sum_i z_i^2\right)^2
\le2\tau(z)^2|z|^2.
\end{aligned}
\tag{8}
$$

The middle bound follows from $|\operatorname{Tr}(ABAB)|\le\operatorname{Tr}(A^2B^2)$ for Hermitian A,B. On (4), therefore, $\|B(z)\|^2\le2M^2\eta^4/N$.

Apply
$\|a+b\|^2\ge(1-\varepsilon)\|a\|^2-(\varepsilon^{-1}-1)\|b\|^2$
to (7). The actual quadratic form obeys

$$
\mathscr H_{\Omega}\ge
\mathscr H^{\rm osc}_{y,\varepsilon,\Omega}-E_{\eta,\varepsilon},
\tag{9}
$$

$$
\mathscr H^{\rm osc}_{y,\varepsilon}
=-h^2\Delta_z+(1-\varepsilon)\frac dN
\|L_y(z+y/2)\|^2+2\Phi(y),
$$

$$
E_{\eta,\varepsilon}
=\frac{2M^2\eta^4}{\varepsilon}+8\sqrt2\eta.
\tag{10}
$$

The Yukawa error in (10) uses linearity and (3), retaining the full frozen Clifford operator rather than replacing its Gibbs factor by a scalar envelope. Min--max ordering of eigenvalues gives

$$
\operatorname{Tr}e^{-\beta\mathscr H_{\Omega}}
\le e^{\beta E_{\eta,\varepsilon}}
\operatorname{Tr}e^{-\beta\mathscr H^{\rm osc}_{y,\varepsilon,\Omega}}.
\tag{11}
$$

This uses trace/eigenvalue monotonicity, not an incorrect operator-monotonicity assertion for the exponential.

## Curvature estimate

Work in the complexified color Hilbert space of dimension d, using the self-adjoint Hilbert--Schmidt convention

$$
D_i=\operatorname{ad}_{y_i},\qquad
\Lambda=\sum_iD_i^2,\qquad Dv=(D_iv)_i.
$$

The singular spectrum of the complexification is the spectrum relevant to the real bosonic quadratic form, without an extra dimension factor. Direct multiplication gives

$$
L_y^*L_y+DD^*=I_9\otimes\Lambda+C_B,
\qquad (C_B)_{ij}=[D_i,D_j],
\tag{12}
$$

$$
A_y^2=I_{16}\otimes\Lambda+C_A,
\qquad C_A=\sum_{i<j}\gamma^i\gamma^j\otimes[D_i,D_j].
\tag{13}
$$

The color identity $\|\operatorname{ad}_X\|_{\rm HS}^2=2N\|X\|_{\rm HS}^2$ and orthogonality of the Clifford bivectors imply the exact bounds

$$
\boxed{\qquad
\|C_B\|_{\rm HS}^2=\frac{8N^2}{d}U(y),
\qquad
\|C_A\|_{\rm HS}^2=\frac{64N^2}{d}U(y).
\qquad}
\tag{14}
$$

These Hilbert--Schmidt estimates, rather than an operator-norm estimate on the curvature, are what keep the final error uniform in N.

For positive n-dimensional matrices S,T and c≥0, the scalar bound
$|\log\cosh(c\sqrt s)-\log\cosh(c\sqrt t)|\le c|\sqrt s-\sqrt t|$,
followed by the elementary eigenvalue estimate below and Hölder, gives

$$
\left|\operatorname{Tr}\varphi_c(S)-\operatorname{Tr}\varphi_c(T)\right|
\le c n^{3/4}\|S-T\|_{\rm HS}^{1/2},
\qquad \varphi_c(s)=\log\cosh(c\sqrt s).
\tag{15}
$$

For completeness, order the eigenvalues s_j,t_j in the same direction and choose corresponding orthonormal eigenbases e_j,f_k. The overlap matrix $w_{jk}=|\langle e_j,f_k\rangle|^2$ is doubly stochastic. Rearrangement gives $\operatorname{Tr}(ST)=\sum_{j,k}s_jt_kw_{jk}\le\sum_js_jt_j$, and hence
$\sum_j|s_j-t_j|^2\le\|S-T\|_{\rm HS}^2$.
Together with $|\sqrt{s_j}-\sqrt{t_j}|\le\sqrt{|s_j-t_j|}$ and Hölder, this proves (15) directly.

The needed trace subadditivity is also exact:

$$
\operatorname{Tr}\varphi_c(P+Q)
\le\operatorname{Tr}\varphi_c(P)+\operatorname{Tr}\varphi_c(Q)
\quad(P,Q\ge0).
\tag{16}
$$

Here is a finite-dimensional proof. The scalar function $\varphi_c$ is concave on $[0,\infty)$, with $\varphi_c(0)=0$: its derivative is $c\tanh(c\sqrt s)/(2\sqrt s)$, which decreases because $\tanh u/u$ decreases for u≥0, equivalently $\sinh(2u)\ge2u$. The derivative has its continuous limiting value at zero.

Scalar concavity implies trace concavity on Hermitian matrices. Indeed, in an eigenbasis of a convex combination, apply scalar Jensen first to its two diagonal entries and then to each diagonal entry's spectral weights; summing gives $\operatorname{Tr}\varphi_c(\lambda X+(1-\lambda)Y)\ge\lambda\operatorname{Tr}\varphi_c(X)+(1-\lambda)\operatorname{Tr}\varphi_c(Y)$.

Now set

$$
\mathcal B=
\begin{bmatrix}\sqrt P\\\sqrt Q\end{bmatrix}
\begin{bmatrix}\sqrt P&\sqrt Q\end{bmatrix},
\qquad J=\operatorname{diag}(I,-I).
$$

The nonzero spectrum of $\mathcal B$ is that of $P+Q$, while
$(\mathcal B+J\mathcal BJ)/2=\operatorname{diag}(P,Q)$.
Trace concavity, unitary invariance, and $\varphi_c(0)=0$ therefore give
$\operatorname{Tr}\varphi_c(P)+\operatorname{Tr}\varphi_c(Q)\ge\operatorname{Tr}\varphi_c(\mathcal B)=\operatorname{Tr}\varphi_c(P+Q)$, proving (16).

Since $D^*D=\Lambda$ and $\varphi_c(0)=0$, apply (16) to (12), then (15) to (12)--(14). With c=βδ, the result is

$$
\boxed{\qquad
\frac12\operatorname{Tr}\varphi_{\beta\delta}(A_y^2)
-\operatorname{Tr}\varphi_{\beta\delta}(L_y^*L_y)
\le C_*\beta U(y)^{1/4}.
\qquad}
\tag{17}
$$

Indeed the unperturbed terms are eight copies of $\operatorname{Tr}\varphi_c(\Lambda)$ on each side. The two error constants are exactly those in (6), because multiplication by δ cancels every power of N and d.

For the weakened oscillator stiffness in (9),

$$
\operatorname{Tr}(L_y^*L_y)=8\operatorname{Tr}\Lambda=16N|y|^2,
\qquad \delta\operatorname{Tr}\sqrt{L_y^*L_y}\le12|y|.
$$

Therefore (17) gives

$$
\frac12\operatorname{Tr}\varphi_{\beta\delta}(A_y^2)
-\operatorname{Tr}\varphi_{\beta\delta\sqrt{1-\varepsilon}}(L_y^*L_y)
\le\beta\bigl[C_*U(y)^{1/4}+12\varepsilon|y|\bigr].
\tag{18}
$$

For comparison, the same argument with square roots and the nuclear-norm triangle also yields the zero-point statement

$$
\delta\left[\operatorname{Tr}\sqrt{L_y^*L_y}
-\tfrac12\operatorname{Tr}|A_y|\right]\ge-C_*U(y)^{1/4}.
\tag{19}
$$

Equation (18) is stronger for the present purpose: it controls the finite-temperature functions, not just the ground energies.

## Gaussian-weighted Mehler estimate

Diagonalize $L_y^*L_y$ on the actual 9d-dimensional real bosonic space. Let its singular values be $\sigma_\ell\ge0$, including every zero, and put

$$
\omega_\ell=\sqrt{(1-\varepsilon)d/N}\,\sigma_\ell,
\qquad \theta_\ell=\beta h\omega_\ell
=\beta\delta\sqrt{1-\varepsilon}\,\sigma_\ell.
$$

In these coordinates the oscillator center is $-y_\ell/2$ in each positive-frequency direction. For one coordinate, its diagonal Mehler kernel is

$$
K_\ell(z,z)=
\left(\frac{\omega_\ell}{2\pi h\sinh(2\theta_\ell)}\right)^{1/2}
\exp\left[-p_\ell(z+y_\ell/2)^2\right],
\qquad p_\ell=\frac{\omega_\ell}{h}\tanh\theta_\ell.
\tag{20}
$$

At zero frequency this is the free diagonal kernel $(4\pi\beta h^2)^{-1/2}$. Dirichlet scalar heat-kernel domination bounds the oscillator trace on the local tube by the full-space diagonal kernel integrated over that tube.

For any γ>0, use $\mathbf1_{|z|<\eta}\le e^{\gamma\eta^2-\gamma|z|^2}$. The resulting one-dimensional Gaussian integral equals

$$
M_\ell(\gamma)
\exp\left[-\frac{\gamma p_\ell}{\gamma+p_\ell}\frac{y_\ell^2}{4}\right],
$$

$$
M_\ell(\gamma)=
\left[4\beta h^2\gamma\,
\frac{\sinh(2\theta_\ell)}{2\theta_\ell}
+4\sinh^2\theta_\ell\right]^{-1/2}.
\tag{21}
$$

The expression is continuous at zero frequency; it equals $(4\beta h^2\gamma)^{-1/2}$ there. Thus there is no inverse-small-frequency divergence and no discarded free direction. The affine-shift exponential is nonpositive in its exponent and can either be retained or bounded by one.

Choose $\gamma=(\beta h^2)^{-1}$. Since $\sinh(2\theta)/(2\theta)\ge1$,

$$
M_\ell(\gamma)\le\frac1{2\cosh\theta_\ell}
\quad\text{for every }\theta_\ell\ge0,
\tag{22}
$$

with equality at zero. Consequently

$$
\operatorname{Tr}e^{-\beta\mathscr H^{\rm osc}_{y,\varepsilon,\Omega}}
\le e^{\eta^2/(\beta h^2)}
\frac{\operatorname{Tr}_{\mathcal F}e^{-2\beta\Phi(y)}}
{\prod_{\ell=1}^{9d}2\cosh\theta_\ell}.
\tag{23}
$$

The exact fermion product (3), the 9d bosonic factors, and (18) imply

$$
\frac{\operatorname{Tr}_{\mathcal F}e^{-2\beta\Phi(y)}}
{\prod_{\ell=1}^{9d}2\cosh\theta_\ell}
\le2^{-d}\exp\{\beta[C_*U(y)^{1/4}+12\varepsilon|y|]\}.
\tag{24}
$$

Combining (11), (23), (24), and $\beta h^2=t/d$ proves (5).

## Commuting zero-mode count

At a commuting center, write its nine diagonal entries as points $a_p\in\mathbb R^9$. For each unordered color pair with $\Delta_{pq}=a_p-a_q\ne0$, the map $L_y$ has sixteen real transverse singular directions of frequency $|\Delta_{pq}|$, and two real longitudinal zero directions. Its full fermion spectrum supplies sixteen positive-frequency slots of that same frequency. Cartan directions supply 9(N−1) further bosonic zero coordinates.

If n_+ is the number of unordered pairs with nonzero gap, the exact counts are

$$
\#\text{positive bosonic frequencies}=16n_+,
\qquad q=9d-16n_+,
\qquad f_0=8d-16n_+.
\tag{25}
$$

Here q counts every longitudinal/gauge, Cartan, and additional collision zero coordinate; f_0 counts all fermion zero slots. For a regular commuting center,

$$
q=d+8(N-1),\qquad f_0=8(N-1).
$$

The unweighted full fast-oscillator trace at ε=0 has the pair factor
$\coth(\beta\delta|\Delta_{pq}|)^{16}$: ground energies cancel exactly, but thermal excitations remain. The Gaussian-localized estimate (22) handles these excitations uniformly through collisions. Its bosonic zero factors are each 1/2, while the fermion zero factors are each 2. The difference f_0−q=−d is exactly the factor 2^{-d} in (24). No gauge or Cartan free factor was silently omitted.

## Large-radius consequence and remaining interface

Suppose the center satisfies

$$
|y|\le R,\qquad U(y)\le C_U R^{-2}.
$$

Choose fixed positive τ,σ,e with σ<log 2, and set

$$
t=\tau/R,\qquad \eta^2=\sigma t,
\qquad \varepsilon=eR^{-3/2}.
\tag{26}
$$

For R sufficiently large, (5) becomes

$$
\boxed{\qquad
\operatorname{Tr}e^{-td\mathscr H_{\Omega_{y,\eta,M}}}
\le\exp\{-d[\log2-\sigma-C R^{-3/2}]\},
\qquad}
\tag{27}
$$

uniformly in N and in all such centers. The constant C depends only on the displayed fixed parameters and C_U. The four errors in (5) all have order dR^{-3/2}; in particular the stiffness loss and quartic remainder are balanced by ε. There is no commuting, stabilizer, spectral-gap, or observed-image low-energy premise.

This is a genuine quantum estimate for the actual local operator. It is not yet an application to the native physical domain. A translated tube is normally not gauge invariant; restricting a physical equivariant vector to it does not produce a physical Dirichlet vector. The covariant family (4) is suitable as input to an equivariant localization or bundle construction, but that construction must retain its overlap, orbit, IMS, and covering costs. A naive cover by balls of radius η can have an entropy much larger than the negative constant in (27). Orbit saturation is not free, and the longitudinal zero modes in (25) cannot be deleted by assertion.

If a native domain or another cutoff removes part of this tube, the local upper bound remains valid for the Dirichlet subdomain. It does not justify decomposing the full native heat trace into such local pieces without an additional localization inequality. If U(y) is not bounded by C_U/R², retain the explicit term td C_*U(y)^{1/4} in (5); no uniform large-R conclusion is then asserted.

The established new interface is therefore (5), proved through the affine identity (7), the finite-temperature curvature cancellation (18), and the zero-frequency-uniform Mehler factor (22). The remaining global step is a physical equivariant localization whose total cost is controlled at the same N² exponential scale.

## Quantified localization limitation

An ordinary Euclidean cover of a thick 9d-dimensional annulus of radius R by balls of Hilbert--Schmidt radius η has cardinality on the scale

$$
\exp\{9d\log(CR/\eta)\}.
\tag{28}
$$

At (26), its logarithm is $(27/2)d\log R+O(d)$. This is larger than the available negative constant $(\log2-\sigma)d$ in (27) for large R. Thus summing local trace bounds over a standard grid does not prove a global negative exponent.

There is also an independent mass-scale obstruction from scalar localization. Even the optimistic cost

$$
\frac{h^2(9d)}{\eta^2}=\frac{9h}{\eta^2}
$$

exceeds $m=hN^{-4/3}$ by the factor $9N^{4/3}/\eta^2$. Care is required about what η measures in this expression: it is the Gaussian coordinate width, not its total Hilbert--Schmidt radius.

For the actual Hilbert--Schmidt radius used in (4), a normalized translated compact profile has an even larger unavoidable cost. If $f\in H_0^1(B_{9d}(\eta))$ and $\|f\|_2=1$, integration by parts gives

$$
9d=-\int z\cdot\nabla|f|^2
\le2\eta\|\nabla f\|_2,
\qquad
\|\nabla f\|_2^2\ge\frac{(9d)^2}{4\eta^2}.
\tag{29}
$$

The continuous translated square partition $f_a(y)=f(y-a)$ has exact derivative-column norm $\int|\nabla f_a(y)|^2da=\|\nabla f\|_2^2$. Its scalar IMS cost is therefore at least

$$
\frac{h^2(9d)^2}{4\eta^2}=\frac{81}{4\eta^2}.
\tag{30}
$$

The same uncertainty bound holds for a Gaussian profile when η denotes its total second-moment radius. A product Gaussian of coordinate width η instead has radius of order η√(9d), which explains the weaker h²(9d)/η² scaling for that different convention.

These comparisons do not rule out using an already authorized actual source row, an equivariant observation, or another non-grid localization mechanism. They show exactly why a single negative local quantum heat exponent cannot simply be assembled into native mass exclusion by an ordinary scalar partition. Any proposed assembly must supply both its true radius convention and its full derivative, multiplicity, orbit, and covering budget.

## Provenance

The existing heat-interface helper supplied the local quantum proof, including the affine shift, the full zero-mode count, and the quantified assembly limitation. The finite trace inequalities are proved directly in (15)–(16); the Mehler kernel is used in its displayed normalization. All coefficients and the full Clifford module belong to this research unit. No other research unit, partner derivation, numerical spectral experiment, or independent audit of unchanged proofs supplies a premise of this note. The new conclusion is the local bound (5), not a global physical heat estimate or a solution of the exact positive-point question.

## Forward interface

The sixty-ninth batch proves a full-Fock low-color-rank perturbation bound, an actual native quantum Yukawa comparison retaining the original kinetic and quartic terms, and stability of the complete frozen oscillator ratio. Its time limitation is explicit; it does not complete the global localization of the local oscillator estimate. See the [new derivation](core-quantum-color-trimming.md).

## Seventieth-batch continuation

The seventieth batch proves an exact full oscillator majorization for spatial rank at most eight, an all-time pressure sign with one commuting direction, and an explicit frequency-time sign for arbitrary nine-direction tuples. The improved pressure enters the original local bound with every quartic and displacement error retained. General global assembly and favorable-center capture remain open. See the [triality comparison](core-triality-oscillator-majorization.md).
