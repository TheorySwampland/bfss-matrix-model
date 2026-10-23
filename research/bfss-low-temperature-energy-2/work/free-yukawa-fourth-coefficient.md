# Fourth Yukawa coefficient

The fourth connected Yukawa coefficient in the actual free singlet thermal trace has an exact commutator formula. Its variance uses the full ladder commutator, including the bosonic-flavor remainder whose mean vanished in the quadratic calculation. At fixed rank and large oscillator inverse temperature, the formula reduces to the variance of the effective fermion Hamiltonian plus an explicit correction proportional to \(N^2\). The subsequent [global antipodal bound](fermion-global-antipodal-bound.md) proves that this effective variance is \(O(N^2)\). The finite-occupation connected bound remains open.

The [entry](../ENTRY.md) was read in full. This note uses the exact ordinary singlet reference and Yukawa normalization of the [first coefficient](free-interaction-coefficient.md), together with the [effective fermion operator](large-mass-effective-fermion.md). All fermions and the gauge constraint are retained. The present fourth coefficient belongs to the pure Yukawa deformation \(H_0+\lambda F\); the mixed quartic–Yukawa terms of the physical family \(H_0+\sqrt g F+gV\) are not computed here. The new deductions have not undergone independent review.

## Exact thermal identity

Put \(d=N^2-1\), let \(Q\) be total bosonic occupation, and use the physical singlet space throughout. In the notation of the first-coefficient source,

\[
H_0=Q+\frac92d,\qquad
C=\sum_{I,a}a_{Ia}B_{Ia},\qquad
F=\frac{C+C^\dagger}{\sqrt{2N}},\qquad
[Q,C]=-C.
\tag{1}
\]

Both \(C\) and \(C^\dagger\) preserve singlets. Define

\[
\langle O\rangle_0
=\frac{\operatorname{Tr}_{\mathrm{singlet}}(e^{-\tau H_0}O)}
{\operatorname{Tr}_{\mathrm{singlet}}e^{-\tau H_0}},
\quad q=e^{-\tau},\quad
D=[C,C^\dagger],\quad
K=[C^\dagger,[C,D]].
\tag{2}
\]

The operators \(D\) and \(K\) are self-adjoint on the finite-occupation core. For \(K\), the Jacobi identity gives
\([C,[C^\dagger,D]]=[C^\dagger,[C,D]]\), which also equals its adjoint. Both commute with \(Q\), and all their free thermal polynomial moments used below are finite.

Let

\[
Z_Y(\lambda,\tau)
=\operatorname{Tr}_{\mathrm{singlet}}e^{-\tau(H_0+\lambda F)},\qquad
a_{4,N}(\tau)
=\frac1{4!}\left.\partial_\lambda^4\log Z_Y(\lambda,\tau)\right|_{\lambda=0}.
\tag{3}
\]

Then

\[
\boxed{\displaystyle
a_{4,N}(\tau)
=\frac{\tau^2\operatorname{Var}_0(D)-\tau\langle K\rangle_0}{8N^2}.
}
\tag{4}
\]

This is an equality of actual finite-rank trace derivatives. Indeed, \(F(Y)\) is a finite-dimensional fermion matrix linear in the bosonic coordinates. The oscillator Feynman–Kac formula bounds its ordered exponential by \(\exp(c_N|\lambda|\int_0^\tau|Y_s|\,ds)\). Gaussian exponential integrability and polynomial moments dominate the first four derivatives locally uniformly in real \(\lambda\). Haar projection contributes unitary gauge insertions and a finite fermion dimension at fixed rank. Thus differentiation through the projected trace is justified. This argument is used only for existence of the derivatives, not as a uniform-in-rank bound.

## Ordered contraction

Here is a direct derivation of (4), without conjugating by an unbounded displacement generator. Put \(E=q^{-1}\), and abbreviate

\[
\mathsf A=\langle(C^\dagger)^2C^2\rangle_0,\qquad
\mathsf B=\langle(C^\dagger C)^2\rangle_0.
\tag{5}
\]

The KMS cyclicity relations are

\[
\langle CY\rangle_0=E\langle YC\rangle_0,\qquad
\langle C^\dagger Y\rangle_0=E^{-1}\langle YC^\dagger\rangle_0.
\tag{6}
\]

