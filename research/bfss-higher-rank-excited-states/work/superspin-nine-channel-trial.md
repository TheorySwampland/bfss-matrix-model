# Superspin nine channel trial

Date: 2026-10-12. Status: new exact finite-moment calculation and rational variational certificate, pending independent review. The Hamiltonian is the specified trace-normalized $h_2=-\Delta/2+V+B$.

## Result

For the canonical positive color-conjugation sector of SU(3) superspin $\kappa=(9,9,9,0)$,

$$
\boxed{
\tau^W_{(9,9,9,0),+}
\leq e_2(9,9,3,0)
\leq\frac{51534881}{1043076}
=49.406640551599\ldots<49.407.
}
\tag{1}
$$

The certificate uses the explicit internal SU(2) trial $(37-16B+B^2)f_3$ defined below. All moments and the final quotient are computed in exact rational arithmetic. Equation (1) is an upper bound on a breakup threshold. It is not a lower comparator for proving binding, and it makes no assertion about the negative conjugation sector.

The [eight-charge Gaussian candidate](superspin-eight-charge-trial.md) has this same canonical sign $+$, as proved below. Thus (1) compares with its actual joint superspin/conjugation sector.

## Exact admission

The [superspin exterior threshold](superspin-exterior-threshold.md) identifies the actual threshold with the infimum of internal ordinary energies whose types satisfy

$$
V_\kappa\subset V_\mu\otimes\mathcal H_\ell,
\qquad \chi=(-1)^\ell,
$$

where $\mathcal H_\ell=V_{(\ell,0,0,0)}$ is the relative spherical-harmonic representation. There is no additional relative Clifford factor in this superspin multiplicity space: it has already been removed by exact normalized-charge recoupling.

For $\mu=(9,9,3,0)$, the [explicit channel construction](superspin-9990-channel.md) gives

$$
V_{(9,9,9,0)}\subset V_{(9,9,3,0)}\otimes\mathcal H_6.
\tag{2}
$$

One direct highest-vector construction uses the $\mathfrak{gl}_3\oplus\mathfrak{so}_3$ Levi. The internal representation contains the Levi module $\det^9\otimes\operatorname{Sym}^6(W^*)$, while $\mathcal H_6$ contains $\operatorname{Sym}^6(W)$ for the three-dimensional isotropic space $W$. Their invariant contraction is a nonzero highest vector of full weight $(9,9,9,0)$. The positive nilradical annihilates both Levi submodules. Degree six gives the canonical sign $+$ and proves the first inequality in (1).

## Candidate conjugation

The canonical lift must be fixed before assigning a sign. In [source Section 2](../input/openai/threshold-bound-state/sections/02-algebra.tex), subsection “The invariant charge and its coercive inequality,” the Clifford module is the exterior algebra in the $T=\gamma^1\gamma^2\gamma^3$ polarization. The empty vector is fixed, and the central minus one of the embedded Spin(3) acts as exterior fermion parity. This is the same lift used in [the exterior threshold convention](superspin-exterior-threshold.md).

For one color, the $J$-polarized seed has integer Spin(9) highest weight $(1,1,1,0)$, by [the extremal-seed construction](extremal-fermion-seed.md). The central minus one of Spin(3), also central minus one in Spin(9), acts as $+1$ on this tensor representation. Therefore this one-color seed is **even in the source's actual $T$ exterior polarization**. No arbitrary phase choice for the seed changes this parity.

The SU(3) color automorphism $C:X\mapsto-X^t$ has five negative and three positive color eigenvalues: the five real symmetric traceless Hermitian generators change sign, while the three imaginary antisymmetric generators do not. In an orthonormal color eigenbasis, its natural exterior lift is the product of the five corresponding one-color fermion-parity operators. The full seed $s_3$ is the graded tensor product of eight copies of the even one-color seed. Consequently

$$
Cs_3=s_3.
\tag{2a}
$$

The result is independent of the chosen color eigenbasis: $s_3$ is color SO(8) invariant, and an orthonormal diagonalizing basis can be chosen with positive determinant. This argument also proves that this seed's natural orthogonal-color vacuum character is trivial, including on determinant-minus-one transformations.

The scalar Gaussian $e^{-\omega r^2/2}$ is invariant under the orthogonal color transformation. Each full supercharge commutes with $C$, because $C$ preserves the trace metric and the Lie bracket and acts simultaneously on coordinates and fermions. Thus the product $\mathcal T$ of eight selected charges also commutes with $C$. For the nonzero candidate of the cited construction,

$$
\boxed{
C\mathcal T\bigl(e^{-\omega r^2/2}s_3\bigr)
=\mathcal T\bigl(e^{-\omega r^2/2}s_3\bigr),
\qquad
\mathcal T\bigl(e^{-\omega r^2/2}s_3\bigr)
\in\mathcal H^+_{3,(9,9,9,0),+}.
}
\tag{2b}
$$

Accordingly the candidate and the comparator (1) have the same canonical conjugation sign, rather than merely the same unlabelled superspin.

## Internal trial

Use the constant physical SU(2) highest fermion vector $s_2$ of type $(3,3,3,0)$, and put

$$
z_j^a=x_{2j-1}^a+i x_{2j}^a,
\qquad Z_2=(z_j^a)_{1\leq j\leq2,\,1\leq a\leq3},
\qquad P=\det(Z_2Z_2^t)^3.
$$

The polynomial has degree $p=12$ and highest weight $(6,6,0,0)$. Consequently the normalized vector

$$
f_\omega=c_\omega P e^{-\omega r^2/2}s_2
$$

