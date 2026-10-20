# Ordinary orbit observation count

Date: 2026-10-20. Batch: 066. Status: a symmetry-sensitive upper bound for the dimension of the actual compact kinetic observation, with a uniform ordinary-type factor, an improved all-rank point-count exponent, and an explicit scalar SU(3) counting calculation. This does not evaluate the physical time correlation or prove absence in an energy interval. The new deductions await independent review. The unit [ENTRY](../ENTRY.md) was read in full.

The observation and its capture constant are those of [ordinary-type point certificate](ordinary-type-point-certificate.md) and [finite-time point exclusion](finite-time-point-exclusion.md). The eigenstate moment input remains [polynomial energy bound](fixed-rank-polynomial-energy-bound.md). This note changes their dimension estimate, preserving the full fermionic fiber and actual physical dynamics.

## Kinetic observation

Put

$$
g_n=n^2-1,\qquad d_n=9g_n,\qquad f_n=2^{8g_n},
\qquad n\ge3.
\tag{1}
$$

Let \(B_R\subset\mathbb R^{d_n}\) be the centered ball used by the compact source frame, and let

$$
T_R=-\frac12\Delta_{B_R}^{D},\qquad
S_\Lambda=\mathbf1_{[0,\Lambda]}(T_R)\otimes1_{F_n}.
\tag{2}
$$

The gauge and ordinary rotation projections commute with this Dirichlet operator. Write \(D_\lambda(R,\Lambda)\) for the number of copies of the ordinary Spin(9) representation \(V_\lambda\) in its gauge-invariant range, without the factor \(d_\lambda=\dim V_\lambda\). Thus \(D_\lambda\) is exactly the source multiplicity dimension entering the finite-wave error, rather than a point-spectrum multiplicity.

The original capture construction gives, for every actual normalized eigenvector below a prescribed ceiling, source mass at least \(\kappa>0\). Its ordinary-block correlation therefore still satisfies

$$
\kappa^2 n_\lambda(I)\le w_{\lambda,T}.
\tag{3}
$$

No scalar invariant projection is applied to the eigenvector or to the propagator in (3).

## Positive heat-kernel majorization

Set \(G=SU(n)\), \(K=\operatorname{Spin}(9)\), and use probability Haar measures. The scalar Dirichlet heat kernel \(k_t(X,Y)\) is nonnegative. For every \((a,b)\in G\times K\), the scalar twisted trace is

$$
Z_t(a,b)
=\int_{B_R}k_t(X,(a,b)X)\,dX\ge0.
\tag{4}
$$

The finite-dimensional fermion action has character \(\chi_F(a,b)\), with \(|\chi_F|\le f_n\). Character projection and division by \(d_\lambda\) give the exact multiplicity heat trace

$$
\begin{aligned}
Z_{\lambda,F}(t)
&=\frac1{d_\lambda}
\operatorname{Tr}\!\left(P_G P_\lambda
e^{-tT_R}\otimes1_{F_n}\right)\\
&=\int_{G\times K}
\overline{\chi_\lambda(b)}\,
\chi_F(a,b)\,Z_t(a,b)\,da\,db .
\end{aligned}
\tag{5}
$$

Both lifted group actions are the actual commuting actions on the Clifford module. The formula includes both fermion parities. Using (4) before taking the character bound yields

$$
0\le Z_{\lambda,F}(t)
\le d_\lambda f_n Z_{G\times K}^{\rm sc}(t),
\qquad
Z_{G\times K}^{\rm sc}(t)
=\int_{G\times K}Z_t(a,b)\,da\,db .
\tag{6}
$$

Consequently,

$$
\boxed{
D_\lambda(R,\Lambda)
\le d_\lambda f_n
\inf_{t>0}e^{t\Lambda}Z_{G\times K}^{\rm sc}(t).
}
\tag{7}
$$

The scalar object on the right counts only joint invariant kinetic modes. It is an upper bound for the dimension on the left, not a realization of the physical Hamiltonian in a scalar invariant subspace. In particular no positivity is assumed for the BFSS matrix heat kernel. Positivity is used only for the auxiliary scalar kinetic kernel (4).

The same argument with no rotation projection gives

$$
\boxed{
\operatorname{rank}(P_GS_\Lambda)
\le f_n\inf_{t>0}e^{t\Lambda}Z_G^{\rm sc}(t).
}
\tag{8}
$$

