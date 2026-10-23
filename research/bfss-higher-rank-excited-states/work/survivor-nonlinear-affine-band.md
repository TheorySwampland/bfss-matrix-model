# Survivor nonlinear affine band

Date: 2026-10-23. Batch: 085. The [entry](../ENTRY.md) was read in full. This note realizes the first Yukawa dressing as the graph of an actual spectral subspace of the complete nonlinear affine normal fiber. The [variance calculation](survivor-normal-yukawa-variance.md) supplies the coefficient; its prior scalar-point provenance is retained there. No coefficient is recomputed here.

The fiber keeps all quartic and Yukawa terms on the fixed transverse affine plane, all 32 real normal coordinates and the full neutral Clifford factor. Its low spectral band has exactly the neutral multiplicity, bounded width, and a gap of order the binary separation. The result is not a statement about the full physical gauge-slice Hamiltonian, a moving tube, or the exponentially long odd-resonance window. No superadiabatic evolution theorem is claimed.

## Exact affine fiber

Use the trace normalization of the variance note. Fix

$$
X_5=eE,\qquad m=\sqrt3e>0,\qquad
X_I=B_I+Y_I\quad(I\ne5),\qquad Y_5=B_5=0,
\tag{1}
$$

where $B_I\in\mathfrak{su}(2)$, $Y_I\in\mathfrak f$, and $\mathfrak f$ is the four-dimensional real off-block color space. Assume $|B|\le K$ with fixed $K$. In particular this includes $B_3=wT_3$, $B_4=wD$ on the prescribed bounded child orbit. The Hilbert space is

$$
\mathscr H=L^2(\mathbb R^{32}_Y)\otimes F_{\mathrm f}\otimes F_{\mathrm n},
\qquad \dim F_{\mathrm f}=\dim F_{\mathrm n}=2^{32}.
\tag{2}
$$

Define $H_m^{\mathrm{aff}}(B)$ using the kinetic operator $-\Delta_Y/2$ and the exact BFSS quartic and Clifford multipliers restricted to (1). No normal-coordinate Taylor truncation is used in that definition. It does omit slow derivatives and the kinetic geometry of a gauge quotient; those omissions are discussed below.

The symmetric color decomposition satisfies $[\mathfrak n,\mathfrak f]\subset\mathfrak f$ and $[\mathfrak f,\mathfrak f]\subset\mathfrak n$, with the two summands orthogonal. Therefore the quartic potential has no cubic or linear normal term. Since $B_5=Y_5=0$, its center contribution is exactly $m^2|Y|^2/2$ and has no term of size $mB Y^2$. Explicitly,

$$
\begin{aligned}
V(B+C+Y)&=V(B)+\frac12m^2|Y|^2+V_{2,B}(Y)+V_{4,\mathrm f}(Y),\\
V_{2,B}(Y)&=\frac14\sum_{I,J\ne5}\left(
\|[B_I,Y_J]+[Y_I,B_J]\|^2
+2\operatorname{Re}\langle[B_I,B_J],[Y_I,Y_J]\rangle
\right),\\
V_{4,\mathrm f}(Y)&=\frac14\sum_{I,J\ne5}\|[Y_I,Y_J]\|^2\ge0.
\end{aligned}
\tag{3}
$$

Thus $V_{2,B}=Y^{\mathsf T}C_B Y/2$ for a real symmetric matrix with $\|C_B\|\le C_K$. All norms and inner products in (3) use the accepted Hilbert–Schmidt convention.

The exact Yukawa multiplier is

$$
F(C+B+Y)=F_{\mathrm f}(C+B)+F_{\mathrm n}(B)+V_Y,
\qquad V_Y=\sum_{I\ne5,a}y_{Ia}\widehat M_{Ia}.
\tag{4}
$$

Here $F_{\mathrm n}$ acts on the entire neutral Fock space and is bounded by $C_K$. The off-block linear coefficient $V_Y$ is exactly the one in the variance note. In particular $\|V_Y(Y)\|\le C|Y|$. There is no finite-Hermite cutoff.

## Quadratic reference band

Let

$$
\Omega_m(B)=(m^2I+C_B)^{1/2}=mI+O_K(m^{-1}),
\tag{5}
$$

