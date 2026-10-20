# Threshold return finite certificate

Date: 2026-10-20. Batch: 064. Status: a constructive sufficient test for absence of a parent atom at a fixed positive child threshold, with an explicit finite approximation error and a physical inverse bound when the test succeeds. The test uses the actual bordered return and requires certified bounds for its fixed physical reference and source maps. Those model-dependent bounds and the finite matrix have not been evaluated here. Small computed singular values do not certify an atom or a reduced inverse after subtracting an unknown parent projection.

The unit [entry](../ENTRY.md) was read in full. This note uses the exact normalized return in [smooth opening return elimination](smooth-opening-return-elimination.md) and its critical realization and physical kernel identification in [SU(3) positive threshold endpoint](su3-positive-threshold-endpoint.md). It makes their compact approximation constructive at the threshold. It does not repeat an earlier numerical check or modify the physical reference.

## Exact input

Fix a positive child point energy $\tau$, its complete finite opening fiber $\mathcal F_\tau$, and one physical boundary branch of the actual reference inverse. Put

$$
T=-\frac{\Delta_y}{2},\qquad
r=\langle y\rangle,\qquad
X=L^2_{-1}(\mathbb R^9;\mathcal F_\tau),\qquad
Z=X\oplus\mathbb C^m.
\tag{1}
$$

Here $\|f\|_X=\|r^{-1}f\|_2$. The finite coordinate contains every reference column. At $z=\tau$, the exact endpoint return is

$$
\mathcal A=1+\mathcal K
=
\begin{pmatrix}
1+R_0(0)V&R_0(0)b\\
\ell&a
\end{pmatrix},
\qquad R_0(0)=T^{-1}.
\tag{2}
$$

Its coefficients retain the physical collar, massive normalization, finite Gram factor, reference feedback and finite coordinate. In particular, $a$ is not assumed invertible. The endpoint theorem gives

$$
\ker\mathcal A\simeq\ker(H_3-\tau)
\tag{3}
$$

through the exact physical reconstruction and extraction. This is the actual physical eigenspace, rather than a channel resonance space.

The coefficient bounds required below are numerical upper bounds

$$
\begin{aligned}
\|V\|_{X\to L^2_{3/2}}&\le C_V,&
\|b\|_{\mathbb C^m\to L^2_{7/4}}&\le C_b,\\
\|\ell\|_{X\to\mathbb C^m}&\le C_\ell,&
\|a-1\|_{\mathbb C^m\to\mathbb C^m}&\le C_a.
\end{aligned}
\tag{4}
$$

The free critical estimate, including its zero boundary value, supplies

$$
\|R_0(0)\|_{L^2_1\to X}\le c_*,
\qquad c_*=\frac1{\sqrt3}.
\tag{5}
$$

Consequently one usable bound for the full perturbation is

$$
\|\mathcal K\|\le C_{\mathcal K}:=
\left\|
\begin{pmatrix}
c_*C_V&c_*C_b\\
C_\ell&C_a
\end{pmatrix}
\right\|_{\mathbb C^2\to\mathbb C^2}.
\tag{6}
$$

All constants in (4) refer to the same fixed actual reference. Choosing an approximation radius later does not alter that reference or improve an unproved reference bound.

## Explicit Newton approximation

Let $S_8=|\mathbb S^8|=32\pi^4/105$ and

$$
c_9=\frac{2}{7S_8}.
\tag{7}
$$

The Newton kernel of $T$ is $c_9|y-y'|^{-7}$. The construction below applies to either $\sigma=3/2$ or $\sigma=7/4$, and to the full finite fiber without a dimension factor.

Choose $M\ge1$ and a scalar cutoff $0\le\xi_M\le1$, equal to one on $|y|\le M$ and zero on $|y|\ge2M$. Define the explicit integral

$$
J_\sigma(M)^2
:=
S_8\int_0^{2M}s^8(1+s^2)^{-\sigma}\,ds.
\tag{8}
$$

For $f\in L^2_\sigma$ with norm at most one, write $h=\xi_Mf$ and $u=R_0(0)h$. Then

$$
\|h\|_2\le1,\qquad
\int_{\mathbb R^9}\|h(y)\|_{\mathcal F_\tau}\,dy\le J_\sigma(M).
\tag{9}
$$