These estimates are uniform in \(\lambda\). A fixed sign projection can only decrease the source dimension.

## Invariant harmonic count

For a compact orthogonal group \(J\) acting on \(\mathbb R^d\), denote by \(p_\ell^J\) the dimension of invariant homogeneous polynomials of degree \(\ell\), and by \(a_\ell^J\) the invariant harmonic dimension. Fischer decomposition is equivariant and gives

$$
a_\ell^J=p_\ell^J-p_{\ell-2}^J,
\qquad
\sum_{\ell\ge0}a_\ell^J z^\ell
=(1-z^2)\sum_{\ell\ge0}p_\ell^Jz^\ell,
\tag{9}
$$

where a negative index means zero. The compact invariant ring is finitely generated. Its Hilbert series is rational; the pole order at one is its Krull dimension. These standard inputs, including the compact-group Molien integral and homogeneous normalization, are stated in Stanley, *Combinatorics and invariant theory*, Theorem 1.1 and the discussion on pp. 346–347 ([primary paper](https://math.mit.edu/~rstan/pubs/pubfiles/39.pdf)).

Let \(q_J\) be the dimension of the principal real orbit space. For a real compact representation it equals the Krull dimension of the invariant ring. To see the dimension directly, choose finitely many real polynomial generators and collect them into a polynomial map \(p\). Invariant polynomials separate any two compact orbits: approximate a continuous function taking different constant values on their disjoint compact union by a real polynomial, then average that polynomial over \(J\). Hence each real fiber of \(p\) is exactly one orbit. On the open set where the Jacobian of \(p\) has maximal rank and the orbit has maximal dimension, the constant-rank theorem gives
\[
\operatorname{rank}Dp=d-\dim(JX).
\]
The characteristic-zero Jacobian criterion identifies this maximal rank with the transcendence degree of the algebra generated by the components of \(p\), hence with its Krull dimension. The use of real fibers matters here; it does not substitute a generic nonclosed complex orbit for the compact quotient.

Since \(|X|^2\) is a nonzero homogeneous divisor of degree two, the invariant ring modulo \(|X|^2\) has Krull dimension \(q_J-1\). Equation (9) is its Hilbert function. A homogeneous system of parameters and a finite homogeneous module generating set therefore give

$$
a_\ell^J\le C_J(1+\ell)^{q_J-2},
\qquad
\sum_{\ell\le L}a_\ell^J\le C_J(1+L)^{q_J-1}.
\tag{10}
$$

The conclusion allows periodic dependence on the degree. It does not require all generators to have degree one, a free invariant ring, or a smooth orbit space at singular strata.

The radial unitary conjugation of \(-\Delta\) in harmonic degree \(\ell\) is

$$
-\frac{d^2}{dr^2}
+\frac{\nu_\ell^2-1/4}{r^2},
\qquad
\nu_\ell=\ell+\frac{d-2}{2},
\quad 0<r<R.
\tag{11}
$$

For the dimensions considered here, its form domain has zero trace at both radial endpoints. Since \(r^{-2}\ge R^{-2}\), the min-max principle gives the elementary lower bound

$$
\lambda_{\ell,k}(T_R)
\ge \frac{\pi^2k^2+\nu_\ell^2-1/4}{2R^2},
\qquad k\ge1 .
\tag{12}
$$

This avoids estimates for individual Bessel zeros. With \(u=t/(2R^2)\), (10)–(12) imply

$$
\begin{aligned}
Z_J^{\rm sc}(t)
&\le e^{u/4}
\left(\sum_{k\ge1}e^{-u\pi^2k^2}\right)
\left(\sum_{\ell\ge0}a_\ell^Je^{-u\nu_\ell^2}\right)\\
&\le C_J(1+R/\sqrt t)^{q_J}.
\end{aligned}
\tag{13}
$$

For \(u\le1\), the two sums cost \(u^{-1/2}\) and \(u^{-(q_J-1)/2}\). For \(u\ge1\), their positive lowest eigenvalue gives a uniform exponentially decaying bound. Singular orbit strata do not add an unproved spectral remainder: (13) follows from the exact invariant harmonic decomposition of the original ball.

## Actual orbit dimension

The gauge representation on the coordinates is nine copies of the real adjoint representation. Two generic traceless Hermitian matrices have only the center as common stabilizer. For example, a regular diagonal matrix and a Hermitian matrix with every off-diagonal entry nonzero have this property. Hence

$$
q_G=9g_n-g_n=8g_n.
\tag{14}
$$

For the joint action, regard a configuration as a linear map \(X:\mathbb R^9\to\mathfrak{su}(n)\). Choose its nonzero singular values distinct. A pair \((a,b)\) stabilizing \(X\) must have \(b\) preserving \(X^*X\). If \(n\ge4\), \(X\) has rank nine, so such \(b\) is a finite set of sign choices. Choose its image to contain two matrices with common centralizer equal to the center; the gauge component for a fixed sign choice then has no continuous freedom.

For \(n=3\), \(X\) has rank eight. The null space is one-dimensional, so its orthogonal stabilizer still has no continuous rotation. An image basis of the entire adjoint space again fixes the gauge component up to the center. These configurations have finite stabilizer, and the set of maximal orbit dimension is open. Thus, for every rank in the question,

$$
\boxed{
q_{G\times K}=9g_n-g_n-36=8g_n-36.
}
\tag{15}
$$

In particular the joint dimension is \(28\) at rank three. The formula is not asserted for rank two, whose spatial stabilizer has positive dimension.

Taking \(t=(1+\Lambda)^{-1}\) in (7)–(8) proves, for \(R\ge1\),

$$
\boxed{
\begin{aligned}
D_\lambda(R,\Lambda)
&\le C_n d_\lambda
\bigl(1+R\sqrt{1+\Lambda}\bigr)^{8g_n-36},\\
\operatorname{rank}(P_GS_\Lambda)
&\le C_n
\bigl(1+R\sqrt{1+\Lambda}\bigr)^{8g_n}.
\end{aligned}}
\tag{16}
$$

The fixed Clifford dimension is included in \(C_n\). The first bound retains the explicit representation factor \(d_\lambda\), including when \(\lambda\) grows with the energy ceiling. It is stronger than a fixed-type asymptotic with an uncontrolled constant depending on \(\lambda\).

## Consequence for actual point counts

The accepted eigenstate moment construction, with its finite exponent \(k_n\ge4\), permits fixed-capture choices

$$
R(M)\le C_n(1+M)^{k_n/4},
\qquad
\Lambda(M)\le C_n(1+M)^{k_n/4}.
\tag{17}
$$

Each actual eigenvector below \(M\) has squared projection mass at least \(\kappa\) in this finite source space. Summing only over orthogonal eigenvectors, not over arbitrary mixed-energy states, and using (16) gives

$$
\boxed{
\begin{aligned}
N_n^{\rm pp}([0,M])
&\le C_n(1+M)^{3g_nk_n},\\
n_{n,\lambda}^{\rm pp}([0,M])
&\le C_n d_\lambda
(1+M)^{(3k_n/8)(8g_n-36)} .
\end{aligned}}
\tag{18}
$$

This replaces the earlier ambient exponent \(27g_nk_n/8\) in the total count by \(3g_nk_n\). At rank three the fixed-type multiplicity exponent is \(21k_3/2\), with the factor \(d_\lambda\), and the total exponent is \(24k_3\). Existing sharper results on special angular regions remain available.

The same source still supports the finite-time correlation and the ordinary-to-superspin triangular count transfer. Only its dimension estimate changes. Neither (18) nor the reduced dimension distinguishes finite positive point spectrum from an unbounded sequence.

## Exact rank-three scalar count

At rank three the coordinate matrix consists of eight vectors in \(\mathbb R^9\). Their SO(9) and O(9) orbits coincide: an orientation reversal on their span can be corrected on its nonzero orthogonal complement. The invariant algebra is therefore the free polynomial algebra on their 36 Gram entries. This is the orthogonal first and second fundamental theorem with eight vectors in dimension nine; see Bourn–Erickson–Willenbring, Theorem 2.2 ([primary article](https://doi.org/10.4153/S0008414X23000780)). There is no nine-vector determinant or Gram relation in this case.

Under the remaining gauge action, the Gram space is

$$
\operatorname{Sym}^2(\mathbf8)
=\mathbf1\oplus\mathbf8\oplus\mathbf{27}.
\tag{19}
$$

Use simple-root coordinates for SU(3). The adjoint weight list, including multiplicity, is

$$
\mathcal A=
\{(1,0),(0,1),(1,1),(-1,0),(0,-1),(-1,-1),(0,0),(0,0)\}.
\tag{20}
$$

Let \(\mathcal W\) be the 36 pair sums \(\alpha_i+\alpha_j\), \(i\le j\), and define

$$
P_j(x,y)=[z^j]\prod_{(a,b)\in\mathcal W}
(1-zx^ay^b)^{-1}.
\tag{21}
$$

The SU(3) Weyl character formula extracts the trivial multiplicity as

$$
\boxed{
b_j=\operatorname{CT}_{x,y}
\bigl[(1-x)(1-y)(1-xy)P_j(x,y)\bigr].
}
\tag{22}
$$

Indeed multiplying a Weyl-invariant character by the positive-root Weyl denominator leaves constant term one for the trivial character and zero for every other highest weight. No factor \(1/6\) belongs in this one-sided denominator formula.

The exact joint harmonic dimensions are

$$
a_{2j}^{G\times K}=b_j-b_{j-1},
\qquad
a_{2j+1}^{G\times K}=0 .
\tag{23}
$$

The [new program](su3-scalar-orbit-count.py) computes (21) by integer coefficient recurrence and (22) by six weight entries. Its [saved result](su3-scalar-orbit-count.json) reaches Gram degree 24, or Cartesian degree 48. The first polynomial dimensions are

$$
(b_0,\ldots,b_8)=(1,1,3,8,20,53,161,447,1292),
\tag{24}
$$

and the corresponding harmonic dimensions are

$$
(1,0,2,5,12,33,108,286,845).
$$

At Gram degree 24 the polynomial dimension is \(793552667\), and the harmonic dimension is \(386108527\). The full symmetric-power dimension is \(21631432489303455\). The computation checks the exact total character dimension \(\binom{j+35}{35}\) at every retained degree. It uses no fermionic basis, BFSS discretization or earlier certificate.

These finite coefficients do not establish the exponent 28 by extrapolation. That exponent was derived independently from the actual orbit dimension and finite generation.

## Explicit heat-tail enclosure

The scalar joint harmonic subspace is contained in the rotation-invariant harmonic subspace. Since the latter has Hilbert series \((1-z^2)^{-35}\), it gives the explicit bound

$$
0\le a_{2j}^{G\times K}\le\binom{j+34}{34}.
\tag{25}
$$

For any computed cutoff \(J\), put

$$
P_J(u)=\sum_{j=0}^{J}(b_j-b_{j-1})
e^{-u(2j+35)^2}.
\tag{26}
$$

For \(x\in[j-1,j]\),
\((j+34)^{34}\le(x+35)^{34}\) and
\(e^{-u(2j+35)^2}\le e^{-u(2x+35)^2}\).
Thus the uncomputed tail is bounded, for every \(u>0\), by

$$
\begin{aligned}
\sum_{j>J}a_{2j}^{G\times K}e^{-u(2j+35)^2}
&\le \frac1{34!}\int_J^\infty
(x+35)^{34}e^{-u(2x+35)^2}\,dx\\
&=\mathcal T_J(u),\\
\mathcal T_J(u)
&=\frac1{2^{36}34!}
\sum_{r=0}^{34}\binom{34}{r}35^{34-r}
u^{-(r+1)/2}
\Gamma\!\left(\frac{r+1}{2},u(2J+35)^2\right).
\end{aligned}
\tag{27}
$$

All terms are nonnegative, so interval evaluation has no alternating tail cancellation. The radial Gaussian sum is at most its integral \(1/(2\sqrt{\pi u})\). Combining (7), (12), and (26)–(27) gives the entirely explicit rank-three dimension bound

$$
\boxed{
D_\lambda(R,\Lambda)
\le
2^{64}d_\lambda
\inf_{u>0}
\frac{e^{\,2uR^2\Lambda+u/4}}{2\sqrt{\pi u}}
\bigl(P_J(u)+\mathcal T_J(u)\bigr).
}
\tag{28}
$$

Any single positive \(u\), with an outward-rounded evaluation, gives a certified upper dimension. The saved degree-24 coefficients can be used directly with \(J=24\); larger cutoffs require only new integer coefficients. Formula (28) does not require an evaluated Hilbert-series numerator or a fitted asymptotic constant.

This bound can replace an ambient source dimension in the finite-wave error budget. It does not compute the actual physical correlation, replace its matrix by the scalar kinetic heat trace, or supply a time at which the absence test succeeds. The rank-dependent moment constants and the full spectral observation remain separate numerical obligations.
