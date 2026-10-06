# Yukawa current and connection check

The complete [entry](../ENTRY.md), [problem](../input/problem.md), and [Yukawa instrument assignment](pinned-yukawa-instrument-task18.md) were read. This message owns the current-algebra and small-rank check. The exact kinetic-channel calculation remains a separate branch. No frozen proof, canonical source, or commit is edited.

Three exact conclusions are available. The derivative current has the Clifford normalization below; its summed double commutator is \(50NF\); and its squared-current sum has the rank-uniform operator bound \(240N(N^2-1)\). The Gaussian connection is generically nonzero. A two-state calculation inside a stabilizer-invariant \(SU(2)\) fermion sector proves this without constructing the full Fock matrices. Nonzero connection does not by itself establish a nonzero Gibbs cross-term expectation or rule out bounded total measurement work.

## Current normalization

Let \([t^a,t^b]=if^{abc}t^c\), with \(\operatorname{Tr}(t^at^b)=\delta_{ab}\), and define the real antisymmetric adjoint matrices

\[
(L_a)_{bc}=f^{acb}.
\qquad
[L_a,L_b]=f^{abc}L_c,
\qquad
\sum_aL_a^2=-2N I_{N^2-1}.
\tag{1}
\]

The last normalization is the adjoint Casimir in the specified trace metric. Expand the prescribed signed Yukawa term directly:

\[
F=-\frac i2\sum_{I,a,b,c,\alpha,\beta}
x_I^a f^{acb}\,
\psi_\alpha^b\Gamma^I_{\alpha\beta}\psi_\beta^c
=\sum_{I,a}x_I^aJ_{Ia},
\qquad
J_{Ia}=-\frac i2\,\psi^{\mathsf T}
(\Gamma^I\otimes L_a)\psi.
\tag{2}
\]

The row and column color order in \(L_a\) matters for the sign. It is fixed here by the actual trace \(\operatorname{Tr}(\psi_\alpha[X_I,\psi_\beta])\), rather than by an independently chosen convention for the Gauss generator.

For a complex skew-transpose one-particle matrix \(h\), define

\[
q(h)=\frac12\psi^{\mathsf T}h\psi,
\qquad
h_{Ia}=-i\Gamma^I\otimes L_a.
\quad
J_{Ia}=q(h_{Ia}).
\tag{3}
\]

The Majoranas satisfy \(\{\psi_p,\psi_q\}=\delta_{pq}\). Direct use of this relation gives

\[
[q(h),\psi]=-h\psi,
\qquad
[q(h),q(k)]=q([h,k]).
\tag{4}
\]

There is no central term in (4): homogeneous Clifford quadratics are trace-free in the finite spin representation, and the commutator is another such quadratic. In particular this map preserves the entire current Lie algebra without requiring any Fock-space matrix calculation. The \(h_{Ia}\) are Hermitian and skew-transpose, so the \(J_{Ia}\) are self-adjoint.

## Exact commutator contraction

The color and gamma contractions needed for the double commutator are

\[
\sum_aL_aL_bL_a=-N L_b,
\qquad
\sum_{I=1}^9\Gamma^I\Gamma^J\Gamma^I=-7\Gamma^J.
\tag{5}
\]

For the first identity, expand
\(\sum_a[L_a,[L_a,L_b]]=-2N L_b\)
and use (1). The gamma identity has one \(+\Gamma^J\) contribution and eight \(-\Gamma^J\) contributions. Thus

\[
\sum_{I,a}h_{Ia}^2=18N I,
\qquad
\sum_{I,a}h_{Ia}h_{Jb}h_{Ia}=-7N h_{Jb}.
\tag{6}
\]

Expanding the double commutator and using the Clifford Lie map proves

\[
\boxed{
\sum_{I,a}[J_{Ia},[J_{Ia},J_{Jb}]]
=50N J_{Jb},
\qquad
\sum_{I,a}[J_{Ia},[J_{Ia},F]]
=50N F.
}
\tag{7}
\]

The signs are consistent with positivity of the one-particle double-commutator superoperator in Hilbert–Schmidt inner product. Equation (7) is an exact finite-rank operator identity. It does not identify \(\sum J_{Ia}^2\) with a scalar: the Clifford Lie map preserves commutators, not ordinary products.

Individual commutators also show why a scalar IMS argument is unavailable:

\[
\begin{aligned}
[h_{Ia},h_{Ib}]&=-I_{16}\otimes[L_a,L_b],\\
[h_{Ia},h_{Jb}]&=-\Gamma^I\Gamma^J\otimes\{L_a,L_b\},
\qquad I\ne J.
\end{aligned}
\tag{8}
\]

