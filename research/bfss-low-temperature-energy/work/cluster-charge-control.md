# Cluster charge control

This note gives a representation-sensitive refinement of the [local cluster trace](cluster-local-trace.md). A reference oscillator with one frequency for each block pair converts part of the fast energy into a penalty for the physical internal gauge Casimir or highest-weight degree. The replacement costs at most \(6N^2M^2/r\) when the internal longitudinal operator norm is bounded by \(M\) and the cross gap is at least \(r\ge16M\); the actual regulated comparison absorbs this error into the longitudinal mass. The result retains a charged internal heat trace. No rank-uniform comparison of charged and singlet internal traces is proved.

The complete [entry](../ENTRY.md), [problem](../input/problem.md), and local cluster comparison were read. The representation estimate, oscillator replacement, and normalization were independently checked by an algebra reviewer. The trace consequence, including the nonlocal Casimir form under domain enlargement, passed a separate [trace review](cluster-charge-review.md). This note makes no claim about a complete localization cover or the requested thermal limits.

## Reference oscillator

Let \(K=S(\prod_iU(n_i))\subset SU(N)\), with at least two blocks, and put

\[
p_c=\sum_{i<j}n_in_j.
\]

Write the longitudinal diagonal block as \(A_i+c_i1_{n_i}\), with \(\operatorname{Tr}A_i=0\). Order the blocks by their separated spectra and assume

\[
\|A_i\|_{\rm op}\le M,\qquad
\delta_{ab}=c_j-c_i+b_b-a_a\ge r\ge16M
\quad(a\in i,b\in j,i<j).
\tag{1}
\]

Here \(a_a,b_b\) are internal eigenvalues. The center gap \(d_{ij}=c_j-c_i\) is the average of the cross gaps, so \(d_{ij}\ge r\). Put \(e_{ab}=b_b-a_a\). For every block pair,

\[
\begin{aligned}
|e_{ab}|&\le2M\le d_{ij}/8,\\
\sum_{a,b}e_{ab}&=0,\\
\sum_{a,b}e_{ab}^2
&=n_j\operatorname{Tr}A_i^2+n_i\operatorname{Tr}A_j^2.
\end{aligned}
\tag{2}
\]

Define \(H_{\rm ref}\) to be the cross supersymmetric oscillator with all bosonic and fermionic excitation frequencies in block pair \(ij\) equal to \(d_{ij}\). Its vacuum energy is zero. Each cross eigenpair has sixteen real bosonic oscillators and sixteen complex fermionic excitation modes. If \(Q_{\rm ref}\) is their total excitation number, then

\[
H_{\rm ref}=\sum_{i<j}d_{ij}Q_{ij}\ge rQ_{\rm ref}.
\tag{3}
\]

The bosonic vacuum is invariant under the block group because the frequency is scalar on each block-pair color space. The balanced fermionic vacuum is also \(K\)-invariant: the occupied determinant character cancels the spin-vacuum character. This is the same balanced polarization used in [multi-block entropy](multi-block-entropy.md). The reference oscillator depends on scalar centers, but not on internal matrix coordinates. In particular, its number operator commutes with the physical internal gauge generators.

The following is a form inequality on the entire cross Hilbert space, with arbitrary bosonic and fermionic excitations:

\[
\boxed{
\begin{aligned}
H_{\rm fast}(m)&\ge\frac12H_{\rm ref}
-6\sum_{i<j}\frac{n_j\operatorname{Tr}A_i^2+n_i\operatorname{Tr}A_j^2}{d_{ij}}\\
&\ge\frac r2Q_{\rm ref}
-\frac6r\sum_i(N-n_i)\operatorname{Tr}A_i^2\\
&\ge\frac r2Q_{\rm ref}-\frac{6N^2M^2}{r}.
\end{aligned}}
\tag{4}
\]

It suffices to prove this at mass zero because the positive cross scalar regulator only increases \(H_{\rm fast}\). Freeze the internal longitudinal matrices and diagonalize them inside each block. Subtracting half the reference bosonic oscillator leaves positive kinetic and potential quadratic forms. For a real oscillator with physical frequency \(d+e\), its residual ground energy is

\[
\frac12f_d(e),\qquad
f_d(e)=\sqrt{\frac12(d+e)^2-\frac14d^2}.
\]

Including the physical fermionic ground constant \(-8(d+e)\) and the subtraction of half the reference ground constant, the residual vacuum contribution of a cross eigenpair is \(8(f_d(e)-d/2-e)\). The remaining fermionic excitation coefficient is \(d+e-d/2\ge3d/8>0\). The exact identity

