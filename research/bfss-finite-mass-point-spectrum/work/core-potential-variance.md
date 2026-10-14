# Full charge potential variance

## Result

The mean of the sixteen actual BFSS potential drifts has an explicit pointwise fermion spectrum. Its coefficients are the eight skew singular values of a real $16\times16$ cross Gram matrix determined by the cubic invariant of the configuration. The centered sixteen-row potential variance always has a nonzero kernel. Its smallest positive eigenvalue can also approach zero while the spatial Gram matrix remains uniformly positive and the angular quartic potential stays below $2/(3N)$.

An explicit four-block family has spatial Gram matrix bounded below by $I_9/13$, potential $v\le2/(3N)$, and positive potential-variance energy $o(N^{-1})$ after multiplication by $r^4$ at the natural radius. Thus the full-rank conclusion of [Optimized transverse radius barrier](optimized-transverse-radius-barrier.md) does not by itself provide a positive gap on the complement of this pointwise kernel.

These are coefficient statements on the full fermion fiber. They do not count physical angular sections, construct a radial spectral trial, or control the kinetic and mixed terms of the [full radial variance](core-joint-radial-transport.md). The calculation is a thirty-second-batch derivation pending independent review.

## Actual frame

Put $d=N^2-1$, and use trace-orthonormal Hermitian color coordinates with real Lie bracket $[X,Y]_{\mathfrak g}=-i(XY-YX)$. For a unit angular configuration $n=(n_1,\ldots,n_9)$, let

$$
\sum_i\|n_i\|_{\rm HS}^2=1,\qquad
W_{ij}=[n_i,n_j]_{\mathfrak g},\qquad
v(n)=\frac12\sum_{i<j}\|W_{ij}\|_{\rm HS}^2.
\tag{1}
$$

The real symmetric gamma matrices satisfy $\{\gamma^i,\gamma^j\}=2\delta_{ij}I_{16}$. Write $\gamma^{ij}=\gamma^i\gamma^j$ and $\gamma^{ijk}=\gamma^i\gamma^j\gamma^k$ for increasing distinct indices. In the real fermion coefficient space $\mathcal E=\mathfrak{su}(N)\otimes\mathbb R^{16}$, define linear maps from the charge-label space by

$$
(E\xi)^A=\sum_i n_i^A\gamma^i\xi,\qquad
(b\xi)^A=-\sum_{i<j}W_{ij}^A\gamma^{ij}\xi.
\tag{2}
$$

