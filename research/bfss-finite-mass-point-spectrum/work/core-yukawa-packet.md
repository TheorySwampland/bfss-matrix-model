# Yukawa and scalar polynomial image of a true low packet

The forty-first-batch [correlated Yukawa column](core-yukawa-mass-image.md) and [actual scalar force](core-force-packet.md) improve the true full-packet polynomial-image error below from $O(h^{3/2})$ to $O(h^{7/4})$. Every fixed mixed image now has mass-order form energy and fixed-enlargement capture. The present derivation remains a valid weaker input.

The fortieth-batch [joint multiplier constraint](core-packet-constraint.md) uses the image theorem below in an exact same-charge pairing. It proves $\|p(V,f)(f+2x^3V)\Pi_\eta\|\le C_{p,E_0}(\eta+h^{3/2})^{1/4}$ for every fixed polynomial on the true full packet. Separate centered-charge norms and the coupled angular count remain open.

## Result

The complete physical Dirichlet low spectral packet is stable, in form energy below the radial scale, under every fixed polynomial in the scalar angular potential and the angular Yukawa multiplier. This is a statement about the true full Hamiltonian on a fixed natural ball or annulus, without an angular compression.

Use the normalization of [Full angular image](core-full-image.md), but return to Cartesian coordinates $y=X/\mathfrak s_N$, with $x=|y|$ and $\omega=y/x$. Put

$$
\begin{gathered}
d=N^2-1,\quad D=9d,\quad h=d^{-1},\quad
V(\omega)=\frac dN v(\omega),\quad
f(\omega)=\frac{F(\omega)}{\sqrt{Nd}},\\
L=\frac{2\mathfrak s_N^2}{d^2}H_D
=-h^2\Delta_y+2xf+2x^4V,\qquad
\Pi_\varepsilon=\mathbf1_{[0,\varepsilon]}(L),\qquad
\varepsilon\le C_0h^{5/3}.
\end{gathered}
\tag{1}
$$

The domain is either $x<\rho$ or $\rho_-<x<\rho_+$, with fixed positive radii. It has the physical gauge constraint, all Spin(9) types and both fermion parities. The form of $L$ is denoted $q_L$.

For each fixed polynomial $p(s,t)$ with real coefficients,

$$
\boxed{
\|L^{1/2}p(V,f)\Pi_\varepsilon\|^2
\le C_p\left(\varepsilon+\frac1{Nd}+h^{3/2}\right)
\le C'_ph^{3/2}=o(h).
}
\tag{2}
$$

The two multipliers $V$ and $f$ commute. A polynomial with complex coefficients follows by separating its real and imaginary parts and changing the constant. The polynomial and its degree are fixed independently of rank. The proof uses the actual full-packet scalar moments from [Scalar image](core-scalar-image.md), together with the small full fermionic commutator row proved below.

The moment input is uniform for every normalized cutoff $0\le\eta\le E_0$, with $E_0$ fixed. The same proof therefore gives the more general bound

$$
\|L^{1/2}p(V,f)\mathbf1_{[0,\eta]}(L)\|^2
\le C_{p,E_0}(\eta+h^{3/2}).
\tag{2a}
$$

Thus polynomial images have form energy $o(h)$ whenever their true spectral input cutoff is $o(h)$, including the larger cutoff used below. The mass-window specialization in (2) is the one used in this batch's comparison.

In particular, for every $\tau>0$,

$$
\boxed{
\|\mathbf1_{(\tau,\infty)}(L)p(V,f)\Pi_\varepsilon\|
\le C_p\sqrt{\frac{\varepsilon+h^{3/2}}{\tau}}.
}
\tag{3}
$$

Taking $\tau=h^{5/4}$ gives an $O_p(h^{1/8})$ norm tail. This is a wider spectral window than the original mass window. Neither invariance at energy $\varepsilon$ nor a bound on its dimension is asserted. These are direct thirty-ninth-batch derivations, pending independent review.

## Full coefficient commutator

Write $F(\omega)=\sum_{j=1}^D\omega_jF_j$, where $j=(I,a)$. In the CAR convention $\{\psi_r,\psi_s\}=\delta_{rs}$, use

