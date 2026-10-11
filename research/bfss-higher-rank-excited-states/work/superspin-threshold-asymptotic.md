# Superspin threshold asymptotic

Date: 2026-10-12. Status: new exact-type trial extension and channel asymptotic, pending independent review. The argument uses the existing internal semiclassical lower bound and exact SU(3) superspin exterior threshold. It does not produce an SU(3) eigenstate.

## Result

Let $\kappa^{(k)}$ be arbitrary dominant Spin(9) superspin weights, integral or half-integral, with

$$
\kappa^{(k)}/k\longrightarrow\Lambda,
\qquad \Lambda_3>0.
$$

Then, for either prescribed canonical color-conjugation sign $\chi=\pm1$, the exact positive-spectral-space SU(3) threshold satisfies

$$
\boxed{
\lim_{k\to\infty}k^{-4/3}
\tau^W_{\kappa^{(k)},\chi}
=F(\Lambda_2,\Lambda_3,\Lambda_4).
}
\tag{1}
$$

Here $F$ is the classical internal SU(2) minimum defined in [su2-classical-minimum.md](su2-classical-minimum.md). The thresholds are those of the actual exact superspin/color restrictions in [superspin-exterior-threshold.md](superspin-exterior-threshold.md). The proof first constructs an optimal channel without prescribing its sign, then uses the new [parity-resolved fermion seed construction](superspin-parity-seed.md) to obtain each sign separately. The conclusion also holds for a sign varying with $k$.

One new ingredient is a semiclassically sharp physical half-integral SU(2) trial. A fixed spinor polynomial raises the scalar highest-weight trial by $(1/2,1/2,1/2,1/2)$, while changing its leading energy only by its bounded weight shift. This removes the relative-Clifford spinor used by the ordinary-sector construction, because that Clifford factor has already been consumed in the exact superspin channel. Fixed nontrivial constant fermion seeds separately resolve the integral parity restrictions.

## Spinor multiplier

Use trace-orthonormal SU(2) colors $a=1,2,3$, real symmetric spatial gamma matrices, and the fixed normalized coordinate-independent Spin(9)$\times$SU(2) singlet $s$ used in [su2-semiclassical-trial.md](su2-semiclassical-trial.md). Define

$$
O_\alpha(Y)=\sum_{I,a,\beta}
Y_I^a\gamma^I_{\alpha\beta}\theta_\beta^a,
\qquad S_v(Y)=O_v(Y)s.
\tag{2}
$$

Choose the unit complex parameter $v$ so that $S_v$ is the highest component of the spinor representation. The construction in [low-rank-superspin-channel.md](low-rank-superspin-channel.md) already proves covariance and nonvanishing. The following exact norms give the additional energy control.

Gauge and Spin(9) invariance imply

$$
\langle s,\theta_\alpha^a\theta_\beta^b s\rangle
=\frac12\delta_{ab}\delta_{\alpha\beta}.
\tag{3}
$$

Indeed, gauge invariance makes the color tensor proportional to $\delta_{ab}$. The real irreducible Spin(9) spinor has scalar complex commutant, so its invariant bilinear tensor is proportional to $\delta_{\alpha\beta}$. The canonical anticommutator fixes the factor $1/2$.

For every real $Y$ and Hermitian-unit complex $v$, the Clifford identity $(\gamma\cdot Y^a)^2=|Y^a|^2I$ then gives

$$
\boxed{
\|S_v(Y)\|^2=\frac12|Y|^2,
\qquad
\sum_{I,a}\|\partial_{Ia}S_v(Y)\|^2=\frac{27}{2}.
}
\tag{4}
$$

In particular this polynomial is nonzero at every nonzero configuration. No possible zero of its highest component at a preferred angular maximum has to be excluded separately. Its degree is one, and it is gauge invariant as a spinor-valued function.

## Half-integral internal trial

Let $m^{(k)}=(m_1,m_2,m_3)$ be dominant nonnegative integral triples with all three entries congruent modulo two, and $m^{(k)}/k\to u$. Use the scalar highest polynomial

$$
P_m=\Delta_1^{(m_1-m_2)/2}
\Delta_2^{(m_2-m_3)/2}D^{m_3}
$$

and the invariant amplitude $A_k$ from [the established trial construction](su2-semiclassical-trial.md). Set

$$
f_k=A_kP_{m^{(k)}},
\qquad \Phi_k=f_kS_v.
\tag{5}
$$

This is a physical highest vector of exact type

$$
\mu^{(k)}=(m_1+\tfrac12,m_2+\tfrac12,m_3+\tfrac12,\tfrac12).
\tag{6}
$$

Fix a strict positive target shape $q^*$. The support of $A_k$ stays in a fixed compact regular shape set, so $|Y|$ is bounded above and bounded away from zero there. Multiplying its norm density by $|Y|^2/2$ preserves the established exponential shape concentration at $q^*$. Thus

