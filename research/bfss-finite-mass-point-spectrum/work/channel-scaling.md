# Channel scaling and representation embedding

## Result

The principal irreducible embedding of SU(2) in SU(N) gives an exact algebraic explanation for the requested $1/N$ energy scale in a **separately quantized truncation**. Its trace index is

$$
\kappa_N=\frac{N(N^2-1)}6,
$$

and its truncated Hamiltonian is unitarily equivalent to $\kappa_N^{-1/3}h_2$. Consequently every accepted positive SU(2) eigenvalue $E$ supplies formal truncated levels

$$
\varepsilon_N^{\mathrm{tr}}=\kappa_N^{-1/3}E,
\qquad
2N\varepsilon_N^{\mathrm{tr}}\longrightarrow 2\,6^{1/3}E.
$$

This is a scaling mechanism, not an affirmative answer to #70. No quantum embedding of these eigenvectors in the physical SU(N) Hilbert space has been constructed. Explicit physical transverse modes have energy $O(1/N)$ as well, so there is no large-$N$ gap that justifies discarding them.

Ordinary block separation gives a different outcome: a fixed positive internal eigenvalue retains its energy as the total rank increases, while motion of separated threshold blocks supplies continuous spectrum at the desired scale. Neither produces the required exact positive point eigenvalues.

## Input

