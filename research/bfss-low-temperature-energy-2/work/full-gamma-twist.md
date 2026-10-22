# Full-gamma obstruction to pathwise positivity

The actual nine-direction \(SU(2)\) BFSS Yukawa matrices admit imaginary-time paths with a strictly negative real fermion trace. This is stronger than the failure of a particular determinant factorization: their quadratic evolution generators generate the full complex spin group \(\operatorname{Spin}(48,\mathbb C)\), including its central element \(-1\). Consequently some finite physical evolution word has trace exactly \(-2^{24}\). Continuous bosonic loops with negative real part follow by smoothing. Spatial inversion or time reversal pairs the weight with its complex conjugate and therefore does not repair positivity on these loops.

This is a statement about the fermion factor of an individual bosonic path. It does not prove that the fully integrated twisted heat trace is negative, does not disprove the desired charged-to-singlet comparison, and supplies no rank-uniform estimate on the total negative contribution. The proof below is algebraic and does not use a high-temperature or weak-coupling approximation. It is a research result awaiting independent review.

## Physical generator

Let \(\Gamma_1,\ldots,\Gamma_9\) be the actual real symmetric \(16\times16\) BFSS gamma matrices:

\[
\Gamma_i\Gamma_j+\Gamma_j\Gamma_i=2\delta_{ij}1,
\qquad \Gamma_1\cdots\Gamma_9=\varepsilon1,
\qquad \varepsilon\in\{1,-1\}.
\tag{1}
\]

For \(SU(2)\), the real adjoint color space is \(\mathbb R^3\), and the map from an adjoint coordinate to its adjoint matrix spans all of \(\mathfrak{so}(3)\). Thus the real Majorana one-particle space is

\[
W=\mathbb R^{16}\otimes\mathbb R^3,
\qquad \dim W=48,
\tag{2}
\]

and the real skew coefficient of the Yukawa quadratic is

\[
A(X)=\sum_{j=1}^9\Gamma_j\otimes a(X_j),
\qquad a(X_j)\in\mathfrak{so}(3).
\tag{3}
\]

Let \(q\) denote the infinitesimal spin representation, so that \(q(A)\) is skew-Hermitian for real skew \(A\). Up to an irrelevant nonzero real normalization, the Hermitian Yukawa Hamiltonian is \(H_F(X)=i q(A(X))\). The full complex Clifford module has dimension

\[
\dim\mathcal F=2^{48/2}=2^{24}.
\tag{4}
\]

Each constant-coordinate imaginary-time step \(e^{-tH_F(X)}\), \(t>0\), is positive Hermitian and is the spin lift of an exponential of \(-itA(X)\). Both signs of every control are physically allowed because \(X_j\) may be replaced by \(-X_j\). There is no extra scalar normal-ordering term in this Majorana quadratic. Any convention-dependent common normalization is absorbed into the coordinate amplitude or the step duration.

Only one spatial coordinate needs to be nonzero during each elementary control step. The conclusion therefore does not arise by replacing BFSS with a generic gauge-covariant matrix potential.

## Lie closure

Define the real Lie algebra

\[
\mathfrak L=\operatorname{Lie}_{\mathbb R}
\left\{i\Gamma_j\otimes a:
1\le j\le9,\ a\in\mathfrak{so}(3)\right\}
\subset\mathfrak{so}(48,\mathbb C).
\tag{5}
\]

The key identity is

\[
\boxed{\mathfrak L=\mathfrak{so}(48,\mathbb C)
\quad\text{as a real Lie algebra}.}
\tag{6}
\]

Here are all the steps of the closure argument.

### Gamma decomposition

For a subset \(I\), write \(\Gamma_I\) for its ordered gamma product. Products of grades zero through four form a basis of \(\operatorname{End}(\mathbb R^{16})\): there are

\[
1+9+36+84+126=256
\tag{7}
\]

such products. Distinct products are trace-orthogonal. Indeed, their product reduces up to sign to a nonempty gamma product of grade at most eight, which anticommutes with some gamma matrix and therefore has trace zero. Transposition gives the sign \((-1)^{|I|(|I|-1)/2}\). Consequently

\[
\begin{aligned}
\operatorname{Sym}_{16}
&=\operatorname{span}_{\mathbb R}
\{\Gamma_I:|I|=0,1,4\},\\
\mathfrak{so}(16)
&=\operatorname{span}_{\mathbb R}
\{\Gamma_I:|I|=2,3\}.
\end{aligned}
\tag{8}
\]

### Color span

For the cross-product matrix \(a(x)y=x\times y\),

\[
a(x)a(y)+a(y)a(x)
=xy^{\mathsf T}+yx^{\mathsf T}-2(x\cdot y)1.
\tag{9}
\]