\[
f_d(e)-\frac d2-e
=-\frac{e^2}{2(f_d(e)+d/2+e)}
\tag{5}
\]

and \(f_d(e)+d/2+e\ge2d/3\), valid for \(|e|\le d/8\), give a residual at least \(-6e^2/d\) for each cross eigenpair. The quadratic identity in (2) then gives (4). In the last step,

\[
\sum_i(N-n_i)\operatorname{Tr}A_i^2
\le M^2\sum_i n_i(N-n_i)
=2M^2p_c\le N^2M^2.
\]

This argument takes no derivative of an internal diagonalization or of an exact-frequency vacuum. The resulting form inequality is invariant under the block group and extends by approximation on the local Dirichlet domain.

## Casimir estimate

Use the inherited metric \(\operatorname{Tr}(t_at_b)=\delta_{ab}\) on the complete Lie algebra of \(K\), including its central directions. Define the complex cross representation

\[
W=\bigoplus_{i\ne j}\operatorname{Hom}(\mathbb C^{n_j},\mathbb C^{n_i}).
\]

The bosonic one-particle representation and the fermionic excitation representation are both eight copies of \(W\). The latter assertion concerns excitations above the balanced vacuum; holes and particles supply opposite orientations. Consequently the degree-\(q\) reference Fock space is a subrepresentation of a finite multiplicity of \(W^{\otimes q}\).

Let \(n_{(1)}\ge n_{(2)}\) be the two largest blocks and \(b=n_{(1)}+n_{(2)}-2\le N-2\). On this tensor power,

\[
\boxed{C_K\le2q^2+bq\le2q^2+(N-2)q.}
\tag{6}
\]

Here and below \(C_K\) is the sum of squares of Hermitian infinitesimal generators. To verify the normalization and constant, use weights in the hyperplane \(\sum_a\lambda_a=0\subset\mathbb R^N\), where roots \(\epsilon_a-\epsilon_b\) have squared length two. Every irreducible highest weight \(\lambda\) in \(W^{\otimes q}\) is an actual weight and is therefore a sum of \(q\) cross roots. Thus \(\|\lambda\|^2\le2q^2\). Let \(\rho_K\) be the sum of the Weyl vectors of the semisimple block factors, with zero central component. For a cross root between blocks \(i,j\),

\[
2\rho_K\mathbin{\cdot}(\epsilon_a-\epsilon_b)
\le n_i+n_j-2\le b.
\]

The inherited Casimir eigenvalue is \(\|\lambda\|^2+2\rho_K\cdot\lambda\), including the central weight norm. This proves (6). Repeating the highest cross root between the two largest blocks attains \(2q^2+bq\) in the tensor power, so the bound is sharp on unrestricted cross representations. No sharpness on the residual singlet sector is asserted.

Let \(J_{{\rm int},a}\) be the generator acting on the nine internal block matrices and their internal fermions, and let \(J_{{\rm fast},a}\) act on the reference cross Fock space. Relative scalar centers and their fermions are invariant. On total residual \(K\)-singlets,

\[
(J_{{\rm int},a}+J_{{\rm fast},a})\Psi=0.
\]

The two actions commute, their Casimirs agree on this invariant subspace, and \(Q_{\rm ref}\) commutes with both actions. Hence, with \(C_{\rm int}=\sum_aJ_{{\rm int},a}^2\),

\[
C_{\rm int}\le2Q_{\rm ref}^2+(N-2)Q_{\rm ref},\qquad
Q_{\rm ref}\ge\phi_N(C_{\rm int}),
\tag{7}
\]

where the inversion uses the joint spectral decomposition of the commuting operators \(C_{\rm int},Q_{\rm ref}\), and

\[
\phi_N(s)=\frac{\sqrt{(N-2)^2+8s}-(N-2)}4.
\tag{8}
\]

Equations (4) and (7) give the physical internal charge penalty

\[
\boxed{
H_{\rm fast}(m)\ge\frac r2\phi_N(C_{\rm int})
-\frac{6N^2M^2}{r}
}
\tag{9}
\]

on the residual singlet space. Splitting the right side of (4) before applying (7) also leaves a reference number term:

\[
H_{\rm fast}(m)\ge\frac r4Q_{\rm ref}
+\frac r4\phi_N(C_{\rm int})
-\frac{6N^2M^2}{r}.
\tag{10}
\]

This second version retains a finite fast heat trace. Replacing \(N-2\) by \(b\) in (8) gives a stronger partition-dependent penalty if desired.

