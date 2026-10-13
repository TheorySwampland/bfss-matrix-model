# Nonlinear selected binary oscillator

## Result and scope

At the scalar binary axis, the frozen selected charge with its quadratic normal multiplier defines a confining nonlinear oscillator on every fast occupation. For the split $1+1$, a reflection grading protects a $256$-dimensional kernel. A direct min–max bound makes this kernel exact and gives a gap at sufficiently large separation:

$$
d^3\ge3528
\quad\Longrightarrow\quad
\dim\ker(E+\mathcal B_2)=256,
\qquad
(E+\mathcal B_2)^2\ge\frac d2(1-P_{\ker}).
\tag{1}
$$

The kernel is neutral under the residual $U(1)$. This theorem concerns the specified frozen selected oscillator, not the original rank-two Hamiltonian and not a growing-rank physical band. The slow derivative, reconstructed kinetic square, orbit term and physical connection have not been included in this model.

This twenty-eighth-batch side calculation preserves the completed delegated derivation, pending independent review. Its algebra uses the accepted selected charge and [binary normal column](binary-vacuum-correction.md). The actual enlarged-band theorem and its distinct physical scope are in [the interacting-band note](binary-interacting-band.md).

## Exact nonlinear square

Choose the accepted real spinor $v$ with $v^{\mathsf T}\gamma^ev=0$. The kinetic spinors $\gamma^rv$ and potential spinors $\gamma^{er}v$, $r\ne e$, are mutually orthogonal. Incorporating the scalar cross operator $K_e=dJ$ in the latter Clifford coordinates puts the linear charge in the form

$$
E=\alpha\cdot p+d\,\beta\cdot z,
\qquad \{\alpha_i,\alpha_j\}=\{\beta_i,\beta_j\}=\delta_{ij},
\qquad \{\alpha_i,\beta_j\}=0.
\tag{2}
$$

Write the quadratic slow-Clifford multiplier as $\mathcal B_2=\theta_s(b(z))$, with the sign of $b$ inherited from the physical selected charge. The scalar-axis family $D_t=E+t\mathcal B_2$ has the exact square

$$
\boxed{
D_t^2=H_0+tC(z)+t^2V_4(z),\qquad
C(z)=-i\sum_j\alpha_j\theta_s(\partial_jb),\qquad H_0=E^2.
}
\tag{3}
$$

The potential part of $E$ anticommutes with $\mathcal B_2$. The differentiated kinetic part gives the linear multiplier $C$. The selected-spinor four-form contribution to $\mathcal B_2^2$ vanishes by Jacobi, leaving

$$
\mathcal B_2^2=V_4,
\qquad V_4=\frac12\sum_{r<s}\|[z_r,z_s]\|^2,
\qquad \|\partial b\|_{\rm HS}^2=7N|z|^2.
\tag{4}
$$

For the coefficient matrix $L=\partial b$, the two Clifford factors give $\|C(z)\|\le\|L\|_*/2$. In particular $C$ has at most linear growth at every fixed rank. Since $V_4\ge0$, (3) implies a uniform oscillator lower bound for $t\in[0,1]$,

$$
D_t^2\ge c_d(p^2+|z|^2)-C_{d,N}.
\tag{5}
$$

The Hermitian polynomial Dirac operator $D_t$ is essentially self-adjoint on the compact smooth core. A deficiency-vector cutoff proof uses its constant bounded principal symbol: the commutator with a scalar cutoff is bounded by the cutoff gradient, independently of the polynomial multiplier. Equation (5) then gives compact resolvent.

The same compact core proves strong resolvent continuity in $t$. The uniform oscillator bound makes the resolvents and their adjoints collectively compact; their strong convergence therefore upgrades to norm convergence. This supplies the spectral-cluster continuity used below, without treating the quadratic multiplier as a small relatively bounded perturbation of $E$.

## Rank-two grading

For $n=m=1$, write $z=(x,y)$ with $x,y\in\mathbb R^8$. The selected quadratic multiplier is

$$
\mathcal B_2=-\sqrt2\,\theta_s\!\left(
\sum_{r<s}\gamma^{rs}v(x_ry_s-y_rx_s)\right).
\tag{6}
$$

Let $P_y$ reflect all eight $y$ coordinates. Let $N_{x,F}$ count the eight oscillator fermions associated with the $x$ kinetic/potential Clifford pairs in (2), with its phase chosen to be zero on the fast vacuum. Define

$$
G=P_y(-1)^{N_{x,F}}.
\tag{7}
$$

This is a self-adjoint involution. Fermion parity in the $x$ pairs negates both $x$ Clifford coefficients of $E$; reflection negates the $y$ coordinate and momentum terms. Reflection also negates (6), while the even fast Clifford factor commutes with every slow Clifford multiplier. Consequently

$$
\{G,D_t\}=0\qquad(0\le t\le1).
\tag{8}
$$

The unperturbed Gaussian is even in $y$ and has $N_{x,F}=0$. Thus every unperturbed slow vacuum has $G=+1$. The slow rank-two factor has dimension $256$, and

$$
\operatorname{ind}_G D_0=256.
\tag{9}
$$

Compact-resolvent continuity along $t$ preserves this index. Locally in $t$, choose a finite spectral interval about zero whose endpoints avoid the spectrum; norm-resolvent continuity preserves its finite spectral projection and the integer trace of $G$ on it. Nonzero eigenvalues pair with their negatives under $G$ and contribute zero trace. Hence the index equals the graded kernel dimension throughout the path, proving

