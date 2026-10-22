# Binary physical range quotient

Date: 2026-10-23. Batch: 079. Status: an exact finite physical source frame obtained by removing full Hamiltonian range columns from a complete polynomial-Gaussian capture space. A creation-operator inequality and a nilpotent lowering inverse give an explicit positive lower bound for the finite range Gram, without constructing its large matrix. The quotient retains the complete point-capture constant and converges strongly to the point projector as the Hermite cutoff grows. This is the newly approved physical source family; no identification with the original radial contact preparation is claimed.

The unit [ENTRY](../ENTRY.md) was read in full. The complete capture input is [physical Gaussian moment certificate](physical-gaussian-moment-certificate.md), with the physical $h=1$ normalization and capture context in [physical core Hermite capture](physical-core-hermite-capture.md). The new [numerical physical capture](su3-numerical-physical-capture.md), equations (24)--(27), now supplies explicit complete parameters on $[1/2,1]$, which transfer through the quotient without another loss. The full polynomial-Gaussian graph core is the one established in [source range capture](binary-source-range-capture.md#polynomial-gaussian-graph-core). No earlier moment or coefficient calculation was rerun.

## Physical space

For physical SU(3), use all $d=72$ bosonic Cartesian coordinates and the complete Clifford space of 128 Majoranas. Impose the color Gauss constraint and either retain all ordinary types or declare one exact invariant sector, such as $(\Lambda,C)=((6,6,6,0),-1)$. Every space and projector below uses the same choice. There is no fast-vacuum or finite Clifford truncation.

Keep the differential normalization

$$
H_h=-\frac{h^2}{2}\Delta+h^{-2}V_4(X)+V_F(X),
\qquad
V_4(X)=\frac12\sum_{i<j}\|[X_i,X_j]_{\mathbb R}\|_{\rm HS}^2,
\qquad
\|V_F(X)\|\le c_F|X|.
\tag{1}
$$

The physical $H_3$ normalization is $h=1$. For another $h$, the capture input must concern that actual $H_h$; no capture constant is transferred between normalizations without its scaling. The constant $c_F$ bounds the complete Yukawa multiplier.

Fix $\omega>0$ and the oscillator

$$
\mathcal L_\omega=\frac12(-\Delta+\omega^2|X|^2)
=\omega(\mathcal N+d/2),
\qquad
a_j=\frac{\sqrt\omega X_j+\omega^{-1/2}\partial_j}{\sqrt2},
\qquad [a_j,a_k^\dagger]=\delta_{jk}.
\tag{2}
$$

Let $\mathscr P_L$ be the physical polynomials of total degree at most $L$ multiplied by $e^{-\omega|X|^2/2}$, and write $\Pi_L$ for its orthogonal projector and $D_L=\dim\mathscr P_L$. The oscillator cutoff commutes with every imposed physical symmetry. Put $\mathscr P_j=\{0\}$ and $D_j=0$ for $j<0$.

For $L\ge4$, set $N=L-4$, let $G_N:\mathbb C^{D_N}\to\mathscr P_N$ be an orthonormal basis map, and define the full range column

$$
T_N(E)=(H_h-E)G_N:\mathbb C^{D_N}\longrightarrow\mathscr P_L.
\tag{3}
$$

The codomain statement follows from the polynomial differential expression. All output components through degree $N+4$ remain. Equation (3) is not a compressed power of $\Pi_NH_h\Pi_N$.

## Highest degree

Conjugating $H_h-E$ by the Gaussian gives a polynomial differential operator whose scalar multiplication term $h^{-2}V_4$ has degree increase four. The conjugated kinetic term raises polynomial degree by at most two, the Yukawa term by one, and the energy term by zero.

If a nonzero Clifford-valued polynomial $p$ has highest homogeneous part $p_n$, the degree-$n+4$ part of its image is therefore

$$
h^{-2}V_4p_n.
\tag{4}
$$

The scalar polynomial $V_4$ is not identically zero. Multiplication by it is injective on every polynomial component, so (4) cannot vanish. Consequently

$$
\boxed{
T_N(E)\text{ is injective for every real }E,
\qquad
\dim\operatorname{Ran}T_N(E)=D_N.
}
\tag{5}
$$

The argument applies before physical projection and hence to every invariant subspace. Since $H_h$ preserves that subspace, no subsequent projection removes the highest term.

## Creation lower bound

There is a quantitative version of (4) in the orthogonal Hermite grading. Expand the actual homogeneous quartic as

$$
V_4(x)=\sum_{|\alpha|=4}v_\alpha x^\alpha,
\qquad
\nu_4^2=\sum_{|\alpha|=4}\alpha!|v_\alpha|^2.
\tag{6}
$$

For any scalar polynomial $f$, repeated use of the canonical commutation relation gives the finite normal-order identity

$$
f(a^\dagger)^*f(a^\dagger)
=\sum_\alpha\frac1{\alpha!}
(\partial^\alpha f)(a^\dagger)
(\partial^\alpha f)(a^\dagger)^*.
\tag{7}
$$

Each summand on the right is positive. For homogeneous quartic $f=V_4$, the terms with $|\alpha|=4$ sum to $\nu_4^2I$. Thus the pure degree-$+4$ block

$$
Q=\frac1{4h^2\omega^2}V_4(a^\dagger)
\tag{8}
$$

satisfies, on every finite Hermite sum including all Clifford components,

$$
\boxed{
Q^*Q\ge s_4^2I,\qquad
s_4=\frac{\nu_4}{4h^2\omega^2}>0.
}
\tag{9}
$$

No minimum of the quartic on the real sphere is used. Its commuting valleys therefore do not invalidate this creation-operator bound.

A concrete SU(3) coefficient gives a numerical lower bound for $\nu_4$ without a moment calculation. Complete the two Hilbert-Schmidt orthonormal Hermitian matrices

$$
T=\frac{\operatorname{diag}(1,-1,0)}{\sqrt2},
\qquad
S=\frac{E_{12}+E_{21}}{\sqrt2}
\tag{10}
$$

to a color basis. They have $\|[T,S]_{\mathbb R}\|_{\rm HS}^2=2$. On the two-coordinate plane $X_1=xT$, $X_2=yS$, with all other coordinates zero, the potential in (1) is exactly $x^2y^2$. Its coefficient contributes $2!2!=4$ to (6). Hence

$$
\boxed{
\nu_4\ge2,\qquad
s_4\ge s_0:=\frac1{2h^2\omega^2}.
}
\tag{11}
$$

The coefficient norm in (6) is invariant under real orthogonal coordinate changes, so this choice of basis entails no restriction on the physical coordinate basis.

## Explicit remainder bound

Write

$$
H_h-E=Q+R_E.
\tag{12}
$$

Every quartic word other than the four-creation word contains an annihilation operator, so its Hermite degree increase is at most two. The kinetic, Yukawa, and scalar energy terms also raise degree by at most two. Therefore

$$
R_E\mathscr P_j\subseteq\mathscr P_{j+2}.
\tag{13}
$$

To bound its norm, set

$$
b_N=2N+d,\qquad
Z_N=\sqrt{b_N(b_N+2)(b_N+4)(b_N+6)}.
\tag{14}
$$

For a vector $u\in\mathscr P_N$, the oscillator form gives

$$
\sum_i\|X_i u\|^2\le\frac{b_N}{\omega}\|u\|^2,
\qquad
\sum_i\|\partial_i u\|^2\le\omega b_N\|u\|^2.
\tag{15}
$$

Each coordinate or derivative raises polynomial degree by at most one. Apply (15) successively to the coordinate products, summing all ordered multi-indices. Since the coordinates commute,

$$
\begin{aligned}
\||X|^4u\|^2
&=\sum_{i_1,\ldots,i_4}
\|X_{i_1}X_{i_2}X_{i_3}X_{i_4}u\|^2
\le\frac{Z_N^2}{\omega^4}\|u\|^2,\\
\|\Delta u\|^2
&=\sum_{i,j}\|\partial_i\partial_j u\|^2
\le\omega^2b_N(b_N+2)\|u\|^2.
\end{aligned}
\tag{16}
$$

The second equality follows either by integration by parts or by the Fourier transform. This derivation uses polynomial coordinate products; it does not treat multiplication by $|X|$ as a Hermite degree-raising polynomial. The radius here is $|X|$, not the inhomogeneous capture weight $\sqrt{1+|X|^2}$.

For Hermitian matrices, diagonalizing one factor gives
$\|[A,B]\|_{\rm HS}^2\le2\|A\|_{\rm HS}^2\|B\|_{\rm HS}^2$.
The potential in (1) consequently obeys

$$
0\le V_4(X)
\le\sum_{i<j}\|X_i\|_{\rm HS}^2\|X_j\|_{\rm HS}^2
\le\frac12|X|^4.
\tag{17}
$$

For an input of exact Hermite degree $j$, $Qu_j$ is the degree-$j+4$ projection of $h^{-2}V_4u_j$. These output degrees are orthogonal as $j$ varies. Equations (16)--(17) therefore imply

$$
\|h^{-2}V_4\Pi_N\|\le\frac{Z_N}{2h^2\omega^2},
\qquad
\|Q\Pi_N\|\le\frac{Z_N}{2h^2\omega^2},
\qquad
\|(h^{-2}V_4-Q)\Pi_N\|
\le\frac{Z_N}{h^2\omega^2}.
\tag{18}
$$

Combining the actual kinetic and Yukawa bounds with (18) gives the fully explicit estimate

$$
\boxed{
\|R_E\Pi_N\|\le r_N(E):=
\frac{h^2\omega}{2}\sqrt{b_N(b_N+2)}
+\frac{Z_N}{h^2\omega^2}
+c_F\sqrt{\frac{b_N}{\omega}}
+|E|.
}
\tag{19}
$$

The bound depends only on $N,d,h,\omega,E$ and the declared full Yukawa constant. It requires no range Gram matrix.

For the full physical SU(3) normalization of [explicit binary potential comparison](su3-explicit-binary-potential-comparison.md), one may take $c_F=28$. Here is the explicit coefficient bound, without forming the Clifford representation matrix. The real antisymmetric $128\times128$ Majorana coefficient matrix $M_X$ has

$$
\|M_X\|_{\rm HS}^2=96|X|^2,\qquad
\|V_F(X)\|
\le\frac14\|M_X\|_1
\le\frac14\sqrt{128}\,\|M_X\|_{\rm HS}
=16\sqrt3\,|X|<28|X|.
\tag{19a}
$$

The first identity follows from the Hilbert-Schmidt-unit color convention $\sum_{a,b}f_{cab}f_{dab}=6\delta_{cd}$ and $\operatorname{tr}(\gamma_i\gamma_j)=16\delta_{ij}$. The factor $1/4$ follows by diagonalizing the real antisymmetric coefficient matrix in the normalized Majorana convention $\{\Gamma_a,\Gamma_b\}=2\delta_{ab}$. All 128 Majoranas are retained. The earlier localized estimate $168R$ is $28$ times a bound $|X|\le6R$ and is not used as a global normalization.

Thus for the physical $h=1$ operator, the explicit input to (23) is

$$
s_0=\frac1{2\omega^2},\qquad
r_N(E)=\frac{\omega}{2}\sqrt{b_N(b_N+2)}
+\frac{Z_N}{\omega^2}
+28\sqrt{\frac{b_N}{\omega}}
+|E|,
\qquad d=72.
\tag{19b}
$$

## Nilpotent inverse

The homogeneous block $Q:\mathscr H_j\to\mathscr H_{j+4}$ is injective with lower bound $s_0$, where $\mathscr H_j$ denotes exact physical Hermite degree $j$. Let $\mathcal J$ be its blockwise Moore-Penrose left inverse, zero on the orthogonal complement of each block range and on degrees below four. Then

$$
\mathcal JQ=I,\qquad
\|\mathcal J\|\le s_0^{-1},
\qquad
\mathcal J\mathscr P_j\subseteq\mathscr P_{j-4}.
\tag{20}
$$

This is a bounded direct sum of finite block inverses. The scalar invariant $Q$ and its block inverse preserve all declared physical symmetries.

Set $K_E=\mathcal JR_E$. Equations (13) and (20) give

$$
K_E\mathscr P_j\subseteq\mathscr P_{j-2},
\qquad
K_E^{m+1}\Pi_N=0,
\qquad
m=\lfloor N/2\rfloor.
\tag{21}
$$

Thus an exact left inverse on $\mathscr P_N$ is the finite geometric series

$$
\mathcal S_N(E)=\sum_{j=0}^{m}(-K_E)^j\mathcal J,
\qquad
\mathcal S_N(E)(H_h-E)u=u
\quad (u\in\mathscr P_N).
\tag{22}
$$

No infinite Neumann-series convergence or smallness assumption on $K_E$ is required. From (19)--(22),

$$
\boxed{
\begin{aligned}
\|(H_h-E)u\|&\ge\gamma_N(E)\|u\|,
\quad u\in\mathscr P_N,\\
\gamma_N(E)
&=\frac{s_0}
{\displaystyle\sum_{j=0}^{\lfloor N/2\rfloor}
\left(\frac{r_N(E)}{s_0}\right)^j},\\
T_N(E)^*T_N(E)&\ge\gamma_N(E)^2I_{D_N}.
\end{aligned}
}
\tag{23}
$$

All constants are explicit in (11), (14), and (19). A uniform bound over a fixed compact energy interval follows by replacing $|E|$ in (19) with its maximum on that interval. For $N=0$ or $1$, the denominator in (23) is one.

The bound is generally small. At fixed $h,\omega,d,c_F,E$, the displayed $r_N$ grows quadratically with $N$, and the series has order $N/2$. It is a finite conditioning guarantee, not a useful large-degree spectral gap. Indeed a positive degree-independent bound is impossible whenever $E\in\sigma(H_h)$: the polynomial-Gaussian graph core would extend such a bound to all of $D(H_h)$, contradicting $\inf_{\|u\|=1}\|(H_h-E)u\|=0$. Highest-degree injectivity and deterioration of the finite minimum singular value are therefore compatible.

## Quotient source

Define the exact range and quotient projectors

$$
\begin{aligned}
\mathscr R_L(E)&=(H_h-E)\mathscr P_{L-4},\\
\Pi_{\mathscr R,L}(E)
&=T_{L-4}(E)
\bigl[T_{L-4}(E)^*T_{L-4}(E)\bigr]^{-1}
T_{L-4}(E)^*,\\
\Pi_{\mathscr B,L}(E)&=\Pi_L-\Pi_{\mathscr R,L}(E).
\end{aligned}
\tag{24}
$$

The inverse in (24) exists by (23), and the range lies inside $\mathscr P_L$. Hence $\Pi_{\mathscr B,L}$ is the orthogonal projector onto

$$
\boxed{
\mathscr B_L(E)=\mathscr P_L\ominus(H_h-E)\mathscr P_{L-4},
\qquad
\dim\mathscr B_L(E)=D_L-D_{L-4}.
}
\tag{25}
$$

Let $B_L(E)$ be any orthonormal basis map for this space. Its columns are genuine physical polynomial Gaussians of degree at most $L$. For $L<4$, use $\mathscr B_L=\mathscr P_L$ directly.

Let $P_E=\mathbf1_{\{E\}}(H_h)$ in the declared physical space. Self-adjointness and the actual range identity give

$$
P_ET_N(E)=0,\qquad
P_E\Pi_{\mathscr R,L}(E)=0.
\tag{26}
$$

Therefore the entire point-capture matrix is preserved exactly:

$$
\boxed{
P_EB_L(E)B_L(E)^*P_E
=P_E\Pi_{\mathscr B,L}(E)P_E
=P_E\Pi_LP_E.
}
\tag{27}
$$

In particular, any admitted complete-frame estimate
$P_E\Pi_LP_E\ge\kappa P_E$ transfers to the new source with the same $\kappa$ and no loss. Neither a numerical $\kappa$ nor a numerical capture degree $L$ is supplied by the present range argument. If the frame is restricted to an ordinary type, (27) is a statement only in that exact type.

The reduction in (25) removes exact point-null range columns. It does not infer positivity of an outgoing or radiative observation matrix.

## Strong limit

At fixed $E,h,\omega$, the spaces $\mathscr R_L(E)$ increase with $L$. The complete polynomial-Gaussian graph core implies

$$
\overline{\bigcup_L\mathscr R_L(E)}
=\overline{\operatorname{Ran}(H_h-E)}
=(\ker(H_h-E))^\perp.
\tag{28}
$$

Since $\Pi_L\to I$ strongly,

$$
\boxed{
\Pi_{\mathscr R,L}(E)\longrightarrow I-P_E,
\qquad
\Pi_{\mathscr B,L}(E)\longrightarrow P_E
\quad\text{strongly}.
}
\tag{29}
$$

This supplies no convergence rate or operator-norm convergence. For example, when $P_E$ has finite rank and $\dim\mathscr B_L(E)>\operatorname{rank}P_E$, the quotient space contains a unit vector orthogonal to the point space, so $\|\Pi_{\mathscr B,L}(E)-P_E\|\ge1$.

The new concrete inputs are the matrix-free range-Gram lower bound (23), the exact quotient dimension (25), and the lossless capture identity (27). They apply to the newly approved full physical source construction and do not establish coverage or radiative positivity for the earlier radial contact family.
