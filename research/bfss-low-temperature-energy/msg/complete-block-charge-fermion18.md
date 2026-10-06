# Complete block fixed fermion occupation

## Result and scope

The fixed ordered axial sea gives an exact occupation comparison for the complete cross fermion operator. For any retained fraction \(0\le\theta<1\),

\[
\boxed{
F_F(B)+E_0(B)
\ge\theta\mathcal K_0(B_1)
-\frac{\mathcal E_F(B)}{1-\theta}
\ge\theta r\mathcal N_0
-\frac{\min\{8d_F,4N^2\}L^2}{(1-\theta)r}.
}
\tag{1}
\]

Here \(\mathcal N_0\) is a constant, residual-group-invariant fermion number, and \(\mathcal K_0\) is its exact axial frequency-weighted version. The inequality uses every cross fermion state. It requires neither an upper axial amplitude nor a moving polarization or derivative estimate. The exact optimal scalar remainder at a fixed \(\theta\) is recorded below, as is the meaning of parameter optimization.

This is a finite fermion statement. The fermion number does not control the charge of the full slow state: cross bosons may supply that charge while all cross fermions remain in the sea. An explicit residual-invariant example below proves this limitation. No projected heat comparison or child-singlet trace conclusion is inferred.

The complete [entry](../ENTRY.md), [problem](../input/problem.md), and [charge task](complete-block-charge-task18.md) were read, together with the three required prior charge sources. The committed [complete-block axial theorem](../work/complete-block-axial-heat.md) supplies the setting. Its finite cross-matrix normalization and weighted trace inequality are proved in [the cross fermion source](live-block-cross-fermion18.md). The previous block batch remains unchanged.

## Fixed polarization

Fix ordered complete blocks \(N=\sum_{a=1}^k n_a\), with

\[
H=S\!\left(\prod_{a=1}^kU(n_a)\right),\qquad
d_F=N^2-\sum_a n_a^2,
\qquad F_{\mathbb C}=\bigoplus_{a\ne b}
\operatorname{Hom}(\mathbb C^{n_b},\mathbb C^{n_a}).
\tag{2}
\]

All different block spectra of \(B_1\) are ordered with cross gaps at least \(r>0\). Every \(B_I\) is block diagonal, and

\[
\sum_{\mu=2}^9 B_\mu^2\le L^2I_N.
\tag{3}
\]

On the complexification of the real cross Majorana space, let \(M=M_0+V\) be the physical Hermitian, purely imaginary skew one-particle matrix for \(F_F(B)\). Choose the fixed overall sign in the adjoint convention so that its Majorana quantization is the physical Yukawa operator. Up to this common sign,

\[
M_0=\Gamma^1\otimes D_1,\qquad
V=\sum_{\mu=2}^9\Gamma^\mu\otimes D_\mu,\qquad
D_I=\operatorname{ad}_F B_I,\qquad e=|D_1|\ge rI.
\tag{4}
\]

No conclusion below depends on the common sign. Set \(E=I_{16}\otimes e\) and \(J=\operatorname{sign}M_0\). The ordered signs of \(D_1\) are constant on each oriented rectangle, so \(J\) is independent of all matrix entries in this ordered component. It commutes with the residual \(H\)-representation. Moreover,

\[
M_0=JE,
\qquad [J,E]=0,
\qquad \{J,V\}=0,
\qquad \operatorname{Tr}(JV)=0.
\tag{5}
\]

In particular, the two axial spectral subspaces are fixed even when internal eigenvalues collide or the axial diameter is unbounded.

Let \(q(M)\) denote physical Majorana quantization. In Majoranas \(c_j\) with \(\{c_i,c_j\}=2\delta_{ij}\), its matrix expression is \(q(M)=\frac14c^{\mathsf T}Mc\). It is linear in \(M\); a pair of one-particle eigenvalues \(\pm\lambda\) gives a complex mode \(\lambda(a^\dagger a-1/2)\). Thus

\[
\inf q(M)=-\frac14\operatorname{Tr}|M|,
\qquad
E_0(B)=\frac14\operatorname{Tr}E=4\operatorname{Tr}_F e.
\tag{6}
\]

Use the fixed axial polarization determined by \(J\), with vacuum \(\Omega_0\). If \(E_+\) denotes its excitation one-particle space and \(e_+(B_1)\) its positive axial frequency matrix, then

