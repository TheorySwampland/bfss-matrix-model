# Effective fermion reflection obstruction

The accepted rank-two result already proves

\[
\Theta_a(g)=\operatorname{Tr}_{\mathcal F}(U(g)e^{aC})>0
\qquad(a>0,\ g\in SU(2)),
\tag{1}
\]

and consequently \(z_j(a)\le(2j+1)z_0(a)\). This is the exact polynomial certificate in [the earlier effective-character calculation, equations (23)–(24)](../../bfss-low-temperature-energy/work/twisted-character-positivity.md#exact-effective-character-test); it is not recomputed here.

The natural reflection-positivity route to extending (1) fails. For the actual nine-direction effective operator \(C=\sum_{I,a}B_{Ia}^2\), its coupling kernel between the two eigenspaces of \(\Gamma^9\) has an exact eigenvalue \(-16n\) at every color rank \(n\ge2\), even after including the positive contribution from \(C_9\). A direct even-algebra reflection form is negative at small positive coupling. No fixed gauge-equivariant orthogonal identification of the two flavor halves makes the kernel positive semidefinite.

Thus the method fails even in the rank-two model where the scalar twisted trace is known to be positive. This note establishes an obstruction to the proposed reflection mechanism, not a negative integrated twisted trace. The [entry](../ENTRY.md) was reread in full. The algebraic conclusion awaits independent review.

## Half-flavor convention

Put \(d=n^2-1\), normalize \(\{\psi_{\alpha b},\psi_{\beta c}\}=\delta_{\alpha\beta}\delta_{bc}\), and let \(f_a\) be the real skew adjoint-color matrices with

\[
\sum_a f_af_a^{\mathsf T}=2n\,1_d,
\qquad
\operatorname{tr}(f_a^{\mathsf T}f_b)=2n\delta_{ab}.
\tag{2}
\]

Choose a real gamma basis in which

\[
\Gamma^9=\begin{pmatrix}1_8&0\\0&-1_8\end{pmatrix},
\qquad
\Gamma^i=\begin{pmatrix}0&g_i\\g_i^{\mathsf T}&0\end{pmatrix},
\quad 1\le i\le8,
\tag{3}
\]

with

\[
g_8=1_8,\qquad
g_j^{\mathsf T}=-g_j,\qquad
g_jg_k+g_kg_j=-2\delta_{jk}1_8
\quad(1\le j,k\le7).
\tag{4}
\]

This is always possible: the off-diagonal block of one gamma is orthogonal and can be made the identity by independent orthogonal changes of basis in the two halves. The remaining Clifford relations then give (4).

Write \(x=\psi_+\), \(y=\psi_-\), each with one-particle space \(V=\mathbb R^8\otimes\mathbb R^d\), and use the antiunitary reflection

\[
\vartheta_0(x_u)=y_u,\qquad
\vartheta_0(y_u)=x_u,\qquad
\vartheta_0(i)=-i.
\tag{5}
\]

For \(u<v\), set

\[
A_{uv}=i x_ux_v,\qquad
\vartheta_0(A_{uv})=-i y_uy_v.
\tag{6}
\]

These are even Hermitian operators, so operators in the two halves commute. The plus gauge current and the actual Yukawa coefficients are

\[
J_{+,a}=\frac i2x^{\mathsf T}(1_8\otimes f_a)x,
\qquad
J_{-,a}=\frac i2y^{\mathsf T}(1_8\otimes f_a)y,
\tag{7}
\]

\[
B_{9,a}=J_{+,a}-J_{-,a},\qquad
B_{i,a}=i x^{\mathsf T}(g_i\otimes f_a)y
\quad(1\le i\le8).
\tag{8}
\]

In particular \(\vartheta_0(J_{+,a})=-J_{-,a}\), so the ninth-direction cross term has the favorable sign

\[
B_{9,a}^2
=J_{+,a}^2+\vartheta_0(J_{+,a}^2)
+2J_{+,a}\vartheta_0(J_{+,a}).
\tag{9}
\]

## Exact cross kernel

Identify a real skew matrix \(w\) on \(V\) with its two-form coefficients \(w_{uv}\), \(u<v\), using norm \(\|w\|^2=\sum_{u<v}w_{uv}^2=-\frac12\operatorname{tr}w^2\). For a real matrix \(M\), \(\Lambda^2M\) acts as \(w\mapsto MwM^{\mathsf T}\). Expanding one cross bilinear gives

\[
(i x^{\mathsf T}My)^2
=\frac14\|M\|_{\mathrm{HS}}^2
+2\sum_{\substack{u<v\\p<q}}
(\Lambda^2M)_{uv,pq}A_{uv}\vartheta_0(A_{pq}).
\tag{10}
\]

There is no degree-two term: the relevant contractions are symmetric in the two remaining indices. At degree four the coefficient is twice the minor \(M_{up}M_{vq}-M_{uq}M_{vp}\), which fixes the sign and factor in (10).

Let \(F_a\) denote the two-form \(1_8\otimes f_a\). Summing (9) and (10) gives the full operator

\[
C=32nd\,1+\sum_a\left[J_{+,a}^2+\vartheta_0(J_{+,a}^2)\right]
+\sum_{\alpha,\beta}K_{\alpha\beta}A_\alpha\vartheta_0(A_\beta),
\tag{11}
\]

where \(\alpha,\beta\) label pairs \(u<v\), and

\[
\boxed{
K=2\left[
\sum_{i=1}^8\sum_a\Lambda^2(g_i\otimes f_a)
+\sum_a|F_a\rangle\langle F_a|
\right].
}
\tag{12}
\]

The last summand is exactly the positive ninth-direction contribution. The scalar \(32nd\) follows from \(\|g_i\otimes f_a\|_{\mathrm{HS}}^2=16n\). Each \(g_i\otimes f_a\) is symmetric or skew, so its exterior square is symmetric and \(K\) is a real symmetric matrix.

## Negative color-singlet mode

Consider the invariant two-form subspace

\[
\mathcal W=\{w\otimes1_d:w\in\mathfrak{so}(8)\}
\subset\Lambda^2V.
\tag{13}
\]

It is gauge invariant. The rank term in (12) annihilates it, because \(F_a=1_8\otimes f_a\) is orthogonal to every \(w\otimes1_d\). Equation (2) gives the exact restriction

\[
K(w\otimes1_d)
=4n\left(\sum_{i=1}^8g_iwg_i^{\mathsf T}\right)\otimes1_d.
\tag{14}
\]

The seven matrices \(g_j\) and the twenty-one matrices \(g_jg_k\), \(j<k\), form an orthogonal basis of \(\mathfrak{so}(8)\). Clifford anticommutation gives

\[
\sum_{i=1}^8g_i g_jg_i^{\mathsf T}=-4g_j,
\qquad
\sum_{i=1}^8g_i(g_jg_k)g_i^{\mathsf T}=4g_jg_k.
\tag{15}
\]

For example, in the first identity the identity block contributes \(+g_j\), the \(i=j\) block contributes \(+g_j\), and the other six blocks each contribute \(-g_j\). Hence

\[
\boxed{
K|_{\mathcal W}
=-16n\,P_7+16n\,P_{21}.
}
\tag{16}
\]

The ninth-direction term has already been included and vanishes on this particular block. Equation (16) is an actual BFSS negative certificate for every \(n\ge2\), requiring no choice of color basis or numerical diagonalization.

### Direct reflection-form failure

Let \(\tau=2^{-8d}\operatorname{Tr}_{\mathcal F}\) be the normalized full Clifford trace, and choose

\[
A=\frac i2x^{\mathsf T}(g_j\otimes1_d)x,\qquad
\widehat A=\frac A{\sqrt d}.
\tag{17}
\]

This plus-half observable is even, Hermitian, and gauge invariant. Its trace is zero and \(\tau(A^2)=d\). Trace factorization between the two even half-algebras gives

\[
\tau\bigl(\vartheta_0(\widehat A)\widehat A\bigr)=0.
\tag{18}
\]

The scalar and local terms in (11) do not contribute to the first derivative of this reflection form. Since the bilinear trace Gram matrix is \(\tau_+(A_\alpha A_\beta)=\delta_{\alpha\beta}/4\), equations (12) and (16) give

\[
\begin{aligned}
\tau\bigl(\vartheta_0(\widehat A)\widehat A\,C\bigr)
&=\frac1{16d}\langle g_j\otimes1_d,
K(g_j\otimes1_d)\rangle\\
&=-4n,
\end{aligned}
\tag{19}
\]

where \(\|g_j\otimes1_d\|^2=4d\). Consequently, at every fixed rank,

\[
\boxed{
\tau\bigl(\vartheta_0(\widehat A)\widehat A\,e^{aC}\bigr)
=-4na+O_n(a^2)<0
}
\tag{20}
\]

for all sufficiently small positive \(a\). This refutes reflection positivity of the Gibbs trace itself for this reflection, not only a sufficient condition on its generator. The calculation stays inside the even subalgebra, where no odd-fermion reflection-product phase is involved.

## No orthogonal identification repairs the sign

Any fixed real orthogonal map between the two half-flavor spaces that commutes with the physical gauge action has the form \(R\otimes1_d\), \(R\in O(8)\). This follows because the real adjoint representation of \(SU(n)\) has scalar real commutant. Define the corresponding antiunitary reflection by \(x\mapsto(R\otimes1_d)y\), \(y\mapsto(R^{\mathsf T}\otimes1_d)x\), and \(i\mapsto-i\).

On the subspace (13), let \(U_R=\Lambda^2R\), acting by \(w\mapsto RwR^{\mathsf T}\). Reexpressing the same operator in the reflected bilinear basis changes its kernel to

\[
K_R=K U_R^{\mathsf T}.
\tag{21}
\]

Positivity of the reflection form for all small positive \(a\) requires \(K_R\) to be Hermitian positive semidefinite: take its first derivative on arbitrary complex linear combinations of the trace-zero bilinears, exactly as in (19). On \(\mathcal W\), all singular values of \(K_R\) equal \(16n\), by (16) and orthogonality of \(U_R\). A positive semidefinite matrix with these singular values must equal \(16n\,1\). Thus positivity would force

\[
U_R=-P_7+P_{21}.
\tag{22}
\]

In particular, \(R(g_jg_k)R^{\mathsf T}=g_jg_k\) for all \(j<k\). Therefore \(R\) commutes with every even product of the seven \(g_j\). Their grades zero, two, four, and six contain \(1+21+35+7=64\) trace-orthogonal matrices: the product of two distinct such monomials is a nonempty even monomial, which anticommutes with one of its constituent \(g_j\) and has zero trace. They consequently span all of \(M_8(\mathbb R)\). Hence \(R\) is a real scalar and orthogonality forces \(R=\pm1_8\). Both choices give \(U_R=1\), contradicting the required minus sign on \(P_7\).

Therefore

\[
\boxed{\text{No fixed gauge-equivariant orthogonal reflection between
the }\Gamma^9\text{ halves is reflection positive for all small }a>0.}
\tag{23}
\]

The same statement holds for the eigenspace split of any \(\Gamma\cdot v\), \(|v|=1\), by \(\operatorname{Spin}(9)\) covariance. It does not cover arbitrary eight-plus-eight spinor subspaces obtained by a general \(O(16)\) transformation outside \(\operatorname{Spin}(9)\). The proof concerns linear flavor reflections commuting with the gauge action; it makes no classification claim about more general trace-positivity mechanisms.

## Twisted-trace boundary

Reflection positivity on the whole even plus algebra would imply nonnegativity of the twisted trace by choosing its test operator to be the plus-half gauge action: the reflected gauge action is the minus-half action, and their product is \(U(g)\). The converse does not follow. The negative witness (17) is a flavor-current observable, not one of those gauge-action test operators.

This distinction is realized by the accepted rank-two result (1): \(\Theta_a(g)>0\) for all positive \(a\) and every \(SU(2)\) gauge element, while (20) is negative at small \(a\) in the same model. Thus the new calculation neither overturns rank-two positivity nor supplies a higher-rank counterexample. It rules out the proposed full even-algebra reflection proof for the actual effective operator.

For background on the even-algebra notion of Majorana reflection positivity, see [Jaffe and Pedrocchi, arXiv:1305.1792](https://arxiv.org/abs/1305.1792); the negative result here follows directly from (10)–(20) without invoking a general reflection-positivity characterization. The general-rank effective charged-trace comparison and the full BFSS charged slow trace remain open.
