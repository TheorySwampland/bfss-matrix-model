# Low rank curvature source

A constant Gram curvature supported on \(r\) color directions changes the core Hamiltonian by a scalar quadratic multiplication operator in exactly \(9(2nr-r^2)\) available incident coordinates. It does not involve the complementary \(\mathfrak{su}(n-r)^9\) coordinates. This remains true after taking the tracefree part of the Gram curvature, even though that operation can destroy its low rank. The reduction is exact on a centered Hilbert–Schmidt ball, but it does not by itself bound the relative heat trace.

The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. This note continues [shifted core curvature heat](shifted-core-curvature-heat.md) without re-reviewing its positivity or heat bounds. The original Gram setting is [protected core buffer peeling](protected-core-buffer-peeling.md). The statements below are direct block algebra and finite-volume heat differentiation; they have not undergone independent review.

## Common support

Let \(B\in\mathfrak{su}(n)^9\), with ambient mass parameter \(N\ge n\). Suppose the raw Hermitian curvature is

\[
K_{IJ}=-i(a_Ia_J^\dagger-a_Ja_I^\dagger),
\qquad a_I:\mathbb C^q\longrightarrow\mathbb C^n.
\tag{1}
\]

Define

\[
W=\sum_{I=1}^9\operatorname{Ran}a_I,
\qquad r=\dim W\le9q,
\qquad P=1-P_W.
\tag{2}
\]

Every \(K_{IJ}\) is supported on the same \(W\). This common support is stronger information than the separate bounds \(\operatorname{rank}K_{IJ}\le2q\). The interesting case below is \(0<r<n\); when \(r=n\), the active coordinates already constitute the entire core.

Relative to \(\mathbb C^n=W^\perp\oplus W\), write

\[
B_I=\begin{pmatrix}C_I&A_I\\A_I^\dagger&D_I\end{pmatrix},
\qquad
K_{IJ}=\begin{pmatrix}0&0\\0&k_{IJ}\end{pmatrix},
\qquad
\operatorname{Tr}C_I=-\operatorname{Tr}D_I.
\tag{3}
\]

The capital \(A_I\) in (3) is a dynamical incident block of \(B\); it is distinct from the fixed Gram column \(a_I\) in (1).

## Exact source identity

Let \(H_K\) and \(H_0\) be the shifted and unshifted core operators from the shifted-heat note, on the same domain and with the same complete fermion module. Set

\[
\kappa_K=\frac N2\sum_{I<J}\|K_{IJ}\|_{\rm HS}^2.
\tag{4}
\]

Then

\[
\boxed{
H_K-H_0=\mathcal W_K(A,D)+\kappa_K,
}
\tag{5}
\]

where the scalar quadratic polynomial is

\[
\boxed{
\mathcal W_K(A,D)
=-iN\sum_{I<J}\operatorname{Tr}_W
\left[k_{IJ}\left([D_I,D_J]
+A_I^\dagger A_J-A_J^\dagger A_I\right)\right].
}
\tag{6}
\]

Indeed, only the \(W\)-corner of \([B_I,B_J]\) is paired with \(K_{IJ}\), and that corner is precisely the expression in parentheses in (6). In particular, the source contains no \(C_I\). It is also the identity on every fermionic state; no fermionic interaction has been discarded or changed.

For the actual tracefree projected source, one instead has

\[
\begin{aligned}
H_{\operatorname{tf}K}-H_0
&=\mathcal W_K(A,D)+\kappa_{\operatorname{tf}K},\\
\kappa_{\operatorname{tf}K}
&=\kappa_K-\frac N{2n}\sum_{I<J}(\operatorname{Tr}_Wk_{IJ})^2.
\end{aligned}
\tag{7}
\]

The polynomial \(\mathcal W_K\) is unchanged because the full commutator is traceless. Thus its support and coordinate count are controlled by the raw common support \(W\), independently of the rank of \(\operatorname{tf}K\).

## Orthogonal coordinate count

Put \(C_I^0=C_I+(\operatorname{Tr}D_I)/(n-r)\,1_{W^\perp}\). The orthogonal color decomposition is

\[
\mathfrak{su}(n)=\mathfrak{su}(W^\perp)\oplus\mathfrak e_W,
\qquad
\dim\mathfrak e_W=n^2-(n-r)^2=2nr-r^2.
\tag{8}
\]