\[
\dim_{\mathbb C}E_+=8d_F,
\qquad
\mathcal N_0=d\Gamma(I_{E_+}),
\qquad
\mathcal K_0(B_1)=d\Gamma(e_+(B_1))
=q(M_0)+E_0,
\qquad
\mathcal K_0\ge r\mathcal N_0.
\tag{7}
\]

There is no choice of varying axial eigenvectors in (7): \(e_+\) is a matrix on the fixed excitation space. Since the color sign in \(e\) is fixed, its entries are linear in \(B_1\) on the ordered region. The same is true of \(\mathcal K_0\).

## Exact scalar remainder

For \(s\ge0\), define

\[
\delta_s(B)
=\frac14\operatorname{Tr}|sM_0+V|-sE_0(B).
\tag{8}
\]

For any \(\theta\le1\), put \(s=1-\theta\). Exact linearity and (6) give

\[
\begin{aligned}
F_F(B)+E_0
&=\theta\mathcal K_0+
\bigl[q(sM_0+V)+sE_0\bigr]\\
&\ge\theta\mathcal K_0-\delta_s.
\end{aligned}
\tag{9}
\]

The scalar \(\delta_s\) is optimal for the displayed coefficient \(\theta\) and fixed background: the bracket is a finite quadratic fermion operator whose lowest eigenvalue is exactly \(-\delta_s\). Its vacuum is only used to determine this spectral lower bound; no state restriction is made in (9).

For an invertible Hermitian matrix \(A\) and any Hermitian \(W\), the previously proved global trace inequality is

\[
0\le\operatorname{Tr}|A+W|-\operatorname{Tr}|A|
-\operatorname{Tr}(\operatorname{sign}A\,W)
\le\frac12\operatorname{Tr}(W|A|^{-1}W).
\tag{10}
\]

Apply it with \(A=sM_0\), \(W=V\), \(s>0\), and use (5). This proves

\[
0\le\delta_s(B)\le\frac{\mathcal E_F(B)}s,
\qquad
\mathcal E_F(B)
=\frac18\operatorname{Tr}(VE^{-1}V)
=2\sum_{\mu=2}^9\operatorname{Tr}_F(D_\mu e^{-1}D_\mu).
\tag{11}
\]

The inverse occurs only on the gapped cross space. The joint cap yields both

\[
\sum_\mu D_\mu^2\le4L^2I_F,
\qquad
\sum_\mu\operatorname{Tr}_F D_\mu^2\le2N^2L^2,
\qquad
\mathcal E_F(B)\le E_F:=\min\{8d_F,4N^2\}\frac{L^2}{r}.
\tag{12}
\]

Combining (9)–(12) proves (1). For example the convenient fixed choice \(\theta=1/2\) gives

\[
F_F(B)+E_0(B)\ge\frac r2\mathcal N_0-2E_F.
\tag{13}
\]

The exact remainder does not diverge at \(\theta=1\). Continuity and the triangle inequality give

\[
\delta_0=\frac14\operatorname{Tr}|V|,
\qquad
\delta_s\le\min\left\{\frac{\mathcal E_F}s,
\frac14\operatorname{Tr}|V|\right\}\quad(s>0).
\tag{14}
\]

Thus the endpoint retains all of \(\mathcal K_0\) at the norm cost \(\operatorname{Tr}|V|/4\), which in general is of order \(N^2L\), rather than the small quadratic cost \(N^2L^2/r\) at a fixed \(\theta<1\).

The cap also gives \(\|q(V)\|\le16\sqrt2d_FL\). Hence the pointwise estimate extends as a multiplication-form inequality on \(D(\mathcal K_0^{1/2})\) over the ordered base, and \(\mathcal K_0+q(V)\) is closed there as a bounded perturbation of the nonnegative multiplication form. Covariance permits its restriction to residual-equivariant vectors. This passage takes no slow derivative and supplies no projected heat assertion.

## Sharpness and parameter choice

The coefficient in the quadratic remainder (11) is optimal uniformly over this BFSS block family. Take two equal scalar blocks,

\[
B_1=\operatorname{diag}(rI/2,-rI/2),\qquad
B_2=\operatorname{diag}(LI,-LI),\qquad B_\mu=0\ (\mu\ge3),
\tag{15}
\]