Taking coordinate basis vectors shows that these anticommutators span every real symmetric \(3\times3\) matrix. Also,

\[
\operatorname{span}[\operatorname{Sym}_3,\operatorname{Sym}_3]
=\mathfrak{so}(3),
\qquad
[\mathfrak{so}(3),\mathfrak{so}(3)]=\mathfrak{so}(3).
\tag{10}
\]

The first equality follows by commuting a diagonal matrix with an off-diagonal symmetric matrix; the second is the usual cross-product relation.

### Bracket generation

For distinct \(i,j\), the initial bracket is

\[
[i\Gamma_i\otimes a,i\Gamma_j\otimes b]
=-\Gamma_i\Gamma_j\otimes\{a,b\}.
\tag{11}
\]

Equations (9) and (11) give every **real** grade-two tensor \(\Gamma_{ij}\otimes S\), \(S\in\operatorname{Sym}_3\), in \(\mathfrak L\). If two gamma pairs are disjoint, their products commute, so

\[
[\Gamma_{ij}\otimes S,\Gamma_{k\ell}\otimes T]
=\Gamma_{ijk\ell}\otimes[S,T]
\tag{12}
\]

up to the ordering sign. Equation (10) gives every **real** grade-four tensor \(\Gamma_I\otimes a\), \(|I|=4\), \(a\in\mathfrak{so}(3)\).

For \(j\notin I\), grade four commutes with \(\Gamma_j\), hence

\[
[\Gamma_I\otimes a,i\Gamma_j\otimes b]
=i\Gamma_I\Gamma_j\otimes[a,b].
\tag{13}
\]

The volume identity in (1) identifies each grade-five product with its complementary grade-four product up to a real sign. Therefore (13) gives every **imaginary** grade-four tensor as well. In particular,

\[
\mathfrak L\cap i\mathfrak L\ne\{0\}.
\tag{14}
\]

To identify the complex span of \(\mathfrak L\), the same-index initial bracket gives \(1\otimes\mathfrak{so}(3)\), and the defining generators give grade one. Grades two and four were just obtained. If \(j\in I\), grade four anticommutes with \(\Gamma_j\), so the bracket in (13) instead contains

\[
\pm i\Gamma_{I\setminus\{j\}}\otimes\{a,b\}.
\tag{15}
\]

This gives all grade-three tensors with symmetric color coefficient. Together with (8), these exhaust

\[
\mathfrak{so}(48,\mathbb C)
=\bigl(\operatorname{Sym}_{16}(\mathbb C)\otimes\mathfrak{so}(3,\mathbb C)\bigr)
\oplus
\bigl(\mathfrak{so}(16,\mathbb C)\otimes\operatorname{Sym}_3(\mathbb C)\bigr).
\tag{16}
\]

Finally, \(\mathfrak J=\mathfrak L\cap i\mathfrak L\) is a complex vector space and an ideal of the complex span \(\mathfrak L+i\mathfrak L\). For \(x\in\mathfrak J\), \(y\in\mathfrak L\), both \([x,y]\) and \(i[x,y]=[ix,y]\) lie in \(\mathfrak L\), and stability under \(iy\) follows by complex linearity. The complex Lie algebra \(\mathfrak{so}(48,\mathbb C)\) is simple. Equations (14) and (16) thus imply \(\mathfrak J=\mathfrak{so}(48,\mathbb C)\), which proves (6).

## Negative physical word

Let \(G_*\) be the subgroup of \(\operatorname{Spin}(48,\mathbb C)\) formed by finite products of the physical quadratic exponentials. It is a subgroup because changing \(X\) to \(-X\) supplies each inverse. Equation (6) implies

\[
G_*=\operatorname{Spin}(48,\mathbb C).
\tag{17}
\]

This conclusion is exact generation, not merely density. To see the distinction, let \(V\) be the real span of the conjugates of the allowed infinitesimal generators by elements of \(G_*\). It is invariant under those conjugations and hence under their differentiated adjoint actions. Therefore it contains the full generated Lie algebra (6). Choose finitely many such conjugates forming a real basis. The product map of their one-parameter exponentials has invertible differential at the origin. Each factor is itself a conjugate of an allowed exponential and therefore belongs to \(G_*\). The inverse function theorem shows that \(G_*\) contains an identity neighborhood. Since \(\operatorname{Spin}(48,\mathbb C)\) is connected, this open subgroup is the whole group.

In particular, a finite word of physical imaginary-time steps realizes the central spin element \(-1\). Its action on the complete Clifford module is minus the identity. For the corresponding piecewise constant control, at trivial gauge twist,

\[
\boxed{
\mathcal W_e[X]
=\operatorname{Tr}_{\mathcal F}
\mathcal T\exp\left[-\int H_F(X(\tau))\,d\tau\right]
=-2^{24}.}
\tag{18}
\]

