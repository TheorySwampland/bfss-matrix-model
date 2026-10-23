# Free Yukawa flavor remainder

The bosonic-flavor remainder in the exact Yukawa ladder commutator obeys

\[
\boxed{
0\le\langle\mathcal R^2\rangle_0
\le1728C_2N^2(N^2-1)\frac{q}{(1-q)^2},
\qquad 0\le q\le\frac14,
}
\tag{1}
\]

where \(C_2\) is the rank-uniform pair secant second-moment constant for the actual free singlet holonomy law. Thus this contribution to the [fourth Yukawa coefficient](free-yukawa-fourth-coefficient.md) is \(O(qN^4)\), with no factorization assumption. The estimate uses a Hilbert–Schmidt contraction over the entire adjoint-matrix family, so it requires no maximum-over-roots bound on the fermion covariance.

The [entry](../ENTRY.md) was read in full. The normalization is that of the [first interaction coefficient](free-interaction-coefficient.md). The needed global inverse-cosine moment is supplied by [free holonomy antipodal moment](free-holonomy-antipodal-moment.md). The derivation has not undergone independent review.

## Adjoint identity

Put \(d=N^2-1\), and use the real antisymmetric adjoint generators

\[
(T_a)_{bc}=f_{abc},\qquad
[T_a,T_b]=-f_{abc}T_c,\qquad
\sum_aT_a^2=-2N\,1_d.
\tag{2}
\]

Their quadratic adjoint Casimir also gives

\[
\sum_a[T_a,[T_a,T_b]]=-2NT_b.
\]

Expanding the double commutator and using (2) yields

\[
\sum_aT_aT_bT_a=-NT_b.
\tag{3}
\]

For the real symmetric matrices \(H_{ab}=\{T_a,T_b\}\), expand the square, relabel the two indices in two of its terms, and apply (2)–(3):

\[
\begin{aligned}
\sum_{a,b}H_{ab}^2
&=2\sum_{a,b}T_aT_bT_aT_b
+2\sum_{a,b}T_aT_b^2T_a\\
&=4N^2\,1_d+8N^2\,1_d
=\boxed{12N^2\,1_d}.
\end{aligned}
\tag{4}
\]

In particular, \(\sum_{a,b}\|H_{ab}\|_{\rm HS}^2=12N^2d\). More generally, for any real \(d\times d\) matrix \(W\),

\[
\begin{aligned}
\sum_{a,b}\|H_{ab}W\|_{\rm HS}^2
&=12N^2\|W\|_{\rm HS}^2,\\
\sum_{a,b}\|WH_{ab}\|_{\rm HS}^2
&=12N^2\|W\|_{\rm HS}^2.
\end{aligned}
\tag{5}
\]

These identities retain the color summation that a separate operator-norm bound on each \(H_{ab}\) would discard.

## Twisted contraction

Let \(R=\operatorname{Ad}U\) in a real orthonormal color basis, and define the normalized twisted bosonic and fermionic expectations at a holonomy where \(\det(1+R)\ne0\). The singular holonomies have Haar measure zero. Choose the one-particle convention in which the twisted bosonic contractions are

\[
\begin{aligned}
\langle a^\dagger_{Jb}a_{Ia}\rangle_{{\rm B},U}
&=\delta_{IJ}M_{ab},&
M&=qR(1-qR)^{-1},\\
\langle a_{Ia}a^\dagger_{Jb}\rangle_{{\rm B},U}
&=\delta_{IJ}P_{ab},&
P&=(1-qR)^{-1}.
\end{aligned}
\tag{6}
\]

The corresponding Majorana covariance is

\[
\langle\psi_{\alpha a}\psi_{\beta b}\rangle_{{\rm F},U}
=\delta_{\alpha\beta}W_{ab},
\qquad W=(1+R)^{-1},\qquad W+W^{\mathsf T}=1_d.
\tag{7}
\]

These are algebraic quasifree Wick contractions of normalized twisted traces; those traces are not asserted to be positive states. Since \(R\) is orthogonal,

\[
\|P\|_{\rm op}\le\frac1{1-q},
\qquad
\|M\|_{\rm op}\le\frac q{1-q}.
\tag{8}
\]

Write \(J(A)=i\psi A\psi/2\), with \(\{\psi_u,\psi_v\}=\delta_{uv}\), and set \(\Gamma^{IJ}=[\Gamma^I,\Gamma^J]/2\). The exact remainder is

\[
\mathcal R
=i\sum_{I\ne J}\sum_{a,b}
a^\dagger_{Jb}a_{Ia}
J(\Gamma^{IJ}\otimes H_{ab}).
\tag{9}
\]

It is self-adjoint: taking its adjoint and exchanging \((I,a)\) with \((J,b)\) uses \(\Gamma^{JI}=-\Gamma^{IJ}\) and \(H_{ba}=H_{ab}\).

For antisymmetric matrices \(A,B\) whose bilinear twisted means vanish, fermionic Wick contraction gives

\[
\langle J(A)J(B)\rangle_{{\rm F},U}
=-\frac12\operatorname{tr}
\bigl[A(1_{16}\otimes W)B(1_{16}\otimes W^{\mathsf T})\bigr].
\tag{10}
\]

Here the means vanish because \(\operatorname{tr}\Gamma^{IJ}=0\). For \(I\ne J\), \((\Gamma^{IJ})^2=-1_{16}\), so

