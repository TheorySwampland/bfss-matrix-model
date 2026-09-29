# Block fermion dressing

This note constructs a smooth equivariant dressing of the complete cross fermion space for two separated blocks. It fixes the fast vacuum, proves an all-state scalar bound for the internal derivative of the dressing, and controls the residual gauge Casimir by the fast excitation energy. The complete [entry](../ENTRY.md), [problem](../input/problem.md), [quadratic comparison](block-normal-quadratic.md), and [canonical heat comparison](two-block-canonical-heat.md) fix the conventions and scope.

The result is a fermion ingredient for a Gauss-penalized physical heat comparison. It does not by itself provide the bosonic dressing, a physical tube cover, or a full singlet heat bound.

## Operator and statement

Write \(N=n_1+n_2\), \(d=N^2-1\), \(h=n_1n_2\), and

\[
\mathcal W=\operatorname{Hom}(\mathbb C^{n_2},\mathbb C^{n_1}),
\qquad
\mathcal V=\mathbb C^{16}\otimes\mathcal W.
\]

The letter \(h\) denotes the color dimension in this note; the one-particle Hamiltonian is denoted by \(\mathsf h\). Fix a nonzero relative center vector \(\Delta=c_1-c_2\), put \(r_0=|\Delta|\), and suppose

\[
\max_I\|A_I\|_{\rm op}\le a\le r_0/64.
\tag{1}
\]

Each block of \(A_I\) is traceless. Define

\[
\begin{aligned}
D_I Z&=\Delta_I Z+A_I^1Z-ZA_I^2,\\
\mathsf h&=\sum_I\Gamma_I\otimes D_I,
&
\mathsf h_0&=\Gamma\cdot\Delta\otimes1_{\mathcal W},\\
g&=r_0-18a\ge\frac{23}{32}r_0.
\end{aligned}
\tag{2}
\]

The cross fermion Fock space is \(\mathcal F=\Lambda\mathcal V\). Its Hamiltonian is \(d\Gamma(\mathsf h)\); \(\operatorname{Tr}\mathsf h=0\), so this also agrees with normal ordering relative to half filling. Let \(F_{\rm exc}=d\Gamma(\mathsf h)-E_f\), where \(E_f\) is the filled-negative-band energy.

There is a smooth unitary \(U(\Delta,A)\) on \(\mathcal V\), with \(U(\Delta,0)=1\), that maps the negative spectral subspace of \(\mathsf h_0\) onto that of \(\mathsf h\). Its Fock lift \(\mathcal U=\Gamma(U)\) is equivariant under
\(H=S(U(n_1)\times U(n_2))\). In the fixed reference polarization,

\[
\widetilde F_{\rm exc}
:=\mathcal U^*F_{\rm exc}\mathcal U
\ge g\,\mathsf n_{\rm ex},
\tag{3}
\]

where \(\mathsf n_{\rm ex}\) counts the \(16h\) particle and hole excitation modes.

Use a fixed Hilbert–Schmidt orthonormal basis of all block-traceless internal coordinates, indexed by \(i\). Set

\[
\mathcal K_i=\mathcal U^*\partial_i\mathcal U,
\qquad
\mathcal L_\alpha
=-\frac{i}{\sqrt N}\sum_i c_{\alpha i}\mathcal K_i,
\tag{4}
\]

where the internal Clifford coefficients obey
\(\{c_{\alpha i},c_{\alpha j}\}=\delta_{ij}\). Then, on the complete internal and cross fermion space,

\[
\boxed{
\frac1{16}\sum_{\alpha=1}^{16}\mathcal L_\alpha^*\mathcal L_\alpha
\le\frac{56160d}{g^2}
<\frac{110000d}{r_0^2}.
}
\tag{5}
\]

No fast ground-state projection occurs in (3) or (5).

Let \(Q_{{\rm f},a}\) be the fixed residual gauge generators on the reference cross Fock space, in an orthonormal basis of the residual Lie algebra. The reference vacuum is \(H\)-trivial, and