The proof is an existence construction through finite-dimensional Lie generation. It does not list the coefficients of a short explicit word or bound its length and amplitudes. It uses precisely the physical matrices (3).

At any prescribed \(\beta>0\), amplitudes can be rescaled so that the finite steps fit into \([0,\beta]\). Insert short intervals with \(X=0\) at both ends and replace jumps by short smooth ramps. The evolution depends continuously on the coefficients in \(L^1\) on a bounded control set; thus the ramps can be chosen so that

\[
X(0)=X(\beta)=0,
\qquad \operatorname{Re}\mathcal W_e[X]<0.
\tag{19}
\]

The smoothed loop has finite bosonic kinetic action and finite scalar BFSS quartic and mass action. It is not removed by the scalar part of the path measure. A sufficiently small uniform neighborhood of this loop also has negative real fermion weight and positive Brownian-bridge support. This does not give a useful lower bound on its probability: the word and the ramps may carry a very large scalar action.

The same closure rules out two direct extensions of the five-direction construction. A real complex structure \(J\) commuting with every \(A(X)\) would commute with the entire complex natural representation in (6), so would have to be a real scalar and could not satisfy \(J^2=-1\). An antilinear operator commuting with every one-particle evolution would commute with both \(Y\) and \(iY\) for every \(Y\in\mathfrak{so}(48,\mathbb C)\), which is impossible for a nonzero invertible antilinear operator. Thus no fixed polarization or commuting antiunitary of those forms protects the full nine-direction one-particle products.

## Pairing limitation

The \(48\)-Majorana Clifford module admits a real Majorana representation. In that basis \(q(A)\) and the gauge spin action \(U_F(g)\) are real, whereas \(H_F=i q(A)\) is purely imaginary. Therefore, with

\[
\mathcal W_g[X]=\operatorname{Tr}_{\mathcal F}
\left(U_F(g)\mathcal T e^{-\int H_F(X(\tau))\,d\tau}\right),
\tag{20}
\]

spatial inversion gives

\[
\mathcal W_g[-X]=\overline{\mathcal W_g[X]}.
\tag{21}
\]

The bosonic kinetic, quartic, and quadratic mass weights are invariant under simultaneous inversion of all nine matrices, and inversion preserves the gauge-twisted endpoint condition. Thus this pairing proves that the integrated twisted trace is real. It replaces the fermion factor by \(\operatorname{Re}\mathcal W_g[X]\), whose positivity is refuted by (19).

Time reversal gives the related identity

\[
\mathcal W_{g^{-1}}[X_{\rm rev}]
=\overline{\mathcal W_g[X]},
\qquad X_{\rm rev}(\tau)=X(\beta-\tau),
\tag{22}
\]

with the endpoint condition correspondingly reversed. This follows directly by taking the adjoint of the time-ordered product; each individual step is Hermitian. At \(g=e\), it again pairs a negative-real-part loop with another negative-real-part loop. Combining the two conjugating involutions does not change that conclusion.

There is also a branch issue in using one-particle determinants. If \(B\in SO(48,\mathbb C)\) is the projection of a spin evolution \(\widehat B\), the full spin character satisfies

\[
\bigl(\operatorname{Tr}_{\mathcal F}\widehat B\bigr)^2
=\det(1+B).
\tag{23}
\]

The negative word (18) projects to \(B=1\), exactly as the identity spin element does. Both give \(\det(1+B)=2^{48}\); their traces have opposite signs. A principal square root of the endpoint determinant therefore cannot reconstruct the physical spin trace. The lift is fixed by the evolution path.

## Integrated-trace boundary

The desired sufficient condition remains

\[
F_{N,\beta}(g)
=\operatorname{Tr}\bigl(U(g)e^{-\beta H_N}\bigr)\ge0,
\tag{24}
\]

or an appropriate subplanar bound on its negative part. Equation (18) does not contradict (24): already at \(g=e\), the integrated trace is strictly positive although negative fermion-weight paths exist. Positive and negative regions are integrated with nontrivial scalar and endpoint weights. Controlling those cancellations remains the missing dynamical estimate.

The five-direction theorem in [the charge-neutralization note](charge-neutralization-channel.md) is therefore a valid positive reference, while its pathwise nonnegative mechanism cannot extend to all nine directions. The present result does not settle whether six, seven, or eight retained directions admit another positive representation.

As separate literature context, [Batra, Lin, and Tang, arXiv:2606.18396v2](https://arxiv.org/abs/2606.18396v2) derive a continuum BFSS Pfaffian phase through a high-temperature effective description and identify its pseudoscalar transformation. Their result is compatible with the obstruction above; neither their perturbative phase calculation nor the present finite-control existence proof estimates the full low-temperature twisted-trace deficit required here.