\[
\left\langle
J(\Gamma^{IJ}\otimes H_{ab})
J(\Gamma^{IJ}\otimes H_{cd})
\right\rangle_{{\rm F},U}
=8\operatorname{tr}(H_{ab}WH_{cd}W^{\mathsf T}).
\tag{11}
\]

In the product of two copies of (9), the only bosonic pairing is

\[
\left\langle
a^\dagger_{Jb}a_{Ia}a^\dagger_{Ld}a_{Kc}
\right\rangle_{{\rm B},U}
=\delta_{JK}\delta_{IL}M_{cb}P_{ad},
\qquad I\ne J,\ K\ne L.
\tag{12}
\]

The resulting replacement \(\Gamma^{KL}=\Gamma^{JI}=-\Gamma^{IJ}\) cancels the factor \(i^2\). There are \(9\cdot8=72\) ordered flavor pairs. Therefore the normalized full twisted expectation is exactly

\[
\boxed{
\langle\mathcal R^2\rangle_U
=576\sum_{a,b,c,d}
P_{ad}M_{cb}
\operatorname{tr}(H_{ab}WH_{cd}W^{\mathsf T}).
}
\tag{13}
\]

## Hilbert–Schmidt estimate

Index a real Euclidean space by the ordered color pairs \((a,b)\), and set

\[
X_{ab}=H_{ab}W,\qquad
Y_{ab}=WH_{ab},\qquad
\mathsf K_{ab,cd}=P_{ad}M_{cb}.
\]

Then

\[
\operatorname{tr}(H_{ab}WH_{cd}W^{\mathsf T})
=\langle X_{ab},Y_{cd}\rangle_{\rm HS}.
\tag{14}
\]

The color-pair operator is \(\mathsf K=(P\otimes M^{\mathsf T})\mathsf S\), where \(\mathsf S\) swaps the two tensor factors. Hence \(\|\mathsf K\|_{\rm op}\le q/(1-q)^2\). Cauchy–Schwarz on the tensor product of the color-pair space and the Hilbert–Schmidt matrix space, followed by (5), gives

\[
\begin{aligned}
\left|
\sum_{a,b,c,d}\mathsf K_{ab,cd}
\langle X_{ab},Y_{cd}\rangle_{\rm HS}
\right|
&\le
\|\mathsf K\|_{\rm op}
\left(\sum_{a,b}\|X_{ab}\|_{\rm HS}^2\right)^{1/2}
\left(\sum_{c,d}\|Y_{cd}\|_{\rm HS}^2\right)^{1/2}\\
&\le12N^2\frac q{(1-q)^2}\|W\|_{\rm HS}^2.
\end{aligned}
\tag{15}
\]

Consequently,

\[
\boxed{
|\langle\mathcal R^2\rangle_U|
\le6912N^2\frac q{(1-q)^2}\|W\|_{\rm HS}^2.
}
\tag{16}
\]

This is an absolute estimate of the fully contracted twisted expectation. It does not assume positivity before holonomy integration.

## Positive holonomy average

The actual free singlet expectation is the average of the normalized twisted expectation against the positive measure

\[
d\mu_{N,q}(U)
=\frac1{\mathcal N_{N,q}}
\det(1+\operatorname{Ad}U)^8
\det(1-q\operatorname{Ad}U)^{-9}\,dU.
\tag{17}
\]

If the eigenangles of \(U\) are \(\theta_1,\ldots,\theta_N\), the adjoint Cartan sector has dimension \(N-1\), while each ordered root has eigenvalue \(e^{i(\theta_i-\theta_j)}\). Thus

\[
\|W\|_{\rm HS}^2
=\frac14\left[
N-1+\sum_{i\ne j}\sec^2\frac{\theta_i-\theta_j}{2}
\right].
\tag{18}
\]

Let

\[
C_2=\sup_{\substack{N\ge2\\0\le q\le1/4}}
\mathbb E_{\mu_{N,q}}
\sec^2\frac{\theta_1-\theta_2}{2}<\infty.
\tag{19}
\]

Since \(C_2\ge1\), exchangeability and (18) imply

\[
\mathbb E_{\mu_{N,q}}\|W\|_{\rm HS}^2
\le\frac{C_2d}{4}.
\tag{20}
\]

Average (16), use (20), and use positivity of the ordinary physical trace of the self-adjoint square \(\mathcal R^2\). This proves (1). In fact (16) and the exact average of (18) hold for every \(0\le q<1\); only the uniform constant in (19) uses the stated interval.

At \(q=0\), \(\mathcal R\) annihilates the bosonic vacuum, and both sides of (1) vanish. All finite-rank trace insertions are justified by finite-occupation cutoffs: \(\mathcal R\) has at most linear occupation growth with bounded fermion coefficients, so its square is summable against the free oscillator trace at \(q<1\). The holonomy estimate uses only the pair second moment, well below the antipodal integrability threshold.

The [fourth-coefficient decomposition](free-yukawa-fourth-coefficient.md#surviving-fluctuation) is

\[
\operatorname{Var}_0([C,C^\dagger])
=\operatorname{Var}_0(S-C_{\mathrm F})+\langle\mathcal R^2\rangle_0.
\tag{21}
\]

Equation (1) resolves the second term. It does not by itself bound the first variance or the nested commutator in that coefficient, nor does it provide an interacting remainder or a pressure limit.