The primary problem is [Physics Atlas #70](../input/70-bfss-finite-mass-point-spectrum.md), with canonical trace normalization $\operatorname{Tr}(t^at^b)=\delta_{ab}$ and fixed coupling. The two supplied preprints are used at their stipulated secondary authority, both at source commit `adc7f1241b42e322a6451854ab7e4b4c146bf78a`:

* [Positive eigenvalues of the relative SU(2) BFSS Hamiltonian](../input/openai/positive-eigenvalues/positive-eigenvalues-relative-su2-bfss.tex), 2026-10-05, Theorem 1.1 and the proposition labeled `prop:confinement`: exact positive SU(2) eigenvalues exist; sufficiently large second Spin(9) highest-weight coordinate gives a reducing sector with compact resolvent.
* [The unique threshold bound state of the SU(N) BFSS model](../input/openai/threshold-bound-state/sections/01-introduction.tex), 2026-09-24, Theorem 1.1: every relative rank has a unique zero state, which is a Spin(9) singlet. Constants in that proof are allowed to depend on the fixed rank. Its cluster description is used to identify the free center Hamiltonian, without claiming a uniform large-rank error estimate.

## Principal embedding

Let $T_a=\sigma_a/\sqrt2$ be the canonical SU(2) basis. Then

$$
[T_a,T_b]=i\sqrt2\,\epsilon_{abc}T_c,
\qquad
\operatorname{Tr}_2(T_aT_b)=\delta_{ab}.
$$

In the irreducible spin-$j$ representation, where $j=(N-1)/2$, write $\rho_N(T_a)=\sqrt2J_a$. The trace identity follows by rotational symmetry and the quadratic Casimir:

$$
\sum_a\operatorname{Tr}_N J_a^2=Nj(j+1),
\qquad
\operatorname{Tr}_N J_aJ_b=\frac{Nj(j+1)}3\delta_{ab}.
$$

Thus $\operatorname{Tr}_N\rho_N(T_a)\rho_N(T_b)=\kappa_N\delta_{ab}$. The orthonormal embedded generators

$$
e_a=\kappa_N^{-1/2}\rho_N(T_a)
$$

obey

$$
[e_a,e_b]=i\sqrt{\frac2{\kappa_N}}\,\epsilon_{abc}e_c.
$$

Restrict classical bosons, momenta, and fermions to this Lie subalgebra:

$$
X_I=q_I^ae_a,\qquad P_I=p_I^ae_a,\qquad \psi_\alpha=\theta_\alpha^ae_a.
$$

The induced canonical metric on the 27 bosonic coordinates is Euclidean. If $K$, $V$, and $Y$ denote respectively the kinetic, quartic bosonic, and linear fermionic pieces of the canonical rank-two operator, separately quantizing the restricted system gives

$$
h^{\mathrm{tr}}_{N,\rho}
=K+\kappa_N^{-1}V+\kappa_N^{-1/2}Y.
$$

This follows directly because the quartic term contains two structure constants and the Yukawa term contains one. The tangent Gauss constraint is the SU(2) Gauss constraint multiplied by a nonzero common factor, so its zero set and gauge-invariant Hilbert space are those of SU(2).

Define the unitary dilation from $y$ coordinates to $q$ coordinates by

$$
(U_\kappa f)(q)=\kappa^{-27/12}f(\kappa^{-1/6}q).
$$

The Jacobian is $dq=\kappa^{27/6}dy$, which verifies unitarity. Under $q=\kappa^{1/6}y$, the three terms scale as

$$
K\mapsto\kappa^{-1/3}K,
\quad
\kappa^{-1}V(q)\mapsto\kappa^{-1/3}V(y),
\quad
\kappa^{-1/2}Y(q)\mapsto\kappa^{-1/3}Y(y).
$$

Consequently

$$
U_\kappa^{-1}h^{\mathrm{tr}}_{N,\rho}U_\kappa
=\kappa^{-1/3}h_2.
$$

The use of a dilation here establishes an equivalence for the truncated operator; it does not replace or rescale the canonical full operator in the problem statement. In raw matrix variables the corresponding configuration is

$$
X_I=\kappa_N^{-1/3}y_I^a\rho_N(T_a).
$$

For a fixed $y$, the matrix operator norm remains of order one, while $\sum_I\operatorname{Tr}X_I^2=\kappa_N^{1/3}|y|^2$ is of order $N$. Thus the matrix radius squared per color, $N^{-1}\sum_I\operatorname{Tr}X_I^2$, remains finite. This is consistent with a smooth extended configuration rather than a fixed small matrix block with additional spectators.

## General embedding

An arbitrary nontrivial unitary SU(2) representation on $\mathbb C^N$ decomposes into irreducible summands of dimensions $n_s$, including $n_s=1$ singlets, with $\sum_s n_s=N$. Its trace index is

$$
\kappa(\rho)=\frac16\sum_s(n_s^3-n_s).
$$

The same separate truncation and dilation give $\varepsilon^{\mathrm{tr}}=\kappa(\rho)^{-1/3}E$. Hence

$$
2N\varepsilon^{\mathrm{tr}}
=\frac{2\,6^{1/3}E}
{\left[\sum_s(n_s/N)^3-N^{-2}\right]^{1/3}}.
$$

Put $a_N=\max_s(n_s/N)$ and $s_N=\sum_s(n_s/N)^3$. Since the nonnegative fractions sum to one,

$$
a_N^3\le s_N\le a_N^2\le1.
$$

Therefore a family of embeddings has bounded formal mass along a rank subsequence exactly when it has a macroscopic irreducible summand along that subsequence, meaning that $a_N$ is bounded below there. A further subsequence has $s_N\to s\in(0,1]$, giving the positive finite limit $2\,6^{1/3}E/s^{1/3}$. Convergence of the original sequence requires convergence of $s_N$; existence of a macroscopic block alone only supplies boundedness and subsequential accumulation.

The principal representation maximizes $\kappa$ and minimizes the formal mass for fixed $E$. For example:

| Representation | Index | Formal scaled energy |
| --- | --- | --- |
| One irreducible $N$-dimensional summand | $N(N^2-1)/6$ | $2\,6^{1/3}E+o(1)$ |
| $N/2$ fundamental doublets, $N$ even | $N/2$ | $2\,2^{1/3}E\,N^{2/3}$ |
| One fixed doublet and $N-2$ singlets | $1$ | $2NE$ |
| Summands of uniformly bounded dimension | $O(N)$ | Diverges at least on the scale $N^{2/3}$ |

These are synchronous subalgebra truncations. Several independent block Hamiltonians instead add their internal energies and have extra relative center coordinates. In particular, the index enhancement of a synchronous representation must not be attributed to a tensor product of separated block eigenstates.

The principal embedding has no nonzero traceless commuting generator: by irreducibility, its commutant in complex matrices is the scalar matrices. A reducible representation can have continuous traceless commuting directions. Absence of a commutant in the principal case does not remove normal matrix fluctuations or the distant commuting valleys of the full model.

## Quantum obstruction

Lie subalgebra closure makes the ansatz a consistent classical truncation. If the normal classical variables and their momenta vanish, the equations have no normal source. This does not construct a reducing subspace of $\mathcal H_N$.

For $N>2$, the 27-dimensional embedded coordinate space has positive codimension in $\mathbb R^{9(N^2-1)}$. A function supported on it is zero almost everywhere in the full Lebesgue measure, while a delta distribution supported there is not square integrable. A nonzero function independent of all normal coordinates is not square integrable either. Gauge saturation of the embedded space still has positive codimension, and gauge averaging does not cure this measure obstruction.

The normal fermions also cannot be set equal to zero as quantum operators: their canonical anticommutation relations require a nontrivial normal Clifford module. A possible normal oscillator state depends on the retained coordinates. Substituting an ansatz $f(q)\chi_q(z)$ into the tangent kinetic term differentiates $\chi_q$ and generates both scalar and perpendicular derivative terms. The full Hamiltonian additionally contains normal quadratic, cubic, and quartic interactions. Neither supplied theorem annihilates these outputs or gives an invariant family of transverse states.

An explicit normal-mode calculation shows why the usual large-gap remedy is unavailable. Under the principal embedded SU(2),

$$
\mathfrak{su}(N)_\mathbb C=\bigoplus_{\ell=1}^{N-1}V_\ell,
\qquad
\sum_{i=1}^3\operatorname{ad}\rho_N(T_i)^2
=2\ell(\ell+1)\quad\hbox{on }V_\ell.
$$

The decomposition follows from $\operatorname{End}(V_j)=V_j\otimes V_j^*=\bigoplus_{\ell=0}^{2j}V_\ell$, with the scalar summand removed. At the snapshot

$$
X_i=a\rho_N(T_i)\quad(i=1,2,3),
\qquad X_A=0\quad(A=4,\ldots,9),
\qquad a=\kappa_N^{-1/3}y,
$$

a trace-normalized spectator fluctuation $Z_A=zY_{\ell m}$ has quadratic Hamiltonian

$$
\frac12p_z^2+a^2\ell(\ell+1)z^2,
\qquad
\omega_\ell=|a|\sqrt{2\ell(\ell+1)}.
$$

Indeed, the quadratic potential is $\tfrac12\sum_i\|[X_i,Z_A]\|_{\mathrm{HS}}^2$, and the displayed Casimir supplies the coefficient. These spectator directions are physical at linear order: an infinitesimal gauge transformation produces $\delta X_A=i[\Lambda,X_A]=0$ when the background $X_A$ vanishes.

The full retained SU(2) model contains the $\ell=1$ modes. The lowest omitted spectator mode is $\ell=2$, giving

$$
\omega_2=\sqrt{12}\,\kappa_N^{-1/3}|y|=O(N^{-1}).
$$

Its frequency divided by the retained eigenvalue scale $\kappa_N^{-1/3}E$ is $\sqrt{12}|y|/E$, independent of rank. More generally, every fixed $\ell$ remains at finite energy after multiplication by $N$.

This is a frozen-background Hessian calculation, not a claim that a nonzero static fuzzy sphere solves the BFSS equations. Such a background is noncommuting and not a supersymmetric static vacuum, so the exact zero-point cancellation established for separated commuting blocks cannot simply be carried over. Even an additional cancellation of transverse vacuum energies would leave the finite-energy omitted modes and derivative couplings present. The calculation rules out a naive gap argument; it does not prove that a suitably dressed exact eigenstate is impossible.

## Separated block

Consider two separated blocks of ranks $n$ and $m$, $n+m=N$, with centers $c_1,c_2$ and trace constraint $nc_1+mc_2=0$. For $r=c_1-c_2$,

$$
c_1=\frac mN r,\qquad c_2=-\frac nN r,
\qquad
n|dc_1|^2+m|dc_2|^2=\frac{nm}{N}|dr|^2.
$$

The leading center kinetic operator is therefore

$$
K_{\mathrm{rel}}=-\frac{N}{2nm}\Delta_r.
$$

If both blocks occupy accepted zero modes and $n/N\to\alpha\in(0,1)$, a fixed relative momentum $k$ has channel energy

$$
\varepsilon_N^{\mathrm{channel}}=\frac{N|k|^2}{2nm},
\qquad
2N\varepsilon_N^{\mathrm{channel}}\to\frac{|k|^2}{\alpha(1-\alpha)}.
$$

Thus the mass scale in #70 is already natural for scattering of macroscopic threshold blocks. The plane wave is not square integrable. Normalized increasingly broad packets give continuum Weyl behavior, subject to the usual separation and channel-error estimates, rather than exact positive eigenvectors. At a fixed rank, Fourier transformation proves that the free center Laplacian has no positive point eigenvalue: an $L^2$ Fourier transform supported on a positive-energy sphere vanishes almost everywhere.

Putting a fixed SU(2) positive eigenvector in one separated block changes the channel threshold by the fixed $E>0$. Tensoring it with a zero-energy block does not divide $E$ by the total rank: the block trace normalization is unchanged. Even before normalizability is addressed, its scaled threshold $2NE$ escapes to infinity. Using an excited macroscopic block with energy $O(1/n)$ would require essentially the desired unresolved construction at that internal rank.

The threshold theorem provides exact internal zero states and the fixed-rank local channel machinery. It supplies neither uniform constants for the simultaneous $N\to\infty$ and separation limit nor a relative-center binding mechanism.

## Angular mechanism

The accepted SU(2) proof suppresses low transverse oscillator levels by taking a Spin(9) highest weight with sufficiently large $\lambda_2$. It then proves a positive linear confining form bound. This establishes exact eigenvectors because the selected angular subspace is an actual reducing subspace of the full SU(2) operator.

Its energy conclusion is an unbounded positive tower at a fixed rank; it gives no rank-dependent upper estimate tending to zero. The higher-rank issue is not addressed by merely taking the same angular label in each rank: multiblock escape has additional orbital rotation content. The separate [rank geometry note](rank-geometry.md) develops this obstruction. A high-rank construction would need to control leakage into all allowed escape channels, not only transplant the SU(2) oscillator calculation.

## Literature connection

[Savvidy, hep-th/0004113v2](https://arxiv.org/html/hep-th/0004113), §3 equation (18), uses an irreducible SU(2) matrix ansatz for a rotating ellipsoidal membrane; §5 and the introductory equation (3) produce a semiclassical fixed-angular-momentum energy proportional to $1/N$. Section 4 explicitly limits the quantum discussion to the reduced collective system. Its abstract connects these levels with proposed scattering resonances. This is a close predecessor of the embedding mechanism, with the same distinction between collective quantization and exact full-Hamiltonian point spectrum.

[Savvidy and Savvidy, hep-th/0009029](https://arxiv.org/abs/hep-th/0009029), studies infinitesimal classical fluctuations of the rotating configuration in the full SU(N) algebra. Such stability can motivate a semiclassical construction but does not establish the exact square-integrable eigenvectors required by #70. No claim about exact point spectrum is imported from this source.

## Remaining target

The principal-embedding route is useful because it gives an exact normalization and identifies the physical degrees of freedom that remain at finite invariant mass. To turn it into an affirmative proof requires an additional theorem: construct full gauge-invariant eigenvectors with nonzero norm in the principal-embedding region and show their eigenvalues are $\kappa_N^{-1/3}(E_*+o(1))$ for some $E_*>0$. The effective finite-mass operator must include the low transverse harmonics, not just the embedded three-color algebra.

Approximate eigenvectors with residual $o(1/N)$ alone do not supply this theorem: the full operator has scattering spectrum in the same window. A positive route must also prove point-spectrum retention, for example through a genuinely reducing confining subspace or another embedded-eigenvalue mechanism. Neither the accepted SU(2) tower nor the all-rank threshold theorem currently supplies that step.