## Highest-weight degree

The internal block coordinates and fermions transform in adjoint representations, so the central torus of \(K\) acts trivially on the internal Hilbert space. An internal highest weight \(\lambda\), written in the same ambient coordinates as above, therefore has zero sum in every block. Define

\[
h_i(\lambda)=\frac12\sum_{a\in i}|\lambda_a|,
\qquad
d_K(\lambda)=\max\left\{\sum_i h_i(\lambda),\,2\max_i h_i(\lambda)\right\}.
\tag{10a}
\]

Every central-neutral constituent of \(W^{\otimes q}\) satisfies

\[
q\ge d_K(\lambda).
\tag{10b}
\]

Indeed, express its highest weight as a sum of \(q\) cross roots. In block \(i\), zero total weight requires the numbers of positive and negative root endpoints to be equal; call each number \(s_i\). The positive weight sum \(h_i(\lambda)\) is at most \(s_i\), and \(\sum_i s_i=q\). Since no cross root has both endpoints in the same block, \(2s_i\le q\). These three facts prove (10b). This is a degree lower bound; no minimal-degree realization is needed.

Let \(\mathcal D_{\rm int}\) act by \(d_K(\lambda)\) on the internal isotypic component \(V_\lambda\otimes\mathcal M_\lambda\). In a total \(K\)-singlet, that component can couple only to the dual fast representation. Dualizing negates and reverses the weights inside each block, preserving every \(h_i\). Therefore

\[
Q_{\rm ref}\ge\mathcal D_{\rm int}
\quad\text{on the residual singlet space}.
\tag{10c}
\]

All isotypic projections commute with \(Q_{\rm ref}\) and with the invariant internal Hamiltonian. Consequently every subsequent charge-penalty formula remains valid with \(\phi_N(C_{\rm int})\) replaced by \(\mathcal D_{\rm int}\), or by the isotypic operator

\[
\mathcal P_{\rm int}
=\max\{\phi_N(C_{\rm int}),\mathcal D_{\rm int}\}.
\tag{10d}
\]

The degree penalty retains information lost by a quadratic Casimir estimate. For example, in one rank-\(n\) internal block the highest weight \(\lambda=2\rho_n=(n-1,n-3,\ldots,1-n)\), with other block weights zero, has

\[
d_K(\lambda)=2\lfloor n^2/4\rfloor,\qquad
C_2(\lambda)=\frac23n(n^2-1).
\]

This type occurs in a single complex adjoint fermion species: the wedge of all positive-root vectors has weight \(2\rho_n\) and is annihilated by every raising generator, because its nonzero replacements duplicate an already occupied positive root. When \(n\) is proportional to \(N\), the degree penalty forces order \(N^2\) cross excitations, whereas the universal Casimir inversion only forces order \(N^{3/2}\). This is a kinematic statement about an actual available representation, not an estimate of its thermal multiplicity or energy.

## Charged trace

Suppose a localized comparison has already established

\[
H^D_{\rm loc}\ge T_c+V_c+H_{\rm int}+\gamma H_{\rm fast}-E_0,
\qquad \gamma>0,
\tag{11}
\]

