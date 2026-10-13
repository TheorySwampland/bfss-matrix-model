# Potential-frame kinetic constraint

## Result

The homogeneous Yukawa multiplier generates an additional small kinetic observable on every compact physical vector whose normalized form energy is at most the radial semiclassical scale. The argument retains the actual Clifford ordering and the full fermion module.

Put

$$
d=N^2-1,\qquad h=d^{-1},\qquad s=\sqrt{d/N},\qquad \delta=(Nd)^{-1/2},\qquad x=|y|,
$$

and use the actual physical Hamiltonian and Cartesian charges from [the scalar force derivation](core-force-packet.md#actual-cartesian-charge):

$$
L=-h^2\Delta_y+2\Phi(y)+2s^2v(y),\qquad
\Phi(y)=xf(\omega)=\delta\mathcal J(A(y)),\qquad
Q_\alpha=-ih\sum_jc(E_je_\alpha)\partial_j+c(Be_\alpha).
\tag{1}
$$

The coefficient maps and the Clifford convention are specified below. Define the actual first-order observable

$$
\mathscr P_{A,\alpha}=h\sum_jc(AE_je_\alpha)\partial_j.
\tag{2}
$$

For every fixed outer radius $\rho$ and fixed $E_0$, every physical form vector $u$ supported in $x\le\rho$, with $n=\|u\|$ and $e=q_L[u]$, satisfies

$$
\boxed{
\begin{aligned}
\|\delta^{-1}[Q_\alpha,\Phi]u\|^2
&\le C_\rho\left[s^{-1}n(n+\sqrt e)+\sqrt N\sqrt e(n+\sqrt e)\right],\\
e\le E_0n^2\quad\Longrightarrow\quad
\|\mathscr P_{A,\alpha}u\|^2
&\le C_{\rho,E_0}\left[s^{-1}n^2+\sqrt{Ne}\,n\right].
\end{aligned}}
\tag{3}
$$

Consequently,

$$
\boxed{
q_L[u]\le C_0h\|u\|^2
\quad\Longrightarrow\quad
\|\mathscr P_{A,\alpha}u\|\le C_{\rho,C_0}s^{-1/2}\|u\|
=O(N^{-1/4})\|u\|.
}
\tag{4}
$$

This applies to the entire true physical Dirichlet packet $\operatorname{Ran}\mathbf1_{[0,\eta]}(L)$ on a fixed ball or annulus when $\eta\le C_0h$. In particular it applies at the original mass window $\varepsilon=b/(dN^{4/3})$. It also applies to compactly localized vectors of the global low spectral packet, as explained below.

These are forty-second-batch derivations, pending independent review. They require no invariance of a spectral interval under matrix multiplication. They constrain a Clifford-valued derivative and do not yet imply an ordinary scalar curl-energy estimate, a coupled angular count, or the existence or exclusion of a positive spectral atom.

## Convention

Use trace-orthonormal Hermitian color generators $T_a$, with real bracket $[X,Y]_{\mathfrak g}=-i(XY-YX)$ and structure constants $[T_a,T_b]_{\mathfrak g}=f_{abc}T_c$. The matrix of $\operatorname{ad}_{T_a}$ has entries $(A_a)_{bc}=-f_{abc}$. The real symmetric gamma matrices obey $\{\gamma^i,\gamma^j\}=2\delta_{ij}$, and $\gamma^{ij}=\gamma^i\gamma^j$ for $i<j$.

On the real coefficient space $\mathfrak{su}(N)\otimes\mathbb R^{16}$, set

$$
\begin{aligned}
(E\xi)^a&=\sum_i y_i^a\gamma^i\xi,& E_j&=\partial_jE,\\
A(y)&=\sum_i\operatorname{ad}_{y_i}\otimes\gamma^i,& A_j&=\partial_jA,\\
(b\xi)^a&=-\sum_{i<j}[y_i,y_j]_{\mathfrak g}^a\gamma^{ij}\xi,& B&=s b,\\
v(y)&=\frac12\sum_{i<j}\|[y_i,y_j]_{\mathfrak g}\|_{\rm HS}^2.
\end{aligned}
\tag{5}
$$

Write $c_r=\sqrt2\psi_r$, so $\{c_r,c_t\}=2\delta_{rt}$, $c(z)^*=c(z)$ for real $z$, and $c(z)^2=|z|^2I$. For a real skew matrix $M$, use

$$
\mathcal J(M)=-\frac i4c^{\mathsf T}Mc,\qquad
[\mathcal J(M),c(z)]=-ic(Mz),\qquad
[\mathcal J(M),\mathcal J(K)]=-i\mathcal J([M,K]).
\tag{6}
$$

Thus the choice of sign is fixed throughout, including the color generators. On the physical form space,

$$
\|Q_\alpha u\|^2=q_L[u],\qquad \alpha=1,\ldots,16.
\tag{7}
$$

The coefficients preserve the physical gauge constraint. The physical charge identity is used only as a form identity; no self-adjoint Dirichlet realization of a charge is asserted.

The following previously derived bounds will be used:

$$
\begin{gathered}
\|A(y)\|\le6x,\qquad \|A(y)\|_{\rm HS}^2=32Nx^2,\qquad
F_j=\mathcal J(A_j),\qquad \left\|(F_j)_j\right\|\le\sqrt{240Nd},\\
\|\Phi(y)\|\le4\sqrt2\,x,\qquad
\left\|([\mathcal J(A(y)),F_j])_j\right\|\le C_\rho\sqrt{Nd}\quad(x\le\rho).
\end{gathered}
\tag{8}
$$

Here and below $(T_j)_j$ denotes the operator column. The coefficient row bound is proved in [the complete coefficient calculation](core-low-degree-yukawa.md), and the last bound is the [bounded-frequency quadratic column estimate](core-yukawa-mass-image.md#actual-yukawa-column). Positivity of the scalar potential and (8) imply

$$
\|h\nabla u\|^2+2s^2\int v(y)|u(y)|^2\,dy
\le e+C_\rho n^2.
\tag{9}
$$

## Exact charge commutator

Since $\partial_j\Phi=\delta F_j$, the product rule and (6) give

$$
\boxed{
\delta^{-1}[Q_\alpha,\Phi]
=\mathscr P_{A,\alpha}-ihC_\alpha+ic(ABe_\alpha),\qquad
C_\alpha=\sum_jc(E_je_\alpha)F_j.
}
\tag{10}
$$

The ordering in $C_\alpha$ is part of the identity. Its naive separate row bound is too large. The symmetric Spin(9) Fierz identity reduces it to a color Dirac operator.

In the gamma convention above, the identity is

$$
\sum_i\left(
\gamma^i_{\alpha\beta}\gamma^i_{\gamma\nu}
+\gamma^i_{\alpha\gamma}\gamma^i_{\beta\nu}
+\gamma^i_{\alpha\nu}\gamma^i_{\gamma\beta}
\right)
=\delta_{\alpha\beta}\delta_{\gamma\nu}
+\delta_{\alpha\gamma}\delta_{\beta\nu}
+\delta_{\alpha\nu}\delta_{\gamma\beta}.
\tag{11}
$$

Equation (11) is the algebraic identity imported from P. V. Buividovich, M. Hanada and A. Schäfer, [*Quantum chaos, thermalization and entanglement generation in real-time simulations of the BFSS matrix model*, arXiv:1810.03378, Appendix E, equation (89)](https://arxiv.org/html/1810.03378#A5). No dynamical approximation or conclusion from that paper is imported.

Define

$$
G_a=\mathcal J(A_a\otimes I_{16})
=\frac i4\sum_{b,c,\beta}f_{abc}c_{b\beta}c_{c\beta},\qquad
G_a^{(\alpha)}=\frac i4\sum_{b,c}f_{abc}c_{b\alpha}c_{c\alpha}.
\tag{12}
$$

Expanding $C_\alpha$ gives $(i/4)f_{abc}\gamma^i_{\beta\alpha}\gamma^i_{\gamma\nu}c_{a\beta}c_{b\gamma}c_{c\nu}$, summed over repeated indices. Every color contraction produced by permuting the three Clifford factors vanishes because it identifies two indices of $f_{abc}$. The remaining cubic contraction is symmetric in $\beta,\gamma,\nu$: simultaneous exchange of the color and spinor slots produces two minus signs. Symmetrize the gamma tensor in these three indices and apply (11). All three resulting delta terms are equal after the same relabeling. Hence

$$
\boxed{C_\alpha=\sum_a c_{a\alpha}G_a.}
\tag{13}
$$

In these signs, $[G_a,c_{b\alpha}]=-if_{abc}c_{c\alpha}$ and $[G_a,G_b]=-if_{abc}G_c$. In particular $C_\alpha$ is Hermitian, since $\sum_a[G_a,c_{a\alpha}]=0$. Directly squaring (13) gives

$$
\boxed{
C_\alpha^2=\mathcal C_G+2\sum_aG_a^{(\alpha)}G_a,
\qquad \mathcal C_G=\sum_aG_a^2.
}
\tag{14}
$$

Indeed the antisymmetric part of $c_{a\alpha}c_{b\alpha}G_aG_b$ is $-2\sum_aG_a^{(\alpha)}G_a$, while commuting $G_a$ through the second Clifford factor contributes $+4\sum_aG_a^{(\alpha)}G_a$. This proves (14) without a fermion trace.

For completeness, both required Casimir bounds follow from their weights. With roots of squared length two, $|\varrho|^2=Nd/12$ and $C(\lambda)=(\lambda,\lambda+2\varrho)$. The Clifford module for sixteen real adjoint copies has a color-invariant complex polarization into eight exterior adjoint copies. Every highest weight is dominated by $16\varrho$, giving $\mathcal C_G\le C(16\varrho)I=24Nd\,I$. For one real adjoint copy, each positive-root real two-plane contributes weights $\pm\beta/2$, while the Cartan directions have zero weight. Every highest weight is therefore dominated by $\varrho$, giving $\sum_a(G_a^{(\alpha)})^2\le C(\varrho)I=(Nd/4)I$. This reasoning also covers odd $d$ by restricting the full Clifford module to the one-spinor Clifford subalgebra; additional multiplicities have no effect on the weights.

Operator Cauchy--Schwarz in (14) now yields

$$
\boxed{
\|C_\alpha\|\le\sqrt{24+2\sqrt6}\,\sqrt{Nd},\qquad
h\|C_\alpha\|\le C s^{-1}.
}
\tag{15}
$$

## Potential term

The exact coefficient identity from [the force calculation](core-force-packet.md#actual-cartesian-charge) is

$$
Ab=\mathcal G,\qquad
(\mathcal G\xi)^a=\sum_i(\partial_{y_i^a}v)\gamma^i\xi,\qquad
\sum_\alpha|\mathcal Ge_\alpha|^2=16|\nabla v|^2.
\tag{16}
$$

The physical force estimate there gives $s^2\||\nabla v|u\|^2\le C_\rho(e+s^{-1}n^2)$. Consequently

$$
\boxed{
\|c(ABe_\alpha)u\|^2
\le C_\rho(e+s^{-1}n^2).
}
\tag{17}
$$

This is a form estimate for every compact physical input, not a premise restricted to an eigenvector.

## Second commutator

Let $R_\alpha=[Q_\alpha,\Phi]$ and $S_\alpha=[\Phi,R_\alpha]$. Define $\mathscr P_{A^2,\alpha}=h\sum_jc(A^2E_je_\alpha)\partial_j$ and $C_{A,\alpha}=\sum_jc(AE_je_\alpha)F_j$. Differentiating the multiplication coefficient in the first-order part of (10) gives the full expansion

$$
\boxed{
\delta^{-2}S_\alpha
=-i\mathscr P_{A^2,\alpha}-hC_{A,\alpha}
-ih[\mathcal J(A),C_\alpha]+c(A^2Be_\alpha).
}
\tag{18}
$$

In particular the term $-hC_{A,\alpha}$ must be kept; commuting only the Clifford coefficient misses the derivative of $\mathcal J(A(y))$.

For fixed $\alpha$, the positive matrix $\sum_jE_je_\alpha(E_je_\alpha)^{\mathsf T}$ is bounded above by $9I$. Thus (8) gives

$$
\sum_j|AE_je_\alpha|^2\le9\|A\|_{\rm HS}^2\le C_\rho N,
\qquad
\sum_j|A^2E_je_\alpha|^2\le C_\rho N.
\tag{19}
$$

The Clifford row norm is exactly the square root of the corresponding scalar sum, because $c(z_j)c(z_j)^*=|z_j|^2I$. Using (8), (19), and $N/\sqrt d=O(1)$ gives

$$
\|\mathscr P_{A^2,\alpha}u\|\le C_\rho\sqrt N\|h\nabla u\|,
\qquad
h\|C_{A,\alpha}\|\le C_\rho h\sqrt N\sqrt{Nd}\le C_\rho.
\tag{20}
$$

The remaining cubic term has a dimension-independent frequency estimate. More generally, for any Clifford polynomial $T$ of degree at most $k$ and real skew $A$ with $\|A\|\le\Lambda$, conjugation $e^{it\mathcal J(A)}Te^{-it\mathcal J(A)}$ is a finite sum of frequencies in $[-k\Lambda,k\Lambda]$: each Clifford factor transforms by the one-particle rotation $e^{tA}$. A fixed smooth Fourier cutoff equal to one on this band has a derivative-reproducing inverse Fourier kernel of $L^1$ norm $C_k\Lambda$. Integrating that kernel against the conjugated operator and using its constant norm proves $\|[\mathcal J(A),T]\|\le C_k\Lambda\|T\|$. This is the same elementary argument as the quadratic-column lemma, applied to a cubic polynomial. Applying it to (13) and (15) gives

$$
h\|[\mathcal J(A),C_\alpha]\|\le C_\rho h\sqrt{Nd}=C_\rho s^{-1}.
\tag{21}
$$

Finally $|Be_\alpha|^2\le\|B\|_{\rm HS}^2=32s^2v(y)$, so (8)--(9) imply $\|c(A^2Be_\alpha)u\|\le C_\rho(\sqrt e+n)$. Equations (18)--(21) prove

$$
\boxed{
\|S_\alpha u\|\le C_\rho\delta^2\sqrt N\left(\|h\nabla u\|+n+\sqrt e\right)
\le C_\rho\delta^2\sqrt N(n+\sqrt e).
}
\tag{22}
$$

The many-particle norm of $\mathcal J(A)$ is never used in the cubic frequency step.

## Positive double commutator

On the smooth physical core, $R_\alpha^*=-R_\alpha$, and $Q_\alpha^2=L$. Expanding a commutator of $Q_\alpha^2$ gives the exact identity

$$
\boxed{
[\Phi,[L,\Phi]]=2R_\alpha^*R_\alpha+\{Q_\alpha,S_\alpha\}.
}
\tag{23}
$$

For example, $[L,\Phi]=Q_\alpha R_\alpha+R_\alpha Q_\alpha$, and commuting $\Phi$ through the two charges contributes $-2R_\alpha^2=2R_\alpha^*R_\alpha$. Therefore its form version is

$$
2\|R_\alpha u\|^2
=\langle u,[\Phi,[L,\Phi]]u\rangle
-2\operatorname{Re}\langle Q_\alpha u,S_\alpha u\rangle.
\tag{24}
$$

The Hamiltonian potential commutes with $\Phi$, and $\Delta\Phi=0$. Direct differentiation gives

$$
[\Phi,[L,\Phi]]
=2h^2\sum_j(\partial_j\Phi)^2
-2h^2\sum_j[\Phi,\partial_j\Phi]\partial_j.
\tag{25}
$$

The derivative column in (8) implies $\|((\partial_j\Phi))_j\|\le\sqrt{240}$ and $\|([\Phi,\partial_j\Phi])_j\|\le C_\rho\delta$. Hence

$$
\left|\langle u,[\Phi,[L,\Phi]]u\rangle\right|
\le C_\rho\left(h^2n^2+h\delta n\|h\nabla u\|\right).
\tag{26}
$$

Use (7), (9), and (22) in (24), then divide by $\delta^2$. The identities $h/\delta=s^{-1}$ and $h^2/\delta^2=s^{-2}$ give

$$
\|\delta^{-1}R_\alpha u\|^2
\le C_\rho\left[
s^{-2}n^2+s^{-1}n(n+\sqrt e)
+\sqrt N\sqrt e(n+\sqrt e)
\right].
\tag{27}
$$

Since $s\ge1$, this proves the first part of (3). Subtract the last two terms of (10) using (15) and (17). When $e\le E_0n^2$, the terms $e$ and $\sqrt N e$ are absorbed into $C_{E_0}\sqrt{Ne}\,n$, while $s^{-2}n^2\le s^{-1}n^2$. This proves the second part of (3). Finally $\sqrt{Nh}=s^{-1}$ proves (4).

## Domain and global observation

Begin with smooth compactly supported physical tests. Every algebraic identity above is then a finite polynomial differential identity. On a fixed ball or annulus, multiplication by $\Phi$ and its powers preserves the physical zero-trace form space. At fixed rank, all coefficients and their derivatives in $R_\alpha$ and $S_\alpha$ are bounded on the compact domain, so those first-order expressions map its $H^1$ form space continuously into $L^2$.

Equation (24) extends by form approximation: its right side is interpreted by (25)--(26) and the pairing $\langle Q_\alpha u,S_\alpha u\rangle$. The approximants can be made physical by compact-group averaging. On a compact domain the potential is bounded at fixed rank, so the $L$ form norm is equivalent to the $H^1$ norm. No boundary integration applies a charge twice to a general Dirichlet vector, and no charge is required to preserve the self-adjoint Hamiltonian domain. The same argument applies to global physical form vectors with fixed compact support.

Let now $L$ denote the global physical operator, $u\in\operatorname{Ran}\mathbf1_{[0,\eta]}(L)$, $\|u\|=1$, and let $\chi(x)$ be a fixed smooth compact radial cutoff. Scalar IMS and the spectral bound give

$$
q_L[\chi u]
=\operatorname{Re}\langle\chi^2u,Lu\rangle+h^2\||\nabla\chi|u\|^2
\le C_\chi(\eta+h^2),\qquad \|\chi u\|\le C_\chi.
\tag{28}
$$

Use the unsimplified form estimate (27), (15), and (17) with the compact vector $\chi u$. If $\eta\le C_0h$, they yield

$$
\boxed{\|\mathscr P_{A,\alpha}\chi u\|\le C_{\chi,C_0}s^{-1/2}.}
\tag{29}
$$

Thus the compact observation applies to the full global packet, including its continuous part. It is an absolute estimate for a normalized global input; it does not bound the Rayleigh quotient of $\chi u$ after dividing by a possibly very small observed norm.

## Angular derivative left unresolved

The coefficient underlying (2) has the exact gamma decomposition

$$
\sum_{i,k}(\operatorname{ad}_{y_k}\partial_i)\otimes\gamma^k\gamma^i
=\left(\sum_i\operatorname{ad}_{y_i}\partial_i\right)\otimes I
+\sum_{k<i}(\operatorname{ad}_{y_k}\partial_i-\operatorname{ad}_{y_i}\partial_k)\otimes\gamma^{ki}.
\tag{30}
$$

Here $\partial_i$ denotes the color gradient, and (30) is the coefficient map subsequently contracted with the actual Clifford generators and the external spinor $e_\alpha$. Its grade-zero part is the orbital Gauss coefficient; the physical constraint relates it to the fermionic color generator. The grade-two part is the color-valued curl derivative. Equation (4) bounds their actual contracted sum.

Recovering a scalar sum of curl squares would require expanding the sum over $\alpha$ of the actual first-order norms, retaining the commutators of the coefficient vector fields and the resulting quadratic fermion term. Gamma trace orthogonality alone does not justify dropping those terms. No such scalar coercivity or comparison with an auxiliary angular Casimir is claimed here.

The forty-third-batch [scalar active kinetic theorem](core-curl-coercivity.md) completes that expansion, bounds the retained fermion correction, and controls the further curvature term by physical scalar localization. It obtains the full ordinary color-active derivative bound on compact physical low-form vectors. Common commuting directions and small color frequencies remain; no angular count follows.
