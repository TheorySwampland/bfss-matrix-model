# Spectator shared quantum extension

Date: 2026-10-20. Batch: 058. Status: a rotation-saturated anisotropic logarithmic estimate, with positive bad phase-space moments and a genuine exterior collar; new results await independent review. The unit [ENTRY](../ENTRY.md) was read fully. Inputs are the [shared classical lead](spectator-hyperbolic-nonlinear-extension.md#shared-classical-lead), the [smooth pair and shared quantum model](spectator-axial-mass-transfer.md), and the accepted full polynomial operator. No old tensor or Floquet certificate is rerun.

## Result

Fix a nonzero amplitude and its compact four-dimensional rotation-saturated axial family \(M_A\). Keep the actual operator

$$
P_{h,\varepsilon}
=\tfrac12(hD)^{\mathsf T}G(hD)+\mathcal V_4+hF-\varepsilon h^{4/3}
\tag{1}
$$

on its inherited minimal domain. All 45 configuration coordinates, their momenta, and the complete finite Clifford fiber remain present.

In the shared symplectic tube, let \(w\) denote all good transverse variables, including the selected hyperbolic pair; let \(C\) denote the remaining spin-three phase variables and \(B\) the perpendicular phase variables. The following weighted tube is defined over the whole saturated family:

$$
\boxed{\quad
\mathcal T_\rho
=\{|w|<\rho,\ |C|<\rho^2,\ |B|<\rho^{3/2}\},
\qquad
\rho=\epsilon h^{1/6}.
\quad}
\tag{2}
$$

The norms are fixed invariant bundle norms. The constant \(\epsilon>0\) is sufficiently small and independent of \(h\). There are bounded scalar cutoffs \(\chi_\rho,\Gamma_\rho\), with \(\chi_\rho=1\) on an inner tube and

$$
\operatorname{supp}\Gamma_\rho
\subset\mathcal T_{K\rho}\setminus\mathcal T_{k\rho},
\qquad K>1>k>0,
\tag{3}
$$

such that every actual minimal-domain vector satisfies

$$
\boxed{
\begin{aligned}
\frac{ch}{L_\rho}\|\chi_\rho u\|^2
\le{}&C\|P_{h,\varepsilon}u\|\,\|u\|
+Ch\|\Gamma_\rho u\|^2\\
&+C\left(
\frac{h^2}{\rho^2}+\frac{h^3}{\rho^6}
+h^2+\frac{h^{3/2}}{L_\rho}
\right)\|u\|^2 ,
\end{aligned}}
\tag{4}
$$

where \(L_\rho=\log(K_0^2\rho^2/h)\asymp\log(1/h)\). Arbitrarily high separated-support errors are included in the displayed smaller terms. Constants may depend on the fixed amplitude and \(\epsilon\).

The remainder in (4) is \(o(h/L_\rho)\). Consequently normalized vectors with positive inner mass and \(\|\Gamma_\rho u_h\|=o(L_\rho^{-1/2})\) have a residual floor \(ch/L_\rho\). Conversely, normalized vectors with residual \(o(h^{4/3})\) and positive inner mass must satisfy

$$
\|\Gamma_\rho u_h\|^2\ge c/L_\rho .
\tag{5}
$$

The collar in (3) is an exterior collar of the saturated family. Orientation is a base coordinate; no shrinking angular cap or cap normalization enters.

This extends the controlled good width from \(h^{1/4}\) to \(h^{1/6}\), while the bad spin-three phase width is \(h^{1/3}\) and the perpendicular phase width remains \(h^{1/4}\). It is an anisotropic theorem, not an enlargement of every normal direction. It neither gives a fixed-radius gap nor settles the unrestricted minimal normal spectrum.

## Shared geometry

The model from the preceding note is

$$
T^*M_A\oplus N_{sa}^{8}\oplus E^{2}
\oplus C_{\rm bad}^{12}\oplus B_{\rm bad}^{60}.
\tag{6}
$$

Superscripts denote real phase-space ranks. Thus the total rank, including the eight-dimensional \(T^*M_A\), is \(90\). There are fourteen good transverse variables: the four cotangent variables over \(M_A\), the eight variables in \(N_{sa}\), and the selected pair \(E\). The two bad blocks have twelve and sixty phase variables.

Use the established flat-sign connection on \(E\), split invariant connections on the other bundles, and a fixed relative Moser map. In local canonical coordinates \(E\) is an exact factor \((X,\Xi)\); overlaps act on it by simultaneous sign and act separately on the remaining variables. Local Darboux reduction of the latter variables can preserve the bad-zero submanifold. Invariant bundle norms define (2) globally.

The full good \(sa\) variational equation is the actual polynomially bounded cocycle established in the preceding note. Its two longitudinal scalar equations have coefficient \(6q^2\), and its six transverse equations have coefficient \(2q^2\). The respective antiperiodic solutions \(q'\) and \(q\), together with unit Wronskian determinant, give double multiplier \(-1\) and at most a two-dimensional Jordan block. The propagator, its inverse, and each fixed parameter derivative therefore grow only polynomially. This assertion includes orientation and its conjugate directions.

At cubic degree the homological transport is the full induced good Jacobi transport, together with the selected-pair charge \(a-b\). For \(a\ne b\), the selected exponential factor dominates that polynomial transport. Forward or backward integration removes every unequal pair power. No transport involving the unclassified bad spin-three block is inverted.

Only a cubic normalization is needed here. The surviving pair-dependent cubic monomial has the form \(X\Xi\) times a linear good coefficient. After the fixed canonical map, the scalar symbol can be written locally as

$$
p_N=p_0(z)+[\lambda(m)+\ell_1(z)]X\Xi
+R_{\rm good}+R_{\rm mix},
\tag{7}
$$

where \(z\) denotes variables other than \(E\), \(\lambda\ge\lambda_0>0\), and

$$
\begin{aligned}
|\ell_1|&\le C\rho,\\
|\partial_E R_{\rm good}|&\le C\rho^3,\\
|\partial_E R_{\rm mix}|&\le C(\rho|C|+|C|^2+|B|^2)
\qquad (|w|\le C_0\rho).
\end{aligned}
\tag{8}
$$

All statements include differentiated Taylor bounds. The term \(p_0\) is independent of \(E\) and retains the unclassified bad dynamics.

The linear bad-\(C\) coefficient is \(O(|w|^2)\), with pair derivative \(O(|w|)\). The exact \(b\)-parity excludes every linear bad-\(B\) term. The actual nonzero selected-\(c\)/good-\(sa\)/bad-\(c\) coefficient in the preceding note is retained in (8); it is not discarded or normalized using an unknown cocycle.

## Exterior collar

The same jets give covariant transverse vector-field bounds

$$
\begin{aligned}
|\dot w|&\le C\bigl(|w|+|w||C|+|C|^2+|B|^2\bigr),\\
|\nabla_t C|&\le C\bigl(|C|+|w|^2+|B|^2\bigr),\\
|\nabla_t B|&\le C|B|.
\end{aligned}
\tag{9}
$$

Base motion is \(O(1)\). Differentiating the fixed bundle metrics along that motion contributes only linear terms to (9). Polynomial growth of the good propagator does not require an invariant isometric normal metric for this local cutoff estimate.

For a product cutoff at radii \((\rho,\tau_c,\tau_b)\), equation (9) gives

$$
|H_p\chi|
\le C\mathcal K,\qquad
\mathcal K=
1+\frac{\rho^2}{\tau_c}
+\frac{\tau_b^2}{\tau_c}
+\frac{\tau_c^2+\tau_b^2}{\rho}.
\tag{10}
$$

At the widths in (2), the additional ratios are \(1,\rho,\rho^3,\rho^2\). Hence \(H_p\chi_\rho=O(1)\). In particular, the quadratic good forcing of bad \(C\) is paid for by the \(C\)-width \(\rho^2\).

Choose nested product profiles and an enlarged derivative cutoff. This constructs (3) directly in the shared tube. Fixed tube and normal-form coordinate changes preserving the specified first-jet block splitting preserve the weighted tubes up to constant enlargement. A quadratic good-coordinate shift in \(C\) is \(O(\rho^2)\), exactly its permitted width; individual \(C\)-norms need not be multiplicatively equivalent.

Quantize the pulled-back cutoff in the original polynomial variables. Its smallest scale is \(\delta=\rho^2\). The scalar kinetic term is quadratic and the scalar potential quartic, so the original Weyl commutator terminates after its cubic Moyal term. The original Clifford coefficient is linear. Therefore

$$
\|i[P_{h,\varepsilon},\chi_\rho]\|
\le C\left(h+\frac{h^2}{\rho^2}+\frac{h^3}{\rho^6}\right).
\tag{11}
$$

The leading \(O(h)\) symbol is supported on the derivative collar. Because \(h/\delta^2=h/\rho^4\to0\), the logarithm below is microlocally local on a smaller scale than every tube width. Enlarged separated supports place both factors of its boundary pairing in \(\Gamma_\rho u\), with arbitrarily high powers of \(h\) as errors. Thus the principal boundary cost is \(Ch\|\Gamma_\rho u\|^2\), with the smaller terms in (11) retained separately.

## Interior commutator

Use the globally defined even pair logarithm

$$
A_{h,\rho}
=\frac1{L_\rho}\left[
\log\frac{X^2+h}{X^2+K_0^2\rho^2}
-\log\frac{\Xi^2+h}{\Xi^2+K_0^2\rho^2}
\right],
\qquad \|A_{h,\rho}\|\le1.
\tag{12}
$$

It is the identity on the remaining variables and the full Clifford fiber. The positive uncertainty bound from the preceding mass-transfer note gives

$$
\frac{X^2}{X^2+h}+\frac{\Xi^2}{\Xi^2+h}\ge c_0I.
\tag{13}
$$

The exact dilation commutator with (12), followed by a sufficiently large fixed \(K_0\), gives \(ch/L_\rho\) on the inner pair tube. The coefficient \(\ell_1^w\) commutes with \(X,\Xi,A_{h,\rho}\); after localization it has norm \(O(\rho)\), so it only changes the positive coefficient by \(O(\rho)\). This cubic case needs no higher mixed-word estimate.

Before cutting a remainder in \(E\), subtract its value at \(E=0\):

$$
R^\Delta(E,z)=R(E,z)-R(0,z).
\tag{14}
$$

The removed part commutes with \(A_{h,\rho}\). Equations (8) imply, on the enlarged tube,

$$
|\partial_E R^\Delta|\le C\rho^3,
\qquad |R^\Delta|\le C\rho^4.
\tag{15}
$$

Consequently an \(E\)-cutoff at scale \(\rho\) preserves the first bound in (15). Cutting the entire bad quadratic Hamiltonian before (14) would instead introduce an artificial \(O(\rho^2)\) pair derivative; that operation is not used.

For a localized Weyl operator \(D\), the exact heat-functional-calculus estimate is

$$
\|[D,A_{h,\rho}]\|
\le\frac{C}{\sqrt h\,L_\rho}
\bigl(\|[D,X]\|+\|[D,\Xi]\|\bigr).
\tag{16}
$$

Commutation with either linear coordinate is exactly \(h\) times a Weyl derivative. Anisotropic rescaling bounds the latter operators by (15): the effective parameters \(h/\rho^2\), \(h/\rho^4\), and \(h/\rho^3\) all tend to zero. Hence

$$
\|i[(R^\Delta)^w,A_{h,\rho}]\|
\le C\frac{\sqrt h\,\rho^3}{L_\rho}
=C\epsilon^3\frac h{L_\rho}.
\tag{17}
$$

Choose \(\epsilon\) sufficiently small.

The fixed microlocally unitary transfer of the full operator has the form \(p_N^w+hF_N+h^2E_h\), with \(F_N\) a smooth full matrix and \(E_h\) bounded on the fixed compact neighborhood. Its \(E\)-independent matrix part commutes with the scalar logarithm. The remaining smooth matrix part contributes \(O(h^{3/2}/L_\rho)\) by (16), and the fixed transfer remainder contributes \(O(h^2)\). Thus all interior errors are absorbed or explicitly retained in (4).

This argument conjugates the full operator on a fixed compact phase neighborhood. It never multiplies an unbounded spectator kinetic operator by an approximate unitarity identity, and it never asserts that momentum-containing bad variables commute with the original operator.

## Positive phase moment

There is also a retained-moment version before specializing the bad widths. In a finite shared chart cover, choose real bad phase-coordinate operators \(\widehat C_j,\widehat W_j\), where \(W=(C,B)\). Fixed outer cutoffs in the variables other than \(E\) make these bounded. They commute exactly with \(X,\Xi\), and hence with (12). For the transferred inner vector \(v\), use a base partition and sum the following positive forms over the charts:

$$
\mathcal M_C(v)^2
=\sum_j\|\widehat C_jv\|^2+h\|v\|^2,\qquad
\mathcal M_W(v)^2
=\sum_j\|\widehat W_jv\|^2+h\|v\|^2.
\tag{18}
$$

These are localized phase-space moments, including bad momenta. They are finite for every \(L^2\) candidate because of the fixed outer cutoffs. They are not moments of configuration multiplication alone.

To see the quantum bound, Hadamard factorization of (8), including (14), writes each pair derivative as

$$
\rho^3a_0+\rho\sum_j a_j C_j+\sum_{j,k}b_{jk}W_jW_k,
\tag{19}
$$

with uniformly bounded coefficient operators after localization. Calculate first with the linear canonical bad coordinates; the fixed outer cutoffs add only separated-support errors. A linear Weyl factor is exactly the symmetric product of its coefficient and coordinate operator. A quadratic Weyl factor is a symmetric sum of \(\widehat W_j b_{jk}^w\widehat W_k\), up to an ordering error \(O(h^2/\sigma^2)\), where \(\sigma\) is the smallest coefficient cutoff scale. Thus its bilinear form is controlled by

$$
\begin{aligned}
C\bigl(\rho^3+h^2/\sigma^2\bigr)\|v_1\|\,\|v_2\|
&+C\rho\bigl[\mathcal M_C(v_1)\|v_2\|
+\|v_1\|\mathcal M_C(v_2)\bigr]\\
&+C\mathcal M_W(v_1)\mathcal M_W(v_2).
\end{aligned}
\tag{20}
$$

This is a form estimate and requires no unbounded fourth moment.

The heat proof of (16) preserves (20). Indeed, for \(Z=X\) or \(\Xi\), all the bad moment operators commute with \(Z\) and \(e^{-tZ^2}\). In the weak Duhamel identity for \([D,e^{-tZ^2}]\), the two terms containing \(Z\) cost \((t-s)^{-1/2}+s^{-1/2}\). Integration in \(s\) gives \(4\sqrt t\). The logarithm's remaining heat integral then gives \(C/\sqrt h\). Applied to (20), this proves

$$
\begin{aligned}
|\langle v,i[(R^\Delta)^w,A_{h,\rho}]v\rangle|
\le\frac{C\sqrt h}{L_\rho}\bigl[
&(\rho^3+h^2/\sigma^2)\|v\|^2\\
&+\rho\mathcal M_C(v)\|v\|
+\mathcal M_W(v)^2\bigr].
\end{aligned}
\tag{21}
$$

With only a shrinking good cutoff and fixed bad cutoff, \(\sigma=\rho\). If the coefficient also has shrinking bad cutoffs, one may take \(\sigma=\delta=\min(\rho,\tau_c,\tau_b)\). Both choices suffice at (2).

For general bad widths no larger than \(\rho\), retain the genuine collar coefficient \(\mathcal K\) from (10). Combining the same identity with (21), and absorbing the \(\rho^3\) term when \(\rho\le\epsilon h^{1/6}\), gives

$$
\begin{aligned}
\frac{ch}{L_\rho}\|\chi u\|^2
\le{}&C\|P_{h,\varepsilon}u\|\,\|u\|
+Ch\mathcal K\|\Gamma u\|^2\\
&+\frac{C\sqrt h}{L_\rho}
\bigl[\rho\mathcal M_C(v)\|v\|+\mathcal M_W(v)^2\bigr]
+\mathcal E_h\|u\|^2,
\end{aligned}
\tag{22}
$$

where \(v\) is the transferred \(\chi u\), and a valid error allowance is

$$
\mathcal E_h
=C\left[
\frac{h^2}{\delta}+\frac{h^3}{\delta^3}+h^2
+\frac{h^{3/2}}{L_\rho}
+\frac{h^{5/2}}{L_\rho\delta^2}
\right].
\tag{23}
$$

Here \(\delta\gg\sqrt h\) is understood with a fixed power separation, so separated-support errors can be made arbitrarily small. Formula (22) is useful as a mass/moment/collar alternative even when the bad moments cannot be absorbed.

On the tube (2), localized phase-space calculus gives

$$
\mathcal M_C(v)\le C(\rho^2+\sqrt h)\|v\|,
\qquad
\mathcal M_W(v)^2\le C(\rho^3+h)\|v\|^2,
\tag{24}
$$

up to arbitrarily small separated-support errors. Thus (22) closes at the same scale as the direct norm proof (17). The independent direct proof makes (4) insensitive to unnecessary losses in a choice of moment quantization.

## Actual domain and symmetry

Let \(U\) denote the fixed shared transfer, including the finite cubic normalization and fixed proper cutoffs. Define the physical bounded observable by pulling back (12) and localizing symmetrically with the original cutoff:

$$
\mathcal A_\rho=\chi_\rho U^*A_{h,\rho}U\chi_\rho.
\tag{25}
$$

The original cutoff is not conjugated by a shrinking-scale Egorov expansion. Separated-support FIO calculus alone places \(U\chi_\rho u\) in an enlarged model tube. Fixed microlocal unitarity identifies its squared norm with \(\|\chi_\rho u\|^2\), up to arbitrary powers of \(h\).

On overlaps, the pair transition is parity and the remaining transition acts in the other factor. These commute with (12). A base partition also commutes with (12); its squared sum is one. Thus chart boundaries introduce no uncancelled \(O(h)\) collar. The usual symmetric partition identity leaves only a bounded \(O(h^2)\) contribution on the fixed compact neighborhood.

The construction can be made equivariant, or its observable can be averaged over the inherited compact symmetry group. The tube and exterior collar are invariant, so this is ordinary probability averaging with the same cutoffs. It preserves every estimate and does not produce the artificial angular collar identified in the previous note. The observable is scalar on the entire Clifford fiber and respects the inherited finite identifications.

For each fixed \(h\), both \(\mathcal A_\rho\) and its full commutator are bounded after proper compact phase localization. The exact identity first holds on the inherited compact smooth core:

$$
|\langle u,i[P_{h,\varepsilon},\mathcal A_\rho]u\rangle|
\le2\|P_{h,\varepsilon}u\|\,\|\mathcal A_\rho u\|.
\tag{26}
$$

It passes by graph closure to the actual minimal domain. Equivalently, the bounded distributional commutator puts \(\mathcal A_\rho u\) in the maximal adjoint domain, and the minimal–maximal pairing gives (26). No additional extension at normal infinity, candidate momentum regularity, or weighted core approximation is imposed. The interior estimate and the quadratic collar estimate now prove (4) and (22).

## Positive mass interpretation

Let \(\mu_h\) be the full-fiber Husimi measure in the original polynomial variables. Gaussian smoothing of the weighted cutoff costs \(O(h/\rho^4)\), determined by its smallest width \(\rho^2\). After fixed enlargements of the tube profiles, (4) gives

$$
\mu_h(\mathcal T_{k_1\rho})
\le CL_\rho\,
\mu_h(\mathcal T_{K_1\rho}\setminus\mathcal T_{k_2\rho})
+CL_\rho\frac{\|P_{h,\varepsilon}u\|}{h}
+o(1),
\tag{27}
$$

for normalized vectors, with fixed \(K_1>k_1>k_2>0\). The smoothing contribution \(O(L_\rho h/\rho^4)\) tends to zero at (2). This is an alternative involving positive phase-space mass in a genuine exterior anisotropic collar.

The result leaves the unknown bad spin-three transport unclassified. It excludes the specified concentration pattern, or forces the displayed phase moment or collar mass, while retaining that transport and the full quantum operator.
