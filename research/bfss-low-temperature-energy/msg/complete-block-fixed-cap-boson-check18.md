# Complete block fixed-cap boson check

This is an independent derivation for the [fixed-cap task](complete-block-fixed-cap-task18.md), following the [capped boson charge construction](complete-block-charge-boson18.md) and the [positive projected heat weight](complete-block-charge-heat18.md). The complete [entry](../ENTRY.md), [problem](../input/problem.md), and [projected operator proof](complete-block-charge-gt-check18.md) were read. No earlier source is changed, and no parent draft was used in this derivation.

Fix every positive parameter, including the gap and the actual fast cap. On the complete \(N=3\), \(2+1\) block base with unbounded axial spread, the projected weight cannot obey a uniform exponential slow-charge bound with any finite prefactor. This includes an oscillator-width cap \(\tau=\ell/\sqrt r\) at any fixed \(r,\ell>0\). The proof uses increasing anisotropy at fixed gap. It does not assert a nonzero large-gap limit or contradict a Gibbs-weighted estimate involving the slow Hamiltonian.

## Operator and proposed bound

Use the actual spaces and physical normalization of the [complete-block axial theorem](../work/complete-block-axial-heat.md). In the \(2+1\) partition,

\[
N=3,\qquad H=S(U(2)\times U(1)),\qquad d_s=d_f=4,
\qquad
\mathscr H_s=L^2(\mathcal B;\mathcal F_s),\qquad
\mathcal K_f=L^2(\mathcal C_\tau)\otimes\mathcal F_f.
\tag{1}
\]

Here the base has \(\Omega=B_1^3I_2-B_1^{(2)}>rI_2\), the transverse slow Gram cap is \(\sum_{\mu=2}^9B_\mu^2<L^2I_3\), and the fast Gram cap is \(\mathcal C_\tau=\{Y:\sum_{\mu=2}^9Y_\mu^2<\tau^2I_3\}\). The fast coordinates comprise eight complex doublets, or 32 real bosonic coordinates. There are 32 complex fast fermion modes and 32 complex slow fermion modes. All these modules are retained.

Let \(H_b^{\rm D}(B_1)\) be the actual capped axial oscillator, let \(E_0(B_1)\) be its unrestricted zero point, and write \(N_b(B_1)=H_b^{\rm D}(B_1)-E_0(B_1)\ge0\). For fixed \(\beta,r,\tau,L>0\) and \(0<\theta<1\), define

\[
\begin{split}
T_\beta(B)&=e^{-\beta N_b(B_1)}\otimes e^{-\beta\theta rN_F^0},\\
P_H&=\int_H U_s(h)\otimes V_f(h)\,dh,\qquad
Q_\beta=\operatorname{Tr}_f(P_HM_{T_\beta}).
\end{split}
\tag{2}
\]

The Haar measure is a probability measure. The actual positive partial trace, its covariance, and its uniform boundedness are established in the projected heat source. In particular \(Q_\beta\) is a bounded positive equivariant operator on the complete slow space. The fixed axial fermion sea \(\Omega_F\) spans an \(H\)-trivial line in \(\ker N_F^0\).

The proposed criterion is

\[
Q_\beta\le C e^{-s\mathcal P_s},
\qquad C<\infty,\quad s>0,
\tag{3}
\]

with \(C\) independent of axial spread. It may depend arbitrarily on the fixed parameters. On the central-neutral integer-spin \(j\) slow type, the two penalties in question have labels

\[
\begin{split}
\mathcal P_s=\varphi_3(C_s):\quad
q_j&=\frac{\sqrt{1+16j(j+1)}-1}{4}\ge j,\\
\mathcal P_s=D_H:\quad q_j&=2j.
\end{split}
\tag{4}
\]

The Casimir here uses the inherited Hilbert–Schmidt normalization, \(C_s=2j(j+1)\). More generally the argument below works for any labels satisfying \(\sum_{j\ge0}(2j+1)e^{-sq_j}<\infty\).

## Uniform spectral filter