on the bounded-amplitude region. Here \(H_{\rm int}\) is an internal block Hamiltonian on a \(K\)-invariant Dirichlet domain, contains no scalar center variables, and commutes with the internal \(K\)-action. This hypothesis is supplied with explicit errors by [internal quartic recovery](cluster-local-trace.md#internal-quartic-recovery), after a common portion of the center regulator is retained. It is essential to establish (11) before using the present trace statement.

Let \(Z_c(\beta)=\operatorname{Tr}e^{-\beta(T_c+V_c)}\). Internal fermions are included in \(H_{\rm int}\), while the \(8(K-1)\) complex relative-center fermions are not. Define the charged internal trace

\[
Z_{\rm int}^{\rm ch}(\beta,r)
=\operatorname{Tr}_{\rm internal}
\exp\!\left[-\beta\left(H_{\rm int}
+\frac{\gamma r}{4}\phi_N(C_{\rm int})\right)\right].
\tag{12}
\]

The trace is over all internal representations. Then (10), min–max, and enlargement of the residual invariant space give

\[
\boxed{
Z^D_{\rm loc}(\beta)
\le e^{\beta(E_0+6\gamma N^2M^2/r)}
2^{8(K-1)}Z_c(\beta)
\coth(\beta\gamma r/8)^{16p_c}
Z_{\rm int}^{\rm ch}(\beta,r).
}
\tag{13}
\]

To justify the fast factor, for every fixed center the ordinary reference number trace is

\[
\operatorname{Tr}_{\rm fast}e^{-sQ_{\rm ref}(c)}
=\left(\frac{1+e^{-s}}{1-e^{-s}}\right)^{16p_c}
=\coth(s/2)^{16p_c}.
\tag{14}
\]

This trace is independent of the oscillator frequencies. The number operator need not commute with the center kinetic energy. The scalar-kernel Trotter argument or finite Hermite compression used in the [compact trace review](cluster-compact-trace-review.md#infinite-dimensional-heat-trace) applies unchanged to its center-dependent fast fiber. The internal operator in (12) acts on a separate tensor factor and can be traced first.

The coupled slow Dirichlet domain can be enlarged to the product of the chosen internal domain and all center space. To check the nonlocal Casimir form, first consider zero extension on the unconstrained reduced spaces. Both domains are invariant under the internal \(K\)-action, so zero extension intertwines that action and every Casimir spectral projection. It therefore preserves the form of \(\phi_N(C_{\rm int})\) exactly. Ordinary \(H^1_0\) zero extension handles the local kinetic terms. Only after these statements does one restrict to total \(K\)-singlets; the internal group action alone need not preserve that total-singlet subspace, whereas its Casimir does. Outside the original center range, extend each positive reference frequency arbitrarily, for example by clipping the absolute center gap below at \(r\). Equation (14) remains unchanged. No derivative estimate for that extension enters this ordinary heat-trace argument.

For the common center regulator \(V_c=Nm^2|c|^2/4\), with kinetic coefficient \(1/(2N)\) in orthonormal center coordinates,

\[
Z_c(\beta)=
\left[2\sinh\!\left(\frac{\beta m}{2\sqrt2}\right)\right]^{-9(K-1)}.
\]

Both the fast factor in (13) and its scalar replacement error have uniform \(O(N^2)\) logarithms at fixed parameters. This refines the local comparison by retaining the energy cost of nontrivial internal gauge representations. It does not improve the already proved bounded-amplitude trace merely by replacing one finite trace with another.

## Regulator absorption

The quadratic version of (4) eliminates its scalar error in the actual regulated comparison. If \(r\ge24\gamma/m^2\), then

\[
\boxed{
\frac{Nm^2}{2}\sum_i\operatorname{Tr}A_i^2+\gamma H_{\rm fast}
\ge\frac{Nm^2}{4}\sum_i\operatorname{Tr}A_i^2
+\frac{\gamma r}{2}Q_{\rm ref}.
}
\tag{15}
\]

Indeed, \(6\gamma(N-n_i)/r\le Nm^2/4\) for every block. The original connecting Yukawa separation \(r\ge16/(\varepsilon m^2)\) already implies this condition whenever \(\gamma\le1-\varepsilon\), because \(24\varepsilon\gamma\le6<16\). No further mass-dependent separation is needed.

For an explicit application, choose \(0<\varepsilon,\sigma\), \(\varepsilon+\sigma<1\), and put \(\gamma=1-\varepsilon-\sigma\). On the local region with all internal matrix operator norms below \(M\), assume

\[
r\ge16M,\qquad r\ge\frac{16}{\varepsilon m^2},
\qquad 28M^2<\sigma r^2.
\tag{16}
\]

The connecting Yukawa estimate and [signed-curvature comparison](cluster-local-trace.md#internal-quartic-recovery) have total scalar error

\[
E_{\rm old}
=\frac{320(N^2-1)}{3\varepsilon r^2}
+\frac{112N^2M^4}
{\sigma r\bigl(r+\sqrt{r^2-28M^2/\sigma}\bigr)^2}.
\tag{17}
\]

Their internal longitudinal regulator has its full coefficient, while the transverse regulator has half its coefficient. Apply (15) and retain a common half-strength center regulator. Let \(H_{\rm int}^{(1/2)}\) contain all internal block kinetic, quartic, and Yukawa terms with their ambient-rank coefficients, and the isotropic internal regulator \(Nm^2\sum_{i,I}\operatorname{Tr}A_{i,I}^2/4\). Its Dirichlet domain has the specified internal amplitude cutoff. Define

\[
\widetilde Z_{\rm int}^{\rm ch}
=\operatorname{Tr}_{\rm internal}
e^{-\beta[H_{\rm int}^{(1/2)}
+(\gamma r/4)\phi_N(C_{\rm int})]}.
\]

Then the actual local Dirichlet trace obeys

\[
\boxed{
Z^D_{\Omega_{\boldsymbol n,M,r}}(\beta)
\le e^{\beta E_{\rm old}}\,2^{8(K-1)}
\left[2\sinh\!\left(\frac{\beta m}{2\sqrt2}\right)\right]^{-9(K-1)}
\coth(\beta\gamma r/8)^{16p_c}
\widetilde Z_{\rm int}^{\rm ch}.
}
\tag{18}
\]

This bound keeps the physical internal gauge penalty and the complete internal Hamiltonian coefficients apart from the explicitly halved positive regulator. There is no additional \(M^2/r\) scalar error. Its remaining internal trace includes every allowed internal representation, and establishing a useful rank-uniform comparison to internal singlet traces is still separate work.

There is also an exactly factorized charged-block version. Let \(\mathcal L_i\) act by \(h_i(\lambda_i)\) on the internal \(SU(n_i)\)-type \(\lambda_i\), and write \(H_{\rm int}^{(1/2)}=\sum_i H_i^{(1/2)}\) on the product of internal amplitude domains. Since \(Q_{\rm ref}\ge\mathcal D_{\rm int}\ge\sum_i\mathcal L_i\), the same proof gives

\[
\boxed{
\begin{aligned}
Z^D_{\Omega_{\boldsymbol n,M,r}}(\beta)
\le{}& e^{\beta E_{\rm old}}\,2^{8(K-1)}
\left[2\sinh\!\left(\frac{\beta m}{2\sqrt2}\right)\right]^{-9(K-1)}
\coth(\beta\gamma r/8)^{16p_c}\\
&\times\prod_i
\operatorname{Tr}_{{\rm internal},i}
\exp\!\left[-\beta\left(H_i^{(1/2)}
+\frac{\gamma r}{4}\mathcal L_i\right)\right].
\end{aligned}}
\tag{18a}
\]

The rank-one block factor equals one. Each remaining factor is a full internal block trace with an explicit highest-weight penalty and the inherited ambient kinetic and quartic coefficients. This is a justified block factorization with charged sectors retained; replacing these factors by unweighted singlet traces is not justified by the present argument.

## Limitation

The exact root-gap oscillator number cannot be substituted for \(Q_{\rm ref}\) in (7). Its bosonic vacuum is generally anisotropic within a block-pair representation. Already for two real oscillators,

\[
\Omega(x,y)\propto e^{-(\omega_1x^2+\omega_2y^2)/2},\qquad
J=-i(x\partial_y-y\partial_x)
\]

satisfies

\[
\|J\Omega\|^2
=\frac{(\omega_1-\omega_2)^2}{4\omega_1\omega_2}>0
\]

when the frequencies differ, although its exact-frequency excitation number is zero. A coordinate-dependent squeezing can trivialize that Fock bundle but transfers a connection into the internal derivatives. The reference comparison (4) avoids this problem because its frequencies depend only on scalar centers.

Nor does a Casimir penalty alone imply comparison to an internal singlet trace for an arbitrary invariant Hamiltonian. For example, take an internal Hilbert space \(\mathbb C\oplus(\mathbb C^L\otimes V_\lambda)\), assign energy \(A>0\) to the singlet and energy zero to a nontrivial representation \(V_\lambda\) and its multiplicity, and couple it to any fast sector containing the dual representation. The internal singlet trace is \(e^{-\beta A}\), while its charged trace includes \(L\dim(V_\lambda)e^{-\beta\gamma r\phi_N(C_2(\lambda))/4}\). The ratio can be arbitrarily large. This only disproves a representation-theoretic comparison under these abstract hypotheses; it is not a BFSS counterexample.

At each fixed rank and fixed bounded internal Dirichlet domain, the charged trace does converge to its internal singlet trace as \(r\to\infty\). Indeed, \(H_{\rm int}\) commutes with \(C_{\rm int}\), its ordinary heat trace is finite, and \(e^{-\beta\gamma r\phi_N(C_{\rm int})/4}\) decreases strongly to the projection onto \(\ker C_{\rm int}\). Dominated convergence in the trace proves this statement. It gives no rank-uniform rate and cannot be exchanged with the prescribed first limit.

For BFSS, a rank-uniform estimate on the multiplicity heat traces of charged internal sectors is needed. The high-internal-amplitude coverage gap also remains: the error in (4) grows with \(M^2/r\), and the present note supplies no complete family of channels with controlled parameter dependence. Neither issue can be removed by imposing a fast-vacuum restriction on the ordinary thermal trace.
