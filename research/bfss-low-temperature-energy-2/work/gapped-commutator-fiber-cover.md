# Gapped commutator fiber cover

A bounded exact Hermitian commutator fiber has a finite operator-norm orbit cover when one maximal-spectrum linear combination has a controlled gap. Its centers are actual points of the same exact fiber. For a common curvature support of dimension \(r\), the logarithmic covering bound is

\[
\boxed{
\log M\le C_d n^2+
C_d(nr+n)\log\left[
C_d\frac R\varepsilon\left(1+\frac Rg\right)\right],
\qquad 0<\varepsilon\le R.
}
\]

Here \(g\) separates the distinct eigenvalues of the chosen normalized linear combination; eigenvalue multiplicities are allowed. For \(R\ge1\), \(0<\varepsilon\le1\), and \(g\ge cR^{-a}\), this gives
\(\log M\le C_{d,a,c}n^2+C_{d,a,c}(nr+n)\log(\mathrm e+R/\varepsilon)\).
The fixed-width case is the one relevant to a later ambient tube localization.

The proof uses a dimension-independent inverse-commutator Schur multiplier and a special-unitary alignment of nearby row frames. The latter is uniform when \(r\le n/2\); an ordinary ambient cover handles larger \(r\). No heat estimate or localization form is proved here.

The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. This is a new quantitative deduction from [Hermitian commutator fiber dimension](hermitian-commutator-fiber-dimension.md). Its finite maximal-spectrum direction set and reconstruction are used without changing that frozen note.

## Exact source and gapped subclass

Fix \(d\ge1\), \(n\ge2\), and a subspace \(W\subset\mathbb C^n\) of dimension \(0\le r<n\). Write

\[
H=SU(W^\perp),\qquad
\|B\|_{\rm op,\infty}=\max_i\|B_i\|_{\rm op}.
\tag{1}
\]

Let the actual prescribed skew-Hermitian commutators be \(F_{ij}\). We allow either a raw common-support source
\[
F_{ij}=\operatorname{diag}(0,f_{ij}),
\]
or its tracefree projection
\[
F_{ij}=\operatorname{diag}(0,f_{ij})
-\frac{\operatorname{Tr}f_{ij}}nI.
\tag{2}
\]

Thus \(H\) centralizes the source in both cases. The physical convention
\(-i[B_i,B_j]=-K_{ij}\) is \(F_{ij}=-iK_{ij}\).

Consider the bounded exact fiber

\[
\mathcal M_F(R)=
\{B\in\operatorname{Herm}(n)^d:
\operatorname{Tr}B_i=0,\ [B_i,B_j]=F_{ij},\
\|B\|_{\rm op,\infty}\le R\}.
\tag{3}
\]

If this set is nonempty, the actual source obeys \(\|F_{ij}\|_{\rm op}\le2R^2\). In the tracefree-projected case, its restriction to \(W^\perp\) is the scalar \(-(\operatorname{Tr}f_{ij})I/n\). Since \(r<n\), this scalar has modulus at most \(2R^2\). Therefore the raw corner always satisfies the useful uniform bound

\[
\boxed{\kappa:=\max_{i,j}\|f_{ij}\|_{\rm op}\le4R^2.}
\tag{4}
\]

For a raw source the factor four can be replaced by two. No arbitrary raw scalar component is presumed bounded when its complement is absent.

Normalize the nonzero vectors in the fixed finite grid from the dimension note:

\[
\mathcal T_{n,d}
=
\left\{\frac t{|t|_2}:
t\in\{0,\ldots,n(n-1)\}^{d},\ t\ne0\right\}.
\tag{5}
\]

Define \(\mathcal M_F(R;g)\) to consist of tuples in (3) for which some \(t\in\mathcal T_{n,d}\) has both properties:

* \(A=t\cdot B\) has the maximal number of distinct eigenvalues among all real linear combinations of the \(B_i\).
* Every pair of distinct eigenvalues of \(A\) is separated by at least \(g>0\).

The scalar case has one distinct eigenvalue. Then maximality and tracelessness force every \(B_i=0\), so it contributes at most one center and needs no gap convention.

The quotient operator metric is

\[
d_H(B,C)=
\inf_{h\in H}\max_i\|B_i-hC_ih^\dagger\|_{\rm op}.
\tag{6}
\]

The covering theorem asserts the existence of
\(B^{(1)},\ldots,B^{(M)}\in\mathcal M_F(R;g)\) such that

