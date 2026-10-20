# SU(3) ordinary Spin(9) fermion decomposition

Date: 2026-10-20. Batch: 069. Status: complete exact ordinary Spin(9) decomposition of the SU(3) gauge-singlet fermion space. The unit [ENTRY](../ENTRY.md) was read in full. This calculation concerns the complete gauge-singlet fermion observation at bosonic Hermite degree zero. It does not count Hamiltonian eigenstates. The deductions await independent review.

The [program](su3-ordinary-spin9-face.py) uses exact integer Laurent polynomials and rational arithmetic. Its [result](su3-ordinary-spin9-face.json) records ordinary Spin(9) highest weights, multiplicities, dimensions, quadratic Casimirs, Cartan-square traces, and the intermediate gauge-invariant first-weight characters. The known total dimension from [physical Hermite character trace](physical-hermite-character-trace.md) is

$$
D_0=\dim F_3^{SU(3)}=342\,992\,521\,134\,080.
$$

## Result

The completed computation covers every \(q=0,\ldots,32\), hence every possible ordinary highest first weight \(\lambda_1=16-q/2\). It gives

$$
\boxed{
F_3^{SU(3)}=\bigoplus_{\lambda}m_\lambda V_\lambda,
\qquad
\#\{\lambda:m_\lambda>0\}=1329,
\qquad
\sum_\lambda m_\lambda=99\,216\,366.
}
$$

All multiplicities are nonnegative integers. Their full dimension sum closes exactly:

$$
\sum_\lambda m_\lambda\dim V_\lambda
=342\,992\,521\,134\,080=D_0.
$$

The even and odd ordinary isotypic dimension sums are each
\(171\,496\,260\,567\,040\). These full-scope equalities were required by the completed program before it wrote the result; the JSON records zero unaccounted dimension.

In particular, the low ordinary types are present with the following complete multiplicities:

| Highest weight \(\lambda\) | Multiplicity | \(\dim V_\lambda\) |
| --- | ---: | ---: |
| \((0,0,0,0)\) | 1,454 | 1 |
| \((1,1,1,1)/2\) | 11,654 | 16 |
| \((1,0,0,0)\) | 7,052 | 9 |
| \((1,1,0,0)\) | 18,618 | 36 |
| \((1,1,1,0)\) | 32,741 | 84 |
| \((1,1,1,1)\) | 41,999 | 126 |

The saved full rotation-moment sum is

$$
\operatorname{Tr}_{F_3^{SU(3)}}J_{12}^{\,2}
=1\,555\,304\,498\,200\,576,
$$

with the normalization specified in (13)–(14) below. It is derived from the complete ordinary decomposition and is not a BFSS Hamiltonian moment.

## Polarization

Use orthogonal torus coordinates \(x_1,x_2,x_3,x_4\) for Spin(9), normalized so that its vector has weights \(0,\pm e_i\), while its sixteen-dimensional spinor has weights \((\pm\tfrac12,\pm\tfrac12,\pm\tfrac12,\pm\tfrac12)\). Polarize the Clifford module by the positive first-coordinate face. Its remaining eight spinor weights are the Spin(7) spinor \(S_8\); the color factor is the eight-dimensional adjoint \(A_8\) of SU(3).

There are sixty-four complex creation modes. Their first weight is \(-\tfrac12\), while the vacuum first weight is \(16\). The transverse and gauge vacuum weights vanish because the corresponding sums of the positive-face weights vanish. Consequently the full joint character is

$$
\chi_{F_3}(x_1,x,z)
=x_1^{16}\sum_{q=0}^{64}x_1^{-q/2}
\chi_{\Lambda^q(S_8\otimes A_8)}(x,z).
\tag{1}
$$

Here \(x=(x_2,x_3,x_4)\) and \(z\) is the SU(3) torus. The chosen creation polarization commutes with SU(3), and its vacuum is a gauge singlet. Both fermion parities are retained. At this rank the parity of every degree-\(q\) face is \((-1)^q\), in agreement with the integral or half-integral Spin(9) weight lattice.