which is positive for sufficiently large $m$. The fast fermion one-particle matrix is $mQ+A_B$, where $\{Q,A_B\}=0$: $\operatorname{ad}(E)$ commutes with the child adjoints and $\Gamma_5$ anticommutes with $\Gamma_I$ for $I\ne5$. Its positive frequencies are consequently $m+O_K(m^{-1})$.

Write $E_b=\operatorname{Tr}\Omega_m/2$ and let $-E_f$ be the fast Clifford ground energy. Both equal $16m+O_K(m^{-1})$ in absolute value. The complete quadratic fiber can then be written

$$
H_{q,m}=H_{\mathrm{exc},m}+A_m,
\qquad
A_m=V(B)+F_{\mathrm n}(B)+E_b-E_f,
\tag{6}
$$

where $\|A_m\|\le C_K$, and $H_{\mathrm{exc},m}$ is the sum of the separately normal-ordered boson and fast fermion Hamiltonians. Let $I_q:F_{\mathrm n}\to\mathscr H$ be the normalized product of their ground vectors and the neutral identity. Then

$$
P_q=I_qI_q^*,\qquad Q_q=1-P_q,\qquad
H_{\mathrm{exc},m}P_q=0,\qquad
H_{\mathrm{exc},m}\ge(m-C_K)Q_q.
\tag{7}
$$

The neutral operator $A_m$ commutes with $H_{\mathrm{exc},m}$ and $P_q$. It is not compressed to one neutral eigenvector. The nonlinear fiber is exactly

$$
H_m^{\mathrm{aff}}=H_{q,m}+V_Y+V_{4,\mathrm f}.
\tag{8}
$$

## Band count without a quartic relative-bound assumption

The Friedrichs realization of (8) is lower bounded and has compact resolvent. Indeed the potential is bounded below by $c m^2|Y|^2-C_m-C|Y|$ once $m$ is sufficiently large, while the Clifford space is finite dimensional. The positive quartic is retained in its form domain; it is not assumed to be relatively bounded by the quadratic oscillator in operator norm.

The oscillator estimate and $\|V_Y(Y)\|\le C|Y|$ give, for every form vector,

$$
|\langle u,V_Yu\rangle|
\le C_Km^{-1/2}\left(m^{-1}\langle u,H_{\mathrm{exc},m}u\rangle+\|u\|^2\right).
\tag{9}
$$

For example $\langle|Y|^2\rangle\le C_Km^{-2}(\langle H_{\mathrm{exc},m}\rangle+m\|u\|^2)$, followed by Cauchy–Schwarz and $\sqrt{x+1}\le x+1$, proves (9). Positivity of the full quartic yields

$$
H_m^{\mathrm{aff}}
\ge(1-C_Km^{-3/2})H_{\mathrm{exc},m}+A_m-C_Km^{-1/2}.
\tag{10}
$$

Let $d=2^{32}$. The min–max principle applied to (10) gives

$$
\lambda_1(H_m^{\mathrm{aff}})\ge-C_K,
\qquad
\lambda_{d+1}(H_m^{\mathrm{aff}})\ge m-C_K.
\tag{11}
$$

On the $d$-dimensional trial space $\operatorname{Ran}I_q$, the odd Yukawa multiplier has zero compression and the Gaussian quartic expectation is $O_K(m^{-2})$. Hence $\lambda_d\le C_K$. Increasing one constant and then the lower bound on $m$, the spectral projection

$$
\boxed{
P_m=\mathbf1_{(-\infty,m/2)}(H_m^{\mathrm{aff}})
}
\tag{12}
$$

has rank exactly $d$, its spectrum lies in $[-C_K,C_K]$, and the remaining spectrum lies in $[m-C_K,\infty)$. This is a complete low band, with all neutral energies and their multiplicities retained. No gap within that band is needed.

## Nonlinear spectral graph

Gaussian moments, uniformly in $|B|\le K$, give the actual operator bounds

$$
\|V_YI_q\|=O_K(m^{-1/2}),\qquad
\|V_{4,\mathrm f}I_q\|=O_K(m^{-2}).
\tag{13}
$$

All polynomial-Gaussian columns belong to the operator domain of (8). The exact identity

$$
H_m^{\mathrm{aff}}I_q-I_qA_m=(V_Y+V_{4,\mathrm f})I_q
\tag{14}
$$

