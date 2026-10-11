# Transverse coupling at the collective scale

Status: exact finite-dimensional matrix-algebra calculation, exact frozen-fiber oscillator matrix element, and a local differential-operator obstruction. These establish that the natural harmonic-vacuum ansatz is not invariant. They do not prove a nonzero decay width or exclude dressed BFSS eigenvectors. Written 2026-10-12.

## Result

Two omitted spin-2 color harmonics already have a nonzero quartic interaction of the same order as the proposed collective energy. For the explicit trace-normalized harmonics below, the matrix potential couples the frozen transverse vacuum to a state with two quanta in each harmonic with matrix element

$$
g_N(s)=\frac{\kappa_N^{-1/3}}{6s^2}
\left[1+\frac37\frac{N^2-9}{N^2-4}\right],
\qquad
\kappa_N=\frac{N(N^2-1)}6,
\qquad s\ne0.
$$

In particular,

$$
2Ng_N(s)\longrightarrow\frac{10\,6^{1/3}}{21s^2}>0.
$$

This is an exact off-diagonal matrix element for the frozen normal Hamiltonian, not an uncontrolled large-rank estimate. The harmonic part, cubic potential, and fermionic multiplication term cannot cancel this particular four-quantum frozen-fiber component because their degree in the normal bosonic variables is less than four.

Allowing the harmonic vacuum to vary with the collective coordinate introduces another obstruction: its derivative has a nonzero two-quantum component. The principal symbol of the collective kinetic operator then prevents its one-dimensional vacuum bundle from being invariant for arbitrary collective wavefunctions. A special dressed eigenvector remains a separate possibility, as explained in [eigenstate-extraction.md](eigenstate-extraction.md).

## Normalization