The second line contains spin-color quadratics beyond the pure color charge. Gauge invariance of \(F\) does not imply that it commutes with each derivative current.

For example, at \(X_I=rt^a\) with every other spatial matrix zero, and \(J\ne I\), it gives
\([F,J_{Ja}]=-2r\,q(\Gamma^I\Gamma^J\otimes L_a^2)\ne0\)
for every nonzero color generator. The Clifford Lie map is injective on these skew matrices, and \(L_a^2\ne0\) in the adjoint representation. Thus noncommutation is not confined to rank two.

## Squared-current bound

For fixed \(I\), diagonalize the real symmetric \(\Gamma^I\). Its \(+1\) and \(-1\) eigenspaces each have dimension eight. Pair the eight real fermion flavors in each eigenspace into four complex adjoint fermions. The corresponding charge representation is, up to the overall sign already fixed in (2), the second quantization of the Hermitian adjoint generators \(iL_a\) on
\(\Lambda(\mathbb C^4\otimes\mathfrak{su}(N)_{\mathbb C})\).
There is no additive charge constant because \(L_a\) is trace-free.

Let \(C_+^a,C_-^a\) denote the two sets of Hermitian adjoint charges with the conventional Lie-algebra sign. Then \(J_{Ia}=C_-^a-C_+^a\). Each of these four-copy adjoint exterior representations has highest weights bounded above by \(8\rho_{\rm W}\), where \(\rho_{\rm W}\) is the Weyl vector. Indeed an adjoint copy has weights given by all roots and zero; a weight in its exterior algebra is a sum of a subset of those weights. In four copies, subtracting any such weight from four times the sum of positive roots, namely \(8\rho_{\rm W}\), leaves a nonnegative integer combination of positive roots.

For a dominant highest weight \(\lambda\) in this representation, Casimir monotonicity in the dominant root order gives

\[
C_2(\lambda)
=(\lambda,\lambda+2\rho_{\rm W})
\le(8\rho_{\rm W},10\rho_{\rm W})
=80\|\rho_{\rm W}\|^2
=\frac{20}{3}N(N^2-1).
\tag{9}
\]

Here long roots have squared length two, as required by \(\operatorname{Tr}(t^at^b)=\delta_{ab}\), and \(\|\rho_{\rm W}\|^2=N(N^2-1)/12\). To see the stated monotonicity, subtract the two Casimir expressions: the difference is
\((8\rho_{\rm W}-\lambda,8\rho_{\rm W}+\lambda+2\rho_{\rm W})\),
which is nonnegative because the first vector is a positive-root combination and the second is dominant.

The quadratic-form inequality \((A-B)^2\le2A^2+2B^2\), summed over charges, then gives

\[
\sum_aJ_{Ia}^2
\le\frac{80}{3}N(N^2-1)I.
\qquad
\boxed{
\sum_{I,a}J_{Ia}^2
\le240N(N^2-1)I.
}
\tag{10}
\]

This is an ambient fermionic operator bound, hence also valid on actual singlet wavefunctions. It retains all sixteen real fermion flavors. It does not project onto a fermion vacuum or infer singlet support merely from an invariant density matrix.

## Exact Gaussian connection

Use raw Yukawa resolution \(\delta>0\), so the candidate in the assignment is \(\delta=N\). At each fixed bosonic configuration define

\[
K_y=(2\pi\delta^2)^{-1/4}
\exp[-(y-F)^2/(4\delta^2)],
\qquad
\mathcal A_{Ia}:=\int_{\mathbb R}K_y\,\partial_{Ia}K_y\,dy.
\tag{11}
\]

The matrices are finite dimensional at fixed \(X\). The integral is norm convergent there, and \(\mathcal A_{Ia}^*=-\mathcal A_{Ia}\), as follows either from differentiating \(\int K_y^2dy=I\) or from the exact formula below.

In a spectral basis of \(F\), with eigenvalues \(\lambda_r\), the divided-difference derivative is
\((\partial_{Ia}K_y)_{rs}=[g_y(\lambda_r)-g_y(\lambda_s)](\lambda_r-\lambda_s)^{-1}(J_{Ia})_{rs}\).
The Gaussian overlap is
\(\int g_y(\lambda_r)g_y(\lambda_s)dy
=e^{-(\lambda_r-\lambda_s)^2/(8\delta^2)}\).
Therefore

\[
\boxed{
\mathcal A_{Ia}
=b_\delta(\operatorname{ad}_F)J_{Ia},
\qquad
b_\delta(z)=
\begin{cases}
\dfrac{1-e^{-z^2/(8\delta^2)}}z,&z\ne0,\\
0,&z=0.
\end{cases}
}
\tag{12}
\]