First, (5) gives the source cutoff error

$$
\|R_0(0)(1-\xi_M)f\|_X
\le c_*M^{1-\sigma}.
\tag{10}
$$

Next, take $N\ge4M$. On $|y|\ge N$, the Newton kernel and (9) imply

$$
\|u(y)\|_{\mathcal F_\tau}
\le c_9\,2^7|y|^{-7}J_\sigma(M).
\tag{11}
$$

Since $r^{-1}\le|y|^{-1}$, integration in nine dimensions gives

$$
\|{\bf1}_{\{|y|\ge N\}}r^{-1}u\|_2
\le
F_\sigma(M,N)
:=
c_9\,2^7\sqrt{\frac{S_8}{7}}\,
J_\sigma(M)N^{-7/2}.
\tag{12}
$$

The exponent is the square root of $\int_N^\infty s^{8-2-14}\,ds=N^{-7}/7$. The output weight is included in this calculation.

For a fully explicit local approximation bound, use the unitary Fourier transform. Its multiplier for $R_0(0)$ is $2|p|^{-2}$. Splitting at $|p|=1$ and using $\|\widehat h(p)\|\le(2\pi)^{-9/2}J_\sigma(M)$ gives

$$
\begin{aligned}
\|u\|_2&\le U_\sigma(M)
:=
2\sqrt{1+\frac{S_8J_\sigma(M)^2}{5(2\pi)^9}},\\
\|\nabla u\|_2&\le G_\sigma(M)
:=
2\sqrt{1+\frac{S_8J_\sigma(M)^2}{7(2\pi)^9}},\\
\|\Delta u\|_2&\le2.
\end{aligned}
\tag{13}
$$

The radial integrals in the low momentum parts are respectively $\int_0^1s^4\,ds=1/5$ and $\int_0^1s^6\,ds=1/7$. Thus (13) also proves the required global $H^2$ regularity for this compact source.

Choose a radial cutoff $\eta_N$ equal to one on the ball of radius $N$ and zero outside the ball of radius $2N$. For definiteness, on the annulus use

$$
\eta_N(y)=1-10t^3+15t^4-6t^5,
\qquad t=\frac{|y|-N}{N}\in[0,1].
\tag{14}
$$

This $C^2$ cutoff is sufficient here, and satisfies

$$
\|\nabla\eta_N\|_\infty\le\frac2N,
\qquad
\|\Delta\eta_N\|_\infty\le\frac{21}{N^2}.
\tag{15}
$$

Indeed its first derivative has maximum absolute value $15/8$, its second derivative has maximum absolute value $10/\sqrt3$, and the radial Laplacian contributes at most $8(15/8)=15$ on the annulus. Also

$$
\|\nabla r^{-1}\|_\infty\le1,\qquad
\|\Delta r^{-1}\|_\infty\le9.
\tag{16}
$$

For $v=\eta_Nr^{-1}u$, the product rule and (13)–(16) therefore yield

$$
\|\Delta v\|_2\le H_\sigma(M,N)
:=
2+2\left(1+\frac2N\right)G_\sigma(M)
+\left(9+\frac4N+\frac{21}{N^2}\right)U_\sigma(M).
\tag{17}
$$

Let $\Omega_N=(-2N,2N)^9$, and let $E_{N,\Lambda}$ be the $L^2$ orthogonal projection onto all Dirichlet eigenfunctions of $-\Delta$ on $\Omega_N$ with eigenvalue at most $\Lambda$, tensored with the complete fiber and extended by zero. Its scalar eigenvalues are explicitly

$$
\lambda_{\mathbf n}
=\left(\frac{\pi}{4N}\right)^2
\sum_{j=1}^9n_j^2,
\qquad \mathbf n\in\mathbb N^9.
\tag{18}
$$

The function $v$ belongs to $H^2(\Omega_N)\cap H^1_0(\Omega_N)$. Expanding in this basis gives

$$
\|(1-E_{N,\Lambda})v\|_2
\le\Lambda^{-1}\|\Delta v\|_2.
\tag{19}
$$

No approximation of an unknown physical eigenprojection is involved. Combining (10), (12) and (19), and using that $1-E_{N,\Lambda}$ is a contraction, proves