$$
\dim\ker D_1\ge256.
\tag{10}
$$

The residual $U(1)$ rotation acts on $x+iy$ and its corresponding fast Clifford coordinates. The grading reverses that charge, so it preserves the neutral subspace. The entire unperturbed kernel is neutral. Repeating the same index argument on that reducing subspace gives a neutral kernel of dimension at least $256$.

## Explicit gap

For this split, $\|\partial b\|_{\rm HS}^2=14|z|^2$ and $\operatorname{rank}\partial b\le14$. Thus the nuclear-norm bound gives

$$
\|C(z)\|\le7|z|.
\tag{11}
$$

The bosonic oscillator satisfies $H_{\rm osc}\le H_0+8d$. For $0<\eta<1$, scalar square completion in (3) therefore gives

$$
D_t^2\ge(1-\eta)H_0-8\eta d
-\frac{49t^2}{2\eta d^2}.
\tag{12}
$$

The first $256$ eigenvalues of $H_0$ are zero and its next eigenvalue is $d$. Applying min–max and optimizing $9\eta d+49t^2/(2\eta d^2)$ yields, when the optimizing $\eta$ is less than one,

$$
\lambda_{257}(D_t^2)
\ge d-\frac{21\sqrt2|t|}{\sqrt d}.
\tag{13}
$$

At $d^3\ge3528$, this lower bound is at least $d/2$ for all $t\in[0,1]$. Equations (10) and (13) prove (1). The neutral lower count already exhausts the full kernel dimension, so every vector in the kernel is neutral.

## Larger child and physical limitation

For larger binary children, the same entrywise conjugation requires a compensating transpose action on the slow Clifford space. Transpose has

$$
a=\frac{n(n-1)+m(m-1)}2
\tag{14}
$$

negative slow color directions. When $a>0$, its slow Clifford lift has trace zero: it is a nonidentity Clifford word of degree $16a$. This particular reflection index is therefore zero outside the $1+1$ split. A zero index supplies neither kernel absence nor a growing-rank positive band theorem.

There is a separate physical obstruction to using this frozen model on broad noncommuting children. The slow curvature multiplier has a nonzero anticommutator with $\mathcal B_2$:

$$
\{D_s^{\rm pot},\mathcal B_2\}
=\sum_{ij,rs}(\gamma^{ij}v)^{\mathsf T}(\gamma^{rs}v)
\langle[b_i,b_j],[z_r,z_s]\rangle.
\tag{15}
$$

This term supplies the physical curvature pairing and cancels a four-form defect of the separately frozen selected charge. Its size on the fixed child tube can be $a_0^2d^2|z|^2$, independently of $N/d^3$. In addition, the missing-momentum derivative coefficient grows like the fast operator radius divided by $d$. Thus (1) cannot be inserted into the physical differential operator while omitting these terms.

## Scalar resummation candidate

A second side calculation supplies a normalizable scalar reference matching the static quartic correction, but does not compare it with the physical operator. With the scalar polynomial $\mathcal P_4$ from [the vacuum correction](binary-vacuum-correction.md), put

$$
Y_R(Z)=Z(I+Z^\dagger Z/R^2)^{-1/2},\qquad R=ad,
\qquad
W_{\rm sc}(z)=\frac d2|z|^2
+\frac{\mathcal P_4(Y_R(z))}{4d}-\frac N{8d^2}|z|^2.
\tag{16}
$$

The matrix contraction is applied to each transverse matrix. Hermitian dilation reduces its differential bounds to the scalar functional calculus $f_R(H)=RH(H^2+R^2)^{-1/2}$, whose resolvent representation is

$$
f_R(H)=\frac{2R}{\pi}\int_0^\infty H(H^2+R^2+s^2)^{-1}\,ds.
\tag{17}
$$

Resolvent differentiation gives $\|Df_R(H)[U]\|_2\le\|U\|_2$ and $\|D^2f_R(H)[U,V]\|_1\le4\|U\|_2\|V\|_2/(\pi R)$. Differentiating the finite collection of quartic trace words then bounds the Hessian of $\mathcal P_4(Y_R)$ by $CR^2$, independently of rank. Consequently

$$
\operatorname{Hess}W_{\rm sc}\ge d(1-Ca^2-N/(4d^3))I.
\tag{18}
$$

For fixed sufficiently small $a$ and $N/d^3$, $e^{-W_{\rm sc}}$ is therefore normalizable and defines a strongly convex scalar Witten reference. The scalar operator $L_0=\sum_j(\partial_j+\partial_jW_{\rm sc})^*(\partial_j+\partial_jW_{\rm sc})$ has this exact zero state. Its one-form partner is $L_0\otimes I+2\operatorname{Hess}W_{\rm sc}\ge cd$, so the factorization transfers the same lower bound to the positive spectrum of $L_0$. This proves the stated gap of order $d$ by the ordinary closed-form construction. The resummation repairs the nonnormalizability of direct quartic exponentiation, but its full comparison with the slow Clifford matrix and physical connection remains unproved. The exact scalar outer-sea construction in [the interacting-band note](binary-interacting-band.md#nonlinear-scalar-sea-scaffold) provides another reference with the same comparison problem. Neither scalar reference proves a physical spectral atom.
