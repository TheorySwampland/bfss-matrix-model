# Conditional source and native macro heat

Two actual interfaces advance the surviving-source problem. First, the outer normal Gaussian can be compared with a block-product reference while retaining the identical actual cutoff, its normalization, every ordinary slow variable, and every scalar source factor. The logarithmic comparison cost is subleading in \(N^2\), including at the established small outer exponent. Second, a normalized scalar heat frame places the actual output in genuine native macro-block domains at a small operator-norm cost. This is a heat comparison; it requires no new mass-scale form localization.

The interfaces retain the unresolved part of the problem. The scalar source does not automatically suppress two macroscopic ordinary residual blocks. Their interacting quantum capacity and the full macro fallback must still be estimated. No replacement of either ordinary child by its kernel, or completed whole-source capacity bound, is asserted.

This is a batch-71 forward calculation, pending independent review. The accepted interfaces are [the actual source exclusion and filter propagation](core-coherent-kernel-capacity.md), [the interacting localized heat](core-interacting-band-quantum.md), and the actual safe outer construction. Only new results needed for the current batch are assembled below. The companion conditional-source derivation was read in full before the final version of this note.

## Source convention

Write

$$
d=N^2-1,\qquad h=d^{-1},\qquad s^2=d/N,\qquad
\varepsilon=h/s,\qquad \mathfrak m=hN^{-4/3}.
\tag{1}
$$

The existing ordinary-return row has an outer splitting of rank \(k_s\), a normalized actual cutoff vacuum \(J_\alpha\), the exact chart and graph unitary \(U_\alpha\), and an actual scalar source \(r_\alpha\). Its prefilter row is

$$
S_\alpha=J_\alpha^*U_\alpha M_{r_\alpha},
\qquad T_\alpha=L_\alpha S_\alpha.
\tag{2}
$$

All ordinary children and centers, their complete slow fermion spaces, and the actual order in \(L_\alpha\) are retained. An added normalized Casimir observation is treated as its full analysis row, not as unweighted copies of (2).

For the original critical observation \(\mathcal B\) from the preceding batch, the actual depleted reference covariance is

$$
C_{\rm out}=T(1-\mathcal B)T^*.
\tag{3}
$$

Its diagonal prefilter density has the exact form

$$
q_\alpha(b)=
\frac{\displaystyle\int
\phi_{\alpha,b}(z)^2\,w_\alpha(b,z)
\,d\gamma_{M_{\alpha,b}}(z)}
{\displaystyle\int
\phi_{\alpha,b}(z)^2\,d\gamma_{M_{\alpha,b}}(z)},
\qquad
w_\alpha=|r_\alpha|^2(1-\mathcal B).
\tag{4}
$$

Here \(z\) is the actual normal coordinate after the stated linear identification, \(M_{\alpha,b}>0\) is its actual Gaussian precision, and
\[
d\gamma_M(z)=
\det(M/(\pi\varepsilon))^{1/2}
\exp(-z^TMz/\varepsilon)\,dz.
\]
The normalized Slater norm and the common graph/coarea factors cancel in this diagonal formula. They remain in the full cross-kernel. Equation (4) retains the actual cutoff even when its unnormalized probability is very small.

## Same-cut conditional comparison

Let \(M,M_0>0\) be precisions on the same real normal space, and retain an arbitrary identical nonnegative cutoff \(\phi\) in the two probability measures

$$
d\nu_M^\phi=
\frac{\phi^2d\gamma_M}{\int\phi^2d\gamma_M},
\qquad
d\nu_0^\phi=
\frac{\phi^2d\gamma_{M_0}}{\int\phi^2d\gamma_{M_0}}.
\tag{5}
$$

Both denominators are positive. Their density ratio is exactly

$$
\boxed{\quad
\frac{d\nu_M^\phi}{d\nu_0^\phi}(z)
=
\frac{\exp[-z^T(M-M_0)z/\varepsilon]}
{\displaystyle\int
\exp[-u^T(M-M_0)u/\varepsilon]\,d\nu_0^\phi(u)}.
\quad}
\tag{6}
$$

