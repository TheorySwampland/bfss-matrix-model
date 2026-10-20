# SU(2) high-row spectral-window tail

Date: 2026-10-20. Batch: 061. Status: a uniform exponential spatial tail, including ambient derivatives through order two, for the entire bounded-energy SU(2) spectral window in the ordinary second-row sum \(\mu_2>2\). The proof combines the accepted sector form coercivity, a scalar radial Agmon estimate for each actual eigenvector, an explicit spectral-window rank bound, and Hilbert--Schmidt summation. The finite fermion fiber and physical gauge condition remain intact. These deductions await independent review. The unit [ENTRY](../ENTRY.md) was read in full on this continuation; the forum is closed and there is no partner unit.

## Result

Let

$$
\Pi=\mathbf1_{\{\text{ordinary Spin(9) type }\mu_2>2\}},\qquad
A_2=H_2|_{\operatorname{Ran}\Pi},\qquad
P_L=\mathbf1_{[0,8L]}(A_2),\qquad L\ge1.
\tag{1}
$$

The projection is extended by zero on the orthogonal complement of this physical reducing sum. Write \(B\in\mathbb R^{27}\), \(r_B=|B|\), and \(\rho_B=\langle B\rangle\). There are fixed positive constants \(C,c,C_0,A\), independent of \(L\), the angular label, and spectral multiplicity, such that

$$
\boxed{
\operatorname{rank}P_L\le C(1+L)^{81/2},
}
\tag{2}
$$

and, for every ambient multi-index \(\alpha\) with \(|\alpha|\le2\),

$$
\boxed{
\left\|\mathbf1_{\{|B|>r\}}\partial_B^\alpha P_L\right\|
\le C(1+L)^{81/4}(1+L+r)^4
\exp\!\left[-c\bigl(r-C_0(1+L)\bigr)^{3/2}\right],
\qquad r\ge A(1+L).
}
\tag{3}
$$

Take \(A>C_0\). The norm is from the physical Hilbert space into the ambient finite-fermion-fiber \(L^2\) space; derivatives need not preserve the physical or ordinary isotypic subspace. An equivalent bound with an integer polynomial prefactor follows by replacing \(81/4\) by \(21\).

For \(L\ge1\), constants may be enlarged to write the exponent as \(-c(r-C_1L)^{3/2}\) on \(r\ge A_1L\), as in the usual energy-dependent turning-radius notation. In particular, for any fixed sufficiently large \(a\),

$$
\left\|\mathbf1_{\{|B|>aL\}}\partial_B^\alpha P_L\right\|
\le C_a(1+L)^{97/4}e^{-c_aL^{3/2}},
\qquad |\alpha|\le2.
\tag{4}
$$

The estimate concerns a spectral projection, not only individual point states. It is uniform on the full ordinary sum \(\mu_2>2\), without an additional first-row cutoff.

## Actual form input

The [internal valley coercivity theorem](internal-valley-coercivity.md) gives fixed constants \(c_*,C_*>0\) such that, on the complete physical reducing form domain of \(\Pi\),

$$
q_2[u]\ge
c_*\left(\|\nabla_Bu\|^2+\|\rho_B^{1/2}u\|^2\right)
-C_*\|u\|^2.
\tag{5}
$$

This is a consequence of its simultaneous radius and separate kinetic-form bounds. Its constants are uniform over the whole reducing sum. Scalar radial multiplication preserves that sum. The same theorem proves compact resolvent there; neither an individual-sector estimate nor a bound on its angular label is substituted for (5).

The Hamiltonian is the actual ambient matrix Schrödinger operator

$$
H_2=-\tfrac12\Delta_B+\mathcal U_4(B)+\mathcal Y(B),
\qquad
\mathcal U_4(B)\ge0,\qquad
|\mathcal U_4(B)|+\|\mathcal Y(B)\|\le C(1+|B|)^4.
\tag{6}
$$

Here \(\mathcal Y\) is the finite-dimensional Hermitian Yukawa multiplier. Its sharper linear bound is available but not needed for the local second-derivative estimate.