Use the physical fast coordinates \(Y_\mu=2^{-1/2}\left(\begin{smallmatrix}0&z_\mu\\z_\mu^*&0\end{smallmatrix}\right)\), \(z_\mu\in\mathbb C^2\), so \(|Y|_{\rm HS}^2=\sum_\mu|z_\mu|^2\). Let \(\Phi_B\) be the positive normalized unrestricted oscillator Gaussian with precision \(N\Omega\) in each of the eight species. Choose the fixed invariant cutoff from the capped construction, with

\[
0\le\chi_\tau\le1,\qquad
\chi_\tau=1\quad\text{on }|Y|\le\tau/4,\qquad
\chi_\tau=0\quad\text{on }|Y|\ge\tau/2,\qquad
|\nabla\chi_\tau|\le C_\chi/\tau.
\tag{5}
\]

Its support is compactly inside the actual Gram cap. Define \(b_B=\|\chi_\tau\Phi_B\|^2\) and \(v_B=b_B^{-1/2}\chi_\tau\Phi_B\). The real Gaussian covariance is \((2N\Omega)^{-1}\), and therefore

\[
b_B\ge\delta:=\Pr\!\left\{\chi_{32}^2\le\frac{3r\tau^2}{8}\right\}>0,
\qquad
\langle v_B,N_b(B_1)v_B\rangle
\le K:=\frac{C_\chi^2}{6\tau^2\delta}.
\tag{6}
\]

These estimates are uniform over the entire positive-gap base. The first follows by comparison with 32 independent standard normals on the inner ball. The second is the exact oscillator ground-state transformation: the shifted energy of the cutoff Gaussian is \((2Nb_B)^{-1}\int|\nabla\chi_\tau|^2\Phi_B^2\). No upper frequency enters either estimate.

Choose a fixed cutoff energy and normalized filtered vector

\[
\Lambda=32(K+1),\qquad
\Pi_B=1_{[0,\Lambda]}(N_b(B_1)),\qquad
t_B=\|\Pi_Bv_B\|^2,\qquad
w_B=t_B^{-1/2}\Pi_Bv_B.
\tag{7}
\]

Spectral Markov and the positive normalization give

\[
t_B\ge1-\frac K\Lambda\ge\frac{31}{32},\qquad
\langle v_B,w_B\rangle=\sqrt{t_B},\qquad
\|w_B-v_B\|^2=2-2\sqrt{t_B}\le\frac{2K}{\Lambda}\le\frac1{16}.
\tag{8}
\]

Thus the filtered vector always exists. Its norm is one, it is real, and it transforms covariantly under \(H\). Reality follows because the capped oscillator, its spectral projection, and \(v_B\) preserve complex conjugation. The stabilizer and central-phase invariance of \(v_B\) are preserved by the spectral projection.

The family is measurable even if an eigenvalue crosses \(\Lambda\). On every compact background set, the fixed-cap potentials and zero-point subtraction depend continuously on \(B_1\) as bounded perturbations of the fixed Dirichlet Laplacian, giving norm-resolvent continuity. Borel functional calculus makes \(\Pi_B\), and hence \(w_B\), strongly measurable. No differentiability of this spectral projection is required. The vector belongs to the actual cap operator domain, but is not asserted to have compact support or to be a smooth physical core section.

Because the full fermionic semigroup is at least its invariant vacuum projection, the actual complete fast operator satisfies

\[
\begin{split}
T_\beta(B)
&\ge e^{-\beta N_b(B_1)}\otimes|\Omega_F\rangle\langle\Omega_F|\\
&\ge e^{-\beta\Lambda}
|w_B\otimes\Omega_F\rangle
\langle w_B\otimes\Omega_F|
=:c_0W_B,
\qquad c_0=e^{-\beta\Lambda}>0.
\end{split}
\tag{9}
\]

The second step uses \(e^{-\beta N_b}\ge e^{-\beta\Lambda}\Pi_B\) and \(|w_B\rangle\langle w_B|\le\Pi_B\). This is an operator lower bound inside the full fermion space, not a truncation of the thermal Hilbert space.

Both \(M_{T_\beta}\) and \(M_W\) commute with the joint residual projection. Multiplication by that projection therefore preserves the positive difference in (9). Monotonicity of the positive partial trace gives

\[
Q_\beta\ge c_0Q_W,\qquad
Q_W:=\operatorname{Tr}_f(P_HM_W),\qquad
0\le Q_W\le I.
\tag{10}
\]