and the gap in (11) imply $\|(1-P_m)I_q\|\le C_Km^{-3/2}$. One direct proof applies the inverse Sylvester map to the high spectral restriction of (14); its two self-adjoint spectra have distance at least $m-C_K$. Equal finite ranks then give

$$
\|P_m-P_q\|\le C_Km^{-3/2}.
\tag{15}
$$

There is consequently a unique graph map $X_m:\operatorname{Ran}P_q\to\operatorname{Ran}Q_q$ whose graph is $\operatorname{Ran}P_m$.

Its leading term can be identified without expanding an infinite-dimensional quartic resolvent. Put

$$
K_m=-\frac1{2m}V_YP_q.
\tag{16}
$$

Since $Y$ is odd, $P_qV_YP_q=0$, so $K_m$ already maps into $Q_q$. Acting on $I_q$, $V_Y$ creates one boson and one fast fermion above the exact quadratic ground. Their energies are $2m+O_K(m^{-1})$. Its neutral Majorana also has a bounded commutator with $F_{\mathrm n}(B)$. Therefore

$$
\|(H_{q,m}V_YI_q-V_YI_qA_m)-2mV_YI_q\|
\le C_Km^{-1/2}.
\tag{17}
$$

The further polynomial-Gaussian bounds are $\|V_Y^2I_q\|=O_K(m^{-1})$ and $\|V_{4,\mathrm f}V_YI_q\|=O_K(m^{-5/2})$. Substitution of (16) into the full operator gives

$$
\left\|H_m^{\mathrm{aff}}(I_q+K_mI_q)-(I_q+K_mI_q)A_m\right\|
\le C_Km^{-3/2}.
\tag{18}
$$

Applying the same high-spectrum Sylvester bound to (18) costs another factor $m^{-1}$. Since $P_q(I_q+K_mI_q)=I_q$ and the two exact projections are already close by (15), this determines the spectral graph:

$$
\boxed{
X_m=-\frac1{2m}V_YP_q+O_K(m^{-5/2})
}
\tag{19}
$$

in operator norm from the full neutral reference band into $\mathscr H$. Thus (19) is the graph of the complete nonlinear fiber, not merely a proposed first-order trial correction.

The accepted variance contraction is $192/m$ times the neutral identity at $B=0$. For bounded $B$, the exact quadratic covariance differs by $O_K(m^{-3})$ and its fast fermion polarization by $O_K(m^{-1})$. It follows, in the same neutral identification, that

$$
I_q^*V_Y^2I_q=\frac{192}{m}I_{F_{\mathrm n}}+O_K(m^{-2}).
\tag{20}
$$

Combining (19) and (20) gives the quantitative graph norm

$$
\boxed{
I_q^*X_m^*X_mI_q
=\frac{48}{m^3}I_{F_{\mathrm n}}+O_K(m^{-4}).
}
\tag{21}
$$

The coefficient in (21) is inherited from the earlier variance calculation. The new point is its realization in the actual spectral projection of (8). The estimate is uniform in every neutral state and in any additional spectator entanglement. The full nonlinear interaction cannot consistently be omitted merely because its dressed band is close to the product vacuum.

## Physical source still required

The fixed affine plane (1) is not the moving heavy horizontal slice. On the reference survivor the exact Gauss relation instead has $Y_5=O(m^{-1})(Y_3,Y_4)$, and its induced metric differs at order $m^{-2}$. Restoring it also restores gauge-spin terms, the exact density, center and child derivatives, and the mixed kinetic operator. Those are operator contributions, not just a change of the frozen finite-dimensional fermion matrix. Their action on (19) has not been estimated here.

If $B=B(t)$ or $m=m(t)$, the band reconstruction has an additional time derivative. A finite or exponentially long propagation comparison requires its source together with all the physical kinetic and localization terms. The static band gap does not bound their time integral. In particular this note does not justify extending the prescribed central-fermion crossing theorem to a low-energy physical BFSS tube, nor does it show that the nonlinear band follows the odd crossing adiabatically.

The [actual local physical energy estimate](survivor-local-fast-energy-control.md) and the present affine spectral graph have different roles: the former controls occupations of genuinely physical localized vectors, whereas the latter constructs a nonlinear spectral band after the stated freezing. A common physical reconstruction and its complete source are still needed to connect them. No effective scalar potential, eigenstate, resonance width, or higher-rank spectral exclusion is inferred. The new deductions await independent review.
