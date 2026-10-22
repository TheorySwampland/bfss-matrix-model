# Free interaction coefficient

The first interaction coefficient in the logarithm of the exact singlet trace is of order \(N^2\), uniformly in rank at every fixed oscillator inverse temperature. Dividing it by \(\tau(N^2-1)\) gives \(51/5+O(e^{-\tau})\) as \(\tau\to\infty\), with an explicit error uniform in rank. The proof combines an exact Yukawa commutator cancellation with the positive twisted bosonic position covariance. It does not bound the expansion remainder or establish a limit at nonzero coupling.

The [entry](../ENTRY.md) was read in full. The normalization is the one in the [problem](../input/21-bfss-low-temperature-energy.md) and [component identity](normalization.md#component-identity). The [large-mass expansion](large-mass-expansion.md) supplies the physical variables \(g=m^{-3}\), \(\tau=\beta m\). The old [color Casimir bound](../../bfss-low-temperature-energy/work/gram-entropy.md#color-casimir-bound), already invoked in the [large-mass envelope](scalar-mass-laplace.md#large-mass-boundary-value), is used read-only. The AI forum is closed and no partner unit is involved. The deduction below has not undergone independent review.

## Algebra

Put \(d=N^2-1\), \([t^a,t^b]=if_{abc}t^c\), and

\[
(T_a)_{bc}=f_{abc},
\qquad [T_a,T_b]=-f_{abc}T_c.
\tag{1}
\]

These are real antisymmetric matrices. For any real antisymmetric matrix on the fermion one-particle space, define

\[
J(M)=\frac i2\psi_u M_{uv}\psi_v.
\tag{2}
\]

The CAR convention \(\{\psi_u,\psi_v\}=\delta_{uv}\) gives

\[
[J(M),\psi_u]=-iM_{uv}\psi_v,
\qquad [J(M),J(K)]=iJ([M,K]).
\tag{3}
\]

With spin index first, the actual Yukawa coefficient and the fermion gauge generator are

\[
B_{Ia}=J(\Gamma^I\otimes T_a),
\qquad G_a=J(1_{16}\otimes T_a),
\qquad F(Y)=\sum_{I,a}Y_I^aB_{Ia}.
\tag{4}
\]

Let \(a_{Ia}\) be the bosonic annihilation operators for mass \(N\) and frequency one. Thus

\[
Y_I^a=\frac{a_{Ia}+a_{Ia}^\dagger}{\sqrt{2N}},
\qquad
H_0=Q+\frac92d,
\qquad Q=\sum_{I,a}a_{Ia}^\dagger a_{Ia}.
\tag{5}
\]

Define

\[
C=\sum_{I,a}a_{Ia}B_{Ia},
\qquad F=\frac{C+C^\dagger}{\sqrt{2N}},
\qquad L_c=i\sum_{I,a,b}a_{Ia}^\dagger(T_c)_{ab}a_{Ib}.
\tag{6}
\]

The generators \(L_c\) and \(G_c\) act on bosons and fermions with the same convention: \([L_c,a_{Ia}]=-i(T_c)_{ab}a_{Ib}\) and \([G_c,\psi_\alpha^a]=-i(T_c)_{ab}\psi_\alpha^b\). Hence the physical singlet condition is

\[
(L_c+G_c)\Phi=0.
\tag{7}
\]

Both \(C\) and \(C^\dagger\) preserve singlets. Put \(\Gamma^{IJ}=[\Gamma^I,\Gamma^J]/2\). The tensor-product commutator gives the exact identity

\[
[B_{Ia},B_{Jb}]
=-i\delta_{IJ}f_{abc}G_c
+iJ\!\left(\Gamma^{IJ}\otimes\{T_a,T_b\}\right).
\tag{8}
\]

Consequently

\[
\begin{aligned}
[C,C^\dagger]
&=\sum_{I,a}B_{Ia}^2+\sum_cL_cG_c+\mathcal R,\\
\mathcal R
&=i\sum_{I,J,a,b}a_{Jb}^\dagger a_{Ia}
 J\!\left(\Gamma^{IJ}\otimes\{T_a,T_b\}\right).
\end{aligned}
\tag{9}
\]

For the sign of the middle term, its direct form is \(-i\sum_{I,a,b,c}f_{abc}a_{Ib}^\dagger a_{Ia}G_c\); interchange \(a,b\) and use total antisymmetry of \(f\) to obtain \(\sum_cL_cG_c\). Equation (9) is an operator identity on the finite-occupation core. The remainder is not asserted to vanish as an operator on singlets.

## Free singlet expectation

For \(\tau>0\), use the ordinary thermal trace

\[
\langle A\rangle_0
=\frac{\operatorname{Tr}_{\rm singlet}(e^{-\tau H_0}A)}
{\operatorname{Tr}_{\rm singlet}e^{-\tau H_0}},
\qquad q=e^{-\tau}.
\tag{10}
\]

The free state is invariant under independent orthogonal rotations of the nine bosonic coordinate flavors, with the fermions held fixed. These transformations commute with the gauge projection and \(H_0\). Every nonzero term of \(\mathcal R\) has \(I\ne J\), since \(\Gamma^{II}=0\); reflection of the bosonic flavor \(I\) reverses the sign of that term. Thus

\[
\langle\mathcal R\rangle_0=0.
\tag{11}
\]

Since \(L_c\) and \(G_c\) commute, (7) also gives \(\langle L_cG_c\rangle_0=-\langle G_c^2\rangle_0\). Combining these two observations yields

\[
\boxed{
\langle[C,C^\dagger]\rangle_0
=\left\langle\mathscr D\right\rangle_0,
\qquad
\mathscr D=\sum_{I,a}B_{Ia}^2-\sum_cG_c^2.
}
\tag{12}
\]

The right side is an expectation identity. In particular, no positive-operator claim for \(\mathscr D\) is being made.

Because \([H_0,C]=-C\) and \(C\) preserves the physical Hilbert space, the ordinary thermal trace identity is

\[
\langle C^\dagger C\rangle_0=q\langle CC^\dagger\rangle_0.
\tag{13}
\]

It follows that

\[
\langle CC^\dagger\rangle_0
=\frac{\langle\mathscr D\rangle_0}{1-q},
\qquad
0\le\langle\mathscr D\rangle_0
\le240N(N^2-1).
\tag{14}
\]

The upper bound uses \(\sum_{I,a}B_{Ia}^2\preceq240Nd\,1\) and \(\sum_cG_c^2\succeq0\). Thus the commutator cancellation removes the extra total-occupation factor that would arise from estimating \(C\) before using the free state and the singlet constraint.

The independent fermion-flavor \(SO(16)\) invariance of this same free state sharpens the result. The [exact flavor covariance](free-fermion-casimir.md#flavor-covariance) gives

\[
\left\langle\sum_{I,a}B_{Ia}^2\right\rangle_0
=\frac{192}{5}Nd-\frac35\langle G^2\rangle_0,
\qquad G^2=\sum_cG_c^2.
\tag{14a}
\]

Therefore

\[
\boxed{
\langle\mathscr D\rangle_0
=\frac{192}{5}Nd-\frac85\langle G^2\rangle_0,
\qquad
0\le\langle\mathscr D\rangle_0\le\frac{192}{5}Nd.
}
\tag{14b}
\]

The commutator positivity also implies \(\langle G^2\rangle_0\le24Nd\), consistently with the independent full-space color Casimir bound for eight complex adjoint flavors. Neither derivation asserts \(\mathscr D\succeq0\) before taking the flavor-invariant free expectation.

All trace manipulations here have finite-rank justification. The fermion operators are bounded, \(C\) has at most the growth of \((Q+1)^{1/2}\), and the free singlet trace is dominated by the full oscillator trace times the finite fermion dimension. Polynomial occupation moments are finite at \(\tau>0\). Finite-occupation cutoffs, followed by these summable bounds, justify (9)–(14).

## Second coefficient

Let

\[
Z_Y(\lambda,\tau)
=\operatorname{Tr}_{\rm singlet}
e^{-\tau(H_0+\lambda F)}.
\tag{15}
\]

Bosonic parity gives \(\langle F\rangle_0=0\). Moreover \(\langle C^2\rangle_0=\langle(C^\dagger)^2\rangle_0=0\), since they change occupation by two. Hence for \(0\le s\le\tau\),

\[
\langle F(s)F\rangle_0
=\frac{\langle\mathscr D\rangle_0}{2N(1-q)}
\left(e^{-s}+qe^s\right),
\qquad F(s)=e^{sH_0}Fe^{-sH_0}.
\tag{16}
\]

The coefficient of \(\lambda^2\) in \(\log Z_Y\) is therefore

\[
\begin{aligned}
a_{Y,N}(\tau)
&=\frac12\left.\frac{\partial^2}{\partial\lambda^2}
\log Z_Y(\lambda,\tau)\right|_{\lambda=0}\\
&=\int_0^\tau(\tau-s)\langle F(s)F\rangle_0\,ds\\
&=\boxed{\frac{\tau}{2N}\langle\mathscr D\rangle_0}.
\end{aligned}
\tag{17}
\]

The integral uses \(\int_0^\tau(\tau-s)(e^{-s}+e^{-(\tau-s)})\,ds=\tau(1-e^{-\tau})\). In particular,

\[
\boxed{
a_{Y,N}(\tau)
=\tau\left[\frac{96}{5}(N^2-1)
-\frac4{5N}\langle G^2\rangle_0\right],
\qquad
0\le a_{Y,N}(\tau)\le\frac{96}{5}\tau(N^2-1).
}
\tag{18}
\]

The [uniform free Casimir estimate](free-fermion-casimir.md#free-physical-ensemble) further gives

\[
\max\left\{0,\frac{96}{5}
-\frac{72}{5}\frac{q}{(1-q)^2}\right\}
\le\frac{a_{Y,N}(\tau)}{\tau(N^2-1)}
\le\frac{96}{5}.
\tag{18a}
\]

Thus this normalized coefficient tends to \(96/5\) as \(\tau\to\infty\), uniformly in rank.

For the physical family \(H_0+\sqrt g F+gV\), the order-\(g\) coefficient is

\[
-\tau\langle V\rangle_0+\frac{\tau}{2N}\langle\mathscr D\rangle_0.
\tag{19}
\]

## Quartic companion

The exact [free-singlet covariance and Wick formula](../../bfss-low-temperature-energy/work/gibbs-trial.md#wick-reduction) give a planar bound on the first term in (19). At fixed holonomy \(U\), put \(R=\operatorname{Ad}U\) on the real traceless color space. The position covariance for one matrix is

\[
K_U=\frac{1-q^2}{2N}
(1-qR)^{-1}(1-qR^{\mathsf T})^{-1}.
\tag{20}
\]

The normalized twisted position distribution is a positive centered Gaussian, independently for each of the nine matrices. Its covariance obeys

\[
\frac{\tanh(\tau/2)}{2N}\,1
\preceq K_U\preceq
\frac{\coth(\tau/2)}{2N}\,1.
\tag{21}
\]

For two independent matrix coordinates, the squared bracket is a positive quadratic form of their tensor product. Its Gaussian expectation is the contraction of that positive form against \(K_U\otimes K_U\). The tensor square inherits the corresponding squared scalar bounds in (21). At \(K_U=(2N)^{-1}1\), the complete quartic expectation equals \(9d\). Therefore, pointwise in holonomy and then under the positive exact singlet holonomy measure,

\[
\boxed{
9d\tanh^2(\tau/2)
\le\langle V\rangle_0
\le9d\coth^2(\tau/2).
}
\tag{22}
\]

The measure is proportional to \(\det(1+R)^8\det(1-qR)^{-9}dU\). Both determinant factors are nonnegative, and the denominator is strictly positive for \(q<1\). Thus averaging preserves both inequalities. No fermion covariance is introduced in this step.

## Physical first coefficient

Define, at every fixed \(N\ge2\) and \(\tau>0\),

\[
\mathcal Z_N(g,\tau)
=\operatorname{Tr}_{\rm singlet}
e^{-\tau(H_0+\sqrt g F+gV)},
\qquad g\ge0,
\qquad
a_{1,N}(\tau)
=\left.\partial_g^+\log\mathcal Z_N(g,\tau)\right|_{g=0}.
\tag{23}
\]

This right derivative exists and is given by (19). For a finite-rank justification, first set \(h=\sqrt g\) and consider \(H(h)=H_0+hF+h^2V\) for real \(h\). In the oscillator Feynman–Kac representation, the nonnegative scalar quartic supplies \(e^{-h^2\int V}\le1\), while the norm of the fermionic evolution is bounded by \(e^{|h|\int\|F\|}\). At fixed rank, \(\|F(Y)\|\le c_N|Y|\), so this exponential and its polynomial insertions are integrable against the oscillator Gaussian loop measure, uniformly for \(h\) in a fixed compact neighborhood of zero. The first two real derivatives introduce only products of the linear fermion norm and quartic position polynomials; they have the same domination. The gauge projection can be inserted as the Haar average of unitary gauge operators, and its absolute trace is dominated by the corresponding finite-rank full-space oscillator estimates. Thus two derivatives may be taken under the trace. Bosonic parity makes the trace even in \(h\), so its second derivative at zero supplies the right \(g\) derivative in (23).

Combining (18), (19), and (22) yields the exact formula and a first uniform bound:

\[
\boxed{
a_{1,N}(\tau)
=\tau\left[
\frac{96}{5}d
-\frac4{5N}\langle G^2\rangle_0
-\langle V\rangle_0
\right],
}
\tag{24}
\]

\[
-9\coth^2(\tau/2)
\le\frac{a_{1,N}(\tau)}{\tau d}
\le\frac{96}{5}-9\tanh^2(\tau/2).
\tag{25}
\]

The sharper small-\(q\) bound follows from \(0\le\langle G^2\rangle_0\le18Nd\,q/(1-q)^2\), proved in [the free Casimir calculation](free-fermion-casimir.md#free-physical-ensemble). Since \(\coth^2(\tau/2)=1+4q/(1-q)^2\) and \(\tanh^2(\tau/2)=1-4q/(1+q)^2\),

\[
\boxed{
\frac{51}{5}-\frac{252}{5}\frac{q}{(1-q)^2}
\le\frac{a_{1,N}(\tau)}{\tau(N^2-1)}
\le\frac{51}{5}+36\frac{q}{(1+q)^2},
\qquad q=e^{-\tau}.
}
\tag{26}
\]

In particular,

\[
\lim_{\tau\to\infty}\sup_{N\ge2}
\left|
\frac{a_{1,N}(\tau)}{\tau(N^2-1)}-\frac{51}{5}
\right|=0.
\tag{27}
\]

The physical curve is \(g=m^{-3}\), \(\tau=\beta m\). Hence its first perturbative term has the uniform form

\[
g a_{1,N}(\beta m)
=\frac{\beta(N^2-1)}{m^2}
\left[\frac{51}{5}+O(e^{-\beta m})\right],
\qquad m\to\infty.
\tag{28}
\]

Equation (28) identifies that coefficient evaluated on the physical curve. It is not a rank-uniform asymptotic expansion of the actual nonzero-coupling trace: the two-derivative argument above has constants depending on rank, and no uniform remainder estimate has been proved. The distinction matters because the physical curve changes both \(g\) and \(\tau\).

## Scope

The independent bosonic flavor symmetry in (11) belongs to the free reference state; the full Yukawa interaction couples bosonic and fermionic rotations, so that step does not transfer unchanged to the interacting state. The proof supplies one exact physical coefficient, its planar bound, and its uniform large-\(\tau\) value. It does not prove convergence of that coefficient at any fixed \(\tau\), an all-order expansion bound, or a fixed-mass planar limit. The covariance-integrability obstruction in [the expansion note](large-mass-expansion.md#exact-covariance-threshold) remains applicable to norm majorants at high orders, while (12)–(18) show explicitly how a physical cancellation avoids such a majorant at second order. The separate [fermion insertion Gram form](free-fermion-insertion.md) preserves positivity of Haar-integrated insertions without providing the missing connected bounds.