Define the exact Spin(7) character

$$
V_q(x)=
\chi_{\left[\Lambda^q(S_8\otimes A_8)\right]^{SU(3)}}(x).
\tag{2}
$$

Only \(0\le q\le32\) is needed to find every ordinary Spin(9) highest weight: a dominant first coordinate is nonnegative, and (1) has no first weight above \(16\).

## Finite character algorithm

The exterior Cauchy identity gives

$$
\Lambda^q(S_8\otimes A_8)
=\bigoplus_{\substack{\lambda\vdash q\\
                      \ell(\lambda)\le8,\ \lambda_1\le8}}
S_\lambda S_8\otimes S_{\lambda'}A_8.
\tag{3}
$$

The identity follows by expanding the finite product \(\prod_{i,j}(1+t u_i v_j)\) in Schur functions. It is an identity of the complete tensor-space representation, before gauge projection. Thus

$$
V_q(x)=\sum_{\lambda\vdash q}
m_{\lambda'}\,s_\lambda(S_8)(x),\qquad
m_\mu=\dim(S_\mu A_8)^{SU(3)}.
\tag{4}
$$

In simple-root SU(3) coordinates the adjoint weight multiset is

$$
\{0,0,\pm(1,0),\pm(0,1),\pm(1,1)\}.
$$

With \(\Phi\) its six nonzero roots,

$$
m_\mu=\frac16\operatorname{CT}_{z}
\left[
s_\mu(A_8)(z)\prod_{\alpha\in\Phi}(1-z^\alpha)
\right].
\tag{5}
$$

The program also evaluates the equivalent negative-positive-root numerator formula

$$
m_\mu=\operatorname{CT}_{z}
\left[
s_\mu(A_8)(z)
(1-z^{-\alpha_1})(1-z^{-\alpha_2})
(1-z^{-\alpha_1-\alpha_2})
\right].
\tag{6}
$$

The agreement of (5) and (6) is checked for each newly computed Schur character. There is no division by a center index: all adjoint Schur characters have root-lattice weights.

For either eight-dimensional weight multiset, complete symmetric characters are computed by the exact Newton recurrence

$$
k h_k=\sum_{j=1}^k p_j h_{k-j},\qquad h_0=1,
\tag{7}
$$

where \(p_j\) multiplies each weight by \(j\), preserving its multiplicity. Jacobi–Trudi then gives

$$
s_\lambda=\det\left(h_{\lambda_i-i+j}\right).
\tag{8}
$$

The determinant is expanded first into products of complete symmetric functions, so repeated products can be cached. Every coefficient division in (7) is exact. Schur weight coefficients are checked to be nonnegative; their sums agree with the hook-content dimensions at dimension eight.

Both eight-dimensional representations are self-dual and have trivial determinant. Pad a partition by zeroes to length eight. Removing its last entry from every row changes the Schur representation only by a determinant power, and replacing it by
\((\lambda_1-\lambda_8,\lambda_1-\lambda_7,\ldots,\lambda_1-\lambda_1)\)
gives its dual, again up to a determinant power. The code therefore chooses the lower-degree representative of this pair and caches its character. This exact simplification substantially reduces the large-degree determinants; it does not identify different SU(3) or Spin(7) representations without a representation-theoretic identity.

At each computed \(q\), the dimension \(V_q(1)\) is also computed directly by the exterior Newton recurrence on eight copies of the adjoint:

$$
k E_k=8\sum_{j=1}^k(-1)^{j-1}p_j(A_8)E_{k-j}.
\tag{9}
$$

Gauge averaging \(E_q\) gives the same dimension as (4). This is a check of the new finite calculation, not a rerun of an earlier certificate.

All transverse characters are invariant under the \(48\)-element signed-permutation Weyl group of Spin(7). The program uses this invariance to accelerate Laurent multiplication. For each left dominant orbit representative \(a\), and every right weight \(b\), it adds
\(|W a|\,c_a d_b\) to the total mass of the output orbit of \(a+b\). Dividing by the size of that output orbit recovers its common weight coefficient exactly. This is ordinary convolution grouped by a finite group action; it is not an approximation.

## Ordinary highest-weight extraction

Let \(V_7\) be the vector of Spin(7). The seven positive Spin(9) roots not already in Spin(7) are \(e_1\) and \(e_1\pm e_j\), \(j=2,3,4\). Their negative-root numerator is

$$
\begin{aligned}
(1-x_1^{-1})\prod_{j=2}^4
(1-x_1^{-1}x_j)(1-x_1^{-1}x_j^{-1})
&=\sum_{r=0}^7(-1)^r x_1^{-r}
\chi_{\Lambda^r V_7}(x).
\end{aligned}
\tag{10}
$$

It follows that, after these seven factors are applied, the coefficient at first weight \(16-q/2\) is the virtual Spin(7) character

$$
R_q(x)=\sum_{r=0}^{\min(7,\lfloor q/2\rfloor)}
(-1)^r V_{q-2r}(x)\chi_{\Lambda^r V_7}(x).
\tag{11}
$$

Multiplying by the remaining Spin(7) negative-root numerator extracts ordinary Spin(9) multiplicities. For
\(\lambda=(16-q/2,\nu_1,\nu_2,\nu_3)\) dominant on a common integral or half-integral lattice,

$$
\boxed{
m_\lambda
=\sum_{w\in W(B_3)}\det(w)\,
[x^{\,\nu+\rho_3-w\rho_3}]R_q(x),
\qquad
\rho_3=(\tfrac52,\tfrac32,\tfrac12).
}
\tag{12}
$$

This follows directly from the Weyl numerator identity for the full Spin(9) character: among its shifted Weyl orbits, a dominant highest weight has exactly its multiplicity at that numerator weight. The code stores doubled coordinates, so all exponent arithmetic is integral. In particular, the stored \(\rho_3\) is \((5,3,1)\).

Every transverse coordinate in a degree-\(q\) term of (11) has magnitude at most \(q/2\). Thus the finite candidate list in (12), together with
\(16-q/2\ge\nu_1\ge\nu_2\ge\nu_3\ge0\), is exhaustive. For \(q>16\), non-Spin(9)-dominant Spin(7) weights are discarded; \(R_q\) need not be an actual positive representation on those discarded weights.

The highest-weight dimension and quadratic Casimir used in the result are

$$
\begin{aligned}
\dim V_\lambda
&=\prod_{i=1}^4\frac{\lambda_i+\rho_i}{\rho_i}
\prod_{1\le i<j\le4}
\frac{(\lambda_i+\rho_i)^2-(\lambda_j+\rho_j)^2}
{\rho_i^2-\rho_j^2},\\
C_2(\lambda)&=\sum_{i=1}^4\lambda_i(\lambda_i+2\rho_i),
\qquad
\rho=(\tfrac72,\tfrac52,\tfrac32,\tfrac12).
\end{aligned}
\tag{13}
$$

The normalization gives \(C_2(V_9)=8\). All thirty-six rotation generators are conjugate in quadratic trace, so

$$
\operatorname{Tr}_{m_\lambda V_\lambda}J_{12}^2
=\frac{m_\lambda\dim V_\lambda\,C_2(\lambda)}{36}.
\tag{14}
$$

Equation (14) records a rotation moment, not a Hamiltonian moment.

## Small face

The first faces have

$$
\dim V_q=
1,\ 0,\ 28,\ 176,\ 1372,\ 8912,\ 52304,\ 282704,\ 1381682
\quad(0\le q\le8).
\tag{15}
$$

At \(q=0\), the only ordinary row is \((16,0,0,0)\), with multiplicity one. At \(q=1\) there is no gauge singlet. At \(q=2\), the only new ordinary row is \((15,1,1,0)\), again with multiplicity one.

At \(q=3\), the invariant cubic color tensors give

$$
V_3=\operatorname{Sym}^3S_8\oplus\Lambda^3S_8,
\qquad \dim V_3=120+56=176.
\tag{16}
$$

The two terms arise from \(\Lambda^3 A_8\) and \(\operatorname{Sym}^3 A_8\), respectively; the mixed Schur color representation \(S_{(2,1)}A_8\) has no singlet. Because \(V_1=0\), equation (11) leaves \(R_3=V_3\). The resulting ordinary rows are:

| Highest weight \(\lambda\) | Multiplicity | \(\dim V_\lambda\) | \(C_2(\lambda)\) |
| --- | ---: | ---: | ---: |
| \((29,1,1,1)/2\) | 2 | 1,860,480 | 317 |
| \((29,3,1,1)/2\) | 1 | 10,914,816 | 324 |
| \((29,3,3,3)/2\) | 1 | 24,837,120 | 332 |

This entire cubic face is absent if SU(3) gauge invariance is replaced by invariance under all orthogonal rotations of its eight color coordinates. Indeed \(-1\in SO(8)\) acts negatively on every cubic color tensor, while the SU(3) tensors in (16) are invariant. Thus even this small face detects ordinary physical rows omitted by that stronger color-singlet restriction.

The range \(q\le8\) contains \(96\) ordinary types, \(2129\) irreducible copies, and total isotypic dimension \(97\,038\,412\,733\). The range \(q\le16\) contains \(700\) ordinary types and total isotypic dimension \(92\,786\,310\,154\,660\).

## Data interface

The JSON `row` array supplies `q`, `highest_weight_doubled`, `dynkin_label`, `multiplicity`, `irrep_dimension`, `isotypic_dimension`, `quadratic_casimir`, `cartan_square_trace`, and `fermion_parity`. Rational values are stored as integer numerator and denominator pairs.

The JSON `degree[q].face_weight_doubled` array stores entries \([a,b,c,m]\), meaning that \(V_q\) has coefficient \(m\) at doubled transverse weight \((a,b,c)\). Its `skew_cauchy_coefficient` array records each partition pair \((\lambda,\lambda')\) and gauge multiplicity \(m_{\lambda'}\).

The Python module can also be imported. `SchurCharacter(ADJOINT, maximum).character(partition)` returns an SU(3) two-dimensional Laurent dictionary; `SchurCharacter(SPINOR, maximum).character(partition)` returns the doubled Spin(7) three-dimensional dictionary. Keeping their tensor products in (3), instead of taking (5), supplies the unprojected joint character when a subsequent operator insertion requires it. The program does not construct or save a large five-dimensional joint dictionary by default.

The internal three-variable `multiply` helper assumes signed-permutation Weyl invariance. It must not be applied to a noninvariant intermediate insertion. Its two-variable multiplication is unrestricted.

## Scope

These are ordinary Spin(9) representations of the full degree-zero physical observation. They are not superspin labels, not selected fermionic seeds, and not positive-energy BFSS states. The observation contains every gauge-singlet fermion type, including repeated copies of the same ordinary representation.

The result makes rowwise full-Hamiltonian moment calculations possible without allocating the entire \(D_0\)-column frame. It does not itself provide a capture constant, any rowwise Hamiltonian second moment, a successful point-exclusion inequality, or a high-energy spectral conclusion. The original all-rank assertion remains unresolved.

## Calculation record

The full computation is run with

```text
uv run research/bfss-higher-rank-excited-states/work/su3-ordinary-spin9-face.py --degree 32 --output research/bfss-higher-rank-excited-states/work/su3-ordinary-spin9-face.json
```

The completed full run exited successfully and reported \(2396.514547459\) seconds of main calculation, approximately \(39\) minutes \(56.5\) seconds. Its saved result retains all thirty-three gauge-projected first-weight characters and every skew-Cauchy coefficient used in the construction, rather than only the final row list. No further numerical computation was started after completion.

Preliminary new computations at degree eight and degree sixteen established the resource scale before extending the same calculation. A first degree-thirty-two run was deliberately interrupted after degree twenty-three to introduce the exact determinant-and-duality simplification above; the saved degree-sixteen result was retained until replacement by the completed calculation. No older certificate was rerun. No separate independent mathematical audit was commissioned.