\[
\boxed{
C_{H,{\rm f}}:=\sum_aQ_{{\rm f},a}^2
\le17N\,\mathsf n_{\rm ex}
\le\frac{17N}{g}\widetilde F_{\rm exc}.
}
\tag{6}
\]

These are bounds on every excitation sector.

## Direct rotation

Put \(S=\operatorname{sgn}\mathsf h\), \(S_0=\operatorname{sgn}\mathsf h_0\), and \(P=(1-S)/2\), \(P_0=(1-S_0)/2\). Since

\[
\|\mathsf h-\mathsf h_0\|
\le\sum_I(\|A_I^1\|+\|A_I^2\|)
\le18a,
\]

the spectrum of \(\mathsf h\) avoids \((-g,g)\). Its negative rank is \(8h\), constant along the segment from \(0\) to \(A\). A Sylvester equation gives the useful projection estimate

\[
\|P-P_0\|
\le\frac{18a}{r_0+g}
\le\frac9{55}.
\tag{7}
\]

For example, \(T=(1-P)P_0\) satisfies
\(\mathsf h_+T+r_0T=(1-P)(\mathsf h-\mathsf h_0)P_0\), so
\(\|T\|\le18a/(r_0+g)\). The opposite off-diagonal projection has the same bound, and the norm of the projection difference is the maximum of these two norms.

Define the principal direct rotation by

\[
U=(SS_0)^{1/2}.
\tag{8}
\]

Equation (7) keeps its defining spectrum away from the negative real axis. It is smooth for all center directions and all \(A\) in (1), and
\(US_0U^*=S\). Its eigenangles have absolute value at most
\(\arcsin(9/55)<1/6\). In particular, all eigenangles of its adjoint action on one-particle matrices have absolute value less than \(1/3\).

The construction uses only spectral calculus and the block-scalar center. Consequently, for the rectangular color representation \(R_kZ=k_1Zk_2^{-1}\),

\[
U(\Delta,kAk^{-1})
=(1_{16}\otimes R_k)\,U(\Delta,A)\,
(1_{16}\otimes R_k)^*.
\tag{9}
\]

It is unnecessary to choose individual eigenvectors, eigenvalue orderings, or a local spin frame.

## Fourier control of the derivative

The following argument controls the second-quantized derivative without assuming that \(\Gamma(U)\) is close to the identity. Its distance from the identity need not be small uniformly in rank.

For an internal direction \(i\), write
\(H_i=\partial_i\mathsf h\) and
\(G_i=[\partial_iP,P]\).
In an eigenbasis of \(\mathsf h\),

\[
(G_i)_{ab}
=-\frac{(p_a-p_b)^2}{\lambda_a-\lambda_b}(H_i)_{ab}.
\tag{10}
\]

Let \(f(s)=s\) for \(|s|\le1\), and \(f(s)=1/s\) for \(|s|\ge1\). With the convention

\[
\widehat f(t)=\frac1{2\pi}\int_{\mathbb R}f(s)e^{-its}\,ds,
\qquad
f(s)=\int_{\mathbb R}\widehat f(t)e^{its}\,dt,
\]

Plancherel and Cauchy–Schwarz give