Only the six charge-zero words contribute at order four. Write \(+\) for \(C^\dagger\), \(-\) for \(C\), and let \(J_\sigma\) be the ordered integral of \(\exp(\sum_{j=1}^4\sigma_jt_j)\) over \(0<t_4<t_3<t_2<t_1<\tau\).

| Word | Free expectation | \(J_\sigma(\tau)\) |
| --- | --- | --- |
| \(++--\) | \(\mathsf A\) | \(E^2/4+(1-\tau)E-\tau/2-5/4\) |
| \(+--+\) | \(E\mathsf A\) | \((E+E^{-1}-2-\tau^2)/2\) |
| \(--++\) | \(E^2\mathsf A\) | \(\tau/2+(\tau+1)E^{-1}+E^{-2}/4-5/4\) |
| \(-++-\) | \(E\mathsf A\) | \((E+E^{-1}-2-\tau^2)/2\) |
| \(+-+-\) | \(\mathsf B\) | \(\tau^2/2+(\tau-3)E+2\tau+3\) |
| \(-+-+\) | \(E\mathsf B\) | \(\tau^2/2-2\tau+3-(\tau+3)E^{-1}\) |

These elementary integrals follow, for example, from their Laplace transforms. With \(S_j=\sum_{i=1}^j\sigma_i\), the nonnegative gaps between the four ordered times and the endpoints give

\[
\int_0^\infty e^{-s\tau}J_\sigma(\tau)\,d\tau
=\frac1{s^2(s-S_1)(s-S_2)(s-S_3)},\qquad s>2.
\tag{7}
\]

Adding the six terms yields

\[
[\lambda^4]\frac{Z_Y(\lambda,\tau)}{Z_Y(0,\tau)}
=\frac{f_A\mathsf A+f_B\mathsf B}{4N^2},
\quad
f_A=\frac{\tau}{2}(E^2-1)-\tau^2E,\quad
f_B=\frac{\tau^2}{2}(E+1)-\tau(E-1).
\tag{8}
\]

Direct expansion of the commutators, followed by (6), gives

\[
\langle D^2\rangle_0=(E+1)\mathsf B-2E\mathsf A,\qquad
\langle K\rangle_0=2(E-1)\mathsf B-(E^2-1)\mathsf A.
\tag{9}
\]

Thus (8) is \((\tau^2\langle D^2\rangle_0-\tau\langle K\rangle_0)/(8N^2)\). The second coefficient of \(Z_Y/Z_Y(0)\) is \(\tau\langle D\rangle_0/(2N)\). Odd coefficients vanish by bosonic parity, so taking the logarithm subtracts exactly \(\tau^2\langle D\rangle_0^2/(8N^2)\), proving (4).

An ordinary scalar oscillator has constant \(D\) and \(K=0\), giving zero fourth logarithmic coefficient. For a two-level ladder \(C=|0\rangle\langle1|\), one has \(D=1-2Q\), \(K=2D\); (4) agrees with the direct expansion of the two-level partition function. These checks fix the sign of the nested term.

## Surviving fluctuation

Let

\[
S=\sum_{I,a}B_{Ia}^2,\qquad
C_{\mathrm F}=\sum_aG_a^2,\qquad
D_0=S-C_{\mathrm F}.
\tag{10}
\]

The operator algebra in the first-coefficient source gives, on the physical singlet space,

\[
D=D_0+\mathcal R,\qquad
\mathcal R
=i\sum_{I,J,a,b}a_{Jb}^\dagger a_{Ia}
J\!\left(\Gamma^{IJ}\otimes\{T_a,T_b\}\right).
\tag{11}
\]

Here \(T_a\) is the real antisymmetric adjoint matrix, \(J(M)=i\psi M\psi/2\), and \(\Gamma^{IJ}=[\Gamma^I,\Gamma^J]/2\), with the source conventions. Every term has \(I\ne J\). Independent bosonic-flavor reflection therefore gives not only \(\langle\mathcal R\rangle_0=0\), but also \(\langle D_0\mathcal R\rangle_0=\langle\mathcal R D_0\rangle_0=0\), because \(D_0\) acts only on fermions. Hence

\[
\boxed{\displaystyle
\operatorname{Var}_0(D)
=\operatorname{Var}_0(S-C_{\mathrm F})+\langle\mathcal R^2\rangle_0.
}
\tag{12}
\]

