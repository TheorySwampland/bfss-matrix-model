# Binary scalar momentum parity

Date: 2026-10-25. Batch: 101. The [entry](../ENTRY.md) was reread fully and the current fifth-order task inspected. This note closes the remaining scalar momentum classes through order $m^{-5}$ in the actual single positive-Gram Cartesian frame. Every Hermitian scalar Weyl term of odd total slow-momentum degree vanishes. In particular the possible cubic-momentum coefficient and scalar $B^4p$ coefficient are zero. The quadratic child–center block is odd in the child coordinate through this order, so its quadratic-child coefficient is also zero. A quartic-momentum term cannot occur before order $m^{-7}$.

The proof uses an antiunitary symmetry of the actual Hamiltonian and the covariance of the fixed graph frame. It does not infer these coefficients from a supersymmetric target or rerun the completed child, center-quadrupole or mixed metric coefficients.

## Actual antiunitary

Let $\theta_{\alpha A}$ be the 128 real Majorana generators of the full SU(3) model. There is an antiunitary $\mathcal K$ fixing every generator. For an explicit construction, use 64 complex fermion modes in the usual occupation basis, with real odd Majorana matrices and imaginary even Majorana matrices. Multiply ordinary complex conjugation by the product of all 64 even Majoranas, normalized to square one. Conjugation by that even product fixes the odd generators and reverses the even generators, compensating complex conjugation. Its square is one. The same construction applies separately to the 64 fast and 64 neutral Majoranas.

For a unit spatial vector $n$, put
$$
S_n=I-2nn^{\mathsf T}.
$$
Let $\mathcal U_n$ lift the real orthogonal spin action $\theta\mapsto\Gamma_n\theta$ on each color, and let $\mathcal P_n$ reflect the bosonic coordinates by $S_n$. The lift is real with respect to $\mathcal K$. It may be chosen separately on fast and neutral fermions, since each factor is even. Define
$$
\mathcal T_n=\mathcal P_n\mathcal U_n\mathcal K.
\tag{1}
$$
The gamma relation is
$$
\Gamma_n\Gamma(v)\Gamma_n=-\Gamma(S_nv).
\tag{2}
$$
The bosonic kinetic and quartic terms are invariant under the simultaneous reflection. The Yukawa multiplier is imaginary in the real-Majorana basis: complex conjugation reverses its sign, while (2) supplies the second sign. Consequently (1) is an exact antiunitary symmetry of the physical Hamiltonian. On the scalar coordinates and momenta it acts as
$$
b\longmapsto S_nb,\qquad p\longmapsto-S_np.
\tag{3}
$$
The bosonic and fermionic color generators both change sign. Thus their sum, and hence the physical Gauss kernel, is preserved. This includes the coarse off-block gauge action and the residual child Gauss condition.

## Constant action in the retained frame

Reflection intertwines the exact normal spaces: $L(S_nb)=S_nL(b)$ and $\Pi(S_nb)=S_n\Pi(b)S_n^{-1}$. The actual Kato isometry, the real density and the normal connection therefore transform covariantly. The quadratic fast Hamiltonian and its positive inverse have the same covariance.

There is no hidden base-dependent phase in passing to the accepted section. Let $I_0(b)$ be the actual quadratic Gaussian/determinant section. The transformed fast section $\mathcal T_n^{f}I_0(b)$ and $I_0(S_nb)$ span the same fast line. Both have exactly zero Berry connection, by the [determinant-line theorem](binary-determinant-flat-connection.md), together with the real normalized bosonic factor. If their ratio is $e^{i\varphi_n(b)}$, differentiating their zero connections gives $d\varphi_n=0$ on every connected common patch. Absorb this constant phase into the fast antiunitary. Then
$$
\mathcal T_n I_0(b)
=I_0(S_nb)\,\mathcal J_n^{N},
\tag{4}
$$
where $\mathcal J_n^{N}$ is the constant neutral spin lift of $\Gamma_n$ composed with real-Majorana conjugation. No extra reference-center vector is needed in (4).

The complementary inverse and every differential block have this covariance. The finite graph equation is solved recursively using the positive fast inverse, and the positive square root of its Gram matrix is unique. Both operations preserve (4). Hence the same constant neutral action intertwines the actual finite normalized effective operator. This statement applies to its formal coefficient expansion before source cutoffs; radial fast cutoffs, when used, preserve the reflection as well.

Let $h_0(b,p)$ denote the Clifford-scalar part of the Hermitian Weyl symbol. Equivalently it is the normalized full neutral trace. Orthogonal Majorana conjugation preserves Clifford grade, and the antiunitary conjugates the scalar trace. Since that scalar Weyl symbol is real, (3)–(4) imply
$$
h_0(S_nb,-S_np)=h_0(b,p).
\tag{5}
$$
This is the scalar symbol in the fixed Cartesian graph frame, not a statement in a new momentum-dependent frame.

For any given center, child and momentum tuple, choose $n$ perpendicular to
$$
C,\quad B^1,\quad B^2,\quad B^3,\qquad
p_C,\quad p_B^1,\quad p_B^2,\quad p_B^3.
\tag{6}
$$
These are eight spatial vectors in nine dimensions. Such an $n$ always exists, and it fixes every vector in (6). Substitution in (5) proves
$$
\boxed{h_0(b,-p)=h_0(b,p).}
\tag{7}
$$
For each use of (5), $n$ is fixed. Choosing one suitable $n$ for the pointwise symbol identity does not differentiate a momentum-dependent antiunitary. The constant-frame argument above is what makes that distinction legitimate.