\[
\|f\|_2^2=\|f'\|_2^2=\frac83,
\qquad
\|\widehat f\|_1
\le\left(\frac{\|f\|_2^2+\|f'\|_2^2}{2}\right)^{1/2}
=\sqrt{\frac83}.
\tag{11}
\]

The transform is initially understood in \(L^2\); the last estimate makes the inverse transform absolutely convergent. Define
\(f_g(s)=(2g)^{-1}f(s/(2g))\).
Then \(f_g(s)=1/s\) for \(|s|\ge2g\) and
\(\|\widehat f_g\|_1\le\sqrt{2/3}/g\). Equation (10) becomes

\[
G_i
=-\int_{\mathbb R}\widehat f_g(t)\,
e^{it\mathsf h}\frac{H_i-SH_iS}{2}e^{-it\mathsf h}\,dt.
\tag{12}
\]

Every map inside this integral is a linear combination of unitary conjugations common to all internal indices \(i\). Its total coefficient variation is at most \(\sqrt{2/3}/g\).

For the right logarithmic derivative \(a_i=(\partial_iU)U^*\), differentiating \(U^2=SS_0\) at fixed center gives

\[
(1+\operatorname{Ad}_U)a_i
=(\partial_iS)S=2G_i.
\tag{13}
\]

Here \(S_0\) is independent of the internal coordinates. To invert (13), let \(\chi\) be the even periodic Lipschitz cutoff equal to one for \(|\theta|\le\pi/4\), decreasing linearly to zero by \(|\theta|=\pi/2\), and zero thereafter on \([-\pi,\pi]\). Put

\[
m(\theta)=1-i\chi(\theta)\tan(\theta/2)
=\sum_{n\in\mathbb Z}m_ne^{in\theta}.
\]

On the relevant adjoint spectrum, \(m(\theta)=2/(1+e^{i\theta})\). The periodic \(H^1\) estimate gives

\[
\begin{aligned}
\sum_n|m_n|
&\le
\left[
\pi\coth\pi\,
\frac1{2\pi}\int_{-\pi}^{\pi}(|m|^2+|m'|^2)\,d\theta
\right]^{1/2}\\
&\le
\left[
\pi\coth\pi
\left(\frac32+\frac12(1+4/\pi)^2\right)
\right]^{1/2}
<4.
\end{aligned}
\tag{14}
\]

Thus

\[
a_i=\sum_{n\in\mathbb Z}m_n U^nG_iU^{-n}.
\tag{15}
\]

Combining (12) and (15), \(a_i\) is a common linear combination of unitary conjugates of \(H_i\), with total coefficient variation bounded by

\[
\mathfrak c=\frac{4\sqrt{2/3}}g.
\tag{16}
\]

Second quantization preserves these conjugation identities:
\(d\Gamma(VHV^*)=\Gamma(V)d\Gamma(H)\Gamma(V)^*\).
All such fast unitaries commute with the internal Clifford coefficients. Therefore any operator-norm bound for
\(\sum_i c_{\alpha i}d\Gamma(H_i)\) transfers to
\(\sum_i c_{\alpha i}d\Gamma(a_i)\), multiplied by \(\mathfrak c\). A final common conjugation by \(\mathcal U\) gives the same bound for \(\sum_i c_{\alpha i}\mathcal K_i\).

This transfer, rather than a small-norm estimate on \(\Gamma(U)-1\), is what keeps the bound independent of rank.

## Bare Clifford and color estimate

We prove

\[
\left\|\sum_i c_{\alpha i}d\Gamma(H_i)\right\|^2
\le5265Nd
\qquad(\alpha=1,\ldots,16).
\tag{17}
\]

First recall an elementary exterior-Fock Casimir bound. For \(l\) copies of the fundamental representation of \(SU(n)\), or of its dual, every irreducible summand of
\(\Lambda(\mathbb C^n\otimes\mathbb C^l)\) has highest weight \(\lambda\) represented by occupations \(0\le z_j\le l\), after subtracting their mean. In the normalization \(\operatorname{Tr}(t_at_b)=\delta_{ab}\),

\[
\|\lambda\|^2\le\frac{nl^2}{4},
\qquad
2\langle\lambda,\rho\rangle\le\frac{ln^2}{4},
\qquad
C_2(\lambda)\le\frac{nl(n+l)}4.
\tag{18}
\]

The first inequality is the variance bound for a variable in an interval of length \(l\). For the second, use
\(\rho_j=(n+1-2j)/2\), subtract the midpoint \(l/2\) from every \(z_j\), and use
\(\sum_j|\rho_j|\le n^2/4\).

Fix a spatial index \(I\) and one block of size \(n\), with partner size \(k\). Write

\[
J_{I,a}=d\Gamma(\Gamma_I\otimes R_a),
\qquad
J_{0,a}=d\Gamma(1_{16}\otimes R_a),
\qquad
T_{\alpha I}=\sum_a c_{\alpha,I,a}J_{I,a}.
\]

For this block, \(R_a\) is the fundamental color action with multiplicity \(k\), or its dual. Diagonalizing \(\Gamma_I\) splits its spin factor into eight positive and eight negative eigenvectors, so \(J_I=J_+-J_-\), with \(8k\) fundamental species in each sector. Equation (18), and the quadratic row inequality, imply

\[
\sum_aJ_{I,a}^2
\le4\frac{n(8k)(n+8k)}4
\le64Nnk,
\qquad
\sum_aJ_{0,a}^2
\le\frac{n(16k)(n+16k)}4
\le64Nnk.
\tag{19}
\]

The coefficients \(c_{\alpha,I,a}\), with fixed \(\alpha,I\), are one adjoint Majorana species. Let \(Q_a\) be its color generator. The spin representation of the real adjoint representation has highest weight bounded by \(\rho\), so

\[
\sum_aQ_a^2\le3\|\rho\|^2
=\frac{n(n^2-1)}4.
\tag{20}
\]

To see the stated highest-weight bound directly, the nonzero weights of the complexified adjoint representation are the root pairs \(\pm\gamma\). Spin weights are half-sums of one signed member from every positive-root pair. Their dominant highest weights are bounded by the sum of the positive roots divided by two, namely \(\rho\). Zero weights only add multiplicity.

The CAR and \([J_{I,a},J_{I,b}]=if_{abc}J_{0,c}\) give exactly

\[
T_{\alpha I}^2
=\frac12\sum_aJ_{I,a}^2-\sum_aQ_aJ_{0,a}
\le64Nnk+\frac{n(n^2-1)}8.
\tag{21}
\]

The inequality follows from
\(-Q\cdot J_0\le(\sum Q_a^2+\sum J_{0,a}^2)/2\).
The internal and cross fermion factors commute here because all \(J\)'s are even.

The two block contributions to \(T_{\alpha I}\) anticommute: their internal Majoranas anticommute, and their left and right color currents commute. Therefore their squares add, giving

\[
\|T_{\alpha I}^{\rm total}\|^2
\le128Nh+
\frac{n_1(n_1^2-1)+n_2(n_2^2-1)}8
\le65Nd.
\tag{22}
\]

In the last step, \(2h\le d\) and
\(\sum_sn_s(n_s^2-1)\le Nd\).
Finally, summing the nine spatial terms by Cauchy–Schwarz gives
\(9\cdot9\cdot65Nd=5265Nd\), which proves (17).

Combining (16) and (17) in (4) proves

\[
\frac1{16}\sum_\alpha\mathcal L_\alpha^*\mathcal L_\alpha
\le\frac1N\,\frac{32}{3g^2}\,5265Nd
=\frac{56160d}{g^2}.
\]

Since \(g\ge23r_0/32\), this is less than \(110000d/r_0^2\), completing the proof of (5).

## Balanced vacuum and residual charge

The physical action of \(k\in H\) on the complex cross fermions is the normal-ordered lift

\[
\rho_{\rm f}(k)
=\det_{\mathcal W}(R_k)^{-8}
\Lambda(1_{16}\otimes R_k).
\tag{23}
\]

The integer power makes (23) globally well defined on the residual group. Filling the negative subspace of \(\mathsf h_0\) fills eight copies of \(\mathcal W\), so that line transforms by \(\det_{\mathcal W}(R_k)^8\). The prefactor in (23) cancels this character exactly. In particular, the reference fast vacuum is trivial under both semisimple block factors and the relative \(U(1)\).

Equation (9) implies that multiplication by \(\mathcal U(\Delta,A)\) intertwines the complete residual action on sections, including conjugation of the internal coordinate \(A\). This is the relevant equivariance statement: conjugating the fiber generator alone at fixed \(A\) would omit the derivative of the dressing along the gauge orbit.

Relative to the filled reference vacuum, the excitation representation is

\[
\Lambda\bigl(8\mathcal W\oplus8\mathcal W^*\bigr).
\tag{24}
\]

Diagonalizing the dressed one-particle Hamiltonian within its two fixed polarization sectors proves (3).

We now prove (6) sector by sector. On the sector with \(p\) excitations, consider a block \(SU(n)\) with partner \(k\). Its weights arise from signed occupations
\(-8k\le z_j\le8k\), with \(\sum_j|z_j|\le p\), followed by subtracting the mean. Thus every highest weight \(\lambda\) in that sector satisfies

\[
\|\lambda\|^2
\le\sum_jz_j^2\le8kp,
\qquad
2\langle\lambda,\rho\rangle
\le(n-1)p.
\tag{25}
\]

Both semisimple blocks together contribute at most \((9N-2)p\).

The unit Hilbert–Schmidt relative central generator has the form
\(\operatorname{diag}(u1_{n_1},v1_{n_2})\), where
\(n_1u+n_2v=0\) and \(n_1u^2+n_2v^2=1\). Its cross charge has magnitude

\[
|u-v|=\sqrt{\frac Nh}.
\]

If \(p_+\) and \(p_-\) are the particle and hole counts, its square is
\((N/h)(p_+-p_-)^2\). There are \(8h\) modes of each sign, so
\(|p_+-p_-|\le8h\) and \(|p_+-p_-|\le p\). The central square is consequently at most \(8Np\). Adding the semisimple estimate yields
\(C_{H,{\rm f}}\le(17N-2)p\le17Np\), as asserted.

In particular, a penalty of the form

\[
\frac{\kappa}{Nr^2}C_{H,{\rm f}}
\le\frac{17\kappa}{g r^2}\widetilde F_{\rm exc}
\tag{26}
\]

can be absorbed by the fast gap at order \(r^{-3}\) when \(g\) is comparable to \(r\). There is no vacuum Casimir remainder in this estimate.

## Coherent internal consequence and domain

Let \(H_{{\rm int},m}^{\rm can}\) be the complete canonical internal Hamiltonian with ambient coupling \(1/N\). At fixed center, conjugation by \(\mathcal U(A)\) introduces precisely the connection \(\mathcal K_i\) in (4). This connection is pure gauge on the entire internal cone. The unitary commutes with the internal Clifford coefficients, the internal superpotential, and the scalar mass. Comparing the complete transformed supercharges gives, on the smooth compact Dirichlet core,

\[
\boxed{
\mathcal U^*H_{{\rm int},m}^{\rm can}\mathcal U
\ge\frac12H_{{\rm int},m}^{\rm can}
-\frac{110000d}{r_0^2}.
}
\tag{27}
\]

Indeed, \(\|Q+\mathcal L\|^2\ge\frac12\|Q\|^2-\|\mathcal L\|^2\), summed over the sixteen supercharges, gives (27) using (5). The nonnegative internal mass permits the same factor \(1/2\). No signed fraction of the internal Yukawa term is estimated separately, and no curvature correction is introduced by this full-unitary conjugation.

The fast Fock space is finite dimensional. On compact parameter patches the dressing and its derivatives are smooth bounded matrices; (5) supplies a uniform internal derivative bound on the cone. Thus multiplication by the dressing preserves the internal Dirichlet form domains, and the compact-core estimates extend by closure. Center derivatives are not estimated in this note; they may be retained as a unitary center connection in a subsequent comparison.

The construction is global in the nonzero center vector, since (8) requires no spin frame. The reference filled line can also be given a smooth global section: the stabilizer \(\operatorname{Spin}(8)\) of a center direction acts with determinant one on the eight-dimensional negative spin subspace, so its determinant line is trivial. Only the internal derivative estimates are needed for (5) and (27).

The [complete independent review](block-fermion-dressing-review.md) passed all twenty-seven equations, including the character cancellation, both Fourier filters, the Clifford–Casimir estimate, the excitation-charge bound, and the coherent internal consequence. Two further independent full-source audits reached the same verdict.