In particular,

\[
\mathcal A_{Ia}
=\frac1{8\delta^2}[F,J_{Ia}]
-\frac1{128\delta^4}[F,[F,[F,J_{Ia}]]]+\cdots,
\qquad
\mathcal A_{Ia}=0
\ \Longleftrightarrow\
[F,J_{Ia}]=0
\tag{13}
\]

at every fixed finite-dimensional fiber. The last equivalence holds because \(b_\delta(z)\ne0\) for real \(z\ne0\). Degenerate eigenvalues cause no singularity; their coefficient is the continuous zero value in (12).

There is nevertheless an exact radial cancellation:
\(\sum_{I,a}x_I^a\mathcal A_{Ia}=b_\delta(\operatorname{ad}_F)F=0\).
The connection is tangent to the scalar radial sphere in configuration space. This fact alone does not remove its contraction with the full kinetic derivative, which contains angular derivatives as well.

For a smooth compactly supported full wavefunction, the exact kinetic-form expansion has the cross term

\[
\int dy\,\|\partial_{Ia}(K_y\psi)\|^2
=\|\partial_{Ia}\psi\|^2
+2\operatorname{Re}\langle\partial_{Ia}\psi,\mathcal A_{Ia}\psi\rangle
+\left\langle\psi,
\int(\partial_{Ia}K_y)^2dy\,\psi\right\rangle.
\tag{14}
\]

Equation (12) shows that completeness cancels only the Hermitian part of the connection, not this anti-Hermitian term. Equations (12)–(14) are pointwise algebra and core-form identities; estimating their actual Gibbs average is a separate question.

## Small-rank sector

Take \(t^a=\sigma_a/\sqrt2\), so \(f^{abc}=\sqrt2\,\varepsilon_{abc}\), and choose real spin coordinates in which
\(\Gamma^1=\operatorname{diag}(I_8,-I_8)\) and
\(\Gamma^2=\begin{pmatrix}0&I_8\\I_8&0\end{pmatrix}\).
Only these two gamma matrices enter this example; they extend to the complete prescribed real Clifford representation.

For one paired spin channel, call the Majoranas in colors 1 and 2 \(a,b\) in the \(+1\) spin space and \(c,d\) in the \(-1\) space. They satisfy \(a^2=b^2=c^2=d^2=1/2\). Equations (1)–(2) give

\[
J_{13}=i\sqrt2(ab-cd),
\qquad
J_{23}=i\sqrt2(ad-bc),
\qquad
G_3=i\sqrt2(ab+cd).
\tag{15}
\]

The last operator is the fermionic color charge up to the harmless overall convention already noted. Define
\(c_+=(a+ib)/\sqrt2\), \(c_-=(c+id)/\sqrt2\).
The subspace \(n_++n_-=1\), with basis \(|10\rangle,|01\rangle\), has \(G_3=0\), and on it

\[
J_{13}=\sqrt2\,\sigma_z,
\qquad
J_{23}=\sqrt2\,\sigma_x,
\qquad
[J_{13},J_{23}]=4i\sigma_y.
\tag{16}
\]

There are eight identical paired spin channels in the full sixteen-Majorana model. Their even bilinears commute across channels, and the unused color-3 fermions are spectators for this calculation. Taking one occupation in every pair gives a color-\(3\) charge-zero sector while retaining all channels; this is not a truncation of the operator identity to an altered physical model.

At the bosonic configuration \(X_1=rt^3\), \(X_I=0\) for \(I\ne1\), the Yukawa operator is \(F=rJ_{13}\), with a sum of the eight copies understood. For differentiation in \(x_2^3\), formula (12) acts independently on those copies. In each two-state factor it gives the exact nonzero connection

\[
\boxed{
\mathcal A_{23}
=\frac{1-e^{-r^2/\delta^2}}{2r}\,i\sigma_y,
\qquad r\ne0,
}
\tag{17}
\]

and the full sector has the corresponding sum over its eight factors. The spectral gap of \(r\sqrt2\,\sigma_z\) is \(2\sqrt2\,r\), so the exponent in (17) is exactly \(r^2/\delta^2\). At the proposed resolution \(\delta=N=2\), it is \(r^2/4\). The small-\(r\) limit agrees with \([F,J_{23}]/(8\delta^2)\).