The second term is nonnegative and cannot be removed using the vanishing first moment. Moreover, the exact flavor formula for \(\langle S\rangle_0\) in the first-coefficient source is an expectation identity; it cannot replace \(S\) by its scalar flavor average inside the variance. Equations (4) and (12) identify the actual fourth-order fluctuation and nested term rather than a disconnected fourth-moment bound.

## Vacuum reduction

At each fixed rank, \(\rho_0\) tends as \(\tau\to\infty\) to the bosonic vacuum tensored with the maximally mixed fermion-singlet state. Write \(\langle\cdot\rangle_s\) for that normalized fermion trace. Since \(\mathcal R\) annihilates the bosonic vacuum and \(C_{\mathrm F}=0\) on fermion singlets,

\[
\lim_{\tau\to\infty}\operatorname{Var}_0(D)
=\operatorname{Var}_s(S)
=4N^2\operatorname{Var}_s(A_N),
\qquad
A_N=9d\,1-\frac{S}{2N}\Big|_{\mathcal F_s}.
\tag{13}
\]

The nested term has a separate vacuum compression. Bosonic Wick contraction gives

\[
\begin{aligned}
K_N
&:=\langle0_{\mathrm B}|K|0_{\mathrm B}\rangle\\
&=2S^2-\sum_{i,j}
\left(B_iB_j^2B_i+B_iB_jB_iB_j\right)\\
&=\sum_i[B_i,[B_i,S]]
-\frac12\sum_{i,j}[B_i,B_j]^2,
\end{aligned}
\tag{14}
\]

where \(i,j\) abbreviate the complete indices \((I,a)\). For example, the two contractions in \(\langle0_{\mathrm B}|C^2(C^\dagger)^2|0_{\mathrm B}\rangle\) give the two sums in the second line, while the remaining vacuum term is \(2S^2\).

The last line of (14) is quartic in Majoranas: a commutator with a fermion bilinear preserves Clifford degree. The [contracted nested-commutator calculation](free-yukawa-nested-commutator.md) gives the exact singlet mean

\[
\boxed{\displaystyle
\langle K_N\rangle_s=\frac{5952}{5}N^2d.
}
\tag{15}
\]

Thus the linear-in-\(\tau\) contribution in (4) is explicitly extensive. The quadratic-in-\(\tau\) term is precisely the effective fermion variance, now known to have order \(\Theta(N^2)\) by the [global antipodal estimate](fermion-global-antipodal-bound.md).

At fixed rank the expectations of \(D\), \(D^2\), and \(K\) are analytic functions of \(q\) near \(q=0\). This follows by decomposing into finite-dimensional occupation spaces: their polynomial occupation growth and the polynomial growth of fixed-rank oscillator multiplicities make the defining series converge for \(|q|<1\), and the partition denominator is nonzero near zero. Consequently (4), (13), and (15) give

\[
\boxed{\displaystyle
a_{4,N}(\tau)
=\frac{\tau^2}{2}\operatorname{Var}_s(A_N)
-\frac{744}{5}\tau(N^2-1)
+O_N(\tau^2e^{-\tau}),
\qquad \tau\to\infty.
}
\tag{16}
\]

The remainder in (16) is not asserted to be uniform in rank. In particular, it does not exchange the low-occupation limit with the prescribed first large-rank limit. It also supplies no lower bound on \(\operatorname{Var}_s(A_N)\) from the known spectral width of \(A_N\); the normalized trace weights matter.

## Remaining estimate

The exact finite-\(q\) connected quantity is

\[
\tau^2\left[
\operatorname{Var}_0(S-C_{\mathrm F})+\langle\mathcal R^2\rangle_0
\right]-\tau\langle K\rangle_0.
\tag{17}
\]

For its fourth logarithmic coefficient to have an \(O(N^2)\) bound, this particular combination must be \(O(N^4)\). Separate \(O(N^4)\) bounds on the variance and the nested mean would suffice at fixed \(\tau\), but cancellation between them is also possible. Such bounds at fixed positive \(q\) are not proved here. The vacuum calculation resolves the nested mean exactly at \(q=0\), and the subsequent [global antipodal estimate](fermion-global-antipodal-bound.md) supplies the required effective variance bound. The finite-\(q\) fluctuation problem and a uniform interacting remainder remain open.

No full-sequence limit of a fourth coefficient, common summability domain, fixed-mass energy limit, or low-temperature coefficient follows from these identities. They provide the exact next connected observable, including the terms that the quadratic cancellation did not control.
