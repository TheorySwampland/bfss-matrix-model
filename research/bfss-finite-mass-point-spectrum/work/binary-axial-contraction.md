# Axial binary Wick contraction

The seventy-third-batch [complete cubic coefficient calculation](binary-cubic-charge-factorization.md#sea-sign) corrects the ground covariance stated after (4) to $(I-iJ_{\rm col}\otimes\Gamma^e)/2$. Consequently the right side of (11) has a minus sign. The even overlap (9) and contribution (10) are unchanged, so (12) is corrected to $d^{-3}\sum_q\omega_q\bigl(a_{e,q}\xi_{e,q}+\frac12\sum_{r\ne e}a_{r,q}\xi_{r,q}\bigr)$. The old isotropy claim, including that wording in the scope below, is superseded. Its norm bound (13), the static calculation, and all statements leaving the moving Schur contraction open retain their scope. The new note keeps both odd cross terms and the slow denominator before obtaining the complete cubic result.

## Scope

The scalar axial nonmetric column has two useful contracted rank gains. Its moving-vacuum first derivative, combined with the odd Yukawa row, gives a spatially isotropic frozen coefficient bounded by $C\sqrt N d^{-3}\|p_*u\|$. Its static frozen contraction is bounded by $CNM\sqrt N/d^4$. Both are $O(N^{-5/6})$ at the natural singleton separation under the stated kinetic premise. The complete moving Schur contraction remains open.

This is a focused thirty-ninth-batch derivation, pending independent review. [ENTRY.md](../ENTRY.md) was read in full. It uses the [exact physical column](binary-square-column.md), the [actual compression](binary-effective-charge.md), the [finite Schur algebra](binary-schur-algebra.md), and the accepted [exact slice formula](../input/openai/threshold-bound-state/sections/04-fast-analysis.tex). All statements below concern the scalar axial coefficient and its frozen fast inverse. They do not replace the moving joint inverse by a frozen inverse on a neighborhood.

Put $M=N-1$, $K_e=dJ_{\rm col}$, and $T_q=J_{\rm col}\Delta_q$, where $\Delta_q$ is real symmetric and commutes with $J_{\rm col}$. Set

$$
\operatorname{Tr}_{\mathbb R}\Delta_q\Delta_{q'}
=2\omega_q\delta_{qq'},
\qquad
\omega_q=1\text{ on the child},\qquad \omega_c=N.
\tag{1}
$$

The positive center convention has $\Delta_c=\sqrt{N/M}\,I$. Reversing its orientation changes the corresponding linear coefficient but none of the bounds. Write $a_{i,q}=\theta_s^q(\Gamma^iv)$ and let

$$
D_{i,q}=Q\partial_{i,q}\Omega\big|_{\rm ax}.
\tag{2}
$$

Choose the vacuum phase with zero Berry form at the axis. Every first derivative has exactly two total fast excitations. The complete complex Gram, already obtained for the physical principal line in [the velocity calculation](binary-vacuum-correction.md#slow-velocity-gram), is

$$
D_{i,q}^*D_{j,q'}
=\frac{2\omega_q}{d^2}\delta_{ij}\delta_{qq'}I.
\tag{3}
$$

The same derivatives apply to the selected line here. Every line $b=c+t h$ along one slow coordinate is commuting. Along that line the selected fast vacuum is the physical principal vacuum. In particular every diagonal second derivative $Q\partial_h^2\Omega$ also agrees at the axis, up to a tangential phase derivative removed by $Q$. This statement does not identify mixed second derivatives for noncommuting directions.

## Orbit overlap

The longitudinal derivatives are bosonic and the transverse derivatives are fermionic. With $Q_q=I_8\otimes\Delta_q$ on the real bosonic coordinate space,

$$
D_{e,q}=-\frac12{:zQ_qz:}\Omega,
\qquad
D_{r,q}=\frac1{4d}\theta_f^{\mathsf T}
 (\Delta_q\otimes\Gamma^r\Gamma^e)\theta_f\Omega.
\tag{4}
$$

The second formula uses the covariance convention of the physical-column note, $\langle\theta_f\theta_f^{\mathsf T}\rangle=(I+iJ_{\rm col}\otimes\Gamma^e)/2$. It follows by lifting the one-body generator $-(\partial\mathsf J_f)\mathsf J_f/2$ to the Clifford module.

At the axis the even charge column is

$$
C_0\Omega
=-i\sum_{i,q}a_{i,q}D_{i,q}
 +\mathcal B_2\Omega+\mathcal O\Omega,
\tag{5}
$$

where $\mathcal O$ is the orbit multiplier plus its density scalar. Its centered fast part is

$$
\mathcal O\Omega
=-\frac i d\sum_{q,A,B,\nu,\mu}
 (\Delta_q)_{AB}(\Gamma^ev)_\nu
 \theta_{f,\nu}^A\theta_{f,\mu}^B\theta_{s,\mu}^q\Omega
 +\text{its centering scalar}.
\tag{6}
$$

The scalar contributes nothing to the overlap with $D$. Bosonic spatial antisymmetry gives $(\mathcal B_2\Omega)^*D_{i,q}=0$. Boson/fermion orthogonality also gives $(\mathcal O\Omega)^*D_{e,q}=0$.

For completeness, if $Y=\Delta_q\otimes\Gamma^r\Gamma^e$ and $X=\Delta_{q'}\otimes[(\Gamma^ev)e_\mu^{\mathsf T}]$, the connected Clifford contraction in the present vacuum gives

$$
\langle(\theta_f^{\mathsf T}X\theta_f)\Omega,
 (\theta_f^{\mathsf T}Y\theta_f)\Omega\rangle
=\operatorname{Tr}(X^{\mathsf T}Y)
=-2\omega_q\delta_{qq'}(\Gamma^rv)_\mu.
\tag{7}
$$

Terms with one color complex structure have zero color trace; the two-complex-structure term equals the real covariance term because $Y$ anticommutes with $\mathsf J_f$. Thus (7) retains both parts of the fast covariance. Inserting the factors in (4) and (6) yields

$$
(\mathcal O\Omega)^*D_{r,q}
=-\frac{i\omega_q}{2d^2}a_{r,q}.
\tag{8}
$$

Equations (3), (5), and (8) prove the exact overlaps

$$
\boxed{
C_0^*D_{e,q}=\frac{2i\omega_q}{d^2}a_{e,q},
\qquad
C_0^*D_{r,q}=\frac{3i\omega_q}{2d^2}a_{r,q}.
}
\tag{9}
$$

Here and below the vacuum embedding on a retained coefficient is implicit in $C_0$.

## Combined derivative coefficient

Since $E^2=2d$ on the range of every $D_{i,q}$, the moving-vacuum part of the nonmetric even column has the frozen contraction

$$
\sigma_1\left(G_0E^{-2}\left[-i\sum_{i,q}D_{i,q}p_{i,q}\right]\right)(\xi)
=\frac1{d^3}\sum_q\omega_q a_{e,q}\xi_{e,q}
 +\frac3{4d^3}\sum_{r,q}\omega_q a_{r,q}\xi_{r,q}.
\tag{10}
$$

The axial odd Yukawa contraction in [the physical-column calculation](binary-square-column.md#axial-wick-diagnostic) supplies

$$
\sigma_1(G_1E^{-2}Y_zJ)(\xi)
=\frac1{4d^3}\sum_{r,q}\omega_q a_{r,q}\xi_{r,q}.
\tag{11}
$$

Consequently these two actual frozen coefficient contributions combine to the spatially isotropic expression

$$
\boxed{
\sigma_1\left(G_0E^{-2}H_{0,\mathrm{vac.der}}
 +G_1E^{-2}Y_zJ\right)(\xi)
=\frac1{d^3}\sum_{i,q}\omega_q
 \theta_s^q(\Gamma^iv)\xi_{i,q}.
}
\tag{12}
$$

The selected kinetic Clifford identity and $\omega_q^2\le N\omega_q$ imply

$$
\left\|\frac1{d^3}\sum_{i,q}\omega_q a_{i,q}p_{i,q}u\right\|
\le\frac{C\sqrt N}{d^3}\|p_*u\|
=O(N^{-5/6})
\tag{13}
$$

at $d\asymp N^{5/6}$ under $\|p_*u\|\le CN^{7/6}$. Formula (12) is not a claim that these are every first-derivative contribution in the ordered moving Schur expression. In particular it excludes the metric square and the remaining ordered inverse corrections.

## Static nonmetric column

Let $h_{\rm stat}$ be the even square-column coefficient at a zero slow-input derivative jet, with the complete $M_A^2/2$ contribution excluded. At the scalar axis $\mathcal F_b\Omega=0$ and $V_c=0$. Thus

$$
h_{\rm stat}
=Q\left[-\frac12\Delta_b\Omega
 +\frac12\sum_A\{L_A,M_A\}\Omega
 +\left(\frac12\sum_AS_A^2+V_4\right)\Omega\right].
\tag{14}
$$

The derivatives in (14) act before axial restriction. In particular the anticommutator is the nonzero slow-divergence multiplier

$$
\frac12\sum_A\{L_A,M_A\}\Omega
=-\frac N{2d}|z|^2\Omega.
\tag{15}
$$

The pure two-boson, fast-fermion-vacuum part of (14) is exactly

$$
\boxed{
\Pi_{2B,0F}h_{\rm stat}
=\frac{5N}{2d}{:|z|^2:}\Omega.
}
\tag{16}
$$

Indeed the longitudinal and transverse Gaussian Laplacians contribute $-N/(4d)$ and $3N/(2d)$, the divergence contributes $-N/(2d)$, and $V_4$ contributes $7N/(4d)$, all multiplying ${:|z|^2:}\Omega$. These are derivatives of the moving selected section, justified by the pure-coordinate commuting-line observation preceding (4). The orbit square is boson-constant. The fermionic Laplacian has only vacuum and four-fermion components: its horizontal first generator is off-diagonal in the polarization and has zero first derivative along each transverse coordinate line at the axis.

The entire static coefficient, including its slow Clifford dependence, obeys

$$
\boxed{\quad
\|h_{\rm stat}\|_{\mathcal F_s\to\mathcal H_f\otimes\mathcal F_s}
\le\frac{CN\sqrt M}{d^2}.
\quad}
\tag{17}
$$

Here are the connected bounds needed for (17). The centered quadratic polynomial has norm $\|{:|z|^2:}\Omega\|=\sqrt{8M}/d$. The pure four-boson coefficient tensors of $V_4$ have Hilbert–Schmidt norm $O(N)$ for the singleton: write its complex coordinate matrices as $1\times M$ rows in the explicit formula of [the vacuum correction](binary-vacuum-correction.md#scalar-four-boson-column); each of its finitely many spatial terms is a color identity or permutation tensor with Hilbert–Schmidt norm at most $CM$. Gaussian Wick contraction then gives $CN/d^2$. For the longitudinal Gaussian fourth chaos, the coefficient tensor is a fixed multiple of $\sum_qQ_q\otimes Q_q$, whose Hilbert–Schmidt norm squared is

$$
\sum_{q,q'}\bigl(\operatorname{Tr}Q_qQ_{q'}\bigr)^2
=256\sum_q\omega_q^2=O(N^2).
\tag{18}
$$

The identical tensor argument for the transverse fermionic second derivative gives a four-creation norm $CN/d^2$: its first pair matrices have trace Gram proportional to $\delta_{rs}\omega_q$. Projection onto the antisymmetric four-fermion tensor can only decrease its Hilbert–Schmidt norm. Vacuum scalar pieces are removed by $Q$.

For the orbit square, define the color-Dirac matrices $D_\nu=\sum_q\Delta_q\otimes\theta_{s,\nu}^q$. The established [singleton color-Dirac estimate](binary-collective-band.md#color-dirac-estimate) gives $\|D_\nu\|\le C\sqrt N$. The quadratic fast-fermion coefficient of $\sum_AS_A^2$ is, up to fixed signs, the block matrix $(D_\nu D_\mu)_{\nu,\mu}/d^2$ and therefore has norm $CN/d^2$ on color, fixed spin, and slow Clifford space. After subtracting its vacuum compression only its two-creation part acts on $\Omega$. Write this as a creation row, its coefficient matrix, and the vacuum creation column. The column has norm $O(\sqrt M)$; the creation row from one to two excitations has norm $\sqrt2$. Consequently

$$
\left\|Q\frac12\sum_AS_A^2\Omega\right\|
\le\frac{CN\sqrt M}{d^2}.
\tag{19}
$$

This argument works on the entire slow Clifford module and does not impose a separate child-singlet condition.

All of $C_0\Omega$ lies in total excitation two. Using its existing norm $\|C_0\Omega\|\le C\sqrt{NM}/d$, equations (17) and $E^{-2}=(2d)^{-1}$ on that sector imply

$$
\boxed{
\|G_0E^{-2}h_{\rm stat}\|
\le\frac{CNM\sqrt N}{d^4}
=O(N^{-5/6}).
}
\tag{20}
$$

The exact two-boson contribution is even smaller:

$$
G_0E^{-2}\Pi_{2B,0F}h_{\rm stat}
=-\frac{5iN}{d^4}\sum_q
 \operatorname{Tr}_{\mathbb C^M}(\Delta_q)\,a_{e,q}.
\tag{21}
$$

Only the normalized center contributes to (21), and its norm is $O(NM/d^4)=O(N^{-4/3})$. The two-fermion orbit component is retained in the more general bound (20).

## Limitation

The scalar-axis frozen coefficients in (12) and (20) are subtarget. Their Wick contractions use the actual differentiated vacuum and preserve the odd row. They do not control an arbitrary nonlocal joint response: replacing $E^{-2}$ by $(E+QsQ)^{-2}$ can mix fast sectors and correlate the slow coefficients. Extending these rank gains requires an estimate that preserves their contracted color structure under the moving inverse, or a different combined operator identity. The full ordered $GW_\chi HJ$, the off-axis analytic remainder, and the original positive point-spectrum question remain unresolved.