with either reversed block labeling if needed for the chosen order. Here \(e=rI_F\), Clifford anticommutation gives \((sM_0+V)^2=(s^2r^2+4L^2)I\), and

\[
\delta_s=4d_F\bigl(\sqrt{s^2r^2+4L^2}-sr\bigr),
\qquad
\mathcal E_F=\frac{8d_FL^2}{r},
\qquad
\frac{\delta_s}{\mathcal E_F/s}\longrightarrow1
\quad\left(\frac{L}{sr}\longrightarrow0\right).
\tag{16}
\]

Thus the factor \(1/(1-\theta)\) and its quadratic coefficient cannot be uniformly reduced in (1) at a prescribed retained fraction. Equation (8), rather than the upper estimate in (11), gives the exact background-dependent tradeoff.

There is also an exact meaning for optimization at a fixed state. Let \(\xi\) be a normalized cross fermion vector, put \(x=\langle\xi,\mathcal K_0\xi\rangle\), and abbreviate \(a=\mathcal E_F(B)\). The weighted comparison (9), (11) holds for every real \(\theta<1\), although its final replacement by \(\theta r\mathcal N_0\) requires \(\theta\ge0\). Applying it to both \(V\) and \(-V\) gives

\[
\bigl|\langle\xi,q(V)\xi\rangle\bigr|
\le sx+\frac as\quad(s>0),
\qquad
\boxed{\bigl|\langle q(V)\rangle_\xi\bigr|\le2\sqrt{ax}.}
\tag{17}
\]

The optimal scalar parameter is \(s=\sqrt{a/x}\) when \(a,x>0\); limiting values cover \(a=0\) or \(x=0\). If \(a=0\), then \(V=0\). In particular,

\[
\langle F_F(B)+E_0\rangle_\xi\ge x-2\sqrt{ax}.
\tag{18}
\]

If only \(0\le\theta<1\) is allowed, the best parameter from the quadratic estimate is \(\theta=\max\{0,1-\sqrt{a/x}\}\), with the endpoint interpretation at zero, and gives

\[
\langle F_F(B)+E_0\rangle_\xi
\ge(\sqrt{x}-\sqrt a)_+^2-a.
\tag{19}
\]

These are expectation inequalities. Taking a pointwise spectral supremum of the linear operator bounds does not in general give an operator bound by the corresponding nonlinear function of \(\mathcal K_0\), because \(q(V)\) need not commute with it.

An explicit two-mode check shows the obstruction. Let \(\mathcal K_0=r(n_1+n_2)\), \(q(V)=t(a_1^\dagger a_2^\dagger+a_2a_1)\), with \(r,t>0\). Its weighted constant is \(a=t^2/(2r)\). On the even sector \((|0\rangle,|12\rangle)\),

\[
\mathcal K_0+q(V)=
\begin{pmatrix}0&t\\t&2r\end{pmatrix},
\quad
\mathcal K_0-2\sqrt{a\mathcal K_0}
=\begin{pmatrix}0&0\\0&2r-2t\end{pmatrix}.
\tag{20}
\]

The difference has determinant \(-t^2\), so the operator version of (18) fails even though every linear comparison is valid. For \(0<t<r\), the putative operator version of (19) also fails: its difference has determinant \(t^2(t/r-1)<0\). This example is in the finite Majorana class of the proof; no physical singlet heat claim relies on it.

## Exact residual representation

For \(a<b\), choose an orientation and put \(W_{ab}=\operatorname{Hom}(\mathbb C^{n_b},\mathbb C^{n_a})\). Under \(h=(h_a)_a\in H\),

\[
\det W_{ab}(h)
=(\det h_a)^{n_b}(\det h_b)^{-n_a}.
\tag{21}
\]

In an oriented complex polarization, the cross spin module has vacuum character \(\prod_{a<b}\det(W_{ab})^{-8}\), while the ordered axial sea fills eight of the sixteen species on each rectangle. Its filled determinant is \(\prod_{a<b}\det(W_{ab})^8\). The characters cancel exactly on the full group \(H\), including the block centers. Thus \(\Omega_0\) is \(H\)-invariant, with no residual determinant line.

Particles and holes supply opposite orientations. The fixed excitation representation and its full Fock space are therefore