$$
\begin{aligned}
&\left\|(1-E_{N,\Lambda})r^{-1}R_0(0)\right\|_{L^2_\sigma\to L^2}
\le e_\sigma(M,N,\Lambda),\\
&e_\sigma(M,N,\Lambda)
:=
c_*M^{1-\sigma}
+F_\sigma(M,N)
+\frac{H_\sigma(M,N)}{\Lambda}.
\end{aligned}
\tag{20}
$$

For every prescribed positive error, choose $M$, then $N$, then $\Lambda$ large enough. Each number in (20) is an elementary expression or the one-dimensional integral (8). These are conservative bounds; optimizing the Fourier split is optional.

## Finite return test

The map $U:X\to L^2$, $Uf=r^{-1}f$, is unitary. Define the finite rank orthogonal projection on $Z$

$$
\Pi=
\begin{pmatrix}
U^{-1}E_{N,\Lambda}U&0\\
0&1_{\mathbb C^m}
\end{pmatrix},
\qquad
Q=1-\Pi.
\tag{21}
$$

In particular, all finite reference coordinates belong to $\operatorname{Ran}\Pi$. From (2), (4) and (20),

$$
\boxed{
\|Q\mathcal K\|\le
\varepsilon:=
\sqrt{
C_V^2e_{3/2}(M,N,\Lambda)^2
+C_b^2e_{7/4}(M,N,\Lambda)^2
}.
}
\tag{22}
$$

This is an operator norm estimate on the entire input space, including inputs outside $\operatorname{Ran}\Pi$. It is stronger than a bound on the residuals of the finitely many computed columns.

In an orthonormal basis of $\operatorname{Ran}\Pi$, suppose a finite matrix $\widetilde A$ has a certified enclosure

$$
\|\widetilde A-\Pi\mathcal A\Pi\|\le\eta.
\tag{23}
$$

A table of entrywise error bounds suffices if it is converted to an operator norm bound, for example by its Frobenius norm. Certifying (23) includes errors in every actual reference and source evaluation in the entries; it is not furnished by (22).

Assume

$$
\varepsilon<1,\qquad
\alpha:=1-\varepsilon,\qquad
d:=\eta+\frac{C_{\mathcal K}\varepsilon}{\alpha}.
\tag{24}
$$

The high block

$$
D_Q=Q\mathcal A Q=1_Q+Q\mathcal KQ
\tag{25}
$$

is invertible with $\|D_Q^{-1}\|\le\alpha^{-1}$. The exact finite Schur complement is

$$
S=\Pi\mathcal A\Pi-
\Pi\mathcal KQ\,D_Q^{-1}Q\mathcal K\Pi,
\qquad
\|S-\widetilde A\|\le d.
\tag{26}
$$

Thus a certified strict inequality

$$
\boxed{
\underline\sigma_{\min}(\widetilde A)>d
}
\tag{27}
$$

proves that the exact return is invertible and, by (3), that

$$
\boxed{\ker(H_3-\tau)=0.}
\tag{28}
$$

The underlined singular value in (27) denotes a rigorous lower bound, with rounding and matrix enclosure errors accounted for exactly once. No unknown parent projection occurs in the construction or hypothesis.

For an explicit inverse bound, put $s=\underline\sigma_{\min}(\widetilde A)-d>0$. The exact block factorization gives

$$
\boxed{
\|\mathcal A^{-1}\|
\le
B_{\mathcal A}:=
\left(1+\frac{C_{\mathcal K}}{\alpha}\right)
\left(1+\frac{\varepsilon}{\alpha}\right)
\max\left\{\frac1s,\frac1\alpha\right\}.
}
\tag{29}
$$

Indeed the two triangular factors have off-diagonal norms at most $C_{\mathcal K}/\alpha$ and $\varepsilon/\alpha$, and the diagonal inverse has norm at most $\max\{s^{-1},\alpha^{-1}\}$. Only the output approximation $Q\mathcal K$ was needed. A small unproved input tail $\mathcal KQ$ was not assumed.

If desired, (26) can be enclosed more sharply by evaluating its correction columns and using the convergent Neumann series for $D_Q^{-1}$. The error of a series stopped after power $j$ is at most $\varepsilon^{j+1}/\alpha$. Such an improvement requires certified operator or column residual estimates for that computation.

## Physical inverse consequence