The Gaussian determinant cancels. In particular, if
\[
\operatorname{supp}\phi\subset\{|z|\le R_f\},
\qquad
\kappa=\varepsilon^{-1}R_f^2\|M-M_0\|,
\]
then every nonnegative measurable actual source weight obeys

$$
\boxed{\quad
e^{-2\kappa}\int w\,d\nu_0^\phi
\le\int w\,d\nu_M^\phi
\le e^{2\kappa}\int w\,d\nu_0^\phi.
\quad}
\tag{7}
$$

This includes weights that depend jointly on every ordinary slow block, the true normal variables, the selected frame, and the original depleted observation. No cutoff-probability lower bound or vacuum-capture assumption is used. A sharper constant uses the oscillation of \(z^T(M-M_0)z/\varepsilon\) on the true support; (7) is the convenient uniform version.

## Low-color reference

On the actual outer slow background, keep its high block \(A\) unchanged. In the full large block \(B\), including its scalar center, choose
\[
P=\mathbf1_{(t_c x_b^2,\infty)}
\left(\sum_iB_i^2\right),\qquad Q=1-P,\qquad
t_c\asymp a_c^2,\quad a_c=N^{-1/3}.
\]
Since \(\operatorname{Tr}\sum_iB_i^2\le x_b^2\),

$$
K:=\operatorname{rank}P\le t_c^{-1},
\qquad
Q\left(\sum_i B_i^2\right)Q\le t_cx_b^2Q.
\tag{8}
$$

Let \(n_0=\operatorname{rank}Q\), which is positive for large \(N\), and put

$$
c_i=\frac{\operatorname{Tr}(QB_iQ)}{n_0},\qquad
B_i^{\,0}=PB_iP+c_iQ.
\tag{9}
$$

This preserves each full block trace. Positivity in (8) bounds both \(QB_iQ\) and \(PB_iQ\) in operator norm by \(a_c x_b\), up to the fixed threshold constant. Also \(|c_i|\le C a_cx_b\). Therefore

$$
\|B_i-B_i^{\,0}\|_{\rm op}\le C a_cx_b,
\qquad
\left(\sum_i\|B_i-B_i^{\,0}\|_{\rm op}^2\right)^{1/2}
\le C a_cx_b.
\tag{10}
$$

This is a small operator perturbation, not a small Hilbert–Schmidt perturbation. The low block and its off-diagonal ordinary variables can still carry a macroscopic Hilbert–Schmidt norm. They are parameters of the actual weight in (4), and are not discarded.

In the reference outer fast symbol, \(B^0\) is block diagonal with one \(K\)-color block and \(n_0\) identical scalar colors. Thus its normal precision and Gaussian prior split into the high-color sector and identical low-color cells. This is a decomposition of the *outer normal probability*. It does not split the ordinary interacting Hamiltonian of \(B\).

## Actual precision estimate

The companion calculation supplies the following explicit operator-norm derivation for the actual modified charge. Let
\[
\Lambda=C_{\rm ann}a_s^{-16}\ge2
\]
be the accepted safe bound on the outer geometry, selected phase map and its inverse. It also bounds the allowed outer rank. Put \(e_B=\|\sum_i(B_i-B_i^0)^2\|_{\rm op}^{1/2}\le Ca_c\). In the actual real color convention, the geometric maps are, up to fixed factors of \(i\),

$$
\begin{aligned}
Lz&=\sum_i(A_iz_i+z_iB_i),&
Vq&=([q,b_i])_i,\\
A_0&=LV,&
H_0&=L^*A_0^{-*},&
\mathsf P_b&=I-L^*(LL^*)^{-1}L.
\end{aligned}
\tag{10a}
$$

The straight operator path from \(B^0\) to \(B\) has
\(\|\dot L\|+\|\dot V\|\le Ce_B\) and
\(\|\dot A_0\|\le C\Lambda e_B\).
For \(C\Lambda^2e_B\) small, the geometric inverse persists. The right inverse \(VA_0^{-1}\) bounds \(L^\dagger\) by \(C\Lambda^2\). The exact derivative of the kernel projector therefore gives

$$
\dot{\mathsf P}_b
=-L^\dagger\dot L\mathsf P_b
-\mathsf P_b\dot L^*(L^\dagger)^*,\qquad
\|\mathsf P_b-\mathsf P_0\|\le C\Lambda^2e_B.
\tag{10b}
$$