\[
E_+=\bigoplus_{a<b}\left(W_{ab}^{\oplus8}\oplus(W_{ab}^*)^{\oplus8}\right)
\cong\mathbb C^8\otimes F_{\mathbb C},
\qquad
\mathcal F_F\cong\Lambda^*E_+.
\tag{22}
\]

The \(q\)-th number eigenspace is precisely \(\Lambda^qE_+\), for \(0\le q\le8d_F\). Its graded character is

\[
\operatorname{Tr}_{\mathcal F_F}\bigl(z^{\mathcal N_0}U_F(h)\bigr)
=\prod_{a<b}\det(1+zW_{ab}(h))^8
\det(1+zW_{ab}^*(h))^8.
\tag{23}
\]

In particular \(\mathcal N_0\) commutes with \(H\). The exact weighted number is instead a covariant family:

\[
U_F(h)\mathcal K_0(B_1)U_F(h)^*
=\mathcal K_0(hB_1h^{-1}).
\tag{24}
\]

At a generic frozen \(B_1\), it need not commute with independent block rotations. Moreover, (5) means the transverse quadratic fermion operator is pure pair creation plus pair annihilation in this polarization; it changes \(\mathcal N_0\) by \(\pm2\). A fixed number representation is not asserted to reduce \(F_F(B)\).

Suppose an irreducible \(H\)-type of highest weight \(\lambda\) occurs in \(\Lambda^qE_+\). Write \(\lambda\) in the ambient root lattice with \(\sum_i\lambda_i=0\), dominant within each block. It is an actual weight in a tensor power of \(q\) cross roots. Consequently

\[
\boxed{
q\ge d_H(\lambda):=
\max\left\{\frac12\sum_i|\lambda_i|,
\max_a\sum_{i\in a}|\lambda_i|\right\}.
}
\tag{25}
\]

Each root has total absolute coordinate sum two and contributes at most one endpoint to a given block, proving the two bounds separately. Write \(z_a=\sum_{i\in a}\lambda_i\) for the central block charge. Then also \(q\ge\frac12\sum_a|z_a|\). The central character on block scalar phases is \(\exp(i\sum_a z_a\varphi_a)\), subject to the actual determinant constraint of \(H\). These charges have not been removed by passing only to the semisimple block group.

Let \(b=n_{(1)}+n_{(2)}-2\), where \(n_{(1)},n_{(2)}\) are the two largest block ranks. With the inherited metric, the full residual Casimir, including its central part, obeys

\[
C_H(\lambda)=\|\lambda\|^2+2\rho_H\cdot\lambda
\le2q^2+bq,
\qquad
q\ge\phi_b(C_H(\lambda)),
\qquad
\phi_b(c)=\frac{\sqrt{b^2+8c}-b}{4}.
\tag{26}
\]

Indeed the norm of each cross root is \(\sqrt2\), and its pairing with \(2\rho_H\) is at most \(b\). Equations (25)–(26) are necessary occurrence conditions. Pauli exclusion may impose further restrictions; no converse or sharp exterior-degree occurrence claim is made.

On the finite cross fermion Fock space, its isotypic degree operator \(\mathcal D_F\) and Casimir \(C_F\) therefore satisfy

\[
\mathcal N_0\ge\mathcal D_F,
\qquad
\mathcal N_0\ge\phi_b(C_F),
\qquad
F_F(B)+E_0\ge
\theta r\max\{\mathcal D_F,\phi_b(C_F)\}
-\frac{E_F}{1-\theta}
\quad(0\le\theta<1).
\tag{27}
\]

The maximum uses their common finite representation decomposition. This is a cross fermion charge bound, even though the left side need not be block diagonal in those representations at a frozen background. It is not a bound on the slow or total fast Casimir.

## Relative center and bosonic obstruction

The full slow Clifford factor splits as

\[
\mathcal F_S\cong
\left(\widehat\bigotimes_a\mathcal F_{\mathfrak{su}(n_a)}\right)
\widehat\otimes
\Lambda^*(\mathbb C^8\otimes\mathbb C^{k-1}).
\tag{28}
\]

The last factor has dimension \(2^{8(k-1)}\) and trivial \(H\)-action. It belongs entirely to the slow factor and is not counted in (22) or (23). The slow orbital and internal fermion factors are central-neutral; physical residual invariance requires the total fast bosonic and fermionic central charges to cancel, not either one separately.

