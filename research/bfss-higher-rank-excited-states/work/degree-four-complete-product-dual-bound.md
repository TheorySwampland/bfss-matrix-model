# Degree-four complete-product dual bound

Date: 2026-10-20. Batch: 071. Status: an explicit weighted dual constant for the new degree-four complete-product current. The physical extraction, overlap, onset and inner-cutoff budgets remain separate. The [ENTRY](../ENTRY.md) was read in full.

The scalar input is the [quintic normal floor](quintic-normal-floor-margin.md), with its [full derivative bound](quintic-floor-incompatible-tree-bound.md) and [contracted weight-gradient bound](quintic-floor-weight-gradient.md). The current identity is the exact ground-state formula in [common cluster tree weight](common-cluster-tree-weight.md), equations (11)–(12), applied to the degree-four adaptive weight. The [physical core current](degree-four-physical-core-current.md) identifies where this dual estimate enters the actual source budget.

## Statement

Let \(Z=\mathbb R^d\), with \(d\in\{9,18\}\), be a complete free center space. On the full center chart \(d=18\); on an exact coarse plateau the active center dimension is nine. Let \(\mathcal K\) carry an arbitrary complete child charge \(Q_c\), and let the constant center Clifford matrices satisfy

$$
\{c_i,c_j\}=\delta_{ij},\qquad
\{Q_c,c_i\}=0,\qquad
S=Q_c+\sum_i c_i p_i,\qquad
S^2=H_c-\frac12\Delta_Z.
\tag{1}
$$

The field below acts only on these center variables. In particular, the coarse statement uses the exact protected plateau, where the field is independent of the child variables. No child energy cutoff or spectral gap is assumed.

Write

$$
\rho=|Z|,\qquad \rho_+=(1+\rho^2)^{1/2},\qquad
h=(1+q/L)^{-3},\qquad
U=\Psi_L(q),\qquad \Psi_L'(q)=q^3h.
\tag{2}
$$

Use the profile specified in the quintic-floor note, and the appropriate complete tree weight \(W=w_4h^{-1/2}\). Set

$$
v=\nabla U,\qquad B=D^2U,\qquad g=\nabla\log W,\qquad
D_W=\nabla-g,\qquad
A=\frac12(v\cdot p+p\cdot v).
\tag{3}
$$

For compact smooth \(\mathcal K\)-valued tests away from the collision sets, define the two positive terms

$$
\mathcal E_{\mathrm{kin}}(f)
=\int B[D_Wf,D_Wf],\qquad
\mathcal E_{\mathrm{mass}}(f)=11\int h|f|^2,\qquad
\mathcal E(f)=\mathcal E_{\mathrm{kin}}(f)+\mathcal E_{\mathrm{mass}}(f).
\tag{4}
$$

The exact current identity and \(c_4\ge11\) give
\(\mathcal E(f)\le\langle f,i[-\Delta_Z/2,A]f\rangle\).
The derivative in (4) is the weighted derivative \(D_W\). Replacing it by \(\nabla\) would discard terms that enter the numerical constant below.

Uniformly for \(L>0\), the complete-product estimate is

$$
\boxed{
\|\rho_+^{-2}Af\|^2
+\|\rho_+^{-2}i[S,A]f\|^2
\le3\cdot10^{18}\,\mathcal E(f).
}
\tag{5}
$$

In particular, \(2\cdot10^9\) is an admissible joint dual norm constant. This statement controls the center current and its complete-charge commutator; it does not replace the separate calculation of the physical source norms.

## Coefficient input

The specified radius \(q\) is convex. Indeed, in a binary tube it is
\((r^2+\mathsf G(r,s)^2)^{1/2}\), where \(\mathsf G\) is convex and nonnegative; the Euclidean norm is convex and increasing in its nonnegative arguments. Outside the tubes \(q=\rho\), with exact matching at their boundaries. Thus

$$
B=\Psi_L''(q)\,dq\otimes dq+\Psi_L'(q)D^2q\ge0,\qquad
q\le2\rho,\qquad
\Psi_L''(q)=3q^2h\,u,\qquad u=\frac{L}{L+q}.
\tag{6}
$$

The global derivative and weight estimates give

$$
\begin{aligned}
\|B\|&\le M_2h\rho^2,& M_2&=45,\\
\|D^3U\|&\le M_3h\rho,& M_3&=400\sqrt{K_0},\\
|v\cdot g|&\le G_0h\rho^2,&G_0&=14/\delta=140000,\\
|Bg|&\le G_1h\rho,&G_1&=1000\sqrt{K_0},\\
K_0&=10^8e^8,&\delta&=10^{-4}.
\end{aligned}
\tag{7}
$$

The constant \(K_0\) in (7) is a specified upper bound for \(\sup b/t^3\), not a claim that the supremum equals that upper bound. The weight estimates retain the singular compatible-tree gradient before contraction with \(v\) or \(B\). They are therefore uniform at arbitrarily small child separation; a bound on the uncontracted \(|g|\) inside a tube would not suffice.

On the exact coarse plateau, all derivatives in (3) and (7) are taken only in the active outer variable \(y\), and \(\rho=|y|\). The independent child factor in a compatible tree has no such derivative. Each tree has active logarithmic gradient at most \(13/|y|\); the exact plateau has \(q=c|y|\), \(c^2\le1+\delta^2\), \(|v|\le2h|y|^3\), \(\|B\|\le4h|y|^2\), and \(\|D^3U\|\le31h|y|\). Thus the same constants in (7) also dominate this nine-dimensional restriction directly. No conversion of the full center radius to the outer radius is needed in that assertion.