$$
F_j=\mathcal J(A_j),\qquad
A_j=\Gamma^I\otimes A_a,\qquad
\mathcal J(M)=-\frac i2\psi^{\mathsf T}M\psi.
\tag{4}
$$

Each $M$ here is real skew. Orthogonal reduction to two-dimensional skew blocks proves

$$
\|\mathcal J(M)\|\le\frac14\|M\|_1,
\qquad
[\mathcal J(M),\mathcal J(K)]=-i\mathcal J([M,K]),
\tag{5}
$$

with the displayed convention for $\mathcal J$. With the trace-orthonormal color basis and adjoint Casimir $2N$,

$$
\operatorname{Tr}(A_j^{\mathsf T}A_k)=32N\delta_{jk},
\qquad
\|A(\omega)\|_{\rm HS}^2=32N,
\quad A(\omega)=\sum_j\omega_jA_j.
\tag{6}
$$

The trace-norm product inequality gives, for every $\omega$ and $j$,

$$
\begin{aligned}
\|[F(\omega),F_j]\|
&\le\frac14\|[A(\omega),A_j]\|_1\\
&\le\frac12\|A(\omega)\|_{\rm HS}\|A_j\|_{\rm HS}
=16N.
\end{aligned}
\tag{7}
$$

Let $f_j=F_j/\sqrt{Nd}$. The [complete Yukawa coefficient row](core-low-degree-yukawa.md) supplies $\sum_j f_j^2\le240I$. The tangent derivative of $f$ is $\nabla_{S,j}f=f_j-\omega_jf$, so

$$
\begin{gathered}
\sum_j(\nabla_{S,j}f)^*(\nabla_{S,j}f)
=\sum_jf_j^2-f^2\le240I,\\
[f,\nabla_{S,j}f]=[f,f_j],\qquad
\left\|\bigl([f,\nabla_{S,j}f]u\bigr)_j\right\|
\le\frac{48}{\sqrt d}\|u\|.
\end{gathered}
\tag{8}
$$

For the last inequality, use (7), divide by $Nd$, square and sum the $9d$ coefficient norms. The sum contains the full fermion module; it uses no fermion trace, singlet assumption or angular-degree bound. The gain $d^{-1/2}$ would be lost if the two factors in the commutator were estimated separately as operators on that module.

For $g=f^m$, $m\ge1$ fixed, the Leibniz identity and $\|f\|\le4\sqrt2$ give

$$
\|g\|\le C_m,\qquad
\|((\nabla_{S,j}g)u)_j\|\le C_m\|u\|,\qquad
\|([g,\nabla_{S,j}g]u)_j\|
\le C_m\sqrt h\|u\|.
\tag{9}
$$

Indeed $[f^m,\nabla f^m]$ is a sum of $m^2$ terms of the form $f^a[f,\nabla f]f^b$. Left multiplication is uniformly bounded and each right multiplier is independent of the tangent index, so (8) bounds each complete column. Cartesian derivatives add the factor $x^{-1}$.

## Matrix multiplier identity

For a Hermitian matrix multiplier $g$ commuting pointwise with $2xf+2x^4V$, integration by parts gives

$$
\begin{aligned}
q_L[gu]
={}&\operatorname{Re}\langle g^2u,Lu\rangle
+h^2\sum_j\|(\partial_jg)u\|^2\\
&+h^2\operatorname{Re}\sum_j
\langle\partial_ju,[g,\partial_jg]u\rangle.
\end{aligned}
\tag{10}
$$

The last line is essential: scalar IMS alone is not the correct identity for $g=f$. The equality follows by expanding $\partial_j(gu)$ and $\partial_j(g^2u)$, before estimating any term.

For a unit vector $u\in\operatorname{Ran}\Pi_\varepsilon$, the spectral term is bounded uniformly by

$$
|\langle g^2u,Lu\rangle|
=|\langle u,\Pi_\varepsilon g^2\Pi_\varepsilon L\Pi_\varepsilon u\rangle|
\le\varepsilon\|g\Pi_\varepsilon\|^2.
\tag{11}
$$