An active vector \(Y_I\in\mathfrak e_W\) is represented by \((A_I,D_I)\), with metric

\[
\|Y_I\|_{\rm HS}^2
=2\|A_I\|_{\rm HS}^2+\|D_I\|_{\rm HS}^2
+\frac{(\operatorname{Tr}D_I)^2}{n-r}.
\tag{9}
\]

Consequently the number of active real bosonic coordinates is

\[
\boxed{
d_W=9(2nr-r^2)\le18nr\le162nq.
}
\tag{10}
\]

The Hessian of \(\mathcal W_K\), regarded as a scalar quadratic form on the full bosonic space, vanishes on \(\mathfrak{su}(W^\perp)^9\) and has rank at most \(d_W\). The identity also gives the exact kinetic split

\[
-\Delta_B=-\Delta_{C^0}-\Delta_Y.
\tag{11}
\]

There is no moving projection, coordinate connection, or Jacobian in this fixed orthogonal decomposition.

On the centered domain

\[
\Omega_R=\{B:|B|_{\rm HS}^2<nR^2\},
\tag{12}
\]

the fixed-\(Y\) slice is the centered cold-core ball

\[
\{C^0:|C^0|_{\rm HS}^2<nR^2-|Y|_{\rm HS}^2\}.
\tag{13}
\]

Thus the finite-coordinate source statement applies to the global centered domain without translating it to a neighborhood of a noncommuting configuration.

## Heat response target

Let \(K_\star\) denote either the raw \(K\) or its tracefree part, and let \(\kappa_\star\) be the corresponding constant in (4) or (7). On a bounded fixed Dirichlet domain, define

\[
H_s=H_0+s\mathcal W_K+s^2\kappa_\star,
\qquad
Z_s(\beta)=\operatorname{Tr}e^{-\beta H_s},
\qquad 0\le s\le1.
\tag{14}
\]

The source is a bounded multiplication operator there, so differentiation under the trace gives

\[
\boxed{
\frac{d}{ds}\log Z_s(\beta)
=-\beta\left(\langle\mathcal W_K\rangle_s+2s\kappa_\star\right).
}
\tag{15}
\]

Here \(\langle\cdot\rangle_s\) is the Gibbs expectation of the actual coupled \(H_s\). In particular,

\[
\log\frac{Z_1(\beta)}{Z_0(\beta)}
=-\beta\int_0^1
\left(\langle\mathcal W_K\rangle_s+2s\kappa_\star\right)\,ds.
\tag{16}
\]

The second derivative is

\[
\frac{d^2}{ds^2}\log Z_s(\beta)
=\beta^2\operatorname{Cov}^{\rm Du}_s(\mathcal W_K,\mathcal W_K)
-2\beta\kappa_\star,
\tag{17}
\]

where \(\operatorname{Cov}^{\rm Du}\) is the nonnegative Duhamel covariance of the centered source. Equation (16) identifies a concrete missing estimate: a defect-size bound on the integrated source response would yield a global relative heat bound. Counting the active coordinates in (10) is not a bound on that Gibbs response.

The same identities hold on a fixed common reducing symmetry sector. In particular, \(K_\star\) preserves the subgroup acting as \(SU(n-r)\) on \(W^\perp\). A full \(SU(n)\)-singlet restriction for fixed noncentral \(K\) is not a reducing sector; its different meaning is explained in the shifted-heat note.

## Coupling retained

The complementary operator is not independent of the active variables. For example, the unshifted commutator has blocks

\[
\begin{aligned}
[B_I,B_J]_{W^\perp W^\perp}
&=[C_I,C_J]+A_IA_J^\dagger-A_JA_I^\dagger,\\
[B_I,B_J]_{W^\perp W}
&=C_IA_J-C_JA_I+A_ID_J-A_JD_I.
\end{aligned}
\tag{18}
\]

These terms couple the large cold core to the incident columns even though the additional source (6) does not contain \(C\). The original mixed Yukawa terms also remain. Therefore (5), (10), and (13) do not factor the heat trace, justify replacing the active system by its frozen-fiber trace, or imply that the free-energy change is \(O(nq)\). A further BFSS-specific estimate must control how the active variables change the accessible cold-core spectrum.

This exact reduction is useful for formulating such an estimate, for checking whether a proposed bound accidentally pays the full \(n^2\) coordinate count, and for keeping raw Gram support available after tracefree projection. No global relative heat estimate or global centered-domain counterexample is proved here.
