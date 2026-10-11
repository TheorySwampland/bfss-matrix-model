# Ground transform

Status: exact ground-state identities and a proof that the space of gauge-invariant scalar multiples of a nonzero BFSS zero mode is not an invariant sector. The accepted zero mode is used at the authority specified in [the input register](../input/README.md). No estimate for its probability measure, and no answer to #70, follows from this calculation. Written 2026-10-12. The new obstruction has not received a separate independent review. A complementary [radial argument](ground-transform-coupling.md) proves the stronger selected-state statement that no positive eigenvector is a radial scalar multiple of the zero mode; [ground-measure.md](ground-measure.md) records finite moments and admissible scalar trials.

## Setup

Fix $N\geq2$, write $m=9(N^2-1)$, and suppress the rank. On the ambient configuration space let

$$
H=-\frac12\Delta+V(X)+F(X),\qquad F(X)=\sum_{I,a}x_I^aF_I^a,
\tag{1}
$$

with the normalization in [the problem](../input/70-bfss-finite-mass-point-spectrum.md). The scalar quartic potential satisfies $V\geq0$, and each $F_I^a$ is Hermitian. Let $\Omega\in D(H)$ be a normalized physical zero mode. Its equivariance and the gauge covariance of (1) make its physical eigen-equation the ordinary distributional matrix equation on $\mathbb R^m$. Elliptic regularity makes $\Omega$ smooth; analytic elliptic regularity applies because all coefficients in (1) are polynomial. In particular, a nonzero $\Omega$ cannot vanish on a nonempty open set.

Put

$$
\rho=\Omega^\dagger\Omega,\qquad
j_k=\operatorname{Im}(\Omega^\dagger\partial_k\Omega),\qquad
U=\{X:\rho(X)>0\}.
\tag{2}
$$

All formulas dividing by $\rho$ are local to $U$. The undivided formulas and their compactly supported integral versions do not need a nonvanishing hypothesis. Initially take smooth compactly supported scalar amplitudes. Amplitudes must be gauge invariant when a statement concerns the physical Hilbert space. An arbitrary scalar amplitude is allowed when deriving an ambient differential identity.

Hermiticity of $V+F$ and $H\Omega=0$ give

$$
\operatorname{div}j
=\operatorname{Im}(\Omega^\dagger\Delta\Omega)=0.
\tag{3}
$$