Write the actual physical forcing and reconstruction from the endpoint theorem as

$$
\mathcal A(z)x=\mathcal F(z)g,\qquad
u=G_{\mathrm r}(z)g+\mathcal U(z)x.
\tag{30}
$$

Here $\mathcal F$ includes the free factor $R_0(z-\tau)$ in its opening component. Suppose numerical bounds on the fixed neighborhood are available:

$$
\begin{aligned}
\|\mathcal F(z)\|_{\mathcal H_1\to Z}&\le C_{\rm force},\\
\|\mathcal U(z)\|_{Z\to\mathcal H_{-1}}&\le C_{\rm rec},\\
\|G_{\mathrm r}(z)\|_{\mathcal H_1\to\mathcal H_{-1}}&\le C_{\rm ref}.
\end{aligned}
\tag{31}
$$

At the threshold boundary value, a successful test gives the full physical inverse estimate

$$
\|G(\tau\pm i0)\|_{\mathcal H_1\to\mathcal H_{-1}}
\le C_{\rm ref}+C_{\rm rec}B_{\mathcal A}C_{\rm force}.
\tag{32}
$$

The construction first gives (32) on the chosen branch. The opposite physical boundary has the same weighted operator norm by adjointness of the selfadjoint physical resolvent.

For a numerical neighborhood, additionally certify a modulus

$$
\|\mathcal A(z)-\mathcal A(\tau)\|
\le\omega_{\mathcal A}(|z-\tau|).
\tag{33}
$$

If $B_{\mathcal A}\omega_{\mathcal A}(\delta)<1$, then throughout that physical half-neighborhood

$$
\|\mathcal A(z)^{-1}\|
\le
\frac{B_{\mathcal A}}
{1-B_{\mathcal A}\omega_{\mathcal A}(\delta)}.
\tag{34}
$$

Using this expression instead of $B_{\mathcal A}$ in (32) gives the corresponding uniform bound on $\rho^{-1}(H_3-z)^{-1}\rho^{-1}$. At nonreal $z$, (30) is the exact physical resolvent identity. At real boundary points it is its continuous return construction. The reference, forcing and reconstruction bounds must cover the same neighborhood.

The endpoint theorem supplies qualitative norm continuity of the compact return. It does not by itself supply a numerical radius in (34). In particular, the Newton tail (12) is a zero-energy estimate and cannot be reused unchanged for a nonzero outgoing free wave.

## Free continuity modulus

The free part of (33) also admits an explicit bound. It is useful to state it separately from the still required reference coefficient modulus. With $J_\sigma$ as in (8), define

$$
\begin{aligned}
Y_\sigma(M)
&:=
4\sqrt{1+\frac{S_8J_\sigma(M)^2}{3(2\pi)^9}}
+4M\sqrt{1+\frac{S_8J_\sigma(M)^2}{5(2\pi)^9}},\\
W_\sigma(M)
&:=
\sqrt{U_\sigma(M)^2+Y_\sigma(M)^2}.
\end{aligned}
\tag{35}
$$

For $h=\xi_Mf$ as above, differentiating $2|p|^{-2}\widehat h(p)$ gives

$$
\|yR_0(0)h\|_2\le Y_\sigma(M),
\qquad
\|R_0(0)h\|_{L^2_1}\le W_\sigma(M).
\tag{36}
$$

For the first differentiated term use $4|p|^{-3}\widehat h$, whose low momentum radial integral is $1/3$. For the second use $2|p|^{-2}\nabla\widehat h$, with

$$
\|\nabla\widehat h\|_2=\|yh\|_2\le2M,
\qquad
\|\nabla\widehat h(p)\|\le(2\pi)^{-9/2}2M J_\sigma(M).
\tag{37}
$$

The second inequality refers to the Euclidean norm in momentum index and fiber together and follows directly from the integral of $yh$.

The compact-source resolvent identity and the uniform free critical bound give, for either closed physical half-plane,

$$
\begin{aligned}
&\|R_0(\zeta)-R_0(0)\|_{L^2_\sigma\to X}
\le\omega_\sigma(|\zeta|),\\
&\omega_\sigma(t)
:=
\inf_{M\ge1}
\left\{
2c_*M^{1-\sigma}
+tc_*W_\sigma(M)
\right\}.
\end{aligned}
\tag{38}
$$

