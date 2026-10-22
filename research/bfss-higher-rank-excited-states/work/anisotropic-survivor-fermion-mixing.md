# Survivor fermion mixing

Date: 2026-10-23. Batch: 079. The intended unit [ENTRY](../ENTRY.md) was read in full. This note concerns the full SU(3) BFSS fermion one-particle matrix evaluated on the accepted symmetric-child survivor. It proves an exact nonzero neutral-to-charged matrix element and convergence of its actual first-order transition integral. It does not assert an all-orders scattering theorem for the 128-dimensional fermion evolution.

## Matrix and projector

Use Hermitian color generators

\[
(T_i)_{jk}=-i\epsilon_{ijk},\qquad
D=\operatorname{diag}(1,-1,0),\qquad
E=\operatorname{diag}(1,1,-2)/\sqrt3,
\]

and the background

\[
X_1=uT_1,\quad X_2=uT_2,\quad X_3=wT_3,
\quad X_4=wD,\quad X_5=eE.
\]

On the complexification of the 128-dimensional real Majorana one-particle space, put

\[
\begin{aligned}
M(t)&=u(t)V+w(t)A+m(t)Q,\\
V&=\Gamma_1\operatorname{ad}T_1+
\Gamma_2\operatorname{ad}T_2,\\
A&=\Gamma_3\operatorname{ad}T_3+
\Gamma_4\operatorname{ad}D,\\
Q&=\Gamma_5\operatorname{ad}E/\sqrt3,
\qquad m=\sqrt3e.
\end{aligned}
\tag{1}
\]

Here \(\operatorname{ad}X(Y)=[X,Y]\), the Clifford matrices are Hermitian, and the color inner product is the Frobenius product. All ranks and multiplicities below refer to this full complexification; treating only one complex cross-block orientation divides the charged multiplicities by two.

Let \(N\) project onto the neutral color space
\(\operatorname{span}\{T_3,D,S_{12},E\}\), where \(S_{12}=E_{12}+E_{21}\), and let \(F=1-N\). Let \(C_0\) project onto the center color direction \(E\). Tensor products with the spinor identity are implicit. Define

\[
P_0=N-\frac18NA^2,\qquad
P_j=P_0-C_0,\qquad
F_c=F-\frac14FA^2,\qquad
P_\sigma=\frac12F_c(1+\sigma Q),\quad \sigma=\pm1.
\tag{2}
\]

These are constant orthogonal projectors. Their ranks are

\[
\operatorname{rank}P_0=32,\quad
\operatorname{rank}P_j=\operatorname{rank}C_0=16,
\quad\operatorname{rank}F_c=32,
\quad\operatorname{rank}P_\sigma=16.
\tag{3}
\]

The identities \(AP_0=AF_c=0\), \(Q^2=F\), and \(QP_\sigma=\sigma P_\sigma\) show that the unperturbed matrix \(M_0=wA+mQ\) vanishes on \(P_0\) and equals \(\sigma m\) on \(P_\sigma\), for arbitrary time dependence of \(w,e\). Thus these particular subspaces have exact unperturbed transport without a moving-eigenvector connection.

## Unperturbed physical branch

In one complex cross-block orientation, the color doublet gives the exact 32-dimensional matrix

\[
M_{\mathrm{cross}}=m\Gamma_5+wA_f,
\qquad A_f=\Gamma_3\sigma_2+\Gamma_4\sigma_3,
\qquad A_f^2=2+2K_f,
\qquad K_f=i\Gamma_3\Gamma_4\sigma_1.
\tag{3a}
\]

The involution \(K_f\) commutes with \(\Gamma_5,A_f\). On its minus eigenspace \(A_f=0\), giving eigenvalues \(\pm m\), each of multiplicity eight. On its plus eigenspace the equation is eight copies of

\[
i\psi'=(m(t)\tau_3+2w(t)\tau_1)\psi.
\tag{3b}
\]

For fixed \(m,w\), this gives \(\pm\sqrt{m^2+4w^2}\), again with multiplicity eight. Formula (3b), rather than just its instantaneous eigenvalues, is the exact transport problem when the child moves.

Filling the 16 negative modes among these 32 complex fermions gives

\[
E_{F,\mathrm{cross}}=-8m-8\sqrt{m^2+4w^2}
=-16m+O(m^{-1}).
\tag{3c}
\]

