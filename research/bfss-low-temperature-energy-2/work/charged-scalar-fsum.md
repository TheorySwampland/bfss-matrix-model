# Charged scalar f-sum

A scalar coordinate f-sum cannot be used as a physical singlet KMS identity when the coordinate leaves the singlet sector. The exact correction contains both the forward singlet heat weight and the reverse charged heat weight. This identifies the additional thermal comparison that a scalar equipartition argument would require.

This note concerns the original fixed-rank positive-mass Hamiltonian. It does not establish a charged-sector bound. The [entry](../ENTRY.md) was read in full. The physical alternative is the combined Majorana remainder in [horizontal Duhamel remainder](horizontal-duhamel-remainder.md), whose Clifford covariance stays explicit.

## One-sided charged pairing

Let \(\mathsf H_s\) be the ambient Cartesian BFSS Hamiltonian at positive mass, and let \(P_0\) be the full bosonic-fermionic singlet projector. Gauge invariance gives
\[
[P_0,\mathsf H_s]=0,\qquad
Z_0=\operatorname{Tr}(P_0e^{-\beta\mathsf H_s}),\qquad
\rho_0=Z_0^{-1}P_0e^{-\beta\mathsf H_s}.
\tag{1}
\]
The ambient Hamiltonian is used only at fixed positive mass; no positivity of its massless restriction outside singlets is assumed.

For operators that can change the gauge sector, define the one-sided bridge
\[
\mathfrak d_0(A,B)
=\frac1{\beta Z_0}\int_0^\beta
\operatorname{Tr}\!\left(
P_0e^{-(\beta-t)\mathsf H_s}A^*
e^{-t\mathsf H_s}B
\right)\,dt.
\tag{2}
\]
On its domain, this is a positive sesquilinear form. If both operators preserve the singlet space, it is the ordinary physical Duhamel pairing. Otherwise it retains charged intermediate states and is not the pairing obtained by putting a singlet projector at every imaginary-time cut.

Choose a spectral basis diagonalizing \(\mathsf H_s\) and \(P_0\), and write \(i\in0\) for singlets. Put
\[
\Delta_{ji}=E_j-E_i,\qquad
\varphi_\beta(\Delta)
=\begin{cases}
(1-e^{-\beta\Delta})/(\beta\Delta),&\Delta\ne0,\\
1,&\Delta=0.
\end{cases}
\]
Then
\[
\mathfrak d_0(A,A)
=\frac1{Z_0}\sum_{i\in0,j}
e^{-\beta E_i}\varphi_\beta(\Delta_{ji})
|A_{ji}|^2.
\tag{3}
\]
The weights are positive even when \(\Delta_{ji}<0\). The formulas may first be read on finite spectral cutoffs and then extended when the displayed moments are finite.

## Exact exit-sector correction

Let \(f=f^*\). Direct expansion gives
\[
\left\langle[f,[\mathsf H_s,f]]\right\rangle_0
=\frac2{Z_0}\sum_{i\in0,j}
e^{-\beta E_i}\Delta_{ji}|f_{ji}|^2.
\tag{4}
\]
On the other hand, (3) gives
\[
\beta\mathfrak d_0([\mathsf H_s,f],[\mathsf H_s,f])
=\frac1{Z_0}\sum_{i\in0,j}
\Delta_{ji}
\left(e^{-\beta E_i}-e^{-\beta E_j}\right)
|f_{ji}|^2.
\tag{5}
\]
For \(i,j\in0\), the sum with the plus sign between the two heat weights cancels under \(i\leftrightarrow j\). Therefore
\[
\boxed{
\left\langle[f,[\mathsf H_s,f]]\right\rangle_0
=
\beta\mathfrak d_0([\mathsf H_s,f],[\mathsf H_s,f])
+\mathcal E_0(f),
}
\tag{6}
\]
where the exact correction is
\[
\boxed{
\mathcal E_0(f)
=\frac1{Z_0}
\sum_{\substack{i\in0\\j\notin0}}
\Delta_{ji}
\left(e^{-\beta E_i}+e^{-\beta E_j}\right)
|f_{ji}|^2.
}
\tag{7}
\]
The term is signed. A lower bound for charged ground energies alone does not assign its sign: an excited singlet state can have energy above a charged intermediate state. In particular, the reverse weight \(e^{-\beta E_j}/Z_0\) must not be replaced by the singlet Gibbs probability of \(j\), which is zero.

If \(f\) preserves singlets, (7) vanishes and (6) becomes the usual physical f-sum. For an adjoint color component, \(P_0fP_0=0\); all nonzero matrix elements from a singlet then use charged intermediate states. That is precisely the case where a naive physical scalar KMS step would lose the entire distinction.

## Scalar configuration component

For a real scalar multiplication function \(f(X)\), every multiplication term in \(\mathsf H_s\) commutes with \(f\). On the Cartesian form core,
\[
[\mathsf H_s,f]
=-\frac i{2N}\sum_\mu\{P_\mu,\partial_\mu f\},
\qquad
[f,[\mathsf H_s,f]]
=\frac1N|\nabla f|^2.
\tag{8}
\]
Hence the scalar contact does give the exact relation
\[
\boxed{
\frac1N\left\langle|\nabla f|^2\right\rangle_0
=
\beta\mathfrak d_0([\mathsf H_s,f],[\mathsf H_s,f])
+\mathcal E_0(f).
}
\tag{9}
\]
It does not give the same relation with the correction omitted. A uniform lower bound on \(\mathcal E_0(f)\), or another comparison controlling its reverse charged heat contribution, would turn (9) into a useful upper bound on the charged bridge covariance. No such estimate is proved here.

For a gauge-equivariant tuple component \(f=B_I^a(X)\), one may sum (9) over \(I,a\), provided the common domain bounds hold. The scalar contact then becomes \(\langle\operatorname{Tr}(DB)^*DB\rangle_0/N\). The sum of charged corrections remains. Replacing these scalar components by the physical Majorana \(\zeta=B\cdot c\) removes charge exit, but its double commutator acquires the Clifford angular and Yukawa terms displayed in the horizontal Duhamel note. These are two different exact formulations of the missing thermal information.

## Calibration

As a finite check of the projector correction, take a one-dimensional harmonic oscillator of mass \(M\) and frequency \(\omega\), use the projector onto its ground state, and set \(f=x\). This projector is only a calibration of (6), not a gauge-singlet model. The only intermediate state has
\[
\Delta=\omega,\qquad |x_{10}|^2=\frac1{2M\omega}.
\]
Thus
\[
\left\langle[x,[\mathsf H,x]]\right\rangle_0=\frac1M,
\qquad
\beta\mathfrak d_0([\mathsf H,x],[\mathsf H,x])
=\frac{1-e^{-\beta\omega}}{2M},
\]
and
\[
\mathcal E_0(x)=\frac{1+e^{-\beta\omega}}{2M}.
\tag{10}
\]
The two terms on the right of (6) add exactly to the scalar f-sum. A projector correction persists even though the Hamiltonian is quadratic and the coordinate double commutator is scalar.

The physical Majorana route and the charged scalar route must therefore retain different extra terms. Neither a small coefficient trace nor an unprojected oscillator equipartition identity supplies the missing BFSS singlet covariance estimate.
