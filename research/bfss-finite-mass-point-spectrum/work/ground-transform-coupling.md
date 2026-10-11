# Ground-state line coupling

## Result

Let \(\Omega\ne0\) be a square-integrable zero mode of the canonical relative SU(\(N\)) BFSS operator, \(N\ge2\). The scalar subspace

$$
\mathcal S_\Omega
=\{f(x)\Omega(x):f\text{ scalar and gauge invariant},\
\int |f|^2\|\Omega\|^2<\infty\}
\tag{1}
$$

is not preserved by the Hamiltonian. In fact, a smooth compactly supported **radial** multiplier already witnesses the failure.

This is an exact statement about the full canonical operator. It uses the even quadratic multiplication term in the BFSS supercharge, analytic elliptic regularity, and square integrability. It does not use an approximation, a tail expansion, a nonvanishing assumption at the origin, or ground-state uniqueness. The accepted unique-zero-mode result therefore supplies a state to which the conclusion applies, but uniqueness is stronger than the proof needs.

The scalar weighted energy identity remains useful for real trial multipliers. It is not an exact scalar reduction of the BFSS spectrum: the Hamiltonian necessarily creates a pointwise spinor component orthogonal to \(\Omega\).

The complementary [ground-transform calculation](ground-transform.md) gives the Berry compression, the horizontal gauge-curvature obstruction, and the impossibility of constant fermion polarization even on an open set. [Ground-measure estimates](ground-measure.md) supply the finite moments needed for radial and quadrupole form trials.

## Exact compression and coupling

Write

$$
h_N=-\frac12\Delta+W(x),
\qquad W(x)=V(x)\mathbf1+F(x),
\qquad h_N\Omega=0.
\tag{2}
$$

The bosonic potential \(V\) is quartic and the Hermitian Yukawa multiplier \(F\) is linear. Define

$$
w(x)=\|\Omega(x)\|^2,
\qquad U=\{x:w(x)>0\},
\qquad P(x)=\frac{\Omega(x)\Omega(x)^*}{w(x)}\quad(x\in U).
\tag{3}
$$

The zero set is allowed. Every expression involving division by \(w\) below is restricted to \(U\). For a smooth compactly supported scalar multiplier, the product rule gives globally

$$
h_N(f\Omega)
=-\frac12(\Delta f)\Omega
-\sum_j(\partial_jf)(\partial_j\Omega).
\tag{4}
$$

On \(U\), put

$$
\beta_j=\frac{\Omega^*\partial_j\Omega}{w}
=\frac12\partial_j\log w+i a_j,
\qquad
b_j=(1-P)\partial_j\Omega.
\tag{5}
$$

Then the parallel and perpendicular parts are exactly

$$
\begin{aligned}
P h_N(f\Omega)&=\Omega L_\Omega f,
&L_\Omega f&=-\frac12\Delta f-\beta\cdot\nabla f,\\
(1-P)h_N(f\Omega)&=C_\Omega f,
&C_\Omega f&=-\sum_jb_j\partial_jf.
\end{aligned}
\tag{6}
$$

The real one-form \(a_j=\operatorname{Im}(\Omega^*\partial_j\Omega)/w\) is the connection of the pointwise normalized ground-state line in this fixed phase convention. Gauge-invariant scalar multipliers are the relevant physical functions, and radial multipliers are automatically among them.

For real \(f\), the closed supercharge identity \(Q_u\Omega=0\), the scalar symbol square, or the product identity paired against \(f\Omega\), gives

$$
q_N(f\Omega)=\frac12\int w|\nabla f|^2.
\tag{7}
$$

This real identity does not require the current \(j_\Omega=\operatorname{Im}(\Omega^*\nabla\Omega)\) to vanish. For complex \(f\), the exact identity is instead

$$
q_N(f\Omega)
=\frac12\int w|\nabla f|^2
+\int j_\Omega\cdot\operatorname{Im}(\overline f\nabla f).
\tag{8}
$$

Here \(\operatorname{div}j_\Omega=0\) follows locally from (2) and Hermiticity of \(W\); it removes the imaginary part of the integrated expression. Thus a scalar real weighted form may be used without proving a vanishing current, but extending it to arbitrary complex multipliers would need that additional input. No such vanishing assumption is made in this note.

## Radial noninvariance theorem

The radial perpendicular derivative

$$
R_\Omega(x)=(1-P(x))\,x\cdot\nabla\Omega(x),
\qquad x\in U,
\tag{9}
$$