## Spectral-window rank

The physical high-row form domain embeds in the ambient domain of the scalar comparison operator
\[
\mathscr L=-\Delta_B+|B|
\]
tensored with the entire finite fermion fiber. The min--max principle applied to (5) gives

$$
\operatorname{rank}P_L
\le d_F\,N_{\mathscr L}\!\left(\frac{8L+C_*}{c_*}\right),
\tag{7}
$$

after adjusting a fixed coefficient in \(\mathscr L\) if necessary. The finite number \(d_F\) is the ambient fermion dimension; gauge invariance and the ordinary reducing restriction can only decrease this count.

For an elementary counting bound, partition \(\mathbb R^{27}\) into unit cubes and impose Neumann conditions at their interfaces. On the cube labeled by \(j\in\mathbb Z^{27}\), the potential is at least \(|j|-\sqrt{27}\). Below energy \(\Lambda\), only \(O((1+\Lambda)^{27})\) cubes can contribute. Each contributing unit-cube Neumann Laplacian has at most \(C(1+\Lambda)^{27/2}\) eigenvalues below \(\Lambda\), by its explicit eigenvalues \(\pi^2|k|^2\), \(k\in\mathbb N_0^{27}\). Neumann bracketing therefore yields

$$
N_{\mathscr L}(\Lambda)\le C(1+\Lambda)^{81/2}.
\tag{8}
$$

Equations (7)--(8) prove (2). This deliberately coarse count is sufficient; no semiclassical asymptotic or regularity of an angular spectral projection is needed.

## Uniform eigenvector weight

Let \(A_2\psi=\lambda\psi\), \(0\le\lambda\le8L\), with \(\|\psi\|=1\). Put \(\ell=1+L\), choose \(R_L=b\ell\) with fixed sufficiently large \(b\), and define

$$
\Phi_L(B)=a\bigl(|B|-R_L\bigr)_+^{3/2}.
\tag{9}
$$

The fixed positive \(a\) is chosen sufficiently small that
\[
\tfrac12|\nabla\Phi_L|^2
=\tfrac{9a^2}{8}(|B|-R_L)_+
\le\tfrac{c_*}{4}\rho_B.
\]
For each finite height \(M\), use \(w_M=\exp(\min\{\Phi_L,M\})\), with harmless smooth radial approximants if needed. This is a bounded Lipschitz multiplier with bounded derivative and preserves the physical high-row form domain.

The exact scalar eigenfunction localization identity is

$$
q_2[w_M\psi]
=\lambda\|w_M\psi\|^2
+\tfrac12\|(\nabla w_M)\psi\|^2.
\tag{10}
$$

One may first use a compact radial cutoff and then remove it in the charge form graph at fixed \(M\). No exponential decay is assumed in this passage.

Combine (5) and (10). On \(|B|>R_L\), choosing \(b\) sufficiently large makes
\[
c_*\rho_B-\lambda-C_*-\tfrac12|\nabla\min\{\Phi_L,M\}|^2
\ge\tfrac{c_*}{2}\rho_B.
\]
On \(|B|\le R_L\), the weight equals one and the negative part is bounded by \(8L+C_*\). Consequently, uniformly in \(M\),

$$
c_*\|\nabla(w_M\psi)\|^2
+\tfrac{c_*}{2}\int_{|B|>R_L}\rho_Bw_M^2|\psi|^2
\le C\ell.
\tag{11}
$$

The exterior integral divided by \(R_L\) bounds the weighted exterior \(L^2\) norm uniformly. The interior norm is at most one. Monotone convergence, weak compactness for the gradient, and the bound on \(\nabla\Phi_L\) now give

$$
\boxed{
\|e^{\Phi_L}\psi\|\le C,\qquad
\|\rho_B^{1/2}e^{\Phi_L}\psi\|
+\|e^{\Phi_L}\nabla\psi\|
\le C(1+L)^{1/2}.
}
\tag{12}
$$

In particular the exponent's turning radius is linear in the energy ceiling, while its coefficient is independent of both energy and angular label.