The last bound follows from \(0\le P_HM_W\le M_W\) and the pointwise identity \(\operatorname{Tr}_fW_B=1\). It also justifies the partial trace independently of any global trace-class property.

## Charge after filtering

Diagonalize \(\Omega\) with eigenvalues \(\omega_+>\omega_-\), and set \(\rho=\omega_+/\omega_-\). For \(g\in SU(2)\), direct integration of one complex doublet gives

\[
\frac{4\det\Omega}{\det(\Omega+g\Omega g^*)}
=\left(1+a_\rho|g_{12}|^2\right)^{-1},
\qquad a_\rho=\frac{(\rho-1)^2}{4\rho}.
\tag{11}
\]

There are eight doublets. The invariant cutoff and \(b_B\ge\delta\) consequently imply

\[
0\le\langle v_B,V_b(g)v_B\rangle
\le\delta^{-1}(1+a_\rho|g_{12}|^2)^{-8},
\qquad
\int_{SU(2)}(1+a|g_{12}|^2)^{-8}dg
\le\frac1{7a}.
\tag{12}
\]

In the last integral \(|g_{12}|^2\) is uniform on \([0,1]\), and its exact value is \([1-(1+a)^{-7}]/(7a)\). If \(\mathsf P_{\le J}\) denotes the fast bosonic projection onto spins \(0,\ldots,J\), the character formula and \(|\chi_j(g)|\le2j+1\) give, uniformly whenever \(\rho\in[\kappa/2,2\kappa]\) and \(\kappa\ge4\),

\[
\|\mathsf P_{\le J}v_B\|^2
\le\frac1{7\delta a_\rho}
\sum_{j=0}^J(2j+1)^2
\le\frac{128(J+1)^3}{7\delta\kappa}.
\tag{13}
\]

Only integer spins and zero central character occur. The cutoff Gaussian is invariant under the stabilizer of \(\Omega\), under common complex phase, and under \(z\mapsto-z\); the oscillator and its spectral projection commute with each of these actions. All three properties also hold for \(w_B\). The fixed sea adds no representation label.

For any integer \(J\ge0\), choose

\[
\kappa\ge
\max\left\{4,\frac{2048(J+1)^3}{7\delta}\right\}.
\tag{14}
\]

Then (8), (13), and contraction by \(\mathsf P_{\le J}\) give

\[
\|\mathsf P_{\le J}w_B\|
\le\|\mathsf P_{\le J}v_B\|+\|w_B-v_B\|
\le\tfrac14+\tfrac14=\tfrac12,
\qquad
\sum_{j>J}p_j(B)\ge\tfrac34,
\tag{15}
\]

where \(p_j(B)=\|\mathsf P_jw_B\|^2\). This is uniform throughout any shell satisfying the ratio condition. The filter is not claimed to commute with the independent fast spin action at fixed background. Inequality (15) uses norm closeness and orthogonal projection, so no such commutation is needed.

## Sphere normalization

Use the complete axial coordinates

\[
B_1(\mu,t,\mathbf n)
=\operatorname{diag}\!\left(-\frac\mu3I_2+t\,\mathbf n\cdot\boldsymbol\sigma,
\frac{2\mu}3\right),\qquad
\Omega=\mu I_2-t\,\mathbf n\cdot\boldsymbol\sigma,
\qquad \mu>t>0.
\tag{16}
\]

Then \(\omega_\pm=\mu\pm t\). For fixed \((\mu,t)\), covariance gives a well-defined family \(w_{\mathbf n}\) on \(S^2\): the stabilizer fixes the vector, not merely its line. Its members are real and normalized. Haar measure on the full \(H\) pushes forward to probability sphere measure \(d\sigma\), with no additional central or stabilizer volume, because the center acts trivially on these vectors.

On scalar slow functions of \(\mathbf n\), with invariant choices in the other slow factors, \(Q_W\) is exactly the sphere Gram operator

