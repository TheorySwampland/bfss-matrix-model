# Multiplicity of low angular potential

The thirty-eighth-batch [uniform second moment](core-potential-band-count.md) strengthens the scalar upper-count limitation to a sufficiently broad two-sided compressed-potential interval, with the stated high-color and degree margins. The injection retains exponential dimension but does not preserve common kinetic equations or control the full angular square.

The thirty-seventh-batch [universal holomorphic Ward calculation](core-high-color-family.md) proves the exact scalar mean for every degree-$\ell$ invariant holomorphic polynomial and constructs exponential multiplicity at auxiliary color Casimir of order $d^2$. Its full interacting variance and natural-annulus energy remain large. This strengthens the scalar upper-count obstruction without supplying a full radial low count.

## Result

The actual scalar BFSS angular potential has a large physical low-Rayleigh subspace even after imposing a natural angular band and the positive branch of one actual angular charge. This prevents replacing the remaining core count by a small count for the scalar potential alone at the thresholds specified below. The construction is explicit and uses the complete canonical fermion module.

Put $d=N^2-1$, $D=9d$, and $a=(D-1)/2$. For every integer $k\ge0$, there is a physical angular subspace $\mathcal W_k$ such that

$$
\begin{gathered}
\dim\mathcal W_k=(d+1)^3,\qquad
\ell\big|_{\mathcal W_k}=2k,\qquad
A_\xi\big|_{\mathcal W_k}=a+2k,\\
P_{\mathcal W_k}vP_{\mathcal W_k}
=\mu_{k,N}P_{\mathcal W_k},\qquad
\boxed{\displaystyle
\mu_{k,N}=\frac{N(36d+30k)}{(9d+4k)(9d+4k+2)}.}
\end{gathered}
\tag{1}
$$

Here $\xi$ is any fixed real unit supercharge label, $A_\xi$ is its free angular Dirac operator, and

$$
v(\omega)=\frac12\sum_{i<j}\|[\omega_i,\omega_j]\|_{\mathrm{HS}}^2,
\qquad |\omega|=1.
\tag{2}
$$

For $k/d\to\eta\in[0,\infty)$,

$$
\mu_{k,N}
=\frac Nd\left[\frac{36+30\eta}{(9+4\eta)^2}+o(1)\right].
\tag{3}
$$

In particular $k\asymp d$ lies in the natural angular regime and still has potential of order $N^{-1}$ with multiplicity of order $N^6$. This is a variational statement about the compressed scalar multiplier, not a statement about its point spectrum on the full sphere.

The same subspace has zero diagonal Yukawa compression, and the Hamiltonian restricted to radial functions with angular values in $\mathcal W_k$ has a gap of order $N^{7/3}$ when $k\asymp d$. Thus these vectors are not candidates for the desired $O(N^{-1})$ energy states. They show precisely which information is lost in passing from the full radial charge system to a scalar-potential count. These are direct thirty-second-batch derivations, pending independent review.

The thirty-third batch constructs a different vacuum adapted to all sixteen free charges and takes its full Spin(9) orbit. That [common highest-weight family](core-joint-highest-weight.md) has dimension of order $N^{14}$, the same scalar-potential quotient, and an explicitly positive interacting variance. Its actual restricted radial energy remains of order $N^{7/3}$; neither construction supplies a low BFSS state.

## Physical polynomial and fermion

Use the canonical real symmetric spatial gamma matrices $\gamma^i$ and Hermitian fermions $\psi_\alpha^b$ with $\{\psi_\alpha^b,\psi_\beta^c\}=\delta_{\alpha\beta}\delta_{bc}$. The selected charge has free Clifford generators

$$
\Gamma_{ib}^{\xi}=\sqrt2\sum_\alpha(\gamma^i\xi)_\alpha\psi_\alpha^b,
\qquad
\{\Gamma_{ib}^{\xi},\Gamma_{jc}^{\xi}\}=2\delta_{ij}\delta_{bc}.
\tag{4}
$$

The real vectors $\gamma^1\xi$ and $\gamma^2\xi$ are orthonormal. Complete them to an orthonormal basis of the sixteen-dimensional real spinor coefficient space, and pair the remaining fourteen vectors arbitrarily. This gives eight complex fermion flavors $c_{b,s}$, with

