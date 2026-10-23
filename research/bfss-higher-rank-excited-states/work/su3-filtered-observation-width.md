# SU(3) filtered observation width

Date: 2026-10-23. Batch: 093. Status: a numerical singular-value floor for the unchanged complete filtered observation. There are at least $N=2^{108018}$ singular values greater than $1/4$. Consequently every approximation of rank $d<N$ has a definite aggregate error, including an approximation assembled from finitely many radiation wavepackets. This statement concerns the rank of the actual approximation map, not the number of ordinary angular labels in an infinite-rank reducing radiation space. The deductions await independent review.

The unit [ENTRY](../ENTRY.md) was read fully, together with the current [STATUS](../STATUS.md). The physical regular chart and its numerical charge lift are used as accepted in [local physical spectral observation](su3-local-physical-spectral-observation.md), equations (14)–(15). The global filter bounds are those of [filtered radiation deficit](su3-filtered-radiation-deficit.md) and [restricted-sector filtered deficit](su3-restricted-sector-filtered-deficit.md). No earlier chart coefficient, rank calculation or certificate is rerun.

## Unchanged complete operator

Use the full physical $H=H_3$, including every ordinary type, both fermion parities and the complete Clifford module. Keep

$$
\begin{gathered}
R=2^{6019},\qquad S=R+2^{14},\\
P=e_{B_S}\mathbf1_{[0,4]}(H_{B_S}^{\rm phys})r_{B_S},\\
F(E)=E e^{-(E-3/4)^2},\qquad \mathcal A=F(H)P.
\end{gathered}
\tag{1}
$$

The known bounds are $\|F(H)\|\le1$ and

$$
\sup_{q\in\mathbb R}\left|\frac{d}{dq}F(q^2)\right|<16.
\tag{2}
$$

The finite rank of $P$ makes $\mathcal A$ Hilbert–Schmidt. Its singular values are listed with full physical multiplicity. The theorem below concerns $\mathcal A$ itself, not an unfiltered Dirichlet or oscillator observation.

## Physical monochromatic trial space

Use the accepted regular commuting Cartan cube $\mathcal Q\subset\mathbb R^{18}$ of side $R/64$, centered at $|A_*|=R/2$. It lies in $R/4<|A|<3R/4$ and has every root separation greater than $|A|/4$. Its nonidentity Weyl translates are disjoint. The associated-bundle construction with normalized gauge orbit measure gives the actual physical isometry $J$ on this cube, with fast support $|Y|<3/4$ and physical output strictly inside $B_R$.

For one self-adjoint physical charge $Q$ and its complete free regular charge $S_f$, the accepted estimate on this cube is

$$
Q^2=H,\qquad S_f^2=-\tfrac12\Delta_A,\qquad
\|(QJ-JS_f)f\|
\le\frac{2^{66}}R\|f\|_{\mathcal V_f},
\quad
\|f\|_{\mathcal V_f}^2=\|f\|^2+\tfrac12\|\nabla_A f\|^2.
\tag{3}
$$

This is the accepted regular graph constant $C_{1/4}=2^{64}$ at annular lower radius $R/4$. The exact density, gauge action, full slow Clifford coefficient and every fast charge output are included.

Tile $\mathcal Q$ by disjoint open cubes of side

$$
w=2^{12},\qquad
m=\frac{R}{64w}=2^{6001},\qquad
N=m^{18}=2^{108018}.
\tag{4}
$$

For each cell $\mathcal Q_j$, let $b_j$ be its normalized real product of first Dirichlet sine modes, extended by zero. Choose a common $p\in\mathbb R^{18}$ with $|p|^2=3/2$ and a unit slow Clifford vector $v_p$ satisfying

$$
S_f(p)v_p=q_0v_p,\qquad q_0=\sqrt3/2.
\tag{5}
$$

Set $f_j=b_j e^{ip\cdot A}v_p$ and $u_j=Jf_j$. The $u_j$ form an orthonormal physical family. Cell boundaries have measure zero, the zero extensions belong to the first-order form domain, and the unchanged isometry loses no dimension under gauge descent. Let $\mathcal U$ be their $N$-dimensional span.

The following bounds are uniform on the entire span, not just on its chosen basis. For $f=\sum_j c_jf_j$ with $\|f\|=1$, disjoint cell supports and the common carrier imply

$$
\|(S_f-q_0)f\|=\frac{3\pi}{w},\qquad
\frac12\|\nabla_A f\|^2
=\frac34+\frac{9\pi^2}{w^2}<1,
\qquad \|f\|_{\mathcal V_f}<2.
\tag{6}
$$

The derivative cross term with the carrier has zero real part in every cell. The first identity uses the actual Clifford symbol norm $|\xi|/\sqrt2$. Thus no matrix norm is estimated by a sum over $N$ columns.

Equations (3) and (6) give the uniform physical charge residual

$$
\boxed{
\|(Q-q_0)u\|
\le\frac{3\pi}{2^{12}}+\frac{2^{67}}R
<2^{-8}=:e_0,
\qquad u\in\mathcal U,\ \|u\|=1.
}
\tag{7}
$$