is not identically zero.

The proof has three steps. The analytic regularity used in the first step is standard for elliptic systems with analytic coefficients: the BFSS Hamiltonian has scalar constant elliptic principal part and finite-dimensional polynomial matrix potential. See [Morrey–Nirenberg, *On the analyticity of the solutions of linear elliptic systems of partial differential equations*](https://doi.org/10.1002/cpa.3160100204). The accepted [charge-domain lemma](../input/openai/threshold-bound-state/sections/02-algebra.tex), `lem:domains`, supplies the initial local regularity and the equivalence between a zero mode and the common charge kernel.

### From radial constancy to inversion

Suppose, for contradiction, that \(R_\Omega=0\) everywhere on \(U\). Fix a spatial ray and consider the real-analytic vector-valued function

$$
g(t)=\Omega(t\omega),\qquad t\in\mathbb R.
$$

On every interval with \(t>0\) and \(g(t)\ne0\), equation (9) says that \(g'(t)\) is a scalar multiple of \(g(t)\). Thus its values lie in a fixed complex line on that interval. Each component perpendicular to this fixed line is a real-analytic scalar function vanishing on an interval, so vanishes on the entire real axis. This also handles passage through a zero of \(g\) and through the origin. Rays on which \(g\) is identically zero need no argument.

It follows that

$$
\Omega(-x)\parallel\Omega(x)
\tag{10}
$$

whenever both vectors are nonzero. No global scalar ratio or phase choice is asserted at their zeros.

### Local free spinor

For any real unit charge, write

$$
Q_u=T_u+B_u(x),
\qquad T_u=-iA_j(u)\partial_j,
\qquad T_u^2=-\frac12\Delta,
\qquad B_u(-x)=B_u(x).
\tag{11}
$$

The last identity is the exact quadratic homogeneity of the massless BFSS charge multiplier. Define the reflected spinor \(\widetilde\Omega(x)=\Omega(-x)\). The common zero-charge equations give

$$
(T_u+B_u)\Omega=0,
\qquad
(T_u-B_u)\widetilde\Omega=0.
\tag{12}
$$

On a neighborhood where both spinors are nonzero, (10) gives a smooth nonzero scalar \(c\) with \(\widetilde\Omega=c\Omega\). Substitution into (12) yields

$$
-iA_j(u)(\partial_j\log c)\Omega=2B_u\Omega.
\tag{13}
$$

Choose a square root of \(c\) on a smaller neighborhood and set \(\chi=\sqrt c\,\Omega\). Equation (13) gives

$$
T_u\chi=0,
\qquad \Delta\chi=0.
\tag{14}
$$

This calculation is local, so possible global winding of \(c\) does not matter. It works for any one unit charge; no simultaneous diagonalization is used.

### Integrable subharmonic contradiction

Define the globally continuous, nonnegative scalar function

$$
v(x)=\|\Omega(x)\|\,\|\Omega(-x)\|.
\tag{15}
$$

On \(\{v>0\}\), the local construction above gives \(v=\|\chi\|^2\), hence

$$
\Delta v=2\|\nabla\chi\|^2\ge0.
\tag{16}
$$

The function extends subharmonically across \(\{v=0\}\). Indeed it is continuous, subharmonic on the positive set, and its local sub-mean inequality at a zero follows directly from nonnegativity. Subharmonicity is a local property, so these neighborhoods cover the whole space.

Cauchy–Schwarz gives

$$
\int_{\mathbb R^D}v(x)\,dx
\le\left(\int\|\Omega(x)\|^2dx\right)^{1/2}
\left(\int\|\Omega(-x)\|^2dx\right)^{1/2}
=\|\Omega\|_2^2<\infty.
\tag{17}
$$

The subharmonic mean inequality therefore implies, for every \(R>0\),

$$
0\le v(x)\le\frac1{|B_R|}\int_{B_R(x)}v
\le\frac{\|\Omega\|_2^2}{|B_R|}\longrightarrow0.
\tag{18}
$$

Thus \(v\equiv0\). But the nonzero real-analytic spinor \(\Omega\) has a dense open nonzero set: otherwise each component would vanish on an open set and hence everywhere. That set and its reflection have a nonempty intersection, where \(v>0\). This contradiction proves the theorem.

The argument actually proves a slightly stronger intermediate fact: no nonzero analytic square-integrable BFSS zero spinor can satisfy global pointwise inversion collinearity (10).

## A compact radial witness

Choose \(x_0\in U\) with \(R_\Omega(x_0)\ne0\). Necessarily \(|x_0|>0\). By continuity the radial perpendicular derivative stays nonzero on a smaller open neighborhood. Choose a real \(\eta\in C_c^\infty((0,\infty))\) with \(\eta'\ne0\) near \(|x_0|^2\), and set

$$
f(x)=\eta(|x|^2).
$$

This multiplier is smooth, compactly supported, and gauge invariant. Since \(\Omega\) is smooth, \(f\Omega\) belongs to the canonical compactly supported physical core. Formula (6) gives

$$
\boxed{
(1-P)h_N(f\Omega)
=-2\eta'(|x|^2)R_\Omega(x)\ne0.
}
\tag{19}
$$

The right side is nonzero on an open set, hence in Hilbert-space norm. Therefore \(h_N(f\Omega)\notin\mathcal S_\Omega\). This proves noninvariance using an authorized physical multiplier, rather than a nongauge scalar test or a formal derivative at a zero.

### Radial eigenvector corollary

No nonzero positive-energy eigenvector has the form \(\Psi(x)=f(|x|)\Omega(x)\). More generally, any exact eigenvector of this radial form is a constant multiple of \(\Omega\) and has zero energy.

To prove this, work near a point \(x_0\) at which \(R_\Omega\ne0\). If \(\Psi\) is an eigenvector, elliptic regularity makes it analytic there, and its scalar ratio to \(\Omega\) is smooth. Since the ratio is radial, its radial derivative exists on an interval about \(|x_0|\). The perpendicular part of the eigenvalue equation is

$$
0=(1-P)h_N(f(|x|)\Omega)
=-\frac{f'(|x|)}{|x|}R_\Omega(x).
\tag{20}
$$

On a smaller open neighborhood this forces \(f\) to be constant on a radial interval. If the eigenvalue is positive, the parallel equation then forces that constant to be zero. The eigenvector vanishes on an open set and therefore everywhere by analytic continuation. At zero energy, subtract the constant multiple of \(\Omega\) on that neighborhood and apply the same continuation argument. This conclusion concerns radial multiples; the note does not exclude eigenvectors with a more general scalar ratio or a perpendicular spinor component.

## Matrix-valued transform

A local matrix frame retains the coupling instead of eliminating it. On a patch inside \(U\), let \(g=\sqrt w\), \(u=\Omega/g\), and choose a smooth unitary matrix \(\mathcal U(x)\) whose first column is \(u\). Put

$$
\mathcal A_j=\mathcal U^*\partial_j\mathcal U,
\qquad \mathcal D_j=\partial_j+\mathcal A_j.
$$

The exact transformed expression is

$$
g^{-1}\mathcal U^*h_N\mathcal U g
=-\frac1{2w}\mathcal D_j\bigl(w\mathcal D_j\bigr)
+\mathcal U^*W\mathcal U
-\frac{\Delta g}{2g}\mathbf1.
\tag{21}
$$

It kills the constant first basis vector because \(h_N\Omega=0\). The off-diagonal components of \(\mathcal A_j e_1=\mathcal U^*\partial_j u\), however, give exactly the derivative coupling in (6). Equation (19) proves that these components cannot all disappear on physical scalar multipliers. Formula (21) is a local identity, not a claim of a global nonsingular frame or a new self-adjoint domain across the zero set.

More generally, for an invertible matrix multiplier \(M\),

$$
M^{-1}h_NM
=-\frac12\Delta
-M^{-1}(\partial_jM)\partial_j
+M^{-1}\left(WM-\frac12\Delta M\right).
\tag{22}
$$

Eliminating the whole last matrix requires every column of \(M\) to solve the zero-energy equation. The accepted uniqueness theorem prevents an invertible matrix made from globally square-integrable physical zero modes: all such columns would be proportional to \(\Omega\). Local or nonnormalizable zero solutions do not contradict uniqueness, but would require separate global, metric, and domain analysis before (22) became a spectral equivalence.

## Consequence

The ground-state weight provides exact real trial energies and useful scalar comparison questions. It does not turn the canonical BFSS operator into a scalar weighted Laplacian. The missing perpendicular component in (19) is forced by the actual supercharge and cannot be removed by assuming a fixed spinor direction for the ground state. Quantitative control of this coupling, and of the complementary matrix operator, remains necessary for a positive point-spectrum conclusion. The derivation has not received a separate independent review.