\[
\mathcal M_F(R;g)
\subset\bigcup_{j=1}^M H\bigl(B^{(j)}+\mathbb B_{\rm op,\infty}(\varepsilon)\bigr),
\tag{7}
\]

with the bound stated above. Replacing closed balls by open balls requires only an arbitrarily small enlargement of the radius, or constructing the net at half the displayed radius.

## Inverse commutator in operator norm

Let
\[
D=\sum_\alpha\lambda_\alpha E_\alpha
\]
be Hermitian, with fixed orthogonal block projections, distinct eigenvalues, and gaps at least \(g\). Define

\[
\mathcal S_D(L)=
\sum_{\alpha\ne\beta}
\frac{E_\alpha LE_\beta}{\lambda_\alpha-\lambda_\beta}.
\tag{8}
\]

This linear map has the dimension-independent bound

\[
\boxed{
\|\mathcal S_D(L)\|_{\rm op}
\le\frac{C_0}{g}\|L\|_{\rm op},
\qquad C_0=\sqrt{8/3}.
}
\tag{9}
\]

For a direct Fourier proof, take the real odd function

\[
f(x)=
\begin{cases}
x,&|x|\le1,\\
1/x,&|x|\ge1.
\end{cases}
\tag{10}
\]

It belongs to \(H^1(\mathbb R)\), and
\[
\|f\|_2^2=\|f'\|_2^2=8/3.
\]
If \(h=(2\pi)^{-1}\widehat f\), weighted Cauchy–Schwarz and Plancherel give

\[
\|h\|_1
\le\frac1{2\pi}
\left(\int_{\mathbb R}\frac{dt}{1+t^2}\right)^{1/2}
\left(\int_{\mathbb R}(1+t^2)|\widehat f(t)|^2dt\right)^{1/2}
=\sqrt{8/3}.
\tag{11}
\]

The scaled function \(f_g(x)=g^{-1}f(x/g)\) has inverse Fourier density
\(h_g(t)=h(gt)\), whose \(L^1\)-norm is at most \(C_0/g\). Since \(f_g(0)=0\) and \(f_g(x)=1/x\) when \(|x|\ge g\), absolute Fourier inversion gives

\[
\mathcal S_D(L)
=\int_{\mathbb R}h_g(t)e^{itD}Le^{-itD}\,dt.
\tag{12}
\]

Unitary conjugation preserves operator norm, proving (9). No Hilbert–Schmidt conversion or factor depending on the number of blocks is used.

Suppose \(D'=\sum_\alpha\lambda_\alpha'E_\alpha\) has the same block projections and also has gaps at least \(g\). The exact identity