This nonvanishing is compatible with physical singlet support, rather than only an unrestricted fermionic fiber. The stabilizer of \(X_1=rt^3\) is the color \(U(1)\), and the sector just constructed is fixed by it. Given a stabilizer-fixed vector \(v\), the map on nonzero \(X_1\),
\(\Psi(X_1,\ldots)=\chi(|X_1|)\eta(\sum_{I\ge2}\|X_I\|^2)R_{\rm F}(g(X_1/|X_1|))v\),
is well defined: changing the rotation \(g\) by a stabilizer element does not change its value. Smooth compact radial cutoffs with \(\chi\) supported away from zero make it a smooth compactly supported physical singlet wavefunction. Choose \(v\) so that the sum in (17) does not annihilate it. Thus gauge symmetry cannot make this connection vanish as a multiplication operator on all physical wavefunctions.

## Positive derivative-square consequence

The squared-current bound does establish the expected bounded positive contribution. The forgotten Gaussian channel has the random-unitary representation with \(U_\xi=e^{i\xi F}\), \(\mathbb E\xi^2=1/(4\delta^2)\). Duhamel differentiation, Cauchy–Schwarz in its integration parameter, and (10) imply

\[
\sum_{I,a}\int(\partial_{Ia}K_y)^2dy
=\sum_{I,a}\mathbb E_\xi
(\partial_{Ia}U_\xi)^*(\partial_{Ia}U_\xi)
\le\frac{60N(N^2-1)}{\delta^2}I.
\tag{18}
\]

For example, write \(U_\xi^*\partial_{Ia}U_\xi
=i\xi\int_0^1e^{-iu\xi F}J_{Ia}e^{iu\xi F}du\); the row sum of squares is bounded by \(\xi^2\) times the averaged unitary conjugates of \(\sum J_{Ia}^2\). The equality of the two derivative-square expressions follows by differentiating the identical two-point Kraus kernels, or their finite-dimensional Gaussian Fourier representation, once in each endpoint.

After the prescribed kinetic factor, this gives

\[
\frac1{2N}
\sum_{I,a}\int(\partial_{Ia}K_y)^2dy
\le30\,\frac{N^2-1}{\delta^2}I,
\qquad
\delta=N:\quad \text{right side}<30I.
\tag{19}
\]

The same estimate gives the usual direct Cauchy–Schwarz control of the cross term, but that control is generally only \(O(N)\) under \(T_\rho=O(N^2)\). Equations (17) and (19) therefore isolate the precise distinction: the positive derivative-square term is uniformly bounded, whereas the connection is genuinely present and its full kinetic contribution still needs the exact actual-state argument assigned to the kinetic branch.

More explicitly, put \(c_\delta=30(N^2-1)/\delta^2\), let \(\Phi_\delta\) be the forgotten Yukawa channel, and take the actual physical Gibbs state \(\rho\). The derivative estimate makes every finite-\(\xi\) unitary output a finite-form physical state; Gaussian integration then gives a finite output kinetic expectation. Since the multiplication terms \(V,M,F\) are preserved, its total measurement work equals the kinetic increase. Unitary Gibbs passivity gives the lower bound, and (14), (18), and Cauchy–Schwarz give the upper bound:

\[
0\le
\operatorname{Tr}[H\Phi_\delta(\rho)]-\operatorname{Tr}(H\rho)
\le c_\delta+2\sqrt{c_\delta T_\rho}.
\qquad
\delta=N:\quad
\text{right side}\le30+2\sqrt{30T_\rho}.
\tag{20}
\]

This is a justified \(O(N)\) work bound at the proposed width using only the known \(T_\rho=O(N^2)\) estimate. It is not the desired \(O(1)\) theorem. The same argument for an arbitrary finite-form input gives the upper bound on its kinetic increase, while the nonnegative lower bound in (20) uses that the input is the actual Gibbs state.

## Algebraic verification

An exact integer check used the \(48\)-dimensional one-particle space at \(SU(2)\), not its \(2^{24}\)-dimensional fermionic Fock space. Seven real \(8\)-by-\(8\) skew Clifford matrices were built from Kronecker products of the real Pauli matrices and embedded into nine real symmetric \(16\)-by-\(16\) gamma matrices. With \(L_a=\sqrt2\,\ell_a\) for the integer cross-product matrices and \(K_{Ia}=\Gamma^I\otimes\ell_a\), all 27 exact contractions satisfied

\[
\sum_{I,a}[K_{Ia},[K_{Ia},K_{Jb}]]
=-50K_{Jb}.
\tag{21}
\]

Since \(h_{Ia}=-i\sqrt2K_{Ia}\), this is precisely \(100h_{Jb}=50Nh_{Jb}\) at \(N=2\). The computation checked all nine gamma anticommutators and every target current with integer arithmetic, using \(\texttt{uv run --with numpy python}\). It supplements the general algebraic proof (5)–(7).