This uses the norm of the compressed multiplier. It does not replace the right side by the generally unjustified pointwise expression $\varepsilon\|gu\|^2$ for each $u$.

Because $V\ge0$, $\|f\|\le4\sqrt2$ and $x$ is bounded above,

$$
h^2\|\nabla_yu\|^2\le q_L[u]+C\|u\|^2\le C.
\tag{12}
$$

On an annulus $x^{-1}$ is bounded. On a ball, the Cartesian Hardy inequality and

$$
h^2\frac{(D-2)^2}{4}=\frac{(9-2h)^2}{4}\ge c>0
\tag{13}
$$

give $\|x^{-1}u\|\le C$. Equations (9)--(13), with $g=f^m$, yield

$$
q_L[f^mu]
\le C_m\varepsilon+C_mh^2\|x^{-1}u\|^2
+C_mh^{3/2}\|h\nabla_yu\|\|x^{-1}u\|
\le C_m(\varepsilon+h^{3/2}).
\tag{14}
$$

This already extends the preceding retained-image theorem to the actual full ball and annulus spectrum.

## Mixed scalar and Yukawa polynomial

The full-packet moment theorem in [Scalar image](core-scalar-image.md) states, for every fixed nonnegative integer $k$,

$$
\|V^k\Pi_\varepsilon\|\le C_k,
\qquad
\|x^{-1}V^k\Pi_\varepsilon\|\le C_k.
\tag{15}
$$

For the ball, the second estimate uses actual exponentially small observation in the forbidden inner ball and localized Hardy, before multiplying by the polynomial upper bound $V\le4d/(9N)$. Its scope includes the entire true low packet. Fractional nonnegative powers follow from $V^a\le1+V^k$ for a larger integer $k$.

Take $g=V^kf^m$, with $k,m\ge0$ fixed. Its scalar factor commutes with all fermion coefficients, and hence

$$
[g,\nabla_Sg]=V^{2k}[f^m,\nabla_Sf^m].
\tag{16}
$$

The accepted force inequality gives

$$
|\nabla_S V^k|^2
\le8k^2\frac dN V^{2k-1}
\quad(k\ge1).
\tag{17}
$$

For $k=0$ this scalar derivative vanishes. By (9), (15) and (17),

$$
\begin{aligned}
\|g\Pi_\varepsilon\|&\le C_{k,m},\\
h^2\sum_j\|(\partial_jg)u\|^2
&\le C_{k,m}\left(h^2+\frac1{Nd}\right),\\
h^2\left|\sum_j\langle\partial_ju,[g,\partial_jg]u\rangle\right|
&\le C_{k,m}h^{3/2}
\|h\nabla_yu\|\|x^{-1}V^{2k}u\|
\le C_{k,m}h^{3/2}.
\end{aligned}
\tag{18}
$$

Inserting these bounds into (10)--(11) proves (2) for monomials. The triangle inequality for $L^{1/2}$ proves it for every fixed polynomial. Nonnegativity of $L$ gives (3).

## Domain and scope

At each fixed rank, $V$ and $f$ are bounded angular multipliers, smooth on the punctured ball. Their Cartesian derivatives are bounded by rank-dependent constants times $x^{-1}$. Hardy therefore makes each fixed polynomial a multiplier of the physical Dirichlet form domain. Radial approximation away from the origin proves (10) on the ball; Hardy and form closure remove that approximation. On an annulus there is no origin issue. The multipliers commute with combined gauge transformations and preserve the zero boundary trace.

No outgoing component has been projected away in (2), and the Hamiltonian used for the input and output is the same full Dirichlet realization. The theorem differs from an assertion about an arbitrary low vector of an angularly compressed Hamiltonian: such a vector does not satisfy the spectral step (11) for $L$. The separate retained scalar-image estimate keeps that distinction explicit.

The image energy is $O(h^{3/2})$, while the original mass window has energy $O(h^{5/3})$. A fixed collection of these images can be captured in a larger window by (3), but this does not control the rank of the original window, prove a centered kinetic or potential norm estimate, or furnish an exact positive BFSS eigenvalue. Degrees growing with rank and arbitrary joint spectral characteristic functions are outside the theorem.