\[
(K_{\mu,t}F)(\mathbf n)
=\int_{S^2}
\langle w_{\mathbf n'},w_{\mathbf n}\rangle
F(\mathbf n')\,d\sigma(\mathbf n').
\tag{17}
\]

Indeed the weak partial-trace formula has coefficient \(\langle w_{\mathbf n},V_b(h)w_{\mathbf n}\rangle\), while \(\mathbf n'=h^{-1}\mathbf n\); covariance changes this to \(\langle w_{\mathbf n'},w_{\mathbf n}\rangle\). The reality of \(w\) makes it the usual symmetric Gram kernel as well. Its feature map \(F\mapsto\int w_{\mathbf n}F(\mathbf n)d\sigma\) is Hilbert–Schmidt, since every feature has norm one. Therefore

\[
K_{\mu,t}\ge0,\qquad
\operatorname{Tr}_{L^2(S^2,d\sigma)}K_{\mu,t}=1,
\qquad
K_{\mu,t}\big|_{\mathcal H_j}
=\frac{p_j(\mu,t)}{2j+1}I_{\mathcal H_j}.
\tag{18}
\]

Here \(\mathcal H_j\) is the \((2j+1)\)-dimensional spin-\(j\) spherical harmonic space. For the last identity, a stabilizer-invariant vector in each fast spin-\(j\) summand has magnetic number zero. Its orbit matrix coefficient is \(p_jP_j(\mathbf n\cdot\mathbf n')\). The addition theorem with probability sphere measure gives the eigenvalue \(p_j/(2j+1)\). Summing its multiplicity gives \(p_j\), and summing all spins gives the trace one in (18). There is one dimension factor, not its square, in the subsequent trace comparison.

## Positive-volume slow test

The physical axial measure in (16) is

\[
dB_1=c\,t^2d\mu\,dt\,d\sigma(\mathbf n)
=:d\nu(\mu,t)\,d\sigma(\mathbf n),\qquad c>0.
\tag{19}
\]

The constant is absorbed into the radial normalization. This follows directly from the three-dimensional traceless Hermitian part and its one relative-center coordinate. No axial coordinate is removed.

Choose a real smooth radial bump \(a_\kappa(\mu,t)\), normalized in \(L^2(d\nu)\), with compact support near \((\omega_+,\omega_-)=(2\kappa r,2r)\), satisfying \(\omega_-\ge3r/2\) and \(\rho\in[\kappa/2,2\kappa]\). Such shells have positive radial measure and finite axial radius. Choose also a normalized invariant smooth transverse slow bump \(b_\perp\), compactly supported in a Hilbert–Schmidt ball strictly inside the transverse Gram cap, and a unit invariant vector \(\Omega_s\) in the complete slow Clifford module. Define the isometric intertwiner

\[
\begin{split}
J_\kappa:L^2(S^2,d\sigma)&\longrightarrow\mathscr H_s,\\
(J_\kappa F)(B)
&=a_\kappa(\mu,t)b_\perp(B_\perp)F(\mathbf n)\Omega_s.
\end{split}
\tag{20}
\]

The map intertwines the full residual group, whose center acts trivially on its range. In particular it preserves each slow spin type and its penalty label. Smooth spherical harmonics give actual smooth slow tests supported in a positive-volume region of the base, with all transverse coordinates and the relative center present.

It is not necessary, and is generally false, that the fixed radial-bump range is invariant under \(Q_\beta\) or \(Q_W\). We use only the compression. The exact formula is

\[
\begin{split}
J_\kappa^*Q_WJ_\kappa
&=\int |a_\kappa(\mu,t)|^2K_{\mu,t}\,d\nu(\mu,t),\\
\operatorname{Tr}(J_\kappa^*Q_WJ_\kappa)&=1,\qquad
\operatorname{Tr}\!\left(\mathsf R_{>J}J_\kappa^*Q_WJ_\kappa\mathsf R_{>J}\right)
\ge\tfrac34.
\end{split}
\tag{21}
\]

Here \(\mathsf R_{>J}\) is the sphere projection onto spins \(j>J\), and (14) is imposed. Formula (21) follows by integrating (17) with the normalized radial density; the invariant transverse bump and slow fermion vector contribute one. The positive operator integral and its trace use Tonelli. Measurability of the filtered family is sufficient.

Compression of (10) gives the decisive positive lower trace

\[
\operatorname{Tr}\!\left(\mathsf R_{>J}
J_\kappa^*Q_\beta J_\kappa\mathsf R_{>J}\right)
\ge\tfrac34e^{-\beta\Lambda}.
\tag{22}
\]

This extended positive trace can equivalently be read as a sum over the orthonormal actual slow tests \(J_\kappa Y_{jm}\), \(j>J\), \(-j\le m\le j\). Thus neither a measure-zero restriction nor pointwise selection of a null radial fiber appears in the argument.

If (3) held, the intertwining property of \(J_\kappa\) would instead imply

\[
\begin{split}
\operatorname{Tr}\!\left(\mathsf R_{>J}
J_\kappa^*Q_\beta J_\kappa\mathsf R_{>J}\right)
&\le C\sum_{j>J}(2j+1)e^{-sq_j},\\
\sum_{j>J}(2j+1)e^{-sj}
&=e^{-s(J+1)}
\left(\frac{2J+3}{1-e^{-s}}
+\frac{2e^{-s}}{(1-e^{-s})^2}\right)
\longrightarrow0.
\end{split}
\tag{23}
\]

For either penalty in (4), the first tail is bounded by the second. First choose \(J\) large enough that the right side of the first line is smaller than \(3e^{-\beta\Lambda}/4\), then choose \(\kappa\) according to (14). This contradicts (22), proving that no finite \(C\) works. The same argument rules out stronger normalized criteria with additional inverse powers of representation dimension.

## Fixed cap and scope

At the oscillator-width scaling, with \(r,\ell>0\) fixed,

\[
\tau=\frac\ell{\sqrt r},\qquad
\delta=\Pr\!\left\{\chi_{32}^2\le\frac{3\ell^2}{8}\right\}>0,
\qquad
K=\frac{C_\chi^2r}{6\ell^2\delta},\qquad
\Lambda=32(K+1)<\infty.
\tag{24}
\]

The lower trace in (22) may be extremely small, but it is positive and independent of the diverging anisotropy. That is enough because the assumed exponential charge tail tends to zero as \(J\to\infty\). This closes the fixed-cap operator-criterion question without making the different claim that a capped weight has a nonzero limit as \(r\to\infty\) at fixed anisotropy.

The unbounded axial base is essential to this construction. Each shell lies in a finite exhaustion, but its required radius grows with \(\kappa\). Constants allowed to depend on an axial upper bound are not excluded. The scalar prefactor in (3) may depend on every fixed parameter, including the mass; such dependence still does not help a uniform bound on this entire base.

The rank-one sea term is only a positive lower contribution to the complete fast weight. Every other fermion occupation sector remains present in \(Q_\beta\). The slow test uses one invariant Clifford vector and a transverse bump for an operator inequality; it does not replace the complete slow trace or discard any relative-center multiplicity in the physical theorem.

Finally, the complete slow Hamiltonian does not enter (3). Its regulator and dynamics can suppress the far axial shells used here. The result refutes a uniform fast-weight operator estimate, not a thermally weighted representation bound, the projected physical heat theorem, the original regulated trace, or any prescribed large-rank or low-temperature limit.

## Assembled proof check

After completing the independent derivation above, this reviewer read all 24 equations and the full prose of the [assembled fixed-cap proof](complete-block-fixed-cap-heat18.md). They pass. Its choice \(\Lambda=32K\) is valid because its explicit \(K\) is strictly positive; the choice \(32(K+1)\) here is only a conservative alternative. Its two-term norm estimate, followed by the same \(\kappa\) threshold, gives exactly the required \(3/4\) high-spin probability.

The assembled source states the more general envelope \(\mathcal W_a=\sum_ja_jP_j^s\), with \(\sum_j(2j+1)a_j<\infty\). Replacing the first tail in (23) by this summable tail proves that version with no additional argument. No monotonicity of the sequence is needed. The source correctly does not infer the result from mere decay \(a_j\to0\).

The actual full-group normalization, the fixed sea as a positive lower contribution, the Borel spectral family, the trace-one Gram feature map, the radial compression rather than a range-invariance claim, and the finite spherical-harmonic test followed by a positive trace limit are all valid. Its fixed-\(r,\tau\) and oscillator-width conclusions have the scope proved here. No correction is outstanding.