Neither (3) nor supersymmetry sets $j$ to zero. In particular, the zero-mode specialization of the [sixteen-charge contraction](multiplet-equation.md#flux-reduction) is $8j_k+\tfrac12\partial_lM_{lk}=0$ with $M_{lk}=-M_{kl}$; this describes a curl and permits a nonzero current.

## Exact scalar identity

The product rule, with no approximation, gives

$$
H(f\Omega)=-\frac12(\Delta f)\Omega-\sum_k(\partial_kf)(\partial_k\Omega).
\tag{4}
$$

Use $\Omega^\dagger\partial_k\Omega=\tfrac12\partial_k\rho+ij_k$ and integrate the Laplacian term once. For the convention $\langle u,v\rangle=\int u^\dagger v$, the sesquilinear form is

$$
q(g\Omega,f\Omega)
=\frac12\int\rho\,\nabla\overline g\cdot\nabla f
-i\int\overline g\,j\cdot\nabla f.
\tag{5}
$$

The last term is Hermitian by (3). For a complex amplitude,

$$
\boxed{
q(f\Omega)=\frac12\int\rho|\nabla f|^2
+\int j\cdot\operatorname{Im}(\overline f\nabla f).
}
\tag{6}
$$

Indeed, the discarded imaginary term is $-\tfrac i2\int j\cdot\nabla|f|^2=0$. Thus the sign of the current term in (6) is positive in these conventions. For a real amplitude it vanishes, leaving

$$
\boxed{q(f\Omega)=\frac12\int\rho|\nabla f|^2\quad(f\text{ real}).}
\tag{7}
$$

Equations (5)–(7) extend to further amplitudes only when the corresponding products and limits belong to the physical form domain. There is no implicit assertion about an arbitrary weighted Sobolev domain near a zero of $\Omega$ or at infinity.

## Orthogonal derivative

On $U$ define

$$
s=\sqrt\rho,\qquad e=\Omega/s,\qquad P=ee^\dagger,\qquad Q=1-P,
$$

$$
a_k=-i e^\dagger\partial_ke=\frac{j_k}{\rho}\in\mathbb R,
\qquad
\kappa_k=Q\partial_ke.
\tag{8}
$$

The derivative separates exactly as

$$
\partial_k\Omega
=(\partial_k\log s+ia_k)\Omega+s\kappa_k.
\tag{9}
$$

Consequently (4) has the pointwise orthogonal decomposition

$$
\boxed{
H(f\Omega)=\Omega\,Af+Tf,
\quad
A=-\frac1{2\rho}\operatorname{div}(\rho\nabla)-ia\cdot\nabla,
\quad
Tf=-s\sum_k\kappa_k\partial_kf.
}
\tag{10}
$$

Here $P(Tf)=0$. The map $f\mapsto f\Omega$ is an isometry from $L^2(\rho\,dX)$ to its closed pointwise line subspace; imposing gauge-invariant amplitudes gives the physical line subspace. Equation (10) identifies $A$ as the formal compression and $T$ as the exact coupling out of that subspace. It does not identify $A$ with a restriction of $H$ to an invariant sector.

In particular,

$$
\|Tf(X)\|^2
=\rho(X)\sum_{k,l}\overline{\partial_kf}\,\partial_lf\,
\kappa_k^\dagger\kappa_l.
\tag{11}
$$

The Gram matrix $\kappa_k^\dagger\kappa_l$ is positive semidefinite. Its real part is the metric measuring change of the fermion line. Its imaginary part determines the Berry curvature:

$$
\partial_ka_l-\partial_la_k
=2\operatorname{Im}(\kappa_k^\dagger\kappa_l).
\tag{12}
$$

Since $\operatorname{div}(\rho a)=0$, one can also write the formal weighted compression as

$$
A=\frac1{2\rho}(-i\nabla+a)\cdot\rho(-i\nabla+a)-\frac12|a|^2.
\tag{13}
$$

This notation does not remove the negative scalar term or the normal coupling.

For comparison, use the unweighted amplitude $u=sf$ and the embedding $J_eu=ue$. Direct kinetic-energy decomposition gives

$$
J_e^*HJ_e
=-\frac12(\nabla+ia)^2+V+e^\dagger Fe
+\frac12\sum_k\|\kappa_k\|^2.
\tag{14}
$$

Equation (14) is again a compression. Since $H(se)=0$, the zero-mode equation cancels its scalar terms when one conjugates by $s$, producing (10). The normal part still equals

$$
QH(ue)=-\sum_k\kappa_k\partial_ku
+u\sum_k\kappa_k\partial_k\log s.
\tag{15}
$$

The condition $QH(se)=0$ was used in (15). It does not imply $QH(ue)=0$ for another amplitude.

## Local invariance criterion

On an open subset of $U$, the following two statements are equivalent:

* $H(f\Omega)$ is pointwise parallel to $\Omega$ for every smooth scalar test amplitude $f$ supported there.
* $\kappa_k=0$ for every coordinate direction, equivalently $dP=0$.

Necessity follows by prescribing $\nabla f$ arbitrarily at a point in (10). Sufficiency is immediate from the same equation. The equivalence with $dP=0$ follows from

$$
\partial_kP=\kappa_ke^\dagger+e\kappa_k^\dagger.
\tag{16}
$$

Thus the ambient criterion says that the fermion line is constant on every connected component. Locally $e=e^{i\theta}v$ for one fixed unit fermion vector $v$, and $a=d\theta$.

There is an essential qualification for physical amplitudes. At a regular gauge orbit, put

$$
\mathcal V_X=\{([\xi,X_I])_I:\xi\in\mathfrak{su}(N)\},
\qquad
\mathcal H_X=\mathcal V_X^\perp.
\tag{17}
$$

The gradients of locally defined gauge-invariant smooth functions span exactly $\mathcal H_X$. Therefore the physical local criterion is only

$$
\kappa(v)=0\quad\text{for every }v\in\mathcal H_X,
\quad\text{equivalently }dP(v)=0\text{ on }\mathcal H_X.
\tag{18}
$$

Vertical derivatives cannot be discarded merely because the amplitudes are gauge invariant. The next argument supplies the additional geometric step needed for a global obstruction.

## Gauge curvature obstruction

For $N\geq2$, the physical closed subspace

$$
\mathcal G_\Omega
=\{f\Omega:f\text{ is gauge invariant and }f\in L^2(\rho\,dX)\}
\tag{19}
$$

is not an invariant, hence not a reducing, subspace of the self-adjoint BFSS Hamiltonian. More concretely, there exists a smooth compactly supported gauge-invariant $f$ for which $QH(f\Omega)$ is nonzero. This excludes invariance of the whole line space; it does not exclude an individual exceptional scalar multiple satisfying both equations in (10).

Here is a proof that keeps the gauge qualification in (18).

Identify the coordinate Lie algebra with its compact real anti-Hermitian version, using the invariant positive inner product. This changes none of the geometric statements. At a point with zero infinitesimal common centralizer, define

$$
K_X\xi=([\xi,X_I])_I,\qquad
\mathcal I_X=K_X^*K_X=-\sum_I\operatorname{ad}(X_I)^2,
$$

$$
\theta_X(v)=K_X^*v=\sum_I[X_I,v_I],\qquad
\mathcal A_X=\mathcal I_X^{-1}\theta_X.
\tag{20}
$$

Then $\mathcal A(K_X\xi)=\xi$, and $\ker\mathcal A=\mathcal H_X$. For horizontal $v,w$, the curvature is

$$
\mathcal F_X(v,w)
=2\mathcal I_X^{-1}\sum_I[v_I,w_I].
\tag{21}
$$

To check (21), differentiate $\theta=\sum_I[X_I,dX_I]$. Its exterior derivative is $d\theta(v,w)=2\sum_I[v_I,w_I]$; the terms differentiating $\mathcal I^{-1}$ vanish on horizontal arguments, as does the quadratic connection term.

Choose $X=(A,B,0,\ldots,0)$ where $A,B$ have common group centralizer equal to the center of $SU(N)$. Such a pair exists: in Hermitian conventions take $A$ diagonal with distinct eigenvalues and a traceless Hermitian $B$ whose off-diagonal entries are all nonzero. At this point $\mathcal I$ is invertible. Vectors $v,w$ supported in the third spatial slot are horizontal and can have arbitrary values there. Because $[\mathfrak{su}(N),\mathfrak{su}(N)]=\mathfrak{su}(N)$, the values of (21) span the entire gauge Lie algebra. This spanning property persists on a nonempty regular open neighborhood $O$.

Since $\Omega$ is nonzero and analytic, $O\cap U$ is nonempty. Suppose now that the normal term vanishes for every gauge-invariant scalar test amplitude. Local quotient coordinates and invariant bump functions make (18) valid throughout $O\cap U$. For smooth horizontal vector fields $V,W$ there,

$$
dP(V)=dP(W)=0\quad\Longrightarrow\quad dP([V,W])=0.
\tag{22}
$$

The vertical part of $[V,W]$ is $-K_X\mathcal F_X(V,W)$. Its horizontal part already annihilates $P$. By the spanning property of the curvature, (22) forces $dP$ to vanish in every vertical direction as well. Hence $dP=0$ on $O\cap U$. On a sufficiently small connected open subset,

$$
\Omega(X)=g(X)v
\tag{23}
$$

for a fixed unit fermion vector $v$ and a nonzero smooth scalar $g$.

The final algebraic and positivity step, proved in the next section, rules out even this local constant polarization of a global $L^2$ zero mode. This contradiction proves the assertion about (19). It also proves the concrete compact-test assertion: if every such test had zero normal term, the contradiction above would apply. Self-adjoint invariant-sector terminology requires the usual domain stability or spectral invariance; no claim is made that mere invariance under an unbounded expression on an arbitrary small domain is equivalent to reduction.

## Constant polarization obstruction

The Yukawa matrices have the following exact property: every common invariant complex line is a common zero line. It is unnecessary to decide whether a nonzero common zero line actually exists in the full Clifford module.

Let $[t^a,t^b]=if_{abc}t^c$, let $(A_a)_{bc}=-f_{abc}$, and use the combined real-fermion index $r=(\alpha,b)$. For a real skew matrix $M$, define

$$
q_{\mathrm{Cl}}(M)=\frac12\sum_{r,s}M_{rs}\psi_r\psi_s.
\tag{24}
$$

The CAR normalization $\{\psi_r,\psi_s\}=\delta_{rs}$ implies

$$
[q_{\mathrm{Cl}}(M),q_{\mathrm{Cl}}(L)]
=q_{\mathrm{Cl}}([M,L]).
\tag{25}
$$

With the sign of the Yukawa term in (1),

$$
F_I^a=-i q_{\mathrm{Cl}}(\Gamma^I\otimes A_a),
\qquad
G^a=-i q_{\mathrm{Cl}}(1\otimes A_a).
\tag{26}
$$

For a fixed spatial index $I$, $(\Gamma^I)^2=1$ and $[A_a,A_b]=f_{abc}A_c$ give

$$
[F_I^a,F_I^b]=-if_{abc}G^c,
\qquad
[G^a,F_I^b]=-if_{abc}F_I^c.
\tag{27}
$$

If every $F_I^a$ preserves $\mathbb Cv$, every commutator in the first equation annihilates $v$. Perfectness of $\mathfrak{su}(N)$ implies $G^cv=0$ for each $c$. Apply the second equation to $v$ and use the common-line property again to obtain $F_I^cv=0$ for all $I,c$.

Now suppose a global $L^2$ zero mode has the form (23) on a nonempty open set where $g\neq0$. Projecting its differential equation orthogonally to $v$ gives

$$
(1-P_v)F(X)v=0
\tag{28}
$$

on that set. The left side is a vector-valued linear polynomial in all coordinates, so every coefficient vanishes. Thus all $F_I^a$ preserve $\mathbb Cv$, and (27) proves $F_I^av=0$.

Define the global scalar function $g_0=v^\dagger\Omega$. Hermiticity now gives $v^\dagger F(X)=0$, so

$$
\left(-\frac12\Delta+V\right)g_0=0
\tag{29}
$$

distributionally on all of $\mathbb R^m$. Moreover, $g_0\in L^2$ and agrees with the nonzero $g$ on the chosen open set. Equation (29) is impossible. To see this without assuming a separate global bosonic operator-domain statement, let $\chi_R$ be a smooth real cutoff equal to one on $|X|\leq R$, zero on $|X|\geq2R$, and with $|\nabla\chi_R|\leq C/R$. Local regularity and (29) imply the exact identity

$$
\frac12\int|\nabla(\chi_Rg_0)|^2
+\int V|\chi_Rg_0|^2
=\frac12\int|\nabla\chi_R|^2|g_0|^2
\leq\frac{C^2}{2R^2}\|g_0\|_2^2.
\tag{30}
$$

On each fixed ball the gradient energy therefore vanishes as $R\to\infty$. Hence $g_0$ is constant, and $L^2(\mathbb R^m)$ forces $g_0=0$, a contradiction. In particular, a nonzero BFSS zero mode cannot have constant fermion polarization even locally on an open set. The proof uses no conjecture about the common kernel of the Yukawa matrices and does not require $\Omega$ to be pointwise real.

## Spectral consequence and remaining gap

For an individual amplitude, an exact eigen-equation $H(f\Omega)=\varepsilon f\Omega$ requires both

$$
Af=\varepsilon f,
\qquad
\sum_k\kappa_k\partial_kf=0.
\tag{31}
$$

A solution of the scalar compressed equation alone is insufficient. For a general physical state $\Psi=f\Omega+\eta$ with $P\eta=0$, the projected equations also contain the coupling between $\eta$ and the line component. Formally their operator matrix is

$$
\begin{pmatrix}A&T^*\\T&C\end{pmatrix},
\tag{32}
$$

where the star uses the weighted scalar inner product and the ordinary normal-fiber inner product. Equation (32) is a local differential or form decomposition; a global closed-block realization requires additional domain analysis near the zero set and at infinity.

Suppose one established a weighted Poincaré inequality

$$
\frac12\int\rho|\nabla f|^2
\geq\lambda_N\int\rho|f|^2,
\qquad \int\rho f=0,
\tag{33}
$$

for real gauge-invariant amplitudes. Equations (7) and (33) would control real scalar trial vectors orthogonal to $\Omega$. They would not give a lower bound for every physical vector orthogonal to $\Omega$. Complex amplitudes retain the current term in (6), and arbitrary physical states retain the normal component and its coupling. Even if the current happened to vanish, the theorem above rules out treating the whole scalar line space as an invariant BFSS sector.

There is a separate spectral limitation: because the full operator has continuum starting at zero, a global positive lower bound on the entire orthogonal complement of the zero mode is not the type of bound one can expect. A negative answer to #70 requires exclusion of positive *point* spectrum in every sufficiently large-rank window $[a/(2N),b/(2N)]$, not a positive gap in the full spectrum. A positive answer requires exact eigenvectors with $2N\varepsilon_N$ tending to a finite nonzero number. A weighted Poincaré inequality for $\rho_N$, even if proved with sharp rank dependence, supplies neither assertion by itself.

The present result closes one specific shortcut: accepted zero modes cannot turn BFSS into an autonomous scalar weighted diffusion by multiplication. Progress through this transform would require quantitative control of $\rho_N$, $j_N$, and the exact normal coupling $\kappa_N$, together with a mechanism controlling embedded spectral atoms of the coupled operator.
