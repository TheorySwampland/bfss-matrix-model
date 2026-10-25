# Binary fast quartic return

Date: 2026-10-25. Batch: 098. The [entry](../ENTRY.md) was read in full and the current batch-097 status inspected. This note computes one actual scalar contribution at order $m^{-5}$: the second return of the pure fast bosonic quartic potential. Its value is $-945/(4m^5)$. It also records the scalar $66/m^5$ in the already determined canonical force-frame correction. Neither number is the complete constant scalar coefficient $c_0$.

The new [exact script](binary-fast-quartic-return.py) and [output](binary-fast-quartic-return.json) use a four-dimensional color Gram matrix and Gaussian moments. No full fast Fock representation or previous top-level coefficient calculation is executed. The first quartic mean $42/m^2$ is an accepted input from [the vacuum coefficient](binary-vacuum-coefficient.md); it is not the new result.

## Connected quartic source

At $B=0$ rescale the 32 real physical normal coordinates by $y=m^{-1/2}z$. There are eight transverse spatial vectors $z_I\in\mathbb R^4$, with independent Gaussian covariance $I_4/2$. The pure fast quartic potential is

$$
V_{4,f}=m^{-2}U(z),\qquad
U(z)=\frac12\sum_{I<J}C(z_I,z_J),\qquad
C(A,B)=\|[A,B]_{\mathbb R}\|^2.
\tag{1}
$$

The bracket uses the actual off-block Hermitian matrices and trace norm. Its value is a neutral color matrix, but $U$ acts as the identity on the full neutral Clifford fiber.

For a fixed unit fast color $A=t_{1,S}$, the quadratic form $C(A,B)=B^TK(A)B$ has exact matrix

$$
K(t_{1,S})=\operatorname{diag}(0,2,1/2,1/2).
\tag{2}
$$

The residual U(2) action is transitive on the unit sphere in the complex two-component fast color space. Thus $\operatorname{tr}K(A)=3|A|^2$ and $\operatorname{tr}K(A)^2=9|A|^4/2$ for every $A$. Conditional Gaussian integration gives

$$
\mathbb E C(A,B)^2=27,\qquad
\operatorname{Var}C(A,B)=18,
\qquad
\operatorname{Cov}(C(A,B),C(A,D))=\frac92,
\tag{3}
$$

where $A,B,D$ are independent four-dimensional Gaussians of covariance $I/2$. For the first identity use $\mathbb E|A|^4=6$ and $\mathbb E_B(B^TKB)^2=[(\operatorname{tr}K)^2+2\operatorname{tr}K^2]/4$. For the covariance use $\mathbb E_B C(A,B)=3|A|^2/2$.

There are 28 spatial pairs and 168 unordered pairs of pairs sharing exactly one spatial index. Disjoint pairs are independent. The factor $1/2$ in (1) therefore gives

$$
\boxed{\operatorname{Var}U
=\frac14\left(28\cdot18+2\cdot168\cdot\frac92\right)=504.}
\tag{4}
$$

## Excitation split and inverse

The Laplacian of a single pair in (1) follows from (2). Summing all pairs gives $\Delta U=21|z|^2$. Wick decomposition at covariance $I/2$ consequently splits the connected source into two- and four-boson columns,

$$
(U-42)\Omega_B=U_2\Omega_B+U_4\Omega_B,
\qquad U_2=\frac{21}{4}(|z|^2-16).
\tag{5}
$$

These columns are orthogonal. Since $\operatorname{Var}|z|^2=16$, (4)–(5) give

$$
\boxed{\|U_2\Omega_B\|^2=441,\qquad
\|U_4\Omega_B\|^2=63.}
\tag{6}
$$

Their unit-mass fast excitation energies are respectively two and four; the fermion vacuum is unchanged. If $R=Qh_0^{-1}Q$, the pure quartic self-return is therefore exactly

$$
\boxed{
-m^{-5}\langle QU\Omega,RQU\Omega\rangle
=-\frac1{m^5}\left(\frac{441}{2}+\frac{63}{4}\right)
=-\frac{945}{4m^5}.
}
\tag{7}
$$

This is one word in the complete normalized reduction. Its mixed returns with the gauge, density, normal kinetic, Born–Huang and two-Yukawa sources have the same possible radial order and are not determined by (7).

## Scalar force-frame part

In the globally plus-Yukawa convention of [the convention record](binary-yukawa-sign-convention.md), $F_{ia}=\partial_{B_i^a}V_F$ is a Hermitian neutral bilinear. For a trace-orthonormal child color, $\operatorname{tr}\operatorname{ad}(q_a)^2=4$ on the child adjoint. The Majorana scalar contraction gives

$$
[F_{ia}^2]_0=\frac18\operatorname{tr}
(\Gamma_i\otimes\operatorname{ad}(q_a))^2=8.
\tag{8}
$$

The accepted [canonical force frame](binary-neutral-force-frame.md) has $\kappa_{ea}=F_{ea}/4$ and $\kappa_{ia}=5F_{ia}/16$ for $i\perp e$. Its constant anticommutator thus has the separate scalar contribution

$$
\boxed{
\left[\frac12\sum_a\{\kappa_a,F_a\}\right]_0
=\frac14(3\cdot8)+\frac5{16}(24\cdot8)=66.
}
\tag{9}
$$

Equation (9) is a scalar part of that specified normalization comparison. It does not identify the scalar part of the sequential reduction or of the complete physical Hamiltonian. In particular the Clifford-grade-four result cannot be extended to scalar grade by omitting the folded normalization and scalar fast sources that vanished from that earlier grade count.

Both (7) and (9) act on every neutral state. All other scalar sources and their ordered physical partners remain to be assembled. No value of $c_0$, compatibility-based cancellation, improved remainder, or spectral conclusion is asserted. The new exact calculation awaits independent review.