\[
\mathcal S_D-\mathcal S_{D'}
=\mathcal S_D\,\operatorname{ad}_{D'-D}\,\mathcal S_{D'}
\tag{13}
\]

holds block by block. Consequently

\[
\boxed{
\|(\mathcal S_D-\mathcal S_{D'})(L)\|_{\rm op}
\le\frac{16}{3g^2}
\|D'-D\|_{\rm op}\|L\|_{\rm op}.
}
\tag{14}
\]

The diagonal pinching complement cancels algebraically in (13); bounding it separately is unnecessary.

## Special-unitary row-frame alignment

Assume for now \(r\le n/2\). Let \(V,V'\in\mathbb C^{r\times n}\) satisfy
\(VV^\dagger=V'V'^\dagger=I_r\), and put

\[
\delta=\|V-V'\|_{\rm op}\le1/16.
\tag{15}
\]

For any special-unitary completions \(U,U_0'\) with last \(r\) rows \(V,V'\), respectively,

\[
\boxed{
\inf_{h\in H}\|U-hU_0'\|_{\rm op}\le40\delta.
}
\tag{16}
\]

Here is an explicit construction. Set
\[
E=V^\dagger,\quad E'=V'^\dagger,\quad
P=EE^\dagger,\quad P'=E'E'^\dagger,
\]
and define

\[
\mathsf A=E'E^\dagger+(I-P')(I-P),
\qquad
T=\mathsf A(\mathsf A^\dagger\mathsf A)^{-1/2}.
\tag{17}
\]

One has \(\mathsf AE=E'\), \(\mathsf A^\dagger E'=E\), and
\(\|\mathsf A-I\|_{\rm op}\le3\delta\). Thus its polar unitary satisfies

\[
TE=E',\qquad
\|T-I\|_{\rm op}
\le\frac{6\delta}{1-3\delta}\le8\delta.
\tag{18}
\]

It is the identity on \((\operatorname{Ran}E+\operatorname{Ran}E')^\perp\), so
\(\operatorname{rank}(T-I)\le2r\). The principal matrix logarithm therefore gives a real lift \(\sigma\) of its determinant phase with

\[
\det T=e^{i\sigma},
\qquad
|\sigma|\le32r\delta.
\tag{19}
\]

Define
\[
D_\sigma=P_W+e^{i\sigma/(n-r)}P_{W^\perp},
\qquad U'=D_\sigma UT^\dagger.
\]
Then \(U'\in SU(n)\), its last \(r\) rows equal \(V'\), and

\[
\|U'-U\|_{\rm op}
\le8\delta+\frac{32r}{n-r}\delta
\le40\delta.
\tag{20}
\]

Two special-unitary completions of the same row frame differ by left multiplication by \(H\), proving (16).

The restriction \(r\le n/2\) is substantive for this alignment statement. For \(V'=e^{i\delta}V\), the determinant correction on the complementary block can require a rotation of order \(r\delta/(n-r)\). The covering theorem for larger \(r\) will use a different elementary bound.

## Lipschitz reconstruction on an actual stratum

Fix a direction \(t\) in (5), a multiplicity pattern \(m_1+\cdots+m_s=n\), and ordered eigenvalue blocks \(E_\alpha\). By maximality of the spectrum, every diagonal compression of \(B_i\) is scalar. Write these scalars as \(\mu_{i\alpha}\), so

\[
|\mu_{i\alpha}|\le R,\qquad
\sum_\alpha m_\alpha\mu_{i\alpha}=0,\qquad
\lambda_\alpha=\sum_it_i\mu_{i\alpha}.
\tag{21}
\]

With \(V=P_WU\), the reconstruction from the dimension note reads

\[
\begin{aligned}
\widehat B_i(V,\mu)
&=\sum_\alpha\mu_{i\alpha}E_\alpha+
\mathcal S_{D_\mu}\bigl(V^\dagger\ell_iV\bigr),\\
D_\mu&=\sum_\alpha\lambda_\alpha E_\alpha,\qquad
\ell_i=\sum_jt_jf_{ji}.
\end{aligned}
\tag{22}
\]

The scalar subtraction in (2) does not change (22), because \(\mathcal S_D\) annihilates scalar matrices. The actual equations and the appropriate diagonal compatibility conditions remain part of the admissible parameter set.

Compare two admissible parameter points from this same gapped stratum. Set

\[
\eta=\max_{i,\alpha}|\mu_{i\alpha}-\mu_{i\alpha}'|,
\qquad
\delta=\|V-V'\|_{\rm op}.
\tag{23}
\]

Because \(|t|_2=1\),

\[
\begin{aligned}
\|\ell_i\|_{\rm op}&\le\sqrt d\,\kappa,\\
\|V^\dagger\ell_iV-V'^\dagger\ell_iV'\|_{\rm op}
&\le2\sqrt d\,\kappa\delta,\\
\|D_\mu-D_{\mu'}\|_{\rm op}&\le\sqrt d\,\eta.
\end{aligned}
\tag{24}
\]

Equations (9), (14), and (22) imply

\[
\max_i\|\widehat B_i-\widehat B_i'\|_{\rm op}
\le C_d\left[
\left(1+\frac{\kappa}{g^2}\right)\eta
+\frac{\kappa}{g}\delta\right].
\tag{25}
\]

Both parameter points represent actual tuples bounded by \(R\). Therefore the completion alignment (16) changes the conjugated tuple by at most \(80R\delta\); it does not require a bound on the separate summands in (22). Combining this with (4) gives

\[
\boxed{
d_H(B,B')
\le C_d\left[
\left(1+\frac{R^2}{g^2}\right)\eta+
\left(R+\frac{R^2}{g}\right)\delta
\right],
\qquad \delta\le1/16.
}
\tag{26}
\]

Both endpoints have their original gap at least \(g\). No assertion is needed that straight interpolation between their parameters remains in the exact fiber or keeps the gap.

## Finite cover with actual centers

In any real \(p\)-dimensional normed space, the unit ball has a radius-\(\delta\) cover of cardinality at most \((1+2/\delta)^p\), by the disjoint-ball volume argument. Applying this directly in the rectangular operator norm gives a row-frame cover with

\[
\log M_V\le2nr\log(1+2/\delta).
\tag{27}
\]

The centers can be chosen in the row-frame set by taking a maximal separated subset. There is no conversion from a Frobenius ball and no \(\log n\) cost.

The scalar set in (21) is contained in the radius-\(R\) ball, for the maximum norm, of a real linear space of dimension \(d(s-1)\). It has a cover with

\[
\log M_\mu\le d(s-1)\log(1+2R/\eta).
\tag{28}
\]

Take, with a sufficiently large constant depending only on \(d\),

\[
\delta=
\frac{\varepsilon}{C_d(R+R^2/g)},
\qquad
\eta=
\frac{\varepsilon}{C_d(1+R^2/g^2)}.
\tag{29}
\]

Since \(\varepsilon\le R\), \(\delta\le1/64\) can be ensured. Cover the two parameter spaces at these scales. In every product cell that contains an admissible parameter point of the actual gapped fiber, choose one such point and one corresponding actual tuple. Empty cells contribute no center. Each occupied cell has parameter diameter at most \(2\delta,2\eta\), so (26), after the constant choice in (29), gives orbit diameter at most \(\varepsilon\).

This occupied-cell construction is essential: no net point is obtained merely by rounding the rational reconstruction. Every chosen center belongs to \(\mathcal M_F(R;g)\), with exactly the prescribed curvature.

The direction count is at most \((n(n-1)+1)^d\). There are at most \(2^{n-1}\) ordered positive multiplicity patterns. Equations (27)–(29), summed over these finite labels, yield for \(r\le n/2\)

\[
\boxed{
\log M
\le C_d n^2+
C_d(nr+n)
\log\left[
C_d\frac R\varepsilon\left(1+\frac Rg\right)
\right].
}
\tag{30}
\]

The label contribution itself is only \(O_d(n+\log n)\); the larger \(C_dn^2\) notation allows harmless fixed costs in later composition.

For \(r>n/2\), use a maximal \(\varepsilon\)-separated subset of the actual fiber in the full tuple operator norm. The ambient tracefree Hermitian space has dimension \(d(n^2-1)\), so the same norm-ball volume argument gives

\[
\log M\le d(n^2-1)\log(1+2R/\varepsilon)
\le C_dnr\log(1+2R/\varepsilon).
\tag{31}
\]

This is already stronger than (30), uses actual centers, and needs no gap. It also handles the full-support case \(r=n\), if desired, without using the raw-source bound (4) or a complementary special-unitary group.

## Polynomial gap and fixed tube width

Suppose

\[
R\ge1,\qquad 0<\varepsilon\le1,\qquad
g\ge cR^{-a},
\qquad a\ge0,\ c>0.
\tag{32}
\]

Then \(\log R\le\log(R/\varepsilon)\), and (30) implies

\[
\boxed{
\log M\le C_{d,a,c}n^2+
C_{d,a,c}(nr+n)\log(\mathrm e+R/\varepsilon).
}
\tag{33}
\]

More generally, (33) holds for arbitrary \(0<\varepsilon\le R\) under a relative gap condition
\[
g\ge cR(\varepsilon/R)^a,
\]
with constants depending on \(d,a,c\). The exact general statement is (30). An absolute polynomial gap \(g\ge cR^{-a}\) alone does not remove its extra \(\log R\) uniformly for every growing \(\varepsilon\le R\). That extra term can instead be absorbed into \(C_dn^2\) when \((nr+n)\log R\le Cn^2\).

For an ordinary operator-norm tube of fixed width \(w>0\) around the gapped fiber, take an orbit net at
\(\varepsilon\le\min\{w/4,1/4,R\}\). Every point of that tube then lies in the union of \(H\)-orbits of balls of radius \(w+\varepsilon\) around the same exact centers. In particular, \(2w\) is a valid seed scale when \(\varepsilon\le w/4\). The radius of a center obeys
\[
|B^{(j)}|_{\rm HS}\le\sqrt{dn}\,R.
\]

This is a geometric cover only. An ambient convolution, an IMS bound, and a local nonlinear shifted-operator estimate require their own form and support arguments. The cover's exact centers and fixed subgroup are available for that composition.

## Remaining gap-free question

The reconstruction (22) is a bounded rational graph on its actual parameter set. Its dimension is \(O(nr+n)\), but its denominators can approach zero without a gap. The boundedness of the output forces cancellations in the numerators; it does not make the separate inverse-commutator Lipschitz estimate uniform.

A quantitative semialgebraic graph theorem may cover this bounded graph without estimating its derivative, at the price of a degree-dependent constant. Such a result must track the number of coordinates, polynomial degree, row-frame constraint, and conversion to operator norm. No gap-free covering bound is inferred here from dimension alone.
