# Five-direction interpolation

The five-direction positivity theorem leads to two exact comparisons with full BFSS. Both retain a signed difference between charged and singlet interaction susceptibilities. Spin(9) averaging alone does not remove that difference: its separate singlet Jensen gap is actually of order \(N^2/m^2\) in the prescribed rank-first order. The obstruction is specific to the BFSS separated-brane channel, where the rescaled five-direction Yukawa term overcancels the bosonic zero-point energy.

An unrescaled interpolation avoids that unstable reference. Its remaining premise is a charge-sensitive connected-covariance estimate. The exact rotation identities determine several nearby covariances but do not determine the covariance needed for charge screening.

## Setup

Write

\[
H_{\rm B}=T+V_{\rm B}+m^2W,\qquad
H=H_{\rm B}+F,\qquad
F=\sum_{i=1}^9F_i,\qquad F_i=X_i\cdot Y_i,
\tag{1}
\]

where \(Y_i\) is the adjoint-valued fermion bilinear carrying \(\Gamma^i\), with the normalization of the prescribed Hamiltonian. All nine coordinate matrices and all scalar bosonic terms remain present throughout. The gauge group may be the full internal \(SU(n)\), or a fixed product of internal block groups for a rotation-invariant slow Hamiltonian. No assertion about a moving block chart follows solely from this setup.

For a gauge irreducible representation \(\lambda\), use the full isotypic trace

\[
Z_\lambda(H)=\operatorname{Tr}_{\mathcal H_\lambda}e^{-\beta H},
\qquad
p_\lambda(H)=\log Z_\lambda(H),
\qquad d_\lambda=\dim V_\lambda,
\tag{2}
\]

and define the charged ratio

\[
L_\lambda(H)=p_\lambda(H)-p_0(H)-2\log d_\lambda.
\tag{3}
\]