$$
\frac{\|\Phi_k\|^2}{\|f_k\|^2}
\longrightarrow\frac12\sum_iq_i^*.
\tag{7}
$$

Here is the kinetic estimate, including the multiplier derivatives. If $P$ is harmonic homogeneous of degree $p$ and $A$ is real and compactly supported, integration of $\operatorname{div}(|Y|^2A^2\operatorname{Re}(\bar P\nabla P))$ gives the exact identity

$$
\int |Y|^2|\nabla(AP)|^2
=\int |Y|^2|P|^2|\nabla A|^2
-2p\int|AP|^2.
\tag{8}
$$

The correction is $O(k)\|f_k\|^2$ for the present polynomial degrees. By (4), the part of $\|\nabla\Phi_k\|^2$ in which derivatives hit only $f_k$ is half the left side of (8). The part in which they hit only $S_v$ is $(27/2)\|f_k\|^2$. Cauchy--Schwarz bounds the cross term by

$$
2\left(\frac12\int |Y|^2|\nabla f_k|^2\right)^{1/2}
\left(\frac{27}{2}\|f_k\|^2\right)^{1/2}
=O(k)\|f_k\|^2.
\tag{9}
$$

The established scalar estimates give the last equality. Dividing (8)--(9) by the norm (7), using shape concentration and the explicit logarithmic derivative of $A_k$, therefore yields

$$
\lim_k\frac{\|\nabla\Phi_k\|^2}
{2k^2\|\Phi_k\|^2}
=\frac12\sum_i\frac{u_i^2}{q_i^*}.
\tag{10}
$$

The quartic expectation converges to $\sum_{i<j}q_i^*q_j^*$ by the same concentration. After physical dilation $X=k^{1/3}Y$, the fermion term is smaller than $k^{4/3}$ by a factor $1/k$, since its matrix norm is bounded on the fixed scaled support. Thus, after normalization and dilation,

$$
\limsup_k\frac{e_2(\mu^{(k)})}{k^{4/3}}
\le F(u_1,u_2,u_3).
\tag{11}
$$

Taking the infimum over strict positive ordered $q^*$ proves (11), including repeated limiting weights and $u_3=0$ by the same positive approximation used in the scalar trial. If $u_2>0$, the established internal lower bound gives equality, and the accepted compact-sector result ensures an actual positive internal eigenvalue for sufficiently large $k$.

## Fixed fermion shift

A useful companion observation needs no polynomial multiplier estimate. Let $t$ be any nonzero coordinate-independent gauge singlet that is a Spin(9) highest vector of fixed weight $\eta$. Then

$$
A_kP_{m^{(k)}}t
$$

has exact type $(m_1,m_2,m_3,0)+\eta$. Its norm is $\|t\|$ times the scalar norm, its kinetic energy uses the unchanged harmonic identity, and its Yukawa term is subleading on the fixed scaled support. Consequently

$$
\limsup_k k^{-4/3}
e_2\bigl((m_1,m_2,m_3,0)+\eta\bigr)
\le F(u_1,u_2,u_3).
\tag{12}
$$

This applies whenever the displayed weight is dominant, as it is for a product of the two highest vectors. The fixed shift does not change the limiting three rows. A claimed application must still establish the existence of the specified constant gauge-singlet seed; the observation does not manufacture arbitrary fermion representations.

## Channel construction

For each target $\kappa$, let $\delta=0$ if it is integral and $\delta=1/2$ if it is half-integral. Put

$$
\begin{aligned}
b&=\kappa_3-\delta,\\
a&=\min\{n\in\mathbb Z:n\ge\kappa_2-\delta, n\equiv b\pmod2\},\\
c&=\min\{n\in\mathbb Z:n\ge\kappa_4-\delta, n\equiv b\pmod2\}.
\end{aligned}
\tag{13}
$$

These integers obey $a\ge b\ge c\ge0$. The scalar construction for $\delta=0$ and (6) for $\delta=1/2$ realize the physical internal type

$$
\mu=(a+\delta,b+\delta,c+\delta,\delta).
$$

Both $\mu$ and $\kappa$ restrict to the Spin(8) constituent

$$
\nu=(\kappa_2,\kappa_3,\kappa_4,\delta).
\tag{14}
$$

All interlacing inequalities follow directly from (13). Frobenius reciprocity gives an occurrence of $V_\kappa$ in $V_\mu\otimes L^2(S^8)$, hence in some scalar harmonic degree $\ell$. Exact channel recoupling removes the active relative Clifford factor, so

$$
\min_{\chi=\pm1}\tau^W_{\kappa,\chi}\le e_2(\mu).
\tag{15}
$$