The residual U(1) charge, with the usual symmetric normal ordering, is \(N_F-16\), so this filling is neutral. The 32 real physical fast bosonic modes contribute \(16m\) at leading order. Restoring \(\hbar\), these terms cancel at order \(\hbar m\); the scalar positive \(\hbar e\) confinement bound cannot be carried into the full BFSS model. This checks the leading physical channel and residual U(1) charge; it does not impose the full interacting Gauss constraint by itself. The [fast Floquet series](anisotropic-survivor-fast-floquet-series.md) treats further frozen-periodic cancellation using the actual two-level transport and the physical bosonic normal modes.

The neutral child contains 48 real Majorana components. Its matrix is \(wA_c\), with spectrum \(0^{16},(2\sqrt2w)^{16},(-2\sqrt2w)^{16}\), while the center contributes 16 further zeros. Since \(A_c\) is constant, its exact transport is \(\exp[-iA_c\int w(t)dt]\). The negative instantaneous branch changes label when \(w\) changes sign. Following an instantaneous ground filling through those crossings therefore requires an additional argument; constant-matrix transport does not automatically perform that exchange.

## Exact coupling

Direct color commutators and Clifford multiplication give

\[
\boxed{
P_0VF_cVP_0=2P_j+3C_0,
\qquad
P_\sigma VP_0VP_\sigma=\frac52P_\sigma.
}
\tag{4}
\]

Separately,

\[
C_0VP_\sigma VC_0=\frac32C_0,
\qquad
P_jVP_\sigma VP_j=P_j,
\qquad
(F-F_c)VP_j=0.
\tag{5}
\]

Consequently \(P_\sigma VP_0\) has rank 16, with all nonzero singular values \(\sqrt{5/2}\). Its restrictions to the center and the child kernel have singular values \(\sqrt{3/2}\) and \(1\), respectively. The combined map \(F_cVP_0\) is invertible between two 32-dimensional spaces, with singular values \(\sqrt2\) and \(\sqrt3\), each of multiplicity 16. No neutral zero-mode direction decouples from both frequency signs.

The full charged projection also obeys

\[
P_0VFVP_0=2P_j+6C_0.
\tag{6}
\]

Thus the instantaneous neutral color subspace is not invariant when \(u\ne0\). This is transfer between color components of the fermion one-particle equation, not a violation of the full Gauss constraint or a statement about a gauge-invariant Fock state.

Equations (2), (4)–(6) were also verified by exact symbolic multiplication in a four-dimensional Clifford representation. Reversing \(\Gamma_5\) supplies the other irreducible representation, and the 16-dimensional BFSS spinor is a direct sum of these representations. Hence the matrix identities hold with the stated full multiplicities. The generators and projectors above specify the calculation completely.

## First-order transport

Keep the actual classical functions \(u,w,e\) fixed, and let \(U_\varepsilon\) solve

\[
i\partial_tU_\varepsilon=(M_0+\varepsilon uV)U_\varepsilon,
\qquad U_\varepsilon(t_0,t_0)=1.
\tag{7}
\]

The parameter \(\varepsilon\) defines a derivative of the fermion transport; it does not rescale the classical survivor. Set

\[
\Phi(t)=\int_{t_0}^t m(s)\,ds,
\qquad
I_\sigma(t)=\int_{t_0}^t u(s)e^{\sigma i\Phi(s)}\,ds.
\tag{8}
\]

Duhamel's formula and the exact constant projectors give

\[
\boxed{
P_\sigma\left.\partial_\varepsilon
U_\varepsilon(t,t_0)\right|_{\varepsilon=0}P_0
=-i e^{-\sigma i\Phi(t)}P_\sigma VP_0 I_\sigma(t).
}
\tag{9}
\]

For real \(u,m\), \(I_- =\overline{I_+}\). Therefore every normalized \(\psi\in\operatorname{ran}P_0\) satisfies

\[
\boxed{
\left\|F_c\left.\partial_\varepsilon
U_\varepsilon(t,t_0)\right|_0\psi\right\|^2
=|I_+(t)|^2\left(2\|P_j\psi\|^2+3\|C_0\psi\|^2\right).
}
\tag{10}
\]

This coefficient is strictly positive whenever \(I_+(t)\ne0\). The issue of accumulated first-order transfer is therefore a concrete scalar oscillatory-integral question, rather than a possible Clifford selection rule.

## Actual survivor integral

