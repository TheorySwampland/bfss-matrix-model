# SU(2) one-loop velocity quadrupole

Date: 2026-10-23. Batch: 089. Status: the complete relative-velocity incidence of the bosonic finite-color SU(2) coefficient, an exact instantaneous sign-changing example, and a quantitative frozen-parameter averaging bound. The [entry](../ENTRY.md) was read fully. This concerns the specified first-loop background effective action. It does not identify the full quantum band Hamiltonian or a physical force from the sign of a velocity-dependent potential.

The [static Gauss coercivity](su2-one-loop-gauss-coercivity.md) and [two-Pauli radial symbol](survivor-one-loop-radial-symbol.md) are accepted inputs. The new [source](su2-one-loop-velocity-quadrupole.py) and [record](su2-one-loop-velocity-quadrupole.json) compute the additional complete-child velocity tensor and its explicit counterexample. No earlier static proof, Floquet expansion or trajectory is rerun.

## Full relative velocity

Keep $B_i=X_{ia}\sigma_a$, $P=\dot X\in\mathbb R^{9\times3}$ and the bosonic Gauss law $X^TP=P^TX$. Let $v\in\mathbb R^9$ be the relative center velocity. With $G=X^TX$, put

$$
k=\operatorname{tr}(P^TP),\qquad
j=4\operatorname{tr}(\operatorname{adj}G),\qquad H_{\mathrm c}=j+k.
\tag{1}
$$

For cyclic $(a,b,c)$ define the actual magnetic two-form and spatial stress matrix

$$
\mathsf B_a=-2(X_bX_c^T-X_cX_b^T),\qquad
L_B=\sum_{a=1}^3\mathsf B_a\mathsf B_a^T
=4X(\operatorname{tr}G\,I_3-G)X^T.
\tag{2}
$$

Here $X_a$ is a spatial column. Each $\mathsf B_a$ is simple, so $0\le L_B\le jI_9$. All nine directions, including the child component parallel to the relative center, remain.

The field strengths entering the primary bosonic tensor are $F_{0i}=P_{ia}\sigma_a+v_iI_2$, $F_{ij}=i[B_i,B_j]$. Reversing the sign of $v$ does not change the SU(2) result. In the convention of the preceding notes,

$$
\mathcal V_1=-\frac{15}{16m^7}\mathcal I(v).
\tag{3}
$$