The orthogonal polar intertwiner of the two nearby projectors identifies their normal spaces with norm error \(C\Lambda^2e_B\). Let \(E_b\) be the resulting orthonormal column embedding of the common normal coordinate into the actual slice. Its Jacobian is one and it preserves normal radius. Both momentum and position are expressed in this same identification. The actual scalar cutoff and weight are pulled back through the *actual* map; they are never evaluated at the reference slow tuple.

The complete modified phase map \(T_f\) has coefficients
\[
A_f=C_f(I-H_0V^*)E_b,\qquad
B_f'=B_{f1}-T_vB_{s0},\qquad
T_v=-C_fH_0Z_z^*C_s^*.
\]
The graph/Gauss term is retained. Its contraction with the slow coefficient has the form
\[
Z_z^*\beta=\sum_i(\beta_i^Az_i-z_i\beta_i^B),
\qquad \beta=C_s^*B_{s0},
\]
where each \(\beta_i\) is a finite linear combination of internal commutators. Consequently
\(\|\delta\beta_i^B\|_{\rm op}\le C\Lambda e_B\), by expanding
\([B_i,B_j]-[B_i^0,B_j^0]\).
Product and inverse differentiation in (10a), including (10b), yields

$$
\|\delta H_0\|\le C\Lambda^4e_B,\qquad
\|\delta A_f\|\le C\Lambda^5e_B,\qquad
\boxed{\ \|\delta T_f\|\le C\Lambda^6e_B.\ }
\tag{10c}
$$

The contraction \(Z_z^*\beta\) is bounded by rectangular matrix operator norms; there is no trace over slow color or Fock variables. Smallness of \(C\Lambda^7e_B\) preserves the selected phase gap along the path, whether or not the reference tuple belonged to the original scalar frame bank.

To pass to the actual real normal precision, form

$$
G=T_f^tT_f,\quad A=G^{1/2},\quad
\mathcal K=A\mathcal JA,\quad
D=(-\mathcal K^2)^{1/2},\quad
C=A^{-1}DA^{-1},\quad M=(C_{qq})^{-1}.
\tag{10d}
$$

Here \(\mathcal J\) is the canonical symplectic matrix. The normal probability has covariance \(\varepsilon C_{qq}/2\). From the phase bounds,
\(\Lambda^{-4}I\lesssim C,M\lesssim\Lambda^4I\).
The inverse identity and the Sylvester formula for a positive square root give the successive bounds
\[
\|\delta G\|\le C\Lambda\|\delta T_f\|,\quad
\|\delta A\|\le C\Lambda^2\|\delta T_f\|,\quad
\|\delta A^{-1}\|\le C\Lambda^4\|\delta T_f\|,
\]
\[
\|\delta\mathcal K\|\le C\Lambda^3\|\delta T_f\|,\quad
\|\delta D\|\le C\Lambda^7\|\delta T_f\|,\quad
\|\delta C\|\le C\Lambda^9\|\delta T_f\|,\quad
\|\delta M\|\le C\Lambda^{17}\|\delta T_f\|.
\]
For example, \(\mathcal K^{-1}\) has norm at most \(C\Lambda^2\), so \(D\ge c\Lambda^{-2}I\), which controls its square-root difference. Thus

$$
\boxed{\quad
\|M-M_0\|\le C\Lambda^{24}a_c,\qquad
\|M_0^{-1/2}(M-M_0)M_0^{-1/2}\|
\le C\Lambda^{28}a_c.
\quad}
\tag{10e}
$$

These are dimension-independent operator estimates. They include the actual modified fast term and do not require small Hilbert–Schmidt distance between \(B\) and \(B^0\).

Every reference coefficient preserves the high-color subspace and the scalar low-color cells. Its covariance functional calculus does too, giving exactly

$$
\gamma_0=\gamma_{\rm high}
\otimes\gamma_{\rm cell}^{\otimes n_0},
\qquad
\dim_{\mathbb R}\mathcal N_{\rm high}=16k_sK,\qquad
\dim_{\mathbb R}\mathcal N_{\rm cell}=16k_s.
\tag{10f}
$$