This argument was applied to one actual eigenvector at a time. An arbitrary vector in \(\operatorname{Ran}P_L\) has not been inserted into (10) as though it solved an eigenvalue equation.

## Ambient derivative

An eigenvector of the physical reducing operator satisfies the ambient distributional equation \(H_2\psi=\lambda\psi\). Indeed, the full Hamiltonian commutes with the compact gauge group, so gauge averaging an arbitrary compact test vector gives the same pairing against the physical eigenvector. The ordinary high-row restriction is reducing for \(H_2\) and does not modify this equation.

Local elliptic regularity for (6) gives, on concentric balls of radii one and two centered at \(x\in\mathbb R^{27}\),

$$
\sum_{|\alpha|\le2}
\|\partial^\alpha\psi\|_{L^2(B(x,1))}
\le C\left(1+L+\langle x\rangle^4\right)
\|\psi\|_{L^2(B(x,2))}.
\tag{13}
$$

The constant is independent of \(x,\lambda\), and the angular label. It is the ordinary interior Laplacian estimate applied to the finite matrix equation; the local polynomial coefficient bound is displayed explicitly. These auxiliary local ball cutoffs need not preserve the ordinary high-row sum, because (5) is not applied to them.

Sum the squares of (13) over a bounded-overlap unit-ball cover of \(\{|B|>r\}\). The enlarged balls remain in \(\{|B|>r-c_d\}\) for one fixed geometric constant \(c_d\). Equations (9) and (12) imply

$$
\sum_{|\alpha|\le2}
\|\mathbf1_{\{|B|>r\}}\partial^\alpha\psi\|^2
\le
C(1+L+r)^8
\exp\!\left[-2a\bigl(r-R_L-c_d\bigr)^{3/2}\right],
\quad r\ge R_L+c_d+1.
\tag{14}
$$

For the polynomial tail in this estimate, put \(s=r-R_L-c_d\ge1\) and \(v\ge0\). The elementary inequality \((s+v)^{3/2}\ge s^{3/2}+v^{3/2}\) shows that the remaining supremum of a fixed polynomial in \(v\) times \(e^{-2av^{3/2}}\) is finite. Thus no uncontrolled polynomial coefficient at a distant ball is hidden in (14).

Enlarging \(C_0\) absorbs \(R_L+c_d\) into \(C_0(1+L)\). Taking square roots gives the individual-eigenvector version of (3).

## Complete window

Choose an orthonormal basis \(\psi_1,\ldots,\psi_{N_L}\) of \(\operatorname{Ran}P_L\) consisting of actual eigenvectors, including every multiplicity. The finite-rank map in (3) has

$$
\begin{aligned}
\left\|\mathbf1_{\{|B|>r\}}\partial^\alpha P_L\right\|^2
&\le
\left\|\mathbf1_{\{|B|>r\}}\partial^\alpha P_L\right\|_{\mathrm{HS}}^2\\
&=\sum_{j=1}^{N_L}
\|\mathbf1_{\{|B|>r\}}\partial^\alpha\psi_j\|^2.
\end{aligned}
\tag{15}
$$

Insert the uniform eigenvector estimate (14) and \(N_L\le C(1+L)^{81/2}\). This proves (3), and substituting \(r=aL\) with fixed sufficiently large \(a\) proves (4).

The derivative is taken after the complete projection; no derivative is commuted through \(\Pi\), the gauge projection, or the sharp energy factor. The finite-rank summation is precisely the step that converts the eigenfunction Agmon bound to a spectral-window operator bound.

## Scope

The theorem applies to the complete ordinary second-row sum \(\mu_2>2\), whose scalar free channel is absent and whose actual form therefore controls a linear radial potential. It does not give this spatial-window estimate for the full SU(2) continuum containing the low ordinary types.

The constants depend only on the established sector coercivity, the fixed SU(2) matrix coefficients, and finite dimension. They have no dependence on a chosen high first-row label or on a basis of eigenvectors. Higher derivatives could be obtained with further polynomial prefactors, but only the orders required here have been established and used.