For the last strict bound, $3\pi<12$ and $2^{67}/R<2^{-10}$. All vectors in $\mathcal U$ are supported strictly inside $B_R$. No global Hamiltonian residual or second charge application is required, and no ordinary angular projection is imposed on this trial space.

## Singular-value floor after both filters

The actual global charge spectral theorem and (2), (7) imply

$$
\|F(H)u-\tfrac34u\|<16e_0,
\qquad
\sqrt{q_H[u]}\le q_0+e_0.
\tag{8}
$$

Since $u$ is a physical Dirichlet form vector on $B_S$ with the same form value, the local spectral theorem gives

$$
\|(1-P)u\|\le\tfrac12(q_0+e_0).
\tag{9}
$$

It is not asserted that the zero extension of a Dirichlet eigenvector is in $D(H)$, or that $P$ commutes with $Q$ or $H$. Equations (8)–(9) only use the common compact form vector $u$.

Therefore every unit $u\in\mathcal U$ satisfies

$$
\begin{aligned}
\|\mathcal A u\|
&\ge\tfrac34-16e_0-\tfrac12(q_0+e_0)\\
&=\frac{351}{512}-\frac{\sqrt3}{4}
=:\mu>\frac14.
\end{aligned}
\tag{10}
$$

The strict final comparison is exact: $223^2=49729>49152=3\cdot128^2$. In particular

$$
\boxed{
P_{\mathcal U}\mathcal A^*\mathcal A P_{\mathcal U}
\ge\mu^2P_{\mathcal U},\qquad
s_N(\mathcal A)\ge\mu>\tfrac14,
\qquad N=2^{108018}.
}
\tag{11}
$$

This lower bound survives the unchanged physical energy filter $F(H)$ and the complete Dirichlet filter $P$. It is stronger than a large rank of $P$ alone: a large-rank observation could in principle have had all but a few singular values suppressed by $F(H)$.

## Finite-rank approximation width

For any bounded operator $B$ of rank at most $d$, its restriction to $\mathcal U$ has a kernel of dimension at least $(N-d)_+$. Choose an orthonormal family in that kernel. Equation (10), summed only over this family in the Hilbert–Schmidt norm, proves

$$
\boxed{
\|\mathcal A-B\|_{\rm HS}^2
\ge\mu^2(N-d)_+
>\frac{N-d}{16}\quad(d<N).
}
\tag{12}
$$

The same argument gives $\|\mathcal A-B\|\ge\mu>1/4$ when $d<N$. It does not require the range of $B$ to consist of radiation.

For an orthogonal radiation projection $P_{\rm fin}$ of finite rank $d$, take $B=P_{\rm fin}\mathcal A$. Then

$$
\boxed{
\|(1-P_{\rm fin})F(H)P\|_{\rm HS}^2
\ge\mu^2(N-d)_+.
}
\tag{13}
$$

Similarly, if a finite-time channel fit is $\Omega_T C$ and has rank at most $d<N$, its fit error alone exceeds $1/4$. It cannot meet the aggregate target $\epsilon_{\rm fit}+\epsilon_{\rm Cook}<2^{-9015}$ from the complete filtered criterion. Reducing the per-column propagation error cannot remove this fit obstruction.

The argument uses a symbolic orthonormal space of explicit physical packets. No $N$-column basis, Gram matrix, or spectral list is allocated or evaluated.

## Angular-frame interpretation and limit

For an angular cutoff $M$, a single fixed child coefficient and single fixed radial momentum profile with every outer harmonic through $M$ and the complete outer Clifford module have dimension

$$
D_M=256\left[\binom{M+8}{8}+\binom{M+7}{8}\right].
\tag{14}
$$

The harmonic identity follows by summing
$\dim\mathcal H_\ell(S^8)=\binom{\ell+8}{8}-\binom{\ell+6}{8}$.
For the [explicit uniform angular family](binary-uniform-angular-frame.md) with $M=2^{2000}$,

$$
D_M<2^{17}M^8=2^{16017}.
\tag{15}
$$

Here each binomial is at most $(M+8)^8\le(2M)^8$. Thus, regardless of how accurately that finite wavepacket frame propagates, its orthogonal range projection has residual at least

$$
\boxed{
\|(1-P_{{\rm frame},M})F(H)P\|_{\rm HS}^2
>\frac{2^{108018}-2^{16017}}{16}.
}
\tag{16}
$$

Equation (16) concerns that finite-dimensional frame range. It must not be applied to its reducing closure under $H$, to a complete radial/child channel, or to a radiation projection containing finitely many angular labels but infinitely many multiplicity directions. Those spaces can have infinite rank. The width theorem also does not count how many distinct ordinary labels are needed: the large trial space contains physical multiplicity as well as angular degrees.

The new angular family can therefore give a substantial proved lower bound on captured trace while a finite-frame representation remains far from a complete fit. A viable aggregate certificate must represent at least the effective rank in (11), or control the remaining infinite channel directions implicitly with an operator estimate. The theorem does not rule out either option, invalidate the filtered criterion, or imply point spectrum. The original higher-rank assertion remains unresolved.