$$
c_{b,1}=\frac1{\sqrt2}
\sum_\alpha[(\gamma^1\xi)_\alpha+i(\gamma^2\xi)_\alpha]\psi_\alpha^b,
\qquad
\Gamma_{1b}^{\xi}+i\Gamma_{2b}^{\xi}=2c_{b,1}.
\tag{5}
$$

The full fermion module is the Fock space of eight copies of the complex adjoint. Its vacuum $\Omega$ is gauge invariant: the quadratic color generator is the exterior action and has zero vacuum constant because the adjoint generator has zero trace. Define three invariant pair creators on six of the other seven flavors,

$$
K_j=\sum_{b=1}^d c_{b,2j}^{*}c_{b,2j+1}^{*},
\qquad j=1,2,3,
\qquad
\mathcal S=\operatorname{span}\{
K_1^{r_1}K_2^{r_2}K_3^{r_3}\Omega:0\le r_j\le d\}.
\tag{6}
$$

Each $K_j$ contracts two adjoint indices with the invariant real inner product. Its powers up to degree $d$ are nonzero, as seen by expanding over distinct color indices. Different triples $(r_1,r_2,r_3)$ have different flavor occupations and are orthogonal. Thus $\dim\mathcal S=(d+1)^3$. Every vector in $\mathcal S$ is a fermion gauge singlet, has even fermion parity, and is annihilated by every $c_{b,1}$.

Let

$$
z_b=x_1^b+i x_2^b,\qquad
q=z\cdot z=\operatorname{Tr}(X_1+iX_2)^2,\qquad
p_k=q^k.
\tag{7}
$$

This gauge-invariant polynomial is harmonic and homogeneous of ordinary degree $2k$. It is also invariant under common real $O(d)$ rotations of all color coordinate vectors; this larger invariance will be used only for an integration identity, not as a symmetry of the BFSS potential. For $\sigma\in\mathcal S$,

$$
\sum_{i,b}\Gamma_{ib}^{\xi}\partial_{x_i^b}(p_k\sigma)
=2kq^{k-1}\sum_bz_b(\Gamma_{1b}^{\xi}+i\Gamma_{2b}^{\xi})\sigma=0.
\tag{8}
$$