Let

$$
Z_0=G_0+\frac d2M_2,\qquad
Z_1=G_1+\frac d2M_3.
\tag{8}
$$

Taking a trace in the Hessian and third derivative gives

$$
\left|v\cdot g+\frac12\operatorname{div}v\right|
\le Z_0h\rho^2,\qquad
\left|Bg+\frac12\nabla\operatorname{div}v\right|
\le Z_1h\rho.
\tag{9}
$$

These estimates hold componentwise on the complete child fiber.

## Current dual estimate

For any fiber-valued vector \(\xi\), the first term in (6) and Cauchy–Schwarz give

$$
|v\cdot\xi|^2
\le \frac{\Psi_L'(q)^2}{\Psi_L''(q)}\,B[\xi,\xi]
=\frac{q^4u^2}{3}\,B[\xi,\xi]
\le\frac{q^4}{3}B[\xi,\xi].
\tag{10}
$$

The limiting value at \(q=0\) follows by continuity. Since
\(Af=-i(v\cdot D_Wf+(v\cdot g+\operatorname{div}v/2)f)\),
equations (9)–(10), \(q\le2\rho\), and \(h\le1\) imply

$$
\|\rho_+^{-2}Af\|^2
\le\frac{32}{3}\mathcal E_{\mathrm{kin}}(f)
+\frac{2Z_0^2}{11}\mathcal E_{\mathrm{mass}}(f).
\tag{11}
$$

In particular, the denominator is the global center weight \(\rho_+^2\). It has not been replaced by an exterior cutoff radius.

## Charge commutator

The complete child charge commutes with \(A\). Direct differentiation gives

$$
i[S,A]f
=\sum_i c_i\left(\sum_jB_{ij}p_j
-\frac i2\partial_i\operatorname{div}v\right)f
=-i\sum_i c_i
\left((BD_Wf)_i+
\left(Bg+\frac12\nabla\operatorname{div}v\right)_if\right).
\tag{12}
$$

For arbitrary fiber vectors \(w_i\), the Clifford norm and ordinary Cauchy–Schwarz yield
\(\|\sum_i c_iw_i\|^2\le(d/2)\sum_i\|w_i\|^2\).
After the two-term inequality in (12), the pointwise bound is

$$
|i[S,A]f|^2
\le d\,|BD_Wf|^2+d\,Z_1^2h^2\rho^2|f|^2.
\tag{13}
$$

Positivity of \(B\) gives \(B^2\le\|B\|B\), including its null directions. Using
\(\rho^2/(1+\rho^2)^2\le1/4\), one obtains

$$
\|\rho_+^{-2}i[S,A]f\|^2
\le\frac{dM_2}{4}\mathcal E_{\mathrm{kin}}(f)
+\frac{dZ_1^2}{44}\mathcal E_{\mathrm{mass}}(f).
\tag{14}
$$

No derivative of the child charge or estimate of its energy entered (12)–(14).

## Numerical bound

For the worst dimension \(d=18\), equations (7)–(8) give
\(Z_0=140405\) and \(Z_1=4600\sqrt{K_0}\).
Adding (11) and (14), the kinetic coefficient is \(1279/6\). The elementary bound \(e^4<55\) gives the exact rational upper bound

$$
\frac{2Z_0^2}{11}+\frac{18Z_1^2}{44}
<
\frac{2(140405)^2}{11}
+\frac{18(4600)^2\,10^8\,3025}{44}
=\frac{28804050039427128050}{11}
<3\cdot10^{18}.
\tag{15}
$$

This proves (5). The arithmetic in (15) was evaluated once using Python exact fractions through `uv run`; it does not rerun the earlier scalar polynomial calculation.

For two arbitrary sources with \(\rho_+^2F_j\in L^2\), the result implies

$$
\begin{aligned}
\left|\langle F_0,Af\rangle+
\langle F_1,i[S,A]f\rangle\right|
&\le2\cdot10^9
\left(\|\rho_+^2F_0\|^2+\|\rho_+^2F_1\|^2\right)^{1/2}
\mathcal E(f)^{1/2},\\
2\left|\langle F_0,Af\rangle+
\langle F_1,i[S,A]f\rangle\right|
&\le\varepsilon\mathcal E(f)
+\frac{4\cdot10^{18}}{\varepsilon}
\left(\|\rho_+^2F_0\|^2+\|\rho_+^2F_1\|^2\right).
\end{aligned}
\tag{16}
$$

This is the explicit center-dual contribution needed when the actual physical extraction supplies the two weighted source norms.

## Domain and remaining budget

All displayed identities first hold on the punctured compact core with a finite complete-child graph approximation. The collision removal and center-origin argument of [physical core current](degree-four-physical-core-current.md), equation (7), extend the form estimate to its natural completion. The center dimension is at least nine in the applications, so the Hilbert-valued Hardy approximation applies. The estimates are independent of the child graph approximation. The weighted operator outputs in (5) then extend by continuity from the energy form.

The constant in (5) supplies one factor in \(A_M\) of the physical core inequality. Completing a numerical capture certificate still requires the actual weighted source coefficients, bounded overlap and row mismatch constants, the exceptional-collar tail, the fast-coordinate onset, and \(B_M(R)\) for the padded physical inner cutoff. These quantities cannot be inferred from the scalar margin or from (5). Once they are evaluated, the already explicit [core-to-Hermite conversion](physical-core-hermite-capture.md) applies to the full physical observation.