The obstruction to replacing the total fast charge by \(\mathcal N_0\) is explicit for a \(2+1\) partition. Let \(z\in\mathbb C^2\) be one transverse cross boson and let \(A\) be the traceless \(2\times2\) part of a transverse slow matrix. Define

\[
Q(z)=zz^\dagger-\frac{|z|^2}{2}I_2,
\qquad
\Psi(B,Y)=\operatorname{Tr}(AQ(z))\,
\chi_S(B)\chi_F(Y)\,
\Omega_S\otimes\Omega_0.
\tag{29}
\]

Choose nonzero invariant smooth compact cutoffs supported in the actual ordered slow domain and fast cap, and a slow invariant fermion vacuum \(\Omega_S\). The fast polynomial \(Q(z)\) is central-neutral and transforms in the \(SU(2)\) adjoint. Equation (29) contracts it with the slow adjoint and is residual \(H\)-invariant. The slow type has Casimir four and degree \(d_H=2\), yet \(\mathcal N_0\Psi=0\). The cutoffs may be chosen so that the vector is nonzero; their invariance preserves its slow and fast representation content. The physical associated-bundle reconstruction gives an admissible compact singlet vector. Thus a proposed inequality \(\mathcal N_0\ge\mathcal D_{\rm slow}\) is false even on the actual residual-invariant core.

Adding the axial bosonic oscillator, whose lower bound is \(E_0\), to (1) does give the frozen full-fast inequality

\[
h_{\rm ax}(B)\ge\theta r\mathcal N_0-\frac{E_F}{1-\theta}.
\tag{30}
\]

It gives no occupation penalty for the bosons. Dropping their remaining positive form would leave an infinite bosonic heat trace. Their exact-frequency vacuum also depends on internal \(B_1\) and is generally anisotropic under independent block rotations. These facts identify the missing input before any projected heat bound can follow.

## Prior comparison

The [cluster charge control](../work/cluster-charge-control.md), equations (3)–(10d), already uses the same balanced sea and cross representation to obtain Casimir and highest-weight degree penalties. Its reference occupation counts both bosons and fermions and is invariant under the internal group because its frequencies depend only on scalar block centers. Comparing the actual oscillator to that reference assumes an axial internal amplitude bound \(\|A_i\|_{\rm op}\le M\) and \(r\ge16M\), and costs \(6N^2M^2/r\) before regulator absorption. That source proves actual charged heat consequences under its hypotheses. Equations (25)–(26) reuse its root-counting argument; (25) also records the same endpoint bound when the fermionic representation has nonzero central block charges.

The present new finite statement preserves a fraction of the fixed fermion occupation under the full transverse Yukawa perturbation, at a quadratic cost \(E_F/(1-\theta)\), without an axial internal amplitude bound. It does not remove the amplitude hypothesis from the older combined boson–fermion reference theorem. In particular, its anisotropic bosonic-vacuum obstruction remains.

The [charge amplitude theorem](../work/charge-amplitude-control.md) instead bounds the charge-aligned multiplier \(|A_I\cdot T|\) using the complete supercharges and a representation-dependent scalar allowance. It neither supplies the missing bosonic occupation comparison nor compares charged heat traces with singlet traces.

The [bounded charge-to-singlet theorem](../work/bounded-charge-singlet.md) does prove a complete interacting multiplicity-to-singlet heat comparison on a bounded parity-symmetric domain, paying \(72uM(n^2-1)\). Its bounded all-coordinate Yukawa norm and parity argument remain additional hypotheses absent from the current unbounded axial family. The present finite fermion estimate supplies no replacement for them.

The strongest established new conclusion here is (1), with its exact optimal scalar (8), the statewise parameter calculation (17)–(19), and the full residual bookkeeping. A combined bosonic occupation comparison compatible with the complete slow matrix heat operator, followed by a justified residual projection step, is still required. The fixed-fermion result alone establishes no physical charged heat theorem, global cover, regulator interchange, or low-temperature coefficient.

All thirty equations and the complete prose passed the [independent source review](complete-block-charge-fermion-review18.md). The finite operator statement and parameter calculation were independently derived by a separate checker. The representation grading, center placement, and example (29) were independently checked by a second algebra reviewer, with an additional independent representation check. The root also read the complete source and found no correction.