The selected free Dirac equation therefore makes $p_k\sigma$ monogenic. With the [actual polar convention](core-angular-transfer.md#chiral-angular-pencil), restriction to the sphere gives $A_\xi(p_k\sigma)=(a+2k)p_k\sigma$. Set

$$
\mathcal W_k=\{p_k\sigma\big|_{S^{D-1}}:\sigma\in\mathcal S\}.
\tag{9}
$$

This proves the dimension, physical gauge invariance, ordinary degree, and positive-branch assertions in (1). No condition is imposed on total Spin(9) type. Only one selected angular charge has been diagonalized; (8) is not a solution of all sixteen interacting charge equations.

## Color average

For fixed real vectors $x_i\in\mathbb R^d$, write

$$
\Delta_{ij}=|x_i|^2|x_j|^2-(x_i\cdot x_j)^2.
\tag{10}
$$

The structure constants in the trace-orthonormal color basis obey $\sum_{a,b,c}f_{abc}^2=2Nd$. The commutator map from $\Lambda^2\mathbb R^d$ to $\mathbb R^d$ has squared Hilbert--Schmidt norm $Nd$. Averaging its squared value on the wedge of two commonly rotated vectors therefore gives

$$
\int_{O(d)}\|[Rx_i,Rx_j]\|_{\mathrm{HS}}^2\,dR
=\frac{2N}{d-1}\Delta_{ij}.
\tag{11}
$$

For example, the averaged quadratic form on $\Lambda^2\mathbb R^d$ is scalar by orthogonal invariance; its trace divided by $d(d-1)/2$ gives the coefficient in (11). Hence the common-color average of the quartic potential is

$$
\int_{O(d)}V(RX)\,dR
=\frac{N}{d-1}\sum_{i<j}\Delta_{ij},
\qquad V(X)=|X|^4v(X/|X|).
\tag{12}
$$

Since $|p_k|^2$ and sphere measure are invariant under this common rotation, (12) can be inserted into the expectation weighted by $|p_k|^2$. As a rough bound, $\sum_{i<j}\Delta_{ij}\le|X|^4/2$, giving $\mu_{k,N}\le N/[2(d-1)]$. The following moment calculation gives the sharper exact value in (1).

## Exact spherical moment

Use the normalized Gaussian measure $\pi^{-D/2}e^{-|X|^2}dX$, and let $\mathbb E_k$ denote expectation after weighting by $|q|^{2k}$ and normalizing. Put $t=|z|^2$, $s=|X|^2$. Then

$$
Z_k:=\mathbb E|q|^{2k}=4^k k!(d/2)_k,\qquad
t\sim\operatorname{Gamma}(d+2k,1),\qquad
s\sim\operatorname{Gamma}(9d/2+2k,1).
\tag{13}
$$

Here $(u)_k=u(u+1)\cdots(u+k-1)$. One direct derivation of $Z_k$ is to expand the Gaussian generating function

$$
\mathbb E e^{u q+v\overline q}=(1-4uv)^{-d/2}
\tag{14}
$$

near $u=v=0$ and compare coefficients. The two Gamma laws follow from radial homogeneity in $\mathbb C^d$ and $\mathbb R^{9d}$ respectively. In particular

$$
\|p_k\|_{L^2(S^{D-1},d\omega)}^2
=\frac{4^k k!(d/2)_k}{(9d/2)_{2k}},
\qquad
\mathbb E_k|q|^2=2(k+1)(d+2k),
\tag{15}
$$

where sphere measure is normalized to one.

For the first two vectors, $\Delta_{12}=(t^2-|q|^2)/4$. The other seven vectors retain their independent centered real Gaussian laws with coordinate variance $1/2$. Thus

$$
\begin{aligned}
\mathbb E_k\Delta_{12}&=\frac{(d-1)(d+2k)}4,\\
\mathbb E_k(\Delta_{1j}+\Delta_{2j})&=\frac{(d-1)(d+2k)}2
&& (3\le j\le9),\\
\mathbb E_k\Delta_{ij}&=\frac{d(d-1)}4
&& (3\le i<j\le9).
\end{aligned}
\tag{16}
$$

There are seven terms of the second kind and twenty-one of the third. Consequently

$$
\mathbb E_k\sum_{i<j}\Delta_{ij}
=\frac{(d-1)(36d+30k)}4,\qquad
\mathbb E_ks^2=\frac{(9d+4k)(9d+4k+2)}4.
\tag{17}
$$

Radial independence and homogeneity divide the first expectation by the second when passing to the sphere. Substitution in (12) proves (1). Because $v$ is scalar on the fermion module and every vector in $\mathcal W_k$ has the same polynomial factor, this is the compression identity on the whole subspace, not just a list of diagonal expectations.

## Consequence for a potential count

Let $E_I$ be a finite angular projection in the selected positive branch that retains degree $2k$; in particular it can be a degree interval behind the buffer of the [finite Schur comparison](core-schur-transport.md#finite-cutoff-and-buffer). On its physical range define

$$
V_I=E_I\Pi_+v\Pi_+E_I.
\tag{18}
$$

The min--max principle applied to $\mathcal W_k$ gives

$$
\boxed{\quad
n_{[0,\mu_{k,N}]}(V_I)\ge(d+1)^3.
\quad}
\tag{19}
$$

At $N\ge3$, this lower bound already exceeds 255. For an interval with $2k/d\to2\eta>0$, any fixed cutoff constant $C>(36+30\eta)/(9+4\eta)^2$ eventually gives $n_{[0,C/N]}(V_I)\ge(d+1)^3$. The coefficient decreases with $\eta$ and is at most $4/9$; thus every $C>4/9$ works for every such fixed interval containing the chosen degree. No claim is made for an arbitrarily small specified $C$ in a fixed bounded angular interval.

The preceding Schur argument gives an injection from a near-critical Schur subspace into a low-potential subspace. Formula (19) shows that an upper bound of 255 for that target cannot hold at these cutoffs. An injection into a large target neither proves nor disproves a small dimension for the original near-critical subspace. Its radial transport and joint-charge constraints remain essential.

## Yukawa and radial energy

Write $F(X)=\sum_{i,b}x_i^bF_{ib}$ for the actual Yukawa multiplier. Multiplication by one coordinate changes ordinary harmonic degree by $\pm1$, so

$$
P_{\mathcal W_k}F(\omega)P_{\mathcal W_k}=0.
\tag{20}
$$

There is also a useful full-column estimate. Weighted covariance on the sphere is diagonal in the spatial and color indices, with

$$
\begin{aligned}
\mathbb E_{k,S}[\omega_i^b\omega_i^c]
&=\frac{d+2k}{d(9d+4k)}\delta_{bc}&& (i=1,2),\\
\mathbb E_{k,S}[\omega_i^b\omega_i^c]
&=\frac1{9d+4k}\delta_{bc}&& (i\ge3).
\end{aligned}
\tag{21}
$$

The mixed spatial covariances vanish by the phase and reflection symmetries of $|q|^{2k}$. With $S_i=\sum_bF_{ib}^2$ and $S=\sum_iS_i$, this yields, for a unit $\sigma\in\mathcal S$,

$$
\left\|F(\omega)\frac{p_k\sigma}{\|p_k\|}\right\|^2
=\frac{\langle\sigma,[S+(2k/d)(S_1+S_2)]\sigma\rangle}{9d+4k}
\le\frac{80}{3}N.
\tag{22}
$$

The last inequality uses the actual [color-Casimir identity](core-low-degree-yukawa.md#color-decomposition), which gives $S_i\le(80/3)Nd$ on fermion gauge singlets. Thus even the full outgoing Yukawa column of this family is only $O(\sqrt N)$, uniformly in $k$.

Use radial half-density coordinates, so a full vector is $r^{-(D-1)/2}f(r)u(\omega)$ with $u\in\mathcal W_k$. More generally $f$ may take values in $\mathcal W_k$. The restriction of the exact Hamiltonian form is

$$
q_H[f]=\int_0^\infty\left[
\frac12\|f'(r)\|^2+
\left(\frac{\alpha_{k,N}}{r^2}+\mu_{k,N}r^4\right)\|f(r)\|^2
\right]dr,
\qquad
\alpha_{k,N}=\frac{(2k+a)(2k+a-1)}2.
\tag{23}
$$

This follows from the spherical Laplacian eigenvalue at degree $2k$, (1), and (20), first on compactly supported radial functions and then by form closure. The subspace is not invariant under the full Hamiltonian. In particular (23) retains the energy of the full charge image and makes no assumption that the angularly compressed charge is the physical charge.

Pointwise minimization over $r>0$ gives

$$
\frac{\alpha_{k,N}}{r^2}+\mu_{k,N}r^4
\ge\frac3{2^{2/3}}\alpha_{k,N}^{2/3}\mu_{k,N}^{1/3}.
\tag{24}
$$

For $k/d$ in any fixed compact subinterval of $[0,\infty)$, the right side is bounded above and below by positive constants times $N^{7/3}$. The lower estimate persists after imposing any radial Dirichlet ball. These low-potential angular vectors therefore have a large restricted radial energy. Neither their dimension nor their potential expectation supplies exact positive eigenvectors, an upper bound for the true low core count, or a decision on the original mass-accumulation question.

## Schur separation

The same explicit family is far from Schur criticality. Write $T=A_\xi|_{\mathcal H_+}$, $P=\Pi_+B\Pi_+$, and $Z=\Pi_+BC\Pi_+$ as in [the actual Schur normal form](core-schur-transport.md#schur-normal-form). Put $\tau=a+2k$. The exact identity $\{T+1,P\}=2F_{++}$ and the degree shifts $\pm1$ give, for $u\in\mathcal W_k$,

$$
\|Pu\|\le\frac2{2\tau+1}\|F(\omega)u\|,
\qquad
\|T^{-1/2}PT^{-1/2}u\|^2
\le\frac{320N}{3\tau(\tau-1)(2\tau+1)^2}\|u\|^2.
\tag{25}
$$

This holds also after a finite degree compression retaining $\mathcal W_k$. Let $X=tT^{-1/2}PT^{-1/2}$, $Y=tT^{-1/2}ZT^{-1/2}$, and $\mathscr R(t)=X(I-Y^2)^{-1}X$. Since $Y$ is skew-adjoint, the middle factor is a positive contraction. At $t=r^3$ with $r\le\rho\sqrt d\,N^{-1/6}$, (25) yields

$$
\boxed{\quad
\langle u,\mathscr R(r^3)u\rangle
\le\frac{320\rho^6d^3}{3\tau(\tau-1)(2\tau+1)^2}\|u\|^2
\le\frac{C_\rho}{d}\|u\|^2.
\quad}
\tag{26}
$$

Our monogenic degree is even, so this is the even positive Schur block used in the retained coercivity criterion. Thus the large dimension in (19) coexists with a Schur Rayleigh quotient tending to zero, while loss of Schur accretivity occurs near one. The scalar count has lost a decisive constraint already at a fixed radius, before any additional question about radial transport.