In multiplicity-space notation this equals \(\log[z_\lambda/(d_\lambda z_0)]\). The [five-direction theorem](charge-neutralization-channel.md#five-direction-extension) gives \(L_\lambda\le0\) whenever at most five actual gamma directions appear in the Yukawa term, including arbitrary real common rescalings of those couplings.

All identities below first concern fixed rank, positive \(m,\beta\), and an occupied isotypic sector. The linear Yukawa perturbations are infinitesimally form bounded against the confining scalar quadratic term. The common form domain, finite heat traces, and polynomial Gibbs moments justify the parameter derivatives used here; equivalently one may first work in common finite spectral compressions and then remove them using those fixed-rank bounds. No rank-uniform susceptibility estimate is supplied by this analytic justification.

For a Gibbs state in sector \(\lambda\), write the centered Duhamel covariance as

\[
\mathcal C_{\lambda,\theta}(A,B)
=\int_0^1\operatorname{Tr}
\left[
\rho_{\lambda,\theta}^{\,u}
(A-\langle A\rangle_{\lambda,\theta})
\rho_{\lambda,\theta}^{\,1-u}
(B-\langle B\rangle_{\lambda,\theta})
\right]du.
\tag{4}
\]

For self-adjoint \(A\), \(\mathcal C(A,A)\ge0\).

## Natural restoration of the missing direction

Let

\[
H_\theta=H_{\rm B}+\sum_{i=1}^5F_i+\theta V,
\qquad
V=\sum_{a=6}^9F_a,
\qquad 0\le\theta\le1.
\tag{5}
\]

The fermion-only rotation represented on the real spinor index by \(\Gamma^6\Gamma^7\Gamma^8\Gamma^9\) fixes every active \(\Gamma^i\), \(i\le5\), and reverses every inactive \(\Gamma^a\), \(a\ge6\). Its implementation on the Clifford module commutes with gauge projection. It fixes \(H_{\rm B}\), since the bosons are unchanged, and conjugates \(H_\theta\) to \(H_{-\theta}\). Consequently every sector pressure \(p_\lambda(\theta)\) is even.

Denote that fermionic unitary by \(U\). The same observation gives the exact operator identity

\[
H_\theta=\frac{1+\theta}{2}H
+\frac{1-\theta}{2}UHU^*.
\tag{5a}
\]

The accepted [complete-supercharge identity](../../bfss-low-temperature-energy/work/charge-amplitude-control.md#gauss-term) is \(H_{m=0}=16^{-1}\sum_\alpha Q_\alpha^2\) before gauge projection: spinor averaging removes the traceless gamma-matrix Gauss term. Hence, for \(|\theta|\le1\), (5a) implies \(H_\theta\ge m^2W\) on every gauge sector. Trace convexity in each gauge sector gives

\[
p_\lambda(0)\le p_\lambda(\theta)\le p_\lambda(1),
\qquad |\theta|\le1.
\tag{5b}
\]

Thus this interpolation is stable on both charged and singlet sectors throughout. The individual supercharge squares also retain the charge-aligned form bounds \(H\ge\pm X_I\cdot T\) on an external-representation realization. Those bounds, and their established absolute-amplitude extension in the linked note, do not compare charged multiplicity entropy with singlet entropy; external zero-weight channels can still remain along commuting valleys.

The differentiated trace identities are

\[
p_\lambda'(\theta)=-\beta\langle V\rangle_{\lambda,\theta},
\qquad
p_\lambda''(\theta)=\beta^2\mathcal C_{\lambda,\theta}(V,V),
\qquad p_\lambda'(0)=0.
\tag{6}
\]

Thus the complete ratio, rather than its numerator or denominator separately, obeys

\[
\boxed{
L_\lambda(H)
=L_\lambda(H_0)
+\beta^2\int_0^1(1-\theta)
\left[
\mathcal C_{\lambda,\theta}(V,V)
-\mathcal C_{0,\theta}(V,V)
\right]d\theta.
}
\tag{7}
\]

The initial term is nonpositive. There is also an exact relative-entropy representation,

\[
p_\lambda(1)-p_\lambda(0)
=D(\rho_{\lambda,0}\Vert\rho_{\lambda,1}),
\tag{8}
\]

because \(\langle V\rangle_{\lambda,0}=0\). Equation (7) is therefore a difference of two relative entropies, together with the initial five-direction slack. The two entropies need not be small individually.

There is a useful neutral-sector benchmark. The invariant scalar Gaussian times the invariant fermion vacuum has zero Yukawa expectation and gives \(p_0(0)\ge-C_\beta N^2\), uniformly for \(0<m\le1\). Equation (5b) and the logarithmic bound (24) below then imply

\[
0\le\frac{\beta^2}{N^2}
\int_0^1(1-\theta)\mathcal C_{0,\theta}(V,V)\,d\theta
\le C_\beta+\frac{27}{2}\log\frac1m.
\tag{8a}
\]

This controls the neutral restoration cost; it does not compare it with the charged cost.

For example, the sufficient charged-trace premise from [screening entropy](screening-entropy.md#a-sufficient-charged-trace-estimate) would follow from

\[
\beta^2\int_0^1(1-\theta)
\left[
\mathcal C_{\lambda,\theta}(V,V)
-\mathcal C_{0,\theta}(V,V)
\right]d\theta
\le a q_\lambda+bN^2\Phi_c(q_\lambda/N^2).
\tag{9}
\]

Here \(q_\lambda\) is the minimum fast screening degree, and \(\Phi_c\) is the already established Fock entropy function. A uniform \(o(N^2)\) upper bound would instead give the representation-independent version of that premise. These are sufficient conditions, not established BFSS estimates. They are stronger than necessary when \(L_\lambda(H_0)<0\).

### What rotation symmetry determines

At \(\theta=0\), the four inactive bosonic coordinates can be rotated independently of the four inactive gamma directions. The symmetry is \(SO(4)_{\rm boson}\times\mathrm{Spin}(4)_{\rm fermion}\), and it preserves each gauge isotypic sector. For inactive indices define

\[
O_{ab}=X_a\cdot Y_b,\qquad a,b\in\{6,7,8,9\}.
\]

Invariance of the Duhamel covariance gives

\[
\mathcal C_{\lambda,0}(O_{ab},O_{cd})
=\kappa_\lambda\delta_{ac}\delta_{bd},
\qquad
\mathcal C_{\lambda,0}(V,V)=4\kappa_\lambda.
\tag{10}
\]

The scalar \(\kappa_\lambda\ge0\) is sector dependent. Rotation symmetry does not equate it with \(\kappa_0\).

The nearby active–inactive rotation identities are exact but control a different tensor. For an active \(i\le5\) and inactive \(a\ge6\), rotating only the bosons in the \(i,a\) plane produces a unitarily conjugate Hamiltonian whose first two derivatives at zero are \(X_a\cdot Y_i\) and \(-X_i\cdot Y_i\). The second derivative of its constant sector pressure gives

\[
\mathcal C_{\lambda,0}(X_a\cdot Y_i,X_a\cdot Y_i)
=-\frac{\langle X_i\cdot Y_i\rangle_{\lambda,0}}{\beta}.
\tag{11}
\]

Rotating only the fermions gives the same formula with \(X_a\cdot Y_i\) replaced by \(X_i\cdot Y_a\). Their mixed covariance vanishes under the independent inactive rotations. These operators transform as \((4,1)\) and \((1,4)\); the required \(O_{ab}\) transforms as \((4,4)\). The Ward identities therefore leave precisely the coefficient in (10) undetermined.

## Spin(9) average and the Jensen gap

For a real symmetric matrix \(M\) on spatial index space, put

\[
F(M)=\sum_{i,j=1}^9M_{ij}\,X_j\cdot Y_i.
\tag{12}
\]

Let \(P\) be an orthogonal projection of rank five, and define

\[
H_P^*=H_{\rm B}+\frac95F(P).
\tag{13}
\]

All rotated five-planes give unitarily equivalent operators in each gauge sector. Their Spin(9) average is exactly the full Hamiltonian, because

\[
\int P\,dP=\frac59\,1,
\qquad
\int H_P^*\,dP=H.
\tag{14}
\]

Convexity of \(A\mapsto\log\operatorname{Tr}_{\mathcal H_\lambda}e^A\) therefore gives

\[
J_\lambda:=p_\lambda(H_P^*)-p_\lambda(H)\ge0.
\tag{15}
\]

The five-direction endpoint then yields the exact identity and bound

\[
\boxed{
L_\lambda(H)=L_\lambda(H_P^*)+J_0-J_\lambda
\le J_0-J_\lambda.
}
\tag{16}
\]

In particular, retaining only \(J_0\) is a genuine loss. It cannot be assumed small.

For a fixed plane put

\[
A_P=F\left(\frac95P-1\right),
\qquad H_u=H+uA_P.
\tag{17}
\]

The full sector Gibbs state is Spin(9) invariant, so \(\langle A_P\rangle_{\lambda,H}=0\). Therefore

\[
\begin{aligned}
J_\lambda
&=D(\rho_{\lambda,H}\Vert\rho_{\lambda,H_P^*})\\
&=\beta^2\int_0^1(1-u)\mathcal C_{\lambda,u}(A_P,A_P)\,du.
\end{aligned}
\tag{18}
\]

Equation (16) is another signed susceptibility difference, with the opposite order of charged and neutral terms because the interpolation starts at the full Hamiltonian and ends at the amplified five-direction reference.

At \(u=0\), \(A_P\) belongs to the traceless symmetric spatial tensor representation. If \(D=(9/5)P-1\), then

\[
\operatorname{Tr}D=0,\qquad
\operatorname{Tr}D^2=\frac{36}{5}.
\tag{19}
\]

Spin(9) invariance fixes the corresponding Duhamel covariance tensor to be a multiple of the projector onto that 44-dimensional representation. It does not identify the coefficient in different gauge sectors. Thus replacing the integrated covariance in (18) by its rotation-invariant scalar coefficient at one endpoint does not supply the missing charge comparison.

## Actual planar size of the separate singlet gap

The large size of \(J_0\) can be proved using the existing exact physical trial construction, rather than inferred from a frozen oscillator alone.

Take two blocks with \(n_1+n_2=N\) and \(n_i/N\to1/2\), separated in an active direction by the center gap \(2R\). Use the singlet trial vector from the earlier unit's [multi-block construction](../../bfss-low-temperature-energy/work/multi-block-entropy.md), including its partial Vandermonde isometry, cross fermion vacuum, and orbit kinetic term. Its cross fermion vacuum is residual-gauge neutral. Every transverse Yukawa compression vanishes by bosonic centering; the internal longitudinal Yukawa compression vanishes as well. The remaining longitudinal term has the exact expectation

\[
\langle F_1\rangle=-16n_1n_2R,
\qquad
\frac{\langle F_1\rangle}{N^2}\longrightarrow-4R.
\tag{20}
\]

The old trial bounds retain all scalar and orbit terms. For fixed sufficiently large \(R\), \(0<m\le1\), and then \(N\to\infty\), they give

\[
\limsup_{N\to\infty}
\frac{\langle H\rangle_{\rm trial}}{N^2}
\le C+\frac{m^2R^2}{2}+\frac{C}{R}+Cm^2,
\tag{21}
\]

with \(C\) independent of \(R,m\) in that range. The internal Gaussian energy is bounded; the orbit term is \(O(N^2/R)\); the remaining cross quartic and imperfect-gap terms are also at most \(O(N^2/R)\). The exact center mass coefficient is \(m^2R^2/2\), since the two equal fractions have limiting centers \(-R,+R\).

On the same vector, the amplified endpoint (13) changes only the compressed longitudinal Yukawa coefficient. Since \(\kappa=9/5\),

\[
\limsup_{N\to\infty}
\frac{\langle H_P^*\rangle_{\rm trial}}{N^2}
\le
C-\frac{16}{5}R+\frac{m^2R^2}{2}
+\frac{C}{R}+Cm^2.
\tag{22}
\]

Choose \(R=16/(5m^2)\), after fixing a sufficiently small positive \(m\). This is a finite rank-independent separation for each fixed regulator, so the rank-first trial bounds apply in their stated order. Spectral Jensen on one normalized singlet trial vector gives

\[
\liminf_{N\to\infty}\frac{p_0(H_P^*)}{N^2}
\ge\frac{128\beta}{25m^2}-C_\beta.
\tag{23}
\]

For the original full BFSS Hamiltonian, the earlier [logarithmic pressure estimate](../../bfss-low-temperature-energy/work/thermal-scaling.md#logarithmic-bound) gives, at fixed \(\beta>0\) and sufficiently small \(m\),

\[
\sup_N\frac{p_0(H)}{N^2}
\le C_\beta+\frac{27}{2}\log\frac1m.
\tag{24}
\]

Combining (23)–(24) proves the actual rank-first obstruction

\[
\boxed{
\liminf_{N\to\infty}\frac{J_0}{N^2}
\ge
\frac{128\beta}{25m^2}
-\frac{27}{2}\log\frac1m-C_\beta.
}
\tag{25}
\]

Thus the separate singlet Jensen gap is not subplanar for all sufficiently small fixed masses; its lower bound diverges when the mass is subsequently removed. No existence of either rank pressure limit is used.

The underlying channel mechanism is the root zero-point balance. The eight transverse complex bosons contribute \(8r\), while the amplified fermion vacuum contributes \(-8\kappa r\). Their sum is \(-32r/5\). The positive scalar mass stops the resulting separation at order \(m^{-2}\). The exact physical trial above promotes that mechanism to (25), including the kinetic metric and gauge constraint.

Equation (25) is not a lower bound on \(J_0-J_\lambda\), on \(L_\lambda(H)\), or on the integrated absolute-value loss \(\delta_N\) from the screening note. The charged Jensen gap may share and cancel the entire large contribution. It disproves the particular proposal to close (16) by treating \(J_0\) alone as subplanar.

## Scalar redistribution does not repair this average

There is also a finite-dimensional obstruction to a natural modification of (13). Preserve \(SO(5)\times SO(4)\) symmetry of each reference and allow positive scalar coefficients:

* \(a,b\) multiply the kinetic terms in the active and inactive directions.
* \(c,d,e\) multiply the scalar commutator squares of active–active, active–inactive, and inactive–inactive pairs.

Requiring the Spin(9) average of this scalar Hamiltonian to equal the original one imposes

\[
5a+4b=9,\qquad
10c+20d+6e=36,
\qquad a,b,c,d,e\ge0.
\tag{26}
\]

These are the traces of the coefficient operators on the spatial vector and spatial two-form representations. The Yukawa average still forces \(\kappa=9/5\).

Along a commuting separation in one active direction, four physical root bosons have frequency \(\sqrt{ac}\,r\) and four have frequency \(\sqrt{bd}\,r\). The coefficient of their zero-point energy is

\[
\sigma_{\rm B}=4\sqrt{ac}+4\sqrt{bd}.
\tag{27}
\]

Using \(u=\sqrt{5a}\), \(v=\sqrt{4b}\), \(w=\sqrt{10c}\), \(z=\sqrt{20d}\), the constraints give \(u^2+v^2=9\), \(w^2+z^2\le36\). Cauchy–Schwarz therefore yields

\[
\sigma_{\rm B}
=\frac4{\sqrt{50}}uw+\frac4{\sqrt{80}}vz
\le\frac{36\sqrt2}{5}
<\frac{72}{5}=8\kappa.
\tag{28}
\]

Every reference in this class consequently retains a negative linear separated channel. The endpoint instability is not repaired by redistributing positive kinetic and commutator-square coefficients in this symmetry class.

For \(p\) active directions, \(3\le p\le9\), the same argument gives

\[
\sigma_{\rm B}^{\max}
\le \frac{18\sqrt{2(p-1)}}p,
\qquad
8\kappa=\frac{72}p.
\tag{29}
\]

The required inequality \(\sigma_{\rm B}^{\max}\ge8\kappa\) holds only at \(p=9\), where it is saturated by the original scalar coefficients. This conclusion concerns the stated positive coefficient class. It does not exclude additional interactions, a different nonconvex comparison, or a charge-sensitive cancellation.

## Remaining estimate

The viable interpolation target is the signed quantity in (7), or equivalently an estimate retaining \(J_\lambda\) in (16). The separate pressures and susceptibilities need not be close, and the amplified five-direction reference demonstrably has a large planar singlet cost. Neither Spin(9) averaging nor the available rotation Ward identities removes that cost by itself.

The natural restoration (5) supplies the more stable formulation: prove a bound of the form (9), with the initial five-direction slack retained when useful. Such a bound would feed directly into the already proved screening-entropy and fast-energy theorem. It would be a BFSS-specific charged thermal statement beyond the present positivity theorem. No result here establishes the full nine-direction charged ratio, the subplanar twisted-trace loss, or the original thermal proposition.