The accepted survivor supplies more than values at its sections. Let \([t_n,t_{n+1}]\) be one complete late flight, including its fixed rescaled critical windows, and write \(S_n=\mathcal S_n\). The [stable-flight theorem, (37)](anisotropic-critical-stable-flight.md#actual-action-transfer) gives a uniform prefix bound on the physical action \(J=A/m\). The [critical-window theorem, (22) and (25)](anisotropic-critical-escape-scale.md) gives the same bound inside each fixed window, since its normalized vector remains bounded and \(\kappa_n^4\asymp S_n^2\). Combined with the accepted return values and the [physical flight clock](anisotropic-survivor-section-linearization.md#physical-hitting-time), these imply

\[
\begin{gathered}
m(t)\asymp n,\qquad
0<m'(t)\le CS_n,\qquad
t_{n+1}-t_n\le C/S_n,\\
J(t)\le CS_n^2,\qquad
|u(t)|+\frac{|u'(t)|}{m(t)}
\le C\frac{S_n}{\sqrt n},
\qquad S_n\asymp e^{-2\pi n}.
\end{gathered}
\tag{11}
\]

Here \(A=u'^2+(m^2+2w^2)u^2+u^4/2\). The constants may depend on the chosen fixed critical-window size. Equation (11) is a uniform bound on the actual trajectory, not just on its section samples.

The actual child coordinates from [the stable-flight exact coordinate](anisotropic-critical-stable-flight.md#exact-coordinate) are

\[
w=aC(\theta),\qquad C(\theta)=\operatorname{cn}(\theta\mid1/2),
\qquad
a'=-u^2CC',\qquad
\theta'=2a+\frac{u^2}{a}C^2.
\tag{12}
\]

The energy and (11) keep \(a\) in a fixed positive compact interval and give \(a\to a_H>0\). Define the positive constant

\[
c_0=\frac1{4K}\int_0^{4K}C(\theta)^2\,d\theta,
\qquad K=K(1/2).
\tag{13}
\]

Choose the real odd periodic function \(B\) satisfying

\[
B'=1-C^2/c_0.
\tag{14}
\]

Such a function exists because the right side is even with zero mean. Next choose a real periodic function \(G\), of zero mean, satisfying

\[
G'=\frac14B''+\frac18C^2B.
\tag{15}
\]

The right side of (15) is odd, so it also has zero mean. All these functions and the required derivatives are bounded.

Let

\[
\begin{aligned}
\mathcal L&=\partial_t^2+m^2+2w^2+u^2,\\
q_\sigma(t)&=e^{\sigma i\Phi(t)}f_\sigma(t),\\
f_\sigma(t)&=\frac1{2a(t)^2c_0}
+\frac{B(\theta(t))}{4\sigma i\,a(t)m(t)}
+\frac{G(\theta(t))}{m(t)^2}.
\end{aligned}
\tag{16}
\]

The actual equation is \(\mathcal Lu=0\). To compute the defect of \(q_\sigma\), first hold \(a,m\) fixed and put \(D_0=2a\partial_\theta\). Writing \(b_1=B/(4\sigma ia)\), equations (14)–(15) are exactly

\[
\begin{aligned}
2\sigma i D_0b_1+2a^2C^2\frac1{2a^2c_0}&=1,\\
2\sigma i D_0G+(D_0^2+2a^2C^2)b_1&=0.
\end{aligned}
\tag{17}
\]

These cancel the constant and \(m^{-1}\) defects. Returning to actual derivatives, (12) gives \(a'=O(u^2)\), \(\theta'-2a=O(u^2)\), while \(m''=-6mu^2\). Differentiating (16) twice therefore gives

\[
\mathcal Lq_\sigma=e^{\sigma i\Phi}(1+r_\sigma),
\qquad
|r_\sigma(t)|\le C(n^{-2}+S_n)
\quad(t_n\le t\le t_{n+1}).
\tag{18}
\]

For clarity, the potentially largest feedback terms in this estimate are \(mu^2\), \(|uu'|\), and \(|m'|\). Equation (11) bounds the first two by \(CS_n^2\) and the last by \(CS_n\). The remaining frozen defect is \((D_0^2+2a^2C^2)G/m^2\). Terms containing \(m''\) come with inverse powers of \(m\). Thus (18) does not assume slow pointwise variation of the rapidly oscillating \(u\).

Use the exact Lagrange identity

\[
\frac{d}{dt}\bigl(uq_\sigma'-u'q_\sigma\bigr)
=u e^{\sigma i\Phi}(1+r_\sigma).
\tag{19}
\]

The boundary term tends to zero, since

\[
|uq_\sigma'-u'q_\sigma|
\le C(m|u|+|u'|)\le CS_n\sqrt n.
\tag{20}
\]

Moreover,

\[
\int_{t_n}^{t_{n+1}}|u r_\sigma|\,dt
\le C\left(n^{-5/2}+\frac{S_n}{\sqrt n}\right).
\tag{21}
\]

The right side is summable. Integrating (19) to infinity proves

\[
\boxed{
I_\sigma(\infty)=\int_{t_0}^{\infty}
u(s)e^{\sigma i\Phi(s)}\,ds\quad\text{exists},
\qquad
|I_\sigma(\infty)-I_\sigma(t)|
\le C e(t)^{-3/2}.
}
\tag{22}
\]

The proof is valid through every zero of \(w\); it divides by its positive mean square, not by \(w(t)^2\). It uses the actual child phase, radial drift, and nonlinear \(u^3\) term throughout.

As one useful additional budget, the same bound gives

\[
\int_{t_N}^{\infty}|u(t)|
\,|I_\sigma(\infty)-I_\sigma(t)|\,dt<\infty,
\tag{23}
\]

because the flight contributions are bounded by \(Cn^{-2}\). This is a possible input to a later matrix normal form. It does not control the other neutral or charged matrix blocks by itself.

Equations (9), (22) give convergence of this first derivative of the interaction-picture evolution. The limiting coefficient need not vanish. Its convergence rules out an unbounded leading resonant accumulation in this particular block.

## Instantaneous zero mode

There is a separate exact static fact. On a four-dimensional Clifford representation, the symmetries

\[
J=i\Gamma_1\Gamma_2\operatorname{Ad}
\operatorname{diag}(-1,-1,1),
\qquad
K=i\Gamma_4\Gamma_5(\,\cdot\,)^T
\tag{24}
\]

commute with every coefficient of \(M\), and with each other. Their joint eigenspaces have dimension eight. Every resulting block has determinant

\[
48u^4w^2(2u^2+m^2+4w^2).
\tag{25}
\]

For an explicit finite verification, use

\[
\Gamma=(\sigma_1\otimes1,\sigma_2\otimes1,
\sigma_3\otimes\sigma_3,-\sigma_3\otimes\sigma_2,
\sigma_3\otimes\sigma_1)
\]

and color basis \((D,\sqrt3E,S_{12},S_{13},S_{23},A_{12},A_{13},A_{23})\), where \(A_{ij}=E_{ij}-E_{ji}\). The joint \(J=K=1\) block, in spin-major zero-based indices \((6,7,11,12,21,24,25,26)\), is

\[
\begin{pmatrix}
0&-iw&m+iw&0&iu&0&0&0\\
iw&0&0&m-iw&u&0&0&0\\
m-iw&0&0&iw&0&-u&-3u&iu\\
0&m+iw&-iw&0&0&-iu&3iu&-u\\
-iu&u&0&0&0&0&0&-2iw\\
0&0&-u&iu&0&0&0&-2iw\\
0&0&-u&-iu&0&0&0&0\\
0&0&-iu&-u&2iw&2iw&0&0
\end{pmatrix}.
\tag{25a}
\]

This color basis is not orthonormal, which explains the unequal factors in reciprocal matrix entries; the determinant is basis independent. Direct elimination gives (25), and the other three sign blocks give the same polynomial. All four were checked with exact symbolic arithmetic. Reversing \(\Gamma_5\) changes \(m\) to \(-m\), leaving (25) unchanged. Consequently the full BFSS spinor gives

\[
\boxed{
\det M=\left[48u^4w^2(2u^2+3e^2+4w^2)\right]^{16}.
}
\tag{26}
\]

For real \(u,w\ne0\), no instantaneous zero eigenvalue survives. At \(w=0\), with \(u\ne0\), the nullity is 32, so (26) supplies no uniform spectral gap through child crossings. An instantaneous spectral statement also does not contradict supersymmetry-generated time-dependent solutions of the fermion equation.

## Scope

The actual matrix has a nonvanishing leading neutral-to-charged coupling, with the exact singular values in (4)–(5). For the neutral zero modes and the exact \(\pm m\) charged branch, the actual first-order transition amplitude nevertheless converges, with tail (22). This conclusion uses the survivor estimates rather than replacing \(u(t)\) by an exactly resonant sinusoid.

The unscaled full evolution corresponds to \(\varepsilon=1\). Convergence of its first derivative at \(\varepsilon=0\) does not control the entire Dyson series, the other charged branch, or transport from the remaining neutral modes. Full fermion scattering, preservation of a physical fast Fock vacuum, and the BFSS spectral question remain outside the result proved here.