The cell retains the actual \(A\), scalar center \(c\), and selected spinor, and need not be isotropic. A choice of basis in the low-color subspace is only a coordinate choice in this Gaussian integral; no new frame label is counted.

The accepted actual cutoff satisfies \(R_f\le C\Lambda^4s^{-3/2}\). Using the exact identity \(hs^2=1/N\), (7) and (10e) now have the explicit logarithmic cost

$$
2\kappa
\le C\Lambda^{32}Na_c.
\tag{10g}
$$

For fixed safe geometry this is \(O(N^{2/3})\). For \(a_s=h^{\gamma_s}\), the relative perturbation tends to zero if
\(\gamma_s<1/2688\), and (10g) is \(o(N^2)\) if
\(\gamma_s<1/768\). Both conditions contain the established
\(\gamma_s<2^{-26}\). Thus the actual shrinking source admits this comparison without an additional capture assumption.

## Exact conditional recursion

After the reference comparison, write the product prior as \(d\gamma_0=d\gamma_1d\gamma_2\), where either factor may contain any group of its normal cells. Keep the actual joint cutoff \(\phi(z_1,z_2)\) and actual joint source weight \(w(z_1,z_2)\). Define

$$
\begin{aligned}
Z_2(z_1)&=\int\phi(z_1,z_2)^2\,d\gamma_2(z_2),\\
q_2(z_1)&=
\frac{\int\phi(z_1,z_2)^2w(z_1,z_2)\,d\gamma_2(z_2)}
{Z_2(z_1)},\\
d\mu_1(z_1)&=
\frac{Z_2(z_1)\,d\gamma_1(z_1)}
{\int Z_2\,d\gamma_1}.
\end{aligned}
\tag{11}
$$

Zero conditional-normalization sets have zero \(\mu_1\)-measure. Fubini gives the exact recursion

$$
\boxed{\qquad
\int w\,d\nu_0^\phi=\int q_2(z_1)\,d\mu_1(z_1).
\qquad}
\tag{12}
$$

The first marginal is tilted by \(Z_2\). Replacing it by the bare Gaussian would remove the true cutoff correlation. The same construction iterates through an arbitrary finite grouping of the reference cells. Every ordinary child and internal off-diagonal variable remains inside \(w\); the recursion introduces no ordinary-return map at the critical scale.