The primary formula and Minkowski convention are equations (4)–(6) of [Taylor–Van Raamsdonk, hep-th/9712159](https://arxiv.org/pdf/hep-th/9712159), together with the bosonic part of equation (21) of [hep-th/9812239](https://arxiv.org/pdf/hep-th/9812239). Section 2.3 of the former explicitly discusses the matrix virial relation for the velocity-squared term at finite matrix size. The derivation below records its exact SU(2) normalization and combines it with the accepted finite-color energy bound; it is not a new claim of the general virial mechanism.

The complete coefficient is

$$
\boxed{
\mathcal I(v)=\mathcal I_{\mathrm c}
+4H_{\mathrm c}|v|^2
+8v^T(PP^T-L_B)v+2|v|^4.
}
\tag{4}
$$

To derive it, first perform the Lorentz contraction with commuting color variables. For a simple magnetic form and an electric vector, the accepted scalar identity is $(|B|^2-|E|^2)^2+4|E\wedge B|^2$. Its term containing two color factors and two scalar velocity factors is

$$
2|v|^2(|E|^2+|B|^2)+4(E\cdot v)^2-4|\iota_vB|^2.
\tag{5}
$$

The Pauli rule $\operatorname{STr}(\sigma_a\sigma_b)=2\delta_{ab}$ gives the quadratic terms in (4); $\operatorname{Tr}I_2=2$ gives the last one. Odd symmetrized Pauli traces vanish, so there is no linear or cubic velocity term. The intrinsic degree-four color contraction is exactly the earlier $\mathcal I_{\mathrm c}$. The new script checks (5) with all nine electric and relative-velocity components, and verifies the stress identity (2) for a general $9\times3$ matrix.

The formula $\mathcal I_{\mathrm c}+4H_{\mathrm c}|v|^2+2|v|^4$ is therefore not an instantaneous identity for every child. It holds, for example, when $v$ is orthogonal to every column of both $X$ and $P$, as on the earlier two-Pauli radial reference. No such orthogonality is imposed in (4).

## Instantaneous sign

The static bound $4H_{\mathrm c}^2/9\le\mathcal I_{\mathrm c}\le2H_{\mathrm c}^2$ and $0\le L_B\le jI_9$ give the useful pointwise estimate

$$
\mathcal I(v)
\ge\frac49H_{\mathrm c}^2-4H_{\mathrm c}|v|^2+2|v|^4.
\tag{6}
$$

In particular the complete instantaneous coefficient remains strictly positive on a uniform low-relative-velocity cone:

$$
\boxed{|v|^2\le H_{\mathrm c}/12
\quad\Longrightarrow\quad
\mathcal I(v)\ge H_{\mathrm c}^2/9.}
\tag{7}
$$

This statement includes arbitrary child orientation and Gauss-admissible velocity. It does not require the orthogonality just described.

At intermediate velocity the sign can change. Choose the admissible instantaneous datum

$$
B_1=a\sigma_1,\quad B_2=a\sigma_2,\quad B_3=c\sigma_3,
\quad B_i=0\ (i>3),\quad P=0,\quad v=s e_3.
\tag{8}
$$

The Gauss law holds exactly. It supplies initial data for the unperturbed bosonic equations; it is not assumed to be a stationary noncommuting configuration. Put $t=4a^2c^2$, $u=4a^4$. A direct finite-color Minkowski contraction gives

$$
\boxed{
H_{\mathrm c}=2t+u,\qquad
\mathcal I(se_3)
=2\bigl[s^2-(2t-u)\bigr]^2
+\frac83t(4u-t).
}
\tag{9}
$$

Thus $c^2>4a^2$, $a\ne0$, permits a negative coefficient by choosing $s^2=2t-u$. One exact instance is

$$
a=\tfrac14,\qquad c=2,\qquad s^2=\tfrac{127}{64},
\qquad H_{\mathrm c}=\tfrac{129}{64},
$$
$$
\mathcal I(0)=\frac{11009}{2048}>0,
\qquad \boxed{\mathcal I(se_3)=-\frac52},\qquad
\mathcal V_1=\frac{75}{32m^7}.
\tag{10}
$$

The script checks (9) by the full Lorentz contraction before the symmetrized Pauli trace, then checks (10) exactly. The example can have arbitrarily small absolute velocity: the classical scaling $X\mapsto\epsilon X$, $P\mapsto\epsilon^2P$, $v\mapsto\epsilon^2v$ multiplies $H_{\mathrm c}$ by $\epsilon^4$ and $\mathcal I$ by $\epsilon^8$ while preserving the sign and Gauss law. The separation can independently be chosen large compared with the scaled child. Small absolute velocity does not imply the relative-energy condition in (7).

Equation (10) is the value of the specified velocity-dependent coefficient. It does not, by itself, mean a repulsive physical force, a positive energy shift in every canonical convention, or a repulsive averaged interaction. The anisotropic term has the exact dynamical structure below.

## Quadrupole identity

The unperturbed child equations in this Pauli convention are

$$
\dot X=P,\qquad
\dot P=-4X(\operatorname{tr}G\,I_3-G).
\tag{11}
$$

Let $Q=XX^T$ be the spatial quadratic moment. Equations (2) and (11) imply

$$
\boxed{\ddot Q=2(PP^T-L_B),\qquad
\mathcal I(v)=\mathcal I_{\mathrm c}+4H_{\mathrm c}|v|^2
+4v^T\ddot Qv+2|v|^4.}
\tag{12}
$$

This identity is exact at matrix size two. It does not use a membrane limit, time periodicity or a scalar approximation to the child. The coefficient of $\ddot Q$ explains the missing orientation dependence in an instantaneous radial substitution.

For constant $v$, average the coefficient while freezing the separation parameter. If $H_{\mathrm c}=E$ and $\|X(0)\|_{\mathrm F},\|X(T)\|_{\mathrm F}\le K$, conservation and $\|P\|_{\mathrm F}\le\sqrt E$ give

$$
\begin{aligned}
\frac1T\int_0^T\mathcal I(v)\,dt
&=\frac1T\int_0^T\mathcal I_{\mathrm c}\,dt
+4E|v|^2+2|v|^4+\mathcal E_T,\\
|\mathcal E_T|&\le\frac{16K\sqrt E\,|v|^2}{T}.
\end{aligned}
\tag{13}
$$

Indeed the extra term is $4v^T[\dot Q(T)-\dot Q(0)]v/T$ and $\|\dot Q\|\le2\|X\|_{\mathrm F}\|P\|_{\mathrm F}$. This proves a finite averaging estimate without assuming existence of a limiting average. In particular, if $E>0$ and $T\ge8K/\sqrt E$,

$$
\frac1T\int_0^T\mathcal I(v)\,dt
\ge\frac49E^2+2E|v|^2+2|v|^4>0.
\tag{14}
$$

If $[\dot Q(T)-\dot Q(0)]/T\to0$, for example on a bounded child trajectory, every limiting average obeys

$$
\boxed{
\frac49E^2+4E|v|^2+2|v|^4
\le\overline{\mathcal I(v)}
\le2E^2+4E|v|^2+2|v|^4.
}
\tag{15}
$$

When the average does not exist, the corresponding liminf and limsup bounds hold. Finite energy alone is insufficient for the quadrupole boundary condition: a freely escaping commuting child can have $\dot Q$ growing linearly. No time-averaged conclusion is assigned to such a child by (15).

## Physical separation and scope

Freezing the denominator and velocity in (13)–(15) is part of that coefficient average. For an actual moving center they are functions of time. With $\mathsf W(t)=m(t)^{-7}v(t)v(t)^T$, the exact integration-by-parts formula is

$$
\int_a^b\mathsf W:\ddot Q\,dt
=\bigl[\mathsf W:\dot Q-\dot{\mathsf W}:Q\bigr]_a^b
+\int_a^b\ddot{\mathsf W}:Q\,dt.
\tag{16}
$$

The endpoint terms and derivatives of the actual separation must therefore be retained before turning a quadrupole term into a negligible dynamical error. They have not been bounded on the survivor's long window here. At first formal loop order the Hamiltonian correction is the negative of the Lagrangian correction evaluated at unperturbed velocities, but subsequent canonical reexpression and the physical reconstruction still matter.

The new deductions are the complete nine-direction incidence (4), the robust slow-velocity cone (7), the exact Gauss-admissible sign change (9)–(10), and the quantitative finite-color averaging estimate (13). The last agrees with the known finite-matrix virial mechanism cited above. Neither instantaneous coefficient sign nor its frozen average gives the full neutral Clifford operator: background-fermion terms at the same order, ordering, higher loops, physical cutoff sources and actual dynamical errors remain. The main higher-rank spectral assertion is unchanged, and these deductions await independent review.