These are the actual radial and potential coefficients of [Radial charge profile](radial-charge-profile.md#actual-radial-operator). Direct Clifford contraction gives

$$
E^TE=I_{16},\qquad b^Tb=2vI_{16}.
\tag{3}
$$

For the first identity, the symmetric spatial Gram matrix cancels every Clifford bivector, leaving $\sum_i\|n_i\|^2I$. For the second, the scalar part of $b^Tb$ is $\sum_{i<j}\|W_{ij}\|^2I$. The remaining possible grade-four coefficients vanish by ad-invariance and Jacobi: for four distinct indices,

$$
\langle W_{ij},W_{kl}\rangle
-\langle W_{ik},W_{jl}\rangle
+\langle W_{il},W_{jk}\rangle=0.
\tag{4}
$$

The grade-two terms cancel upon symmetrizing the two pair labels. This proves (3) directly from the BFSS coefficient rather than an arbitrary matrix model.

The real scalar $h_{ijk}=\langle n_i,[n_j,n_k]_{\mathfrak g}\rangle$ is alternating in its three indices. Contracting (2) therefore gives the exact cubic identity

$$
E^Tb=-3\sum_{i<j<k}h_{ijk}\gamma^{ijk}.
\tag{5}
$$

Terms with a repeated index vanish by ad-invariance; the three remaining placements of the first index give the factor three. Every $\gamma^{ijk}$ is real skew, so $E^Tb$ is skew.

At a point where $v>0$, set

$$
s=\sqrt{2v},\qquad F=b/s,\qquad T=E^TF.
\tag{6}
$$

Equations (3)--(5) imply

$$
F^TF=E^TE=I_{16},\qquad T^T=-T,\qquad \|T\|\le1,
\qquad
T=-\frac3s\sum_{i<j<k}h_{ijk}\gamma^{ijk}.
\tag{7}
$$

Thus the cross Gram matrix is completely specified by the actual cubic invariant. The norm bound follows because $E$ and $F$ are isometries.

## Mean drift spectrum

Use $c(z)=\sqrt2\,\theta(z)$, so $\{c(z),c(w)\}=2\langle z,w\rangle I$ for real coefficients. Abbreviate $e_\alpha=Ee_\alpha^{\rm std}$ and $f_\alpha=Fe_\alpha^{\rm std}$. The actual radial drift from (2) is

$$
B_\alpha=-is\,c(e_\alpha)c(f_\alpha),\qquad
B_\alpha^*=B_\alpha,\qquad B_\alpha^2=s^2I,
\qquad \overline B=\frac1{16}\sum_{\alpha=1}^{16}B_\alpha.
\tag{8}
$$

Skewness of $T$ gives $\langle e_\alpha,f_\alpha\rangle=0$, which proves the Hermiticity and square in (8). Expanding the centered squares gives the positive operator identity

$$
\boxed{
S_B:=\frac1{16}\sum_\alpha(B_\alpha-\overline B)^2
=2vI-\overline B^2\ge0.
}
\tag{9}
$$

Let $t_1,\ldots,t_8\in[0,1]$ denote the eight skew singular values of $T$, including zero values. A common orthogonal change of charge labels leaves $\overline B$ invariant and puts $T$ in real two-dimensional skew blocks. For each block, choose orthonormal vectors $e_1,e_2,g_1,g_2$ with

$$
f_1=t e_2+\sqrt{1-t^2}\,g_1,\qquad
f_2=-t e_1+\sqrt{1-t^2}\,g_2.
\tag{10}
$$

All these four-dimensional spaces can be chosen mutually orthogonal. When $t=1$, the vectors $g_1,g_2$ have zero coefficient and can be supplied from unused fermion directions. There is room to do this for every $N\ge2$, since $16d\ge48$.

On the four-dimensional complex Clifford module of one block, define

$$
\begin{aligned}
H_t&=-i\bigl(c(e_1)c(f_1)+c(e_2)c(f_2)\bigr)\\
&=2tA+\sqrt{1-t^2}(B+C),\\
A&=-ic(e_1)c(e_2),\quad
B=-ic(e_1)c(g_1),\quad C=-ic(e_2)c(g_2).
\end{aligned}
\tag{11}
$$

Here $A^2=B^2=C^2=I$, $B$ and $C$ commute, and $A$ anticommutes with each of them. On the two-dimensional $BC=+1$ sector, $H_t=2tA+2\sqrt{1-t^2}B$ has eigenvalues $\pm2$. On the $BC=-1$ sector, it equals $2tA$ and has eigenvalues $\pm2t$. Therefore its spectrum can equivalently be written as $\epsilon(1+t)+\delta(1-t)$ with $\epsilon,\delta\in\{\pm1\}$.

The eight quadratic blocks commute. Since the full complex fermion module has dimension $2^{8d}$, this proves the complete spectrum, including multiplicity,

$$
\boxed{
\operatorname{spec}\overline B
=\left\{\frac{s}{16}\sum_{j=1}^8
\bigl[\epsilon_j(1+t_j)+\delta_j(1-t_j)\bigr]:
\epsilon_j,\delta_j\in\{\pm1\}\right\}.
}
\tag{12}
$$

Each sign choice in (12) contributes multiplicity $2^{8d-16}$; coincident values have their multiplicities added. The sixteen nonnegative frequencies sum to sixteen, so $\|\overline B\|=s$. If exactly $m$ of the $t_j$ equal one, there are $m$ zero frequencies. The two extreme eigenvalues $\pm s$ consequently each have multiplicity $2^{8d-16+m}$, and

$$
\boxed{\dim\ker S_B=2^{8d-15+m}.}
\tag{13}
$$

This kernel is the direct sum of the common $+s$ and common $-s$ eigenspaces of the sixteen $B_\alpha$. Indeed, (9) shows that a kernel vector satisfies $B_\alpha u=\overline Bu$ for every $\alpha$; its two $\overline B$ spectral components have the asserted common eigenvalues. At $v=0$, every $B_\alpha$ vanishes and the entire fiber is the kernel instead.

There is also an exact formula for the smallest positive eigenvalue of $S_B$. Let

$$
w=\min\{1+t_j,1-t_j:1\le j\le8,\ 1\pm t_j>0\}.
\tag{14}
$$

Ignoring the zero frequencies, the nearest value below $s$ in (12) is $s(1-w/8)$. Since $0<w\le2$, comparison with (9) gives

$$
\boxed{g_B=v\left(\frac w2-\frac{w^2}{32}\right).}
\tag{15}
$$

In particular, if all $t_j<1$, then $w=1-\max_jt_j$. The positive gap need not be continuous when a frequency reaches zero, because the kernel dimension then increases.

## Full-rank configuration

The following actual color-matrix family shows why a lower bound on the spatial Gram eigenvalues cannot uniformly separate $\|T\|$ from one. Let $N=8k$, and set

$$
\tau_i=\sigma_i/\sqrt2,\qquad
\operatorname{Tr}(\tau_i\tau_j)=\delta_{ij},\qquad
[\tau_i,\tau_j]_{\mathfrak g}=\sqrt2\,\epsilon_{ijk}\tau_k.
\tag{16}
$$

Split the color space into four blocks of dimension $2k$. For $a=1,\ldots,4$, let $n_{2a-1}$ and $n_{2a}$ be supported only on block $a$, with respective values $A_q(I_k\otimes\tau_1)$ and $A_q(I_k\otimes\tau_2)$. On each of the four blocks let $n_9$ equal $C_q(I_k\otimes\tau_3)$, where

$$
A_q^2=\frac{1-q}{8k},\qquad
C_q^2=\frac q{4k},\qquad 0<q<1.
\tag{17}
$$

All nine matrices are traceless Hermitian. Orthogonality of the Pauli matrices and of the four color blocks gives

$$
\sum_i\|n_i\|^2=1,\qquad
G(n)=\operatorname{diag}\left(
\underbrace{\frac{1-q}{8},\ldots,\frac{1-q}{8}}_{8\ \mathrm{entries}},q\right).
\tag{18}
$$

Only the three commutators in each spatial triple $(9,2a-1,2a)$ are nonzero. Within a block, their squared norms are $2kA_q^4$, $2kA_q^2C_q^2$ and $2kA_q^2C_q^2$. Thus

$$
\boxed{
v=4k(A_q^4+2A_q^2C_q^2)
=\frac{(1-q)(1+3q)}{16k}
\le\frac1{12k}=\frac2{3N}.
}
\tag{19}
$$

Define $J_a=\gamma^9\gamma^{2a-1}\gamma^{2a}$. The only nonzero cubic invariants in (5), up to alternating permutations, are those of these four triples. Each equals $\sqrt2\,kA_q^2C_q$. Therefore

$$
\boxed{
T=-\frac{t(q)}4\sum_{a=1}^4J_a,\qquad
t(q)^2=\frac{9q(1-q)}{1+3q}.
}
\tag{20}
$$

The coefficient follows explicitly from $3\sqrt2\,kA_q^2C_q/s=t(q)/4$. There is no contribution between distinct color blocks.

The four real skew matrices $J_a$ commute and satisfy $J_a^2=-I$. Every nonempty product of distinct $J_a$ is, up to sign, a Clifford monomial of degree between one and eight, and has trace zero in the sixteen-dimensional spin representation. Consequently each joint complex character projection has trace one: all sixteen joint sign choices $J_a=i\epsilon_a$ occur once. The eigenvalues of $\frac14\sum_aJ_a$ are therefore $\pm i$ once each, $\pm i/2$ four times each, and zero six times. Its real skew singular values give

$$
\boxed{
(t_1,\ldots,t_8)
=\left(t,\frac t2,\frac t2,\frac t2,\frac t2,0,0,0\right).
}
\tag{21}
$$

At $q=1/3$, equations (18)--(21) become

$$
G=\operatorname{diag}(1/12,\ldots,1/12,1/3),\qquad
v=\frac2{3N},\qquad \|T\|=1.
\tag{22}
$$

In particular, no inequality $1-\|T\|^2\ge c\lambda_{\min}(G)$ with $c>0$ can hold for all actual configurations. Exactly one skew singular value equals one, so this full-rank configuration has $\dim\ker S_B=2^{8d-14}$. The other positive frequencies have minimum $1/2$, and the gap above this enlarged kernel is $31v/128$ by (15).

## Arbitrarily small positive gap

The nearby family is more informative than an isolated saturated point. The exact identity

$$
1-t(q)^2=\frac{(1-3q)^2}{1+3q}
\tag{23}
$$

shows that every skew singular value is strictly below one whenever $q\ne1/3$. For all sufficiently small $|q-1/3|$, the spatial Gram matrix in (18) satisfies $G\ge I_9/13$. On that punctured neighborhood, (15) and (21) give

$$
g_B=v\left[\frac{1-t(q)}2-\frac{(1-t(q))^2}{32}\right]
\sim\frac3{4N}(q-1/3)^2
\quad\text{as }q\longrightarrow1/3.
\tag{24}
$$

Here $1-t(q)=\frac94(q-1/3)^2+O((q-1/3)^3)$ and $v=\frac2{3N}-\frac3{2N}(q-1/3)^2$. Thus there is no positive uniform gap even after imposing both $G\ge I_9/13$ and $v\le2/(3N)$. For each nearby $q\ne1/3$, these two restrictions have strict slack and $\|T\|<1$. Continuity gives open angular neighborhoods with the same restrictions and comparably small positive gap; the phenomenon is not confined to the exactly saturated configuration.

Put $\mathfrak s_N=\sqrt d\,N^{-1/6}$ and choose $q_N=1/3+N^{-2}$ along the ranks $N=8k$. At $r=\rho\mathfrak s_N$, (24) yields

$$
\boxed{
r^4g_B=O_\rho(N^{-5/3})=o(N^{-1}),\qquad
G(n(q_N))\ge I_9/13,\qquad v(n(q_N))\le2/(3N).
}
\tag{25}
$$

This is an explicit coefficient calculation below the mass-window energy scale. It is not a bound for the full radial Hamiltonian.

## Scope

The spatial Gram barrier rules out deficient spatial shape in a fixed observed core, and the potential observation restricts $v$ to order $N^{-1}$. The family above shows that these two types of restriction alone do not uniformly control the positive spectrum of the pointwise potential variance. The determinant barrier also has a radius-dependent shape threshold; no claim is made that every configuration in (18) lies in every retained radius range.

The dimensions in (13) and (22) are full fermion-fiber dimensions. They are not dimensions of gauge-invariant angular sections or of any physical spectral subspace. In particular, the displayed color configurations have stabilizers, and no passage from their pointwise Clifford eigenspaces to global physical sections is asserted.

Finally, with $M_\alpha(r)=A_\alpha/r+r^2B_\alpha$, the centered full radial graph involves the kinetic variance, $r^4S_B$, and their mixed term. The mixed term can cancel or reinforce the separate potential term. Neither the common pointwise potential kernel nor the arbitrarily small positive gap in (25) therefore constructs a low radial state or excludes coercivity of the complete retained radial form. The remaining control must use that full differential structure.

## Forty-fifth-batch continuation

The [residual endpoint calculation](core-polar-endpoint.md) shows that the actual common potential endpoint leaves a large quadratic fermion Hamiltonian. At $q=99/100$, $x=3$, the resulting fiber satisfies the known radial lower-potential condition and the stronger joint constraint with $O(h)$ error. The [stabilizer continuation](core-stabilizer-endpoint.md) retains at least $2^{24}k^{32}$ connected-stabilizer invariant vectors at $N=8k$. Their extension to angular sections with controlled kinetic energy is not proved.