This bound tends to zero as $t\downarrow0$: first choose $M$, then $t$. It does not assert norm continuity of $R_0:L^2_1\to X$.

For example, if $\omega_V,\omega_b,\omega_\ell,\omega_a$ bound the coefficient differences in the operator spaces of (4), then a usable modulus in (33) is the norm of the numerical $2$ by $2$ matrix

$$
\omega_{\mathcal A}(t)
\le
\left\|
\begin{pmatrix}
C_V\omega_{3/2}(t)+c_*\omega_V(t)&
C_b\omega_{7/4}(t)+c_*\omega_b(t)\\
\omega_\ell(t)&\omega_a(t)
\end{pmatrix}
\right\|.
\tag{39}
$$

In this formula $C_V,C_b$ can be their threshold bounds, because the decomposition is $(R_0(\zeta)-R_0(0))V(\tau)+R_0(\zeta)(V(z)-V(\tau))$, and likewise for $b$.

## What a failed test says

The exact reduction also gives a finite multiplicity upper bound. Under (24), if the singular values of $\widetilde A$ are known with enclosures, then

$$
\dim\ker(H_3-\tau)
=\dim\ker S
\le
\#\{j:\sigma_j(\widetilde A)\le d\}.
\tag{40}
$$

With interval singular values, count every interval whose lower endpoint is at most $d$. To prove (40), restrict $\widetilde A$ to $\ker S$: its norm there is at most $d$, so the singular-value min–max principle gives the bound.

For the actual BFSS parent, this upper bound has an additional consequence. The exact positive-energy $\mathrm{Cl}_{16}$ decomposition in [ordinary superspin threshold relation](ordinary-superspin-threshold-relation.md) implies that the complete physical multiplicity $q_\tau=\dim\ker(H_3-\tau)$ is a multiple of $256$. If $n_{\rm small}$ is the certified upper count in (40), then

$$
\boxed{
q_\tau\le256\left\lfloor\frac{n_{\rm small}}{256}\right\rfloor,
\qquad
n_{\rm small}\le255\ \Longrightarrow\ q_\tau=0.
}
\tag{41}
$$

Thus absence may already follow when the smallest-singular-value condition (27) fails. For a finite matrix of dimension at least $256$, a certified lower bound $\underline\sigma_{256}(\widetilde A)>d$, with singular values ordered increasingly, is sufficient. This uses the complete physical return and only the factor $256$; a larger factor involving a fixed superspin would require an exactly restricted physical return. The multiplicity argument alone does not furnish the quantitative inverse bound (29).

A small singular value does not give a nonzero kernel, an exact atom multiplicity, or a bound for the inverse on a complement to an unknown kernel. The test therefore supplies either strict absence, an upper bound, or no useful conclusion. A reduced physical inverse constant in the presence of a parent atom requires separate certified information about that atom and its physical weighted pairing.

Nor does a determinant winding of the real outgoing return automatically count embedded eigenvalues. The boundary family is only known to be norm continuous through the threshold; the radiation condition remains part of the exact kernel identification. A Hermitian part alone may have conservative zeros with nonzero radiation. The present construction makes no spectral-flow count across that continuum.

## Remaining physical input

The constructive statement has four independent numerical inputs.

* A specified actual reference $H_{\mathrm r}$ and certified weighted inverse bounds, including the form-source bounds used to construct $V,b,\ell,a$. The existing existence of a reference with no atom at $\tau$ does not assign numerical constants to an arbitrary finite-rank reference choice.
* Certified upper bounds (4) and, for a numerical neighborhood, the coefficient moduli in (39). These must include the inner collar and every retained finite coordinate.
* An enclosure (23) for the finite matrix of the same exact return, plus certified singular-value bounds. Finite matrix entry quadrature and the global operator estimate (22) are distinct requirements.
* The physical forcing and reconstruction bounds (31), if a physical resolvent constant rather than absence alone is needed.

The free approximation part (8)–(22) is explicit and independent of an unknown parent projection. Its finite basis may be very large; no complexity estimate or numerically feasible rank is asserted. This note has not evaluated the model-dependent inputs or established a successful inequality (27) for the BFSS Hamiltonian. It therefore does not settle the research question, but isolates a sufficient finite certificate and the exact physical constants still missing.