The first three entries of $\mu$ differ from $(\kappa_2,\kappa_3,\kappa_4)$ by at most one, and its fourth entry is bounded. The scalar upper bound and (11) prove the upper limit for the minimum of the two signs, including sequences alternating between integral and half-integral weights.

For the lower limit, the [internal semiclassical lower-bound argument](su2-semiclassical-lower.md#minimum-over-allowed-channels) already applies to either conjugation sign: every admitted internal type obeys $\mu_i\ge\kappa_{i+1}$ for $i=1,2,3$. An almost-minimizing finite-energy channel sequence has bounded scaled first row, a subsequential limiting fourth row zero, and limiting energy at least $F(\Lambda_2,\Lambda_3,\Lambda_4)$. Taking the minimum of the two signs does not alter this argument. This proves the min-sign version of (1) and the lower bound for each sign separately.

## Prescribed conjugation

The [parity seed note](superspin-parity-seed.md) proves the missing representation construction, including explicit rounded weights and an exact finite character certificate. It uses the following three cases.

* For integral $\kappa_4\ge1$, a constant gauge-singlet fermion highest vector of weight $(2,1,1,1)$ multiplies a scalar $P_{(a,b,c)}$ to give $\mu=(a+2,b+1,c+1,1)$. The rounded integers obey $b=\kappa_3-1$, and both $\mu$ and $\kappa$ contain the Spin(8) types $(\kappa_2,\kappa_3,\kappa_4,\pm1)$. One such internal type supplies both conjugation signs.
* For integral $\kappa_4=0$, the scalar fermion seed gives a near-optimal internal type with harmonic parity $\chi_0=(-1)^{\kappa_1+\kappa_2}$. A constant gauge-singlet seed of weight $(3,1,0,0)$ gives a second near-optimal type with parity $-\chi_0$. In each case the three scalar polynomial rows have the required common parity and differ from the desired dropped rows only by bounded amounts.
* For half-integral $\kappa$, the construction (13)--(14) contains both common Spin(8) types $(\kappa_2,\kappa_3,\kappa_4,\pm1/2)$. The same internal type supplies both signs.

The first case needs a real constant-seed existence statement: the gauge-invariant 48-fermion module contains $(2,1,1,1)$ and $(3,1,0,0)$ once each. The cited note derives these multiplicities from its finite torus character, supplies a runnable integer certificate, and identifies the same rows in the primary character calculation. The smaller four-form seed $(1,1,1,1)$ is absent and is not used.

For clarity, the mechanism behind the two nonzero-fourth-coordinate cases is exact antipodal pairing. Under Frobenius reciprocity, the harmonic multiplicity space is $\operatorname{Hom}_{\operatorname{Spin}(8)}(V_\kappa,V_\mu)$. A half-turn taking the relative north pole to the south pole exchanges its one-dimensional summands labeled by $\nu_4$ and $-\nu_4$. The induced antipodal operator squares to one because source and target have the same central character, even when the half-turn lift itself squares to $-1$. Thus the exchanged pair has one eigenline of each sign. For integral fourth-row-zero weights, the tensor parity relation $(-1)^\ell=(-1)^{|\kappa|+|\mu|}$ determines the two opposite signs instead. These are parity-resolved statements; ungraded common branching alone would not prove them.

For every case and either chosen sign, the resulting internal weight satisfies

$$
\mu^{(k)}=(\kappa_2^{(k)},\kappa_3^{(k)},\kappa_4^{(k)},0)+O(1).
$$

Equation (12) gives the upper energy estimate for the constant-seed cases, and (11) gives it for the linear spinor case. Therefore

$$
\limsup_k k^{-4/3}\tau^W_{\kappa^{(k)},\chi}
\le F(\Lambda_2,\Lambda_3,\Lambda_4)
$$

for each sign. Subsequence selection over the finitely many cases covers arbitrary changes of parity and fourth-row type along the sequence. The already proved lower limit completes (1). The exact exterior theorem applies for all sufficiently large $k$, since $\kappa_3^{(k)}>2$ eventually.

## Consequence and boundary

Every exact positive-superspin subthreshold eigenstate sequence with $\kappa^{(k)}/k\to\Lambda$ and $\Lambda_3>0$, in either conjugation sign, now satisfies the explicit energy hypothesis of [high-spin-eigenstate-escape.md](high-spin-eigenstate-escape.md). Consequently its norm in every ball $|X|\le Rk^{1/3}$ is $O(k^{-\infty})$ for each fixed $R$. The additional energy hypothesis is automatic for these subthreshold sequences.

Equation (1) gives the leading threshold coefficient with every requested compact label retained. It supplies no subleading binding sign, no rate for the threshold error, and no positive SU(3) eigenvalue. The original every-fixed-rank point-spectrum assertion remains unresolved.