## Cubic-momentum source

For clarity, the potentially nonzero order-five cubic sources can also be located before applying (7). Let
$$
D(p)=Q\nabla_pI_0=O(m^{-1}|p|),\qquad
R_f=H_f^{-1}Q=O(m^{-1}),\qquad
C_1(p)=-iD(p).
$$
The common scalar kinetic energy $T=|p|^2/2$ cancels from the zeroth Sylvester denominator. Its first commutator with the graph does not cancel individually. With $x=R_fD(p)$, the normalized graph expansion has cubic principal coefficient
$$
\begin{aligned}
\left[C_1^*R_f[T,R_fC_1]
+\frac12[C_1^*R_f^2C_1,T]\right]_{p^3}
&=\frac i2\left[
(\nabla_px)^*x-x^*\nabla_px
\right]\\
&=\operatorname{Im}\langle x,\nabla_px\rangle.
\end{aligned}
\tag{8}
$$
Its nominal size is $m^{-5}|p|^3$. The second term is the positive-Gram contribution, and is essential for Hermiticity.

There is also a direct quadratic complementary source
$$
C_2(p)=\frac12Q\bigl(p_a\,\delta G_{ab}\,p_b\bigr)I_0
=O(m^{-3}|p|^2).
$$
Its return with $C_1$ has the same nominal cubic order. It must be retained alongside (8), rather than omitted because the original Hamiltonian is second order.

The symmetry (1) gives a real structure along the joint direction $p$: choose $n$ from (6), and use (4). The covariant derivative, positive inverse and direct real metric source preserve that structure. Thus the scalar pairing in (8) is real, while the Hermitian cross of the real $C_2$ with the imaginary $C_1$ has zero scalar part. Equivalently both conclusions follow from (7). Therefore
$$
\boxed{[h_0]_{m^{-5}p^3}=0}
\tag{9}
$$
with all mixed center–child velocities retained. The ordinary lower derivatives and their Weyl terms are not separate cubic principal symbols.

The same exact symmetry removes every scalar linear-momentum source through the requested order, including a hypothetical $B^4p/m^5$ determinant term and the scalar traces of nonlinear, gauge and normalization connections. The determinant theorem alone would not cover the latter; (1)–(7) do. Matrix-valued neutral-Clifford connections are not scalar traces and are not set to zero by this argument.

## Quadratic block and momentum degree

Through order five, the scalar quadratic-momentum coefficient comes from the direct real quadratic-vacuum metric and its bare derivative return,
$$
K^{\mathrm{quad}}_{ab}
=\frac12\langle I_0,\delta G_{ab}I_0\rangle
-\operatorname{Re}\langle D_a,R_fD_b\rangle,
\tag{10}
$$
with their child Taylor jets. This formula retains the actual magnetic oscillator and the normal connection. Two nonlinear Yukawa corrections to this degree begin at order six; their single cross with the even bare derivative source is zero by fast fermion parity. A common neutral-Yukawa commutator differentiates the potential and lowers the momentum degree, so it does not supply another scalar quadratic symbol.

In the oriented complex off-block representation, the pseudoreal color antiunitary
$$
\Theta=(I_{\mathrm{spin}}\otimes i\sigma_2)\,\text{complex conjugation}
$$
maps the actual quadratic fiber at $(C,B)$ to that at $(C,-B)$. The real Gaussian metric has the same covariance. A child derivative changes sign and a center derivative does not; the real weighted pairings in (10) therefore give
$$
\boxed{
K_{CC}(C,-B)=K_{CC}(C,B),\quad
K_{BB}(C,-B)=K_{BB}(C,B),\quad
K_{CB}(C,-B)=-K_{CB}(C,B).
}
\tag{11}
$$
Thus the second child jet of the mixed block is zero. This proves the absence of a scalar $B^2p_Cp_B/m^5$ coefficient from its actual two sources. The known $B p_Cp_B/m^4$ coefficient is retained; the diagonal order-five jets are the already computed child metric and center quadrupole, not recalculated here.

Finally the source count rules out a hidden order-five quartic momentum. The leading derivative source is $m^{-1}p$ with graph $m^{-2}p$ and quadratic return $m^{-3}p^2$. Each additional common-$T$ commutator costs a slow derivative and a positive inverse, hence two inverse masses while adding one momentum. The first possible cubic is order five; the next quartic is order seven. The direct quadratic complement source is $m^{-3}p^2$, so its square after one positive inverse is likewise $m^{-7}p^4$. The leading graph Gram is $m^{-4}p^2$; its common kinetic anticommutator cancels, leaving the commutator already retained in (8). Hence
$$
\boxed{[h_0]_{m^{-5}p^4}=0,}
\tag{12}
$$
and no higher momentum degree occurs through order five.

Equations (7), (9), (11) and (12) close the scalar differential classes requested here. They do not remove any matrix-valued center connection or supply uncomputed higher-order coefficients. They also do not by themselves improve the full propagated remainder or prove a prepared-window, long-time or point-spectrum statement. The new symmetry and source closure await independent review.