Use the canonical operator and trace normalization of [#70](../input/70-bfss-finite-mass-point-spectrum.md). Let $J_a$ be the spin-$j$ irreducible SU(2) matrices, with $j=(N-1)/2$, and set

$$
[J_a,J_b]=i\epsilon_{abc}J_c,
\qquad
\operatorname{Tr}J_aJ_b=\frac{\kappa_N}{2}\delta_{ab},
\qquad
c=j(j+1)=\frac{N^2-1}{4}.
$$

The collective background is

$$
X_a=\sqrt2\,s\,\kappa_N^{-1/3}J_a\quad(a=1,2,3),
\qquad X_A=0\quad(A=4,\ldots,9).
$$

The full retained SU(2) color algebra is the spin-1 summand of the adjoint matrix decomposition. The spin-2 summand is the lowest omitted harmonic when $N\ge3$. Its spectator oscillator frequency is

$$
\omega_{2,N}(s)=\sqrt{12}\,|s|\,\kappa_N^{-1/3},
$$

as derived in [transverse-scale.md](transverse-scale.md). No statement that this static noncommuting background is a BFSS equilibrium is required for the following algebraic calculation.

## Explicit quadrupole

Put $J_\pm=J_1\pm iJ_2$, $A=J_+^2$, and

$$
C_N=\operatorname{Tr}(AA^\dagger)
=\frac{N(N^2-1)(N^2-4)}{30}.
$$

The Hermitian matrices

$$
Q=\frac{A+A^\dagger}{\sqrt{2C_N}},
\qquad
R=\frac{A-A^\dagger}{i\sqrt{2C_N}}
$$

are orthonormal in the trace metric and belong to the spin-2 color representation. Indeed, $A$ is its highest-weight vector, $\operatorname{Tr}A^2=0$, and $[J_3,Q]=2iR$. If $B=J_3/\sqrt{\kappa_N/2}$ is the normalized spin-1 generator, trace cyclicity gives

$$
\operatorname{Tr}B[Q,R]
=\frac{\operatorname{Tr}[J_3,Q]R}{\sqrt{\kappa_N/2}}
=2i\sqrt{\frac2{\kappa_N}}.
$$

Thus $[Q,R]$ has a nonzero spin-1 component of squared norm $8/\kappa_N$. This alone proves that the leading coupling cannot disappear through an SU(2) tensor-selection rule.

The full norm is also explicit. The ladder relations give

$$
[A,A^\dagger]=4J_3(2c-1-2J_3^2),
\qquad
[Q,R]=\frac{i}{C_N}[A,A^\dagger].
$$

For completeness, define the rank-3 tensor

$$
K_3=J_3^3-\frac{3c-1}{5}J_3.
$$

The trace sums

$$
\operatorname{Tr}J_3^2=\frac{Nc}{3},
\quad
\operatorname{Tr}J_3^4=\frac{Nc(3c-1)}{15},
\quad
\operatorname{Tr}J_3^6=\frac{Nc(3c^2-3c+1)}{21}
$$

show that $K_3$ is orthogonal to $J_3$ and

$$
\operatorname{Tr}K_3^2=\frac{Nc(4c-3)(c-2)}{175}.
$$

Consequently

$$
[Q,R]
=\frac{4i}{C_N}
\left[\frac{4c-3}{5}J_3-2K_3\right],
$$

and the orthogonal spin-1 and spin-3 contributions yield

$$
\|[Q,R]\|_{\mathrm{HS}}^2
=\frac8{\kappa_N}B_N,
\qquad
B_N=1+\frac37\frac{N^2-9}{N^2-4}.
$$

At $N=3$, the spin-3 component is absent and $B_3=1$. At large rank, $B_N\to10/7$.

## Quartic matrix element

Choose two distinct spatial spectator matrices

$$
X_4=uQ,\qquad X_5=vR.
$$

The exact contribution of their commutator to the bosonic potential is

$$
V_{45}=\frac12\|[X_4,X_5]\|_{\mathrm{HS}}^2
=\frac{4B_N}{\kappa_N}u^2v^2.
$$

The collective rescaling $u=\kappa_N^{1/6}\zeta$, $v=\kappa_N^{1/6}\eta$ makes this

$$
V_{45}=4B_N\,\kappa_N^{-1/3}\zeta^2\eta^2.
$$

Thus it belongs to the leading finite-mass operator, rather than to a correction that vanishes with rank.

Freeze $s\ne0$, and use the two harmonic oscillators with their actual Hessian frequency $\omega=\omega_{2,N}(s)$. For their normalized Hermite states,

$$
\langle2|u^2|0\rangle=\frac{\sqrt2}{2\omega},
\qquad
\langle2,2|u^2v^2|0,0\rangle=\frac1{2\omega^2}.
$$

Therefore

$$
\langle2,2|V_{45}|0,0\rangle
=\frac{2B_N}{\kappa_N\omega^2}
=\frac{B_N}{6s^2}\kappa_N^{-1/3}=g_N(s).
$$

This matrix element can be selected in the full frozen spectator Gaussian product by leaving every other oscillator in its vacuum. To produce the target with two quanta in each of these two specific real modes, a polynomial term needs at least degree two in $u$ and degree two in $v$. The total quartic potential has exactly the displayed coefficient of $u^2v^2$; no term involving another coordinate can contribute to that same matrix element. The normal kinetic operator and the frozen quadratic potential have no such component. Cubic terms and the boson-linear fermion term have insufficient degree. The result acts as the identity on the fermion state, and hence cannot be removed by choosing its parity.

This demonstrates failure of the harmonic vacuum line for the frozen normal Hamiltonian. The full Hamiltonian also differentiates the collective coordinates, and its total matrix element can have additional contributions. The frozen result is not being identified with an on-shell transition amplitude to a complete breakup channel.

## Cubic breathing coupling

There is already a simpler, allowed coupling between the collective breathing coordinate and a pair of omitted quanta. With $X_4=uQ$ and the other spectator matrices zero, its exact quadratic potential along the collective family is

$$
V_{\mathrm{bg},4}=6s^2\kappa_N^{-2/3}u^2.
$$

Writing $s=s_0+\delta s$, with $s_0>0$, gives the cubic fluctuation term

$$
V^{(3)}=12s_0\kappa_N^{-2/3}\delta s\,u^2.
$$

In the frozen oscillator basis at $s_0$,

$$
\langle2|V^{(3)}|0\rangle
=\sqrt6\,\kappa_N^{-1/3}\delta s.
$$

This coefficient is another direct expression of the absence of an adiabatic separation at large rank. It is a local collective-to-transverse coupling, with two normal quanta, and does not require a full scattering construction.

## Vacuum-bundle derivative

For one omitted real oscillator, on $s>0$ its normalized ground state is

$$
\chi_s(u)=\left(\frac{\omega(s)}\pi\right)^{1/4}
e^{-\omega(s)u^2/2},
\qquad
\omega(s)=\sqrt{12}\,s\,\kappa_N^{-1/3}.
$$

Differentiation gives the exact identities

$$
\partial_s\chi_s
=-\frac1{2\sqrt2s}|2_s\rangle,
$$

$$
\partial_s^2\chi_s
=-\frac1{8s^2}|0_s\rangle
+\frac1{2\sqrt2s^2}|2_s\rangle
+\frac{\sqrt6}{8s^2}|4_s\rangle.
$$

In particular, the norm of the derivative perpendicular to the vacuum line is $1/(2\sqrt2s)$, independent of rank. A change of phase of $\chi_s$ can alter only its component parallel to the vacuum and cannot remove this perpendicular derivative.

The induced metric on the collective radial line is

$$
\sum_I\operatorname{Tr}(dX_I)^2
=3\kappa_N^{1/3}ds^2,
$$

so its kinetic operator is $-\kappa_N^{-1/3}\partial_s^2/6$. Applying it to $f(s)\chi_s$ produces the perpendicular components

$$
\kappa_N^{-1/3}
\left(\frac{f'}{6\sqrt2s}-\frac{f}{12\sqrt2s^2}\right)|2_s\rangle
-\frac{\sqrt6\,\kappa_N^{-1/3}}{48s^2}f|4_s\rangle.
$$

These formulas describe the radial restriction of the Cartesian kinetic energy, not a replacement of the full 27-coordinate collective Laplacian or of the gauge quotient. They show that its leakage is also at order $1/N$; shrinking the oscillator frequency with rank does not shrink the relative change of its vacuum.

More generally, in Cartesian collective and normal coordinates, let $P(q)$ be an orthogonal fiber projector and consider

$$
H=-\frac12\Delta_q+H_\perp(q).
$$

The off-diagonal action on $P(q)f(q)$ contains

$$
-(1-P)(\partial_iP)\partial_i f.
$$

A multiplication operator such as the potential cannot cancel this term for arbitrary choices of the first derivative of $f$. Thus invariance of the bundle for all compactly supported collective sections requires $(1-P)\partial_iP=0$, and hence $\partial_iP=0$ for an orthogonal projector. The harmonic-vacuum projector fails this necessary condition. In a local gauge slice, the corresponding statement uses the induced covariant derivative; the radial change of the Gaussian width remains a nonzero perpendicular change and is not a Berry phase.

The full normal bundle contains many oscillators, and taking their tensor product does not remove this fact: the two-quantum derivative in one oscillator is orthogonal to the corresponding derivative in another. A hypothetical exact dressed bundle would have to satisfy a different invariance identity involving its full normal dynamics and gauge geometry.

## Individual Gaussian obstruction

There is a stronger, still narrowly scoped conclusion for a real Gaussian ansatz. Split the full Cartesian bosonic coordinates orthogonally into base coordinates $q$ and normal coordinates $z$, with the latter containing the single spectator ray $X_4=uQ$. Suppose on an open base set that

$$
\Psi(q,z)=F(q)\exp\left[-\frac12z^TA(q)z\right],
$$

where $A(q)$ is a real positive symmetric matrix and $F(q)$ is a fermion-valued coefficient; a normalization determinant and a base-dependent fermion state can both be included in $F$. Assume the regularity needed to evaluate the differential equation there. This describes the bare harmonic Gaussian construction before any gauge projection that changes its functional form.

After dividing by the nonzero Gaussian, the part of the base kinetic operator homogeneous of degree four in $z$ is exactly

$$
-\frac18\sum_i\left[z^T(\partial_{q_i}A)z\right]^2F(q).
$$

Derivatives of $F$ have degree at most two in $z$. The normal kinetic operator has degree at most two after the same division, and the Yukawa operator has degree at most one. The only possible opposing fourth-degree term is the pure normal matrix potential $V_B(z)$.

On the ray with only $X_4=uQ$ nonzero in $z$, one has $V_B(z)=0$: a single spatial matrix has no nonzero commutator with another normal spatial matrix. The coefficient of $u^4$ in an exact eigenvalue equation is therefore

$$
-\frac18\left|\nabla_q A_{QQ}(q)\right|^2F(q)=0.
$$

Hence such an eigenfunction must have $F(q)=0$ wherever $\nabla_q A_{QQ}\ne0$. This excludes a nonzero individual eigenvector of this ansatz in that region, not only an invariant family of all collective wavefunctions. No cancellation between different real covariance derivatives is possible because their squares have the same sign.

For the natural harmonic covariance, $A$ is homogeneous of degree one wherever the normal Hessian is positive and smooth: its Hessian is homogeneous of degree two, and $A$ is its positive square root. Euler's identity gives

$$
q\cdot\nabla_q A_{QQ}=A_{QQ}>0.
$$

Thus the obstruction holds throughout such a conical region. At the principal background, the radial metric and $A_{QQ}=\omega_{2,N}(s)$ give the explicit lower bound

$$
|\nabla_q A_{QQ}|^2
\ge\frac{(\partial_s\omega_{2,N})^2}{3\kappa_N^{1/3}}
=\frac4{\kappa_N}.
$$

The uncanceled fourth-degree coefficient is at most $-u^4F/(2\kappa_N)$. After $u=\kappa_N^{1/6}\zeta$, it is again of order $\kappa_N^{-1/3}$.

The assumptions matter. A non-Gaussian transverse state, a complex covariance with a nontrivial phase, a superposition generated by full gauge projection, or an exact eigenfunction that does not factor in this form is outside this argument. It is an explicit obstruction to the natural real harmonic Gaussian ansatz, not a general positive-eigenvalue exclusion theorem.

## Symmetry and scope

The quartic interaction is a scalar under the exact spatial rotation and gauge actions and preserves fermion parity. Around the isotropic collective background, its sum over modes preserves the residual combined spatial-color symmetry; the chosen $Q,R$ component displays a nonzero part of that invariant coupling. Thus simple fermion-parity conservation and the principal SU(2) tensor rule do not protect the bare harmonic-vacuum ansatz. This statement does not assert a nonzero matrix element for every accepted SU(2) eigenvector after global gauge and Spin(9) projection.

The calculation identifies three concrete terms at the same $\kappa_N^{-1/3}$ energy scale: collective-to-pair cubic coupling, pair-to-pair quartic coupling, and the derivative of the normal vacuum. Restoring the omitted modes therefore changes the leading finite-mass problem. To decide #70, a further argument must determine whether that enlarged interacting problem has exact finite-rank spectral atoms. Non-invariance of the simple ansatz alone proves neither their existence nor their absence.
