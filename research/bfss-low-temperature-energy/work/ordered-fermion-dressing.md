# Ordered fermion dressing

An arbitrary positive first block difference gives a globally smooth dressing of the complete fast fermion space, with a block-derivative cost independent of transverse amplitude and commutators. The negative Dirac polarization makes an angle less than \(\pi/4\) with a fixed reference polarization. This replaces the small-internal-amplitude hypothesis of [block fermion dressing](block-fermion-dressing.md). The derivative estimate includes the relative center and preserves complete child supercharges.

The full [entry](../ENTRY.md) and [problem](../input/problem.md) fix the objective and normalization. The complete child operator is the one in [coherent curvature form](coherent-curvature-form.md#fixed-block-variable). The earlier dressing source supplies its proved common sign-derivative filter, block-traceless Clifford–color estimate, and reference charge calculation. The new steps are the uniform angle bound, enlarged rotation filter, inclusion of the relative-center derivative, and an interface-sized color contraction. The complete result passed the [independent review](ordered-fermion-dressing-review.md); the new color refinement has a separate [detailed audit](../msg/interface-fermion-review18.md). No bosonic dressing, live angular estimate, or thermal limit follows from this fermion result alone.

## Ordered Dirac operator

Let \(N=p+q\), \(p,q\ge1\), \(h=pq\), and

\[
\mathcal H=\operatorname{Hom}(\mathbb C^q,\mathbb C^p),\qquad
D_I Z=B_I^+Z-ZB_I^-,\qquad
\mathsf h=\sum_{I=1}^9\Gamma^I\otimes D_I,
\qquad D_1=e\ge rI>0.
\tag{1}
\]

All eight transverse Hermitian differences are arbitrary. Set \(S_0=\Gamma^1\otimes I_{\mathcal H}\). The anticommutator identity implies

\[
\{S_0,\mathsf h\}=2I_{16}\otimes e,\qquad
|\mathsf h|\ge rI.
\tag{2}
\]

Indeed, on a normalized eigenvector of eigenvalue \(\lambda\), one has \(\lambda\langle S_0\rangle=\langle e\rangle\ge r\), while \(|\langle S_0\rangle|\le1\). Scaling all transverse differences to zero preserves this argument. Thus each spectral sign has rank \(8h\).

Write \(P=1_{(-\infty,0)}(\mathsf h)\), \(P_0=(1-S_0)/2\), \(S=1-2P\), and let \(A_-=-\mathsf h|_{\operatorname{ran}P}\ge rI\). Compressing (2) gives

\[
A_-(PS_0P)+(PS_0P)A_-=-2P(I_{16}\otimes e)P,
\]
\[
PS_0P=-2\int_0^\infty e^{-tA_-}P(I_{16}\otimes e)Pe^{-tA_-}\,dt<0.
\tag{3}
\]

The strict sign follows by testing a nonzero vector inside the integral. Consequently

\[
\|P_0u\|^2>\tfrac12\|u\|^2
\quad(0\ne u\in\operatorname{ran}P),\qquad
\|P-P_0\|<\frac1{\sqrt2}.
\tag{4}
\]

The projection ranks agree, so the first inequality puts every principal angle below \(\pi/4\). The nonstrict version of the second bound is uniform over the whole ordered class; no uniform strict improvement is claimed.

The principal direct rotation is therefore

\[
U=(SS_0)^{1/2},\qquad US_0U^*=S,
\qquad \operatorname{spec}(\arg U)\subset(-\pi/4,\pi/4).
\tag{5}
\]

It is smooth on the whole open region \(e>0\), even at crossings within the positive or negative bands. If all transverse differences vanish, then \(S=S_0\) and \(U=I\), even when \(e\) is not scalar. Spectral calculus makes it covariant under residual block conjugation, since that action commutes with \(S_0\).

## Complete Fock statement

The full cross Fock space is \(\mathcal F_{\rm f}=\Lambda(\mathbb C^{16}\otimes\mathcal H)\), of dimension \(2^{16h}\). Its fast Hamiltonian is \(F_{\rm f}=d\Gamma(\mathsf h)\). Here \(\operatorname{Tr}\mathsf h=0\), so its scalar minimum and excitation are

\[
\epsilon_{\rm f}=-\tfrac12\operatorname{Tr}|\mathsf h|,
\qquad F_{\rm ex}=F_{\rm f}-\epsilon_{\rm f}I\ge0,
\qquad \mathcal U=\Gamma(U).
\tag{6}
\]

Relative to the fixed filled-negative reference sea, let \(\mathsf n_{\rm ex}\) count all \(16h\) particle and hole modes. Since (5) maps the reference sign subspaces to the actual ones,

\[
\widetilde F_{\rm ex}:=\mathcal U^*F_{\rm ex}\mathcal U
\ge r\mathsf n_{\rm ex}.
\tag{7}
\]

This is an all-state statement, with no fast ground-state projection.

Take a real Hilbert–Schmidt orthonormal basis of the complete traceless block-diagonal color space, including the relative central direction. Index its nine spatial copies by \(i=(I,a)\). With the actual slow Majoranas, put

\[
c_{\alpha,I,a}=\sum_\beta\Gamma^I_{\alpha\beta}\psi_\beta^a,
\quad \mathcal K_i=\mathcal U^*\partial_i\mathcal U,
\quad \mathcal L_\alpha=-\frac i{\sqrt N}\sum_i c_{\alpha i}\mathcal K_i.
\tag{8}
\]

For fixed \(\alpha,I\), the coefficients indexed by different color directions have anticommutator \(\delta_{ab}\). No anticommutation assertion across arbitrary spatial indices is needed. On the complete slow and fast fermion space, including any finite spectator factor, the new derivative bound is

\[
\boxed{\quad
\frac1{16}\sum_{\alpha=1}^{16}\mathcal L_\alpha^*\mathcal L_\alpha
\le C_*\frac h{r^2}I,
\qquad C_*=622080.
\quad}
\tag{9}
\]

The constant is explicit, not optimized. The interface factor \(h=pq\) holds even at arbitrarily unbalanced ranks, with no excitation cutoff.

## Common derivative filter

Let \(H_i=\partial_i\mathsf h\), \(G_i=[\partial_iP,P]\), and \(a_i=(\partial_iU)U^*\). The established sign filter, valid for every Hermitian matrix with gap \(r\), gives

\[
G_i=-\int_{\mathbb R}\widehat f_r(t)\,
e^{it\mathsf h}\frac{H_i-SH_iS}{2}e^{-it\mathsf h}\,dt,
\qquad \|\widehat f_r\|_1\le\frac{\sqrt{2/3}}r.
\tag{10}
\]

For clarity, \(f_r(s)=(2r)^{-1}f(s/(2r))\), where \(f(s)=s\) for \(|s|\le1\) and \(f(s)=1/s\) otherwise, with Fourier inversion convention \(f(s)=\int\widehat f(t)e^{its}dt\). The spectral divided difference of \([\partial P,P]\) equals (10). The earlier proof establishes the stated Fourier variation using \(\|f\|_2^2=\|f'\|_2^2=8/3\).

The reference \(S_0\) is constant under every block derivative. Differentiating \(U^2=SS_0\) yields

\[
(1+\operatorname{Ad}_U)a_i=(\partial_iS)S=2G_i.
\tag{11}
\]

By (5), the adjoint eigenangles lie in \([-\pi/2,\pi/2]\). Choose an even periodic cutoff \(\chi\) equal to one on that interval, linear down to zero by \(|\theta|=3\pi/4\), and zero thereafter on \([-\pi,\pi]\). Define

\[
m(\theta)=1-i\chi(\theta)\tan(\theta/2)
=\sum_{k\in\mathbb Z}m_ke^{ik\theta}.
\tag{12}
\]

This periodic function belongs to \(H^1\) and equals \(2/(1+e^{i\theta})\) on the required interval. On its nonconstant support,

\[
|\tan(\theta/2)|\le1+\sqrt2,\qquad
|m'|\le\frac4\pi(1+\sqrt2)+2+\sqrt2.
\]
\[
\sum_k|m_k|
\le\left\{\pi\coth\pi\left[
1+\frac34(1+\sqrt2)^2+
\frac34\left(\frac4\pi(1+\sqrt2)+2+\sqrt2\right)^2
\right]\right\}^{1/2}<12.
\tag{13}
\]

The normalized integral of \(|m|^2+|m'|^2\) is bounded by the bracket in (13); the nonconstant support has length \(3\pi/2\). Weighted Cauchy–Schwarz for Fourier coefficients uses \(\sum_k(1+k^2)^{-1}=\pi\coth\pi\). Thus (11) has the exact solution

\[
a_i=\sum_km_kU^kG_iU^{-k}.
\tag{14}
\]

Combining (10) and (14), each \(a_i\) is a common linear combination of unitary conjugates of \(H_i\), with coefficient variation at most

\[
\mathfrak c=\frac{12\sqrt{2/3}}r.
\tag{15}
\]

Every conjugation is the same for all derivative indices. The final conjugation by \(U^*\) preserves this property for \(U^*\partial_iU\). Second quantization preserves conjugation identities. Its even unitaries commute with every slow Clifford coefficient, so an operator-norm estimate on the bare contracted currents transfers with factor \(\mathfrak c\). A one-particle norm alone would not justify this passage to the full Fock space.

## Complete color contraction

Fix one spatial index and one slow supercharge component. For a block of rank \(n\) and partner rank \(k\), let \(c_a\) be its single adjoint Majorana species, \(Q_a\) the corresponding spin color generator, and \(J_{I,a}=d\Gamma(\Gamma^I\otimes t_a)\), \(J_{0,a}=d\Gamma(I_{16}\otimes t_a)\) the fast currents. For the right block use the dual fundamental action. The earlier Clifford–color calculation gives the exact identity and unweakened Fock Casimir bound

\[
T_{\alpha I}^{(n)}=\sum_ac_aJ_{I,a},\qquad
\bigl(T_{\alpha I}^{(n)}\bigr)^2
=\frac12\sum_aJ_{I,a}^2-\sum_aQ_aJ_{0,a},
\qquad \sum_aJ_{I,a}^2\le8nk(n+8k)I.
\]

The coupling term admits an interface-sized bound. In trace-zero weight coordinates for \(SU(n)\), each root has squared length two. The adjoint real representation has one torus rotation plane per positive root, so every weight in its Clifford spin representation is a half-sum of signed positive roots. The Cartan directions contribute only multiplicity. Thus each highest weight \(\mu\) occurring in the slow spin factor satisfies \(|\mu_i|\le(n-1)/2\). The other slow fermions also contribute only multiplicity for these generators.

Only a short tensor argument is needed. Write a highest-weight vector of \(V_\mu\otimes\mathbb C^n\) as \(\sum_i v_i\otimes e_i\) and choose the largest index with \(v_i\ne0\). For every positive matrix unit \(E_{ab}\), \(a<b\), its coefficient equation is \(E_{ab}v_i+\delta_{ai}v_b=0\). The second term vanishes by maximality, so \(v_i\) is a highest vector of \(V_\mu\). The tensor highest weight must be \(\mu+\nu_i\), where \(\nu_i=\epsilon_i-\mathbf1/n\). For the dual, choose the smallest nonzero index and use \(E_{ab}v_i-\delta_{bi}v_a=0\); the highest weight is then \(\mu-\nu_i\). No converse tensor-decomposition rule is needed.

In the physical generator normalization, \(C(\lambda)=\langle\lambda,\lambda+2\rho\rangle\), with \(\rho_i=(n+1-2i)/2\) and \(C({\rm fund})=(n^2-1)/n\). Half the Casimir difference therefore gives the coupling eigenvalues

\[
\frac{C(\mu+\nu_i)-C(\mu)-C({\rm fund})}{2}=\mu_i+1-i,
\qquad
\frac{C(\mu-\nu_i)-C(\mu)-C({\rm fund})}{2}=-\mu_i+i-n.
\]

Both have absolute value at most \(B_n=3(n-1)/2\), on every slow spin summand. On one exterior species \(\Lambda^\ell\mathbb C^n\), the triangle inequality for the sum of fundamental currents gives coupling norm at most \(B_n\ell\). The invariant exterior pairing identifies that species with \(\Lambda^{n-\ell}(\mathbb C^n)^*\), giving also \(B_n(n-\ell)\). The same holds for a dual species. There are \(16k\) species, and their occupations reduce the coupling. Consequently, on the complete correlated slow and fast space,

\[
\left\|\sum_aQ_aJ_{0,a}\right\|
\le B_n\sum_{s=1}^{16k}\min(\ell_s,n-\ell_s)
\le12nk(n-1),
\]
\[
\boxed{\quad
\bigl(T_{\alpha I}^{(n)}\bigr)^2
\le nk(16n+32k-12)I.
\quad}
\tag{16}
\]

At fixed \(I\), the left and right block contributions anticommute: their slow Clifford coefficients anticommute while their fast currents commute. Adding the estimates for \((n,k)=(p,q)\) and \((q,p)\) gives \(\|T_{\alpha I}^{\rm tr}\|^2\le(48N-24)h\). These estimates require neither low particle number nor independent species states.

The normalized relative central color direction has difference \(\sqrt{N/h}\,I_{\mathcal H}\). Hence its current obeys

\[
H_{I,0}=\sqrt{N/h}\,\Gamma^I\otimes I_{\mathcal H},
\quad \|d\Gamma(H_{I,0})\|=8\sqrt{Nh},
\quad \|c_{\alpha,I,0}d\Gamma(H_{I,0})\|^2=32Nh.
\tag{17}
\]

The one-particle gamma matrix has \(8h\) eigenvalues of each sign, and \(c_{\alpha,I,0}^2=1/2\), proving the factors in (17). At this fixed spatial index, the central current commutes with both block-traceless currents. Its slow coefficient anticommutes with theirs. Thus the central term anticommutes with their sum, and the squares add. Hence

\[
\|T_{\alpha I}^{\rm full}\|^2
\le(80N-24)h\le80Nh,
\]
\[
\left\|\sum_{I,a}c_{\alpha,I,a}d\Gamma(H_{I,a})\right\|^2
\le9\sum_I\|T_{\alpha I}^{\rm full}\|^2\le6480Nh.
\tag{18}
\]

Rank-one blocks cause no exception: their traceless contribution is absent, and the corresponding polynomial allowance remains nonnegative. Equations (15), (18), and the physical factor \(1/N\) in (8) give

\[
\frac1{16}\sum_\alpha\mathcal L_\alpha^*\mathcal L_\alpha
\le\frac1N\frac{144(2/3)}{r^2}(6480Nh)I
=622080\frac h{r^2}I,
\tag{19}
\]

which proves (9).

## Coherent child comparison

Let \(H_{{\rm ch},m}\) be the complete flat block-coordinate child Hamiltonian with ambient coefficient \(N\), both child fermion factors, and the free relative center, with the original nonnegative scalar mass. At zero mass its compact-core form is \(16^{-1}\sum_\alpha\|Q_\alpha f\|^2\). Since \(\mathcal U\) acts only on fast fermions and is even,

\[
\mathcal U^*Q_\alpha\mathcal U=Q_\alpha+\mathcal L_\alpha.
\tag{20}
\]

It commutes with the slow superpotential and with the scalar regulator. For every \(0<\theta<1\), the vector inequality \(\|x+y\|^2\ge\theta\|x\|^2-\theta\|y\|^2/(1-\theta)\) gives

\[
\boxed{\quad
q_{H_{{\rm ch},m}}[\mathcal U f]
\ge\theta q_{H_{{\rm ch},m}}[f]
-\frac{\theta}{1-\theta}C_*\frac h{r^2}\|f\|^2.
\quad}
\tag{21}
\]

All child kinetic, quartic, and signed Yukawa terms share the same retained coefficient. No bound of bare kinetic energy by complete child energy is used.

Fix any open Dirichlet domain where \(e\ge rI\). Smooth multiplication by \(\mathcal U\) and its inverse preserves its compact core. Both have the core upper form estimate

\[
q_{H_{{\rm ch},m}}[\mathcal U^{\pm1}f]
\le2q_{H_{{\rm ch},m}}[f]+2C_*\frac h{r^2}\|f\|^2.
\tag{22}
\]

For the inverse, its supercharge correction is the conjugate of \(-\mathcal L_\alpha\), so the same column bound applies. Both maps therefore extend boundedly in the complete child form norm and are inverse to one another there. This proves preservation of the closed form domain and extends (21) by core approximation. Additional spectator variables or invariant domain restrictions do not require a product domain.

On the entire region \(e>0\), smoothness still holds, but there is no fixed positive uniform gap. With \(\rho(B)=\lambda_{\min}e(B)\), the local argument instead gives the core remainder \(C_*h\|\rho^{-1}f\|^2\). The corresponding extension is on the closure in the sum of this weighted norm, the child form norm, and the Hilbert norm. Smoothness alone does not imply preservation of the unweighted form domain as \(\rho\downarrow0\).

## Residual charge

For the residual group \(H=S(U(p)\times U(q))\), its physical cross-Fock action is

\[
\rho_{\rm f}(k)=\det_{\mathcal H}(R_k)^{-8}
\Lambda(I_{16}\otimes R_k),
\qquad R_kZ=k_+Zk_-^{-1}.
\tag{23}
\]

The fixed reference negative space is eight copies of \(\mathcal H\), so its filled determinant character cancels the prefactor in (23). The reference vacuum is exactly residual trivial, including the central \(U(1)\). Covariance of (5) means that multiplication by \(\mathcal U(B)\) intertwines the combined coordinate and fiber action. It does not assert commutation with a fiber generator at a fixed noninvariant background.

The reference excitation representation remains \(\Lambda(8\mathcal H\oplus8\mathcal H^*)\). The completed charge calculation consequently applies without modification:

\[
\boxed{\quad
C_{H,\rm f}\le17N\mathsf n_{\rm ex}
\le\frac{17N}{r}\widetilde F_{\rm ex}.
\quad}
\tag{24}
\]

The derivative and charge bounds apply to the complete Fock space and permit arbitrary slow/fast correlations. They do not remove the live angular operator, supply a bosonic dressing on a common cap, control a global covering, or prove any prescribed thermal limit. The new contribution is an amplitude-independent full-fermion ingredient on every fixed positive ordered-gap domain.