has exact physical ordinary type $(9,9,3,0)$. The three vectors $f_\omega$, $Bf_\omega$, and $B^2f_\omega$ remain in that type because $B$ commutes with the full gauge and rotation action.

The Clifford fourth-moment identity and holomorphic Laplacian identity from [su2-krylov-moment.md](su2-krylov-moment.md) apply unchanged. In particular,

$$
\Delta(PB^2s_2)=(288+32p)Ps_2=672Ps_2.
\tag{3}
$$

This identity gives the nonharmonic kinetic entry exactly; it is not replaced by the harmonic degree-fourteen formula.

## Exact moment

Write $M_j=\langle f_\omega,B^jf_\omega\rangle$ and $V_j=\langle f_\omega,VB^jf_\omega\rangle$. The nonzero entries needed here are

$$
\boxed{
M_2=\frac{168}{\omega},\quad
M_4=\frac{82128}{\omega^2},\quad
V_0=\frac{186}{\omega^2},\quad
V_2=\frac{33648}{\omega^3},\quad
V_4=\frac{17672328}{\omega^4}.
}
\tag{4}
$$

The [exact Gaussian moment program](krylov_gaussian_moment.py) now accepts the determinant power as a parameter. For power three it expands $P$ into 130 monomials with Bargmann norm $25401600$, integrates each term by factorial contractions, and gives the [retained rational output](superspin-nine-channel-moment.json). This is the same finite integration procedure used in [the degree-eight calculation](su2-krylov-trial.md), with no quadrature or stochastic error.

For reproducibility, use $Z\in\mathbb C^{3\times3}$ for all paired planes and set $t=\operatorname{tr}(ZZ^\dagger)$, $a=\operatorname{tr}[(ZZ^\dagger)^2]$, $u=|Y|^2$ for the last three real rows, and $c=\operatorname{tr}[\operatorname{Re}(Z^\dagger Z)Y^tY]$. The unchanged Clifford polynomial is $184t^2-24a+16tu+48c$. Its exact unit-width moments are:

| Invariant | Expectation | Expectation with $V$ |
| --- | ---: | ---: |
| $t^2$ | $462$ | $99369$ |
| $a$ | $246$ | $52605$ |
| $tu$ | $189/2$ | $20502$ |
| $c$ | $63/2$ | $13455/2$ |

These values immediately give the fourth and inserted fourth moments in (4). The lower moments follow from the same finite sums.

## Exact compression

In the scaled basis $\{f_\omega,\sqrt\omega Bf_\omega,\omega B^2f_\omega\}$, the exact Gram matrix is

$$
S=
\begin{pmatrix}
1&0&168\\
0&168&0\\
168&0&82128
\end{pmatrix}>0.
$$

The kinetic, quartic, and Yukawa matrices are

$$
T=\omega
\begin{pmatrix}
51/4&0&2058\\
0&2226&0\\
2058&0&1072812
\end{pmatrix},
\qquad
V=\omega^{-2}
\begin{pmatrix}
186&0&33648\\
0&33648&0\\
33648&0&17672328
\end{pmatrix},
$$

$$
B=\omega^{-1/2}
\begin{pmatrix}
0&168&0\\
168&0&82128\\
0&82128&0
\end{pmatrix}.
\tag{5}
$$

For example, with $s=p+27/2=51/2$, the nonharmonic diagonal before rescaling is

$$
\langle B^2f_\omega,T B^2f_\omega\rangle
=\frac{s+2}{2}\omega M_4-336M_2
=\frac{1072812}{\omega}.
$$

The mixed kinetic entry follows by acting on the harmonic first vector. Spatial parity gives the other zeros. Thus (5) is the actual three-state form matrix, with no estimated diagonal.

## Rational certificate

At width $\omega=3$, choose the unscaled coefficient vector $(37,-16,1)$:

$$
\Psi=(37-16B+B^2)f_3.
$$

Exact evaluation gives

$$
\boxed{
\|\Psi\|^2=\frac{86923}{3},\qquad
q_2[\Psi]=\frac{51534881}{36}.
}
\tag{6}
$$

Their quotient proves (1). The [certificate program](superspin_nine_channel.py) reuses the parameterized exact moment and three-state engines and verifies the rational comparison with $49.407$; its [result](superspin-nine-channel-result.json) records the exact norm, separate form contributions, and matrices.

A numerical minimization of (5) gives approximately $49.40614248$ at $\omega=3.00373582$. It is supplementary: the rational width and integer coefficient vector in (6) supply the certificate independently of numerical optimization.

## Lower-bound scope

There is a useful exact restriction on the remaining channel minimization. Restriction of $\kappa=(9,9,9,0)$ to Spin(8) has $\nu_1=\nu_2=9$. Any common constituent of an internal type $\mu$ obeys the interlacing inequalities

$$
\nu_1\geq\mu_2\geq\nu_2.
$$

Consequently every admitted internal ordinary type has

$$
\boxed{\mu_2=9,}
\tag{7}
$$

which sharpens the general necessary condition $\mu_2\geq9$ to equality for this rectangular superspin. This branching fact does not by itself improve the operator lower estimate. The subsequent [global occupation bound](su2-global-occupation-bound.md) improves the older $L(9)=1.3127\ldots$ estimate to $4$ for either conjugation sign. Thus the currently certified positive-sign interval is

$$
4\leq\tau^W_{(9,9,9,0),+}
\leq\frac{51534881}{1043076}.
$$

The trial calculation in this note supplies the upper endpoint; the lower endpoint uses the separate operator argument. A SU(3) trial in this superspin sector requires comparison with a justified lower bound, or another determination of the actual channel minimum, before a binding conclusion can follow.