Equations (7) and (12) are a valid comparison for the actual diagonal source weights and for their positive heat-trace contributions with the actual \(L_\alpha\) retained. They do not by themselves give a Loewner comparison between the *full* two different cross-covariances: separate Gaussian factors at different labels need not be one common input multiplier. The actual \(C_{\rm out,\alpha\alpha'}\) is kept unchanged when a full coherent rank bound is used.

## Scalar heat frame

The next interface uses the actual global canonical slow charge \(S\), with
\[
H=S^2\ge0,\qquad
[S,M_\chi]=-ih\,c(d\chi).
\]
The actual returned output has compact interior slow support, so its previously proved native form agrees with this global canonical form on that output. It is therefore legitimate to use the global \(H\) in the source rank comparison; no energy bound is inferred for the uncut prefilter coefficient. Its invariant bounded Lipschitz multipliers preserve the graph domain, as in the accepted source construction. Let a real locally finite scalar frame satisfy

$$
\sum_j\chi_j^2=1,\qquad
\sum_j|\nabla\chi_j|^2\le L^2.
\tag{13}
$$

The same statement holds for a measurable continuous frame with the sums replaced by its actual normalized integrals. Set
\[
J_\chi u=(\chi_ju)_j,\qquad S_\oplus=\bigoplus_j S,
\qquad P=J_\chi J_\chi^*.
\]
Then \(J_\chi\) is an isometry and

$$
J_\chi^*S_\oplus J_\chi=S,\qquad
B:=(1-P)S_\oplus J_\chi,\qquad
\|B\|\le C hL.
\tag{14}
$$

The first identity follows from \(\sum_j\chi_jd\chi_j=\frac12d\sum_j\chi_j^2=0\). The second follows from the row commutator bound; all spin factors are retained.

Relative to \(\operatorname{ran}P\oplus\operatorname{ran}(1-P)\), \(S_\oplus\) has diagonal upper-left block \(S\) and bounded off-diagonal block \(B\). Subtracting that bounded off-diagonal part leaves a self-adjoint block-diagonal operator on the same domain. Duhamel first gives
\[
\|J_\chi^*e^{itS_\oplus}(1-P)\|\le |t|\|B\|.
\]
A second integration, now compressed to \(\operatorname{ran}P\), yields

$$
\|J_\chi^*e^{itS_\oplus}J_\chi-e^{itS}\|
\le\frac{t^2}{2}\|B\|^2.
\tag{15}
$$

The heat Fourier formula uses a centered Gaussian in \(t\) of variance \(2\beta\). Integrating (15) proves

$$
\boxed{\quad
\left\|\sum_j\chi_j e^{-\beta H}\chi_j-e^{-\beta H}\right\|
\le C\beta h^2L^2.
\quad}
\tag{16}
$$

No physical form estimate is applied to \(\chi_jX\). In particular, the mass-scale scalar IMS error is not charged to the original low vectors. The reference heat error in (16) is the quantity used below.

For a genuine constant fermionic-band form restriction \(H_J=D^*D\), with \(D=SJ\) on its closed native form domain, the same argument can instead be applied to the self-adjoint Dirac dilation
\[
\mathbb S=\begin{pmatrix}0&D^*\\D&0\end{pmatrix}.
\]
The scalar frame acts on both summands, its bounded commutator follows from that of \(S\), and the first diagonal block of \(e^{-\beta\mathbb S^2}\) is \(e^{-\beta H_J}\). This requires the actual closed local form restriction; it does not identify \(e^{-\beta H_J}\) with \(Je^{-\beta H}J\).

## Canonical macro chart and fallback

Fix one actual Cartesian component \(B_1\) of the full ordinary large child and a parameter \(x>0\). Put \(g=x/\sqrt N\) and
\[
d_1(B)=\operatorname{dist}(0,\operatorname{spec}B_1).
\]
This function is 1-Lipschitz in the Hilbert–Schmidt metric. Choose a Lipschitz angle \(\theta\) equal to zero for \(d_1\le g/2\), equal to \(\pi/2\) for \(d_1\ge g\), and with \(|\nabla\theta|\le C/g\). Define

$$
\chi_{\rm bad}=\cos\theta,\qquad
\chi_{{\rm good},k}=
\sin\theta\,
\mathbf1_{\{\operatorname{rank}\mathbf1_{(0,\infty)}(B_1)=k\}}.
\tag{17}
$$

A rank change occurs only across the zero-gap set, where \(\sin\theta\) is identically zero on a neighborhood. These are legitimate globally Lipschitz scalar functions. At each point at most one good rank is active, so

$$
\chi_{\rm bad}^2+\sum_k\chi_{{\rm good},k}^2=1,\qquad
|\nabla\chi_{\rm bad}|^2+\sum_k|\nabla\chi_{{\rm good},k}|^2
\le Cg^{-2}.
\tag{18}
$$

There is no Grassmann-net label or eigenbasis choice in this scalar frame. All rank values and the bad branch are retained.

Use the genuine invariant open native domains

$$
\begin{aligned}
\Omega_{{\rm good},k}
&=\{d_1>g/4,\ \operatorname{rank}\mathbf1_{(0,\infty)}(B_1)=k\},\\
\Omega_{\rm bad}&=\{d_1<2g\}.
\end{aligned}
\tag{19}
$$

Their source-frame supports have a buffer at least \(cg\) from the corresponding boundary. The child, center, fermion, and gauge factors are unchanged. Let \(H_{\Omega_j}\) denote the actual nonnegative Dirichlet form restriction, extended by zero when placed in the common ambient space.

For a supported vector at distance \(\ell\) from the new boundary, the local wave equations for the original and Dirichlet operators agree before time \(\ell/(Ch)\). The cosine heat formula and the norm bound two for the difference of cosine propagators therefore give

$$
\left\|P_D(e^{-\beta H}-e^{-\beta H_\Omega})P_D\right\|
\le 2\,\operatorname{erfc}
\left(\frac{\ell}{C h\sqrt\beta}\right).
\tag{20}
$$

This is the wave/native interface developed in the batch-71 interacting calculation. It concerns the same local Hamiltonian and its actual form restriction, not a frozen oscillator. The Gauss-invariant support and domains preserve the physical constraint.

For each branch, (20) gives the two-sided form bound by its error times \(\chi_j^2\) after sandwiching with \(\chi_j\). Summing (18) shows that the errors do not acquire a branch count. Combining with (16) gives the positive contraction

$$
\mathcal A_\beta^{\rm macro}
=\sum_j\chi_j e^{-\beta H_{\Omega_j}}\chi_j,\qquad
0\le\mathcal A_\beta^{\rm macro}\le I,
\tag{21}
$$

and

$$
\boxed{\quad
\|\mathcal A_\beta^{\rm macro}-e^{-\beta H}\|
\le
C\beta h^2g^{-2}
+2\,\operatorname{erfc}
\left(\frac{cg}{h\sqrt\beta}\right)
=:\delta_{\rm macro}.
\quad}
\tag{22}
$$

At \(\beta=t d\), \(t\asymp x^{-1}\), this is

$$
\delta_{\rm macro}
\le \frac{C}{Nx^3}
+C e^{-cNx^3}.
\tag{23}
$$

The native good chart now permits a genuine internal two-block calculation. It still contains the complete off-diagonal ordinary variables and the exact nonlinear potential. Equation (23) does not perform that partial trace or control the retained bad branch.

## Actual source rank after macro localization

Let the original low subspace \(V\) and the actual contraction \(T\) obey
\[
X=T|_V,\qquad X^*X\ge g_0I,\qquad
X^*HX\le E_0\mathfrak m I.
\]
The accepted original observation has
\(\Pi_V\mathcal B\Pi_V\le\epsilon I_V\). Put

$$
r_\beta=g_0e^{-\beta E_0\mathfrak m/g_0},\qquad
\widetilde r_\beta=(\sqrt{r_\beta}-\sqrt\epsilon)^2,
\qquad \epsilon<r_\beta.
\tag{24}
$$

The preceding actual-source rank argument compares the original \(V\) with \(C_{\rm out}\) at threshold \(\widetilde r_\beta\). Replacing its heat by (21) shifts that threshold by at most \(\delta_{\rm macro}\), since \(T\sqrt{1-\mathcal B}\) is a contraction. Equivalently, set

$$
C^{\rm macro}=J_\chi C_{\rm out}J_\chi^*,\qquad
C^{\rm macro}_{jj'}=\chi_jC_{\rm out}\chi_{j'},\qquad
E_\Omega=\bigoplus_j e^{-\beta H_{\Omega_j}/2}.
\tag{25}
$$

All cross-label products remain. Min–max and the equality of the nonzero singular spectra give

$$
\boxed{\quad
\dim V\le
N_{[\widetilde r_\beta-\delta_{\rm macro},\infty)}
(E_\Omega C^{\rm macro}E_\Omega),
\qquad \delta_{\rm macro}<\widetilde r_\beta.
\quad}
\tag{26}
$$

Any positive Schatten-power trace bound may be applied to this same full operator when finite. The original \(X\) is not redefined as a new mass-form row. The exact Gram is preserved by \(J_\chi\); the comparison is justified by the heat estimate, so no unproved small mass-form cost of (17) is inserted.

The same construction applies separately in each actual outer label, with the error controlled in the direct-sum norm. Existing source filters and their actual order stay inside \(C_{\rm out}\). A further normalized constant-Casimir frame is retained as its contraction row. Arbitrary independent heat temperatures still require their own source-retention interface; (26) uses the specified common heat time.

## Scope at the end of the batch

An actual family explains why the ordinary residuals cannot be omitted from this interface. For \(N=2m+1\), take one peeled color with first component \(a=cx\), and give the remaining \(2m\) colors the common trace-compensating center \(-a/(2m)\). Split that large block into two \(m\)-color blocks with opposite first-component centers of size \(\rho x/\sqrt{2m}\). Choose the fixed \(c,\rho>0\) so their total norm is in the required annular plateau. In the other eight components retain arbitrary traceless internal tuples \(V_{+,i},V_{-,i}\) satisfying
\[
\sum_{\pm,i}|V_{\pm,i}|_{\rm HS}^2\le R_0^2,\qquad
\max_{\pm,i}\|V_{\pm,i}\|_{\rm op}\le M/\sqrt N.
\]
The first component is scalar inside each residual block and hence commutes with these internal variables. Directly,

$$
U(b)\le C M^2R_0^2,\qquad
\left\|Q_b\big|_{\rm bulk}\right\|_{\rm op}\le C/N,\qquad
Q_b\big|_{\rm peeled}\ge c_0>0.
\tag{27}
$$

The constants here may depend on the chosen fixed shell and \(c,\rho,M,R_0\). The quartic inequality uses
\(\|[V_i,V_j]\|_{\rm HS}\le2\|V_i\|_{\rm op}\|V_j\|_{\rm HS}\)
and the actual \(O(N)\) quartic coefficient. A genuine potential-source collar can be respected by choosing its strict plateau parameters; no purity or interaction mask absent from the true source is added.

For every critical threshold \(t\asymp N^{-2/3}\), the full \(Q_b\) has exactly one high color. Thus its critical rank is below \(k_0\asymp N^{2/3}\), and the original wide observation is zero. The same remains true throughout the actual small outer-force support by the preceding batch's quadratic-slice estimate. In contrast, the outer \(a_s\)-threshold, high-frequency factor, and gap are all on a strict plateau for small fixed \(a_s\), or for the established decreasing scale at large \(N\). The force factor is nonzero near the actual normal origin. Therefore the critical depletion does not delete this ordinary residual family from the basic actual source.

This statement concerns the verified source factors. Every additional actual scalar factor, including any later interaction or purity restriction, must remain in \(w_\alpha\). Its value is not inferred from the energy filter.

There is a useful quantitative version when the actual permitted radial cutoff profile is fixed with a common inner ball
\[
|z|\le r_*=c_{a_s}s^{-3/2}
\]
on which the vacuum cutoff and force factor equal one, and all other scalar factors are on their strict plateaus. This is an allowed buffered implementation of the existing source, not a property inferred from normalization for an arbitrary unspecified cutoff. At fixed safe outer geometry and rank one, the actual Gaussian precisions are bounded between \(c_{a_s}I\) and \(C_{a_s}I\), and the real normal dimension is \(D=16(N-1)\). Its unnormalized Gaussian probability of that ball is at least

$$
\frac{c_{a_s}^{D/2}(r_*^2/\varepsilon)^{D/2}}
{\Gamma(D/2+1)}
\exp[-C_{a_s}r_*^2/\varepsilon]
\ge e^{-C'_{a_s}N},
\qquad
r_*^2/\varepsilon=c_{a_s}^2N.
\tag{28}
$$

The denominator of the actual cutoff measure is at most one, so it cannot reduce this lower bound. The selected-spinor frame has its actual normalization \(\int w_g(y)\,dg=1\) and \(w_g\le2\). Integrating this identity inside the common inner ball, together with the normalized threshold frame, proves the same lower bound for the integrated prefilter source density:

$$
\int q_{{\rm src},t,g}(b)\,dt\,dg\ge e^{-C''_{a_s}N}.
\tag{29}
$$

No assertion that the ball captures most of the vacuum is needed. This fixed-safe-geometry result shows that the normal source weight need not have an \(N^2\)-order entropy penalty. It is not extended to arbitrary shrinking cutoff profiles without their actual constants, and it is not a lower bound on the interacting heat kernel.

Before residual gauge reduction, the internal tuples above retain
\(8[(m^2-1)+(m^2-1)]\) real coordinates and both complete ordinary fermion spaces. Their interacting quantum heat is precisely what a recursive calculation must keep. This dimension count alone is not used as a uniform metric-entropy lower bound.

The conditional normal comparison and the native macro heat frame address different parts of the same actual source. Equations (7) and (12) retain the true cutoff correlation while replacing only its normal Gaussian prior. Equations (21)–(26) retain the full cross-covariance while placing the output in genuine macro domains with an explicitly paid heat error.

The remaining step is an interacting estimate in those domains that retains both complete ordinary children and the actual off-diagonal variables, together with a bound for the full macro fallback. Neither a product Gaussian prior nor a component spectral gap factors the nonlinear ordinary Hamiltonian. No additional capture premise is assumed here.
