# Late triangle bright column

Date: 2026-10-20. Batch 061. This note computes a nonzero complete decorated input column of the static principal \(T_{111}\to P_{004}\) coefficient. Both short-fermion placements, all Cartan contractions, mixed Gauss terms, and the retained first-order diagonal are included. The result is a selected output projection; the other output coefficients are not needed for its nonzero lower bound and were not computed.

The unit [ENTRY](../ENTRY.md) was reread in full. The new [bright-column script](late-triangle-bright-column.py) and its [successful run record](late-triangle-bright-column.txt) use the full Cartan Hamiltonian of [the preceding odd-column calculation](late-triangle-odd-column.md). A separate new [trace-difference calculation](late-triangle-w-trace.py), with its own [run record](late-triangle-w-trace.txt), supplies the cancellation recorded below. Neither earlier certificate was rerun.

## Convention

At the computed point,

$$
c_1=-\tfrac12e,\qquad c_2=\sqrt2\,u,\qquad c_3=\tfrac12e,
\qquad r_{12}=r_{23}=\tfrac32,\qquad s=r_{13}=1,
\qquad z=(f_1+i f_2)/\sqrt2.
$$

All eight transverse bosonic polarizations, all oriented fast fermions, and all 32 real Cartan generators are retained. The first coefficient is split as \(H_1=D+O\), with \(D\) fast-energy preserving and \([H_0,S_1]=-O\). The computed static tensor is

$$
b_{3,\mathrm{static}}
=P\left(
[H_2,S_1]
+\frac12[[D,S_1],S_1]
+\frac13[[O,S_1],S_1]
\right)P.
\tag{1}
$$

The retained \(D\) correction in (1) is nonzero in the present result. The full construction has 7,968 first-order monomials, including 2,304 retained terms, and 43,828 second-order monomials. Coefficients lie directly in \(\mathbb Q(i,\sqrt2,\sqrt3)\).

The input fast spinors on \(12\) and \(23\) use the horizontal \(S_-\) coordinates. The output fermion on \(31\) has physical chirality \(S_+\). Define

$$
K=\gamma^{f_1}\gamma^{f_2}|_{S_-}.
$$

In the explicit triality basis \(g_u=I\), the code identifies the coordinate spaces of \(S_-\) and \(S_+\). Intrinsically every displayed output matrix below carries the unitary map \(\gamma^u:S_-\to S_+\) on its left.

## Complete short-source matrix

Let \(N_{12}\) and \(N_{23}\) be the coefficients of

$$
\begin{aligned}
&F^\dagger_{31,\lambda}C_{13,u}C_{13,z}
F_{12,\mu}A_{23,z},\\
&F^\dagger_{31,\lambda}C_{13,u}C_{13,z}
A_{12,z}F_{23,\mu},
\end{aligned}
\tag{2}
$$

respectively. The initial long \(31\)-boson \(C_{31,z}\) is unchanged. All 64 entries of each matrix were computed. The result is

$$
\boxed{
N_{12}=\gamma^u\left(\frac{\sqrt2}{2}I-\frac{i\sqrt2}{6}K\right),
\qquad N_{23}=-N_{12}.
}
\tag{3}
$$

The separate terms in (1), for \(N_{12}\), are

| Contribution | Matrix, after the left factor \(\gamma^u\) |
| --- | --- |
| \([H_2,S_1]\) | \(5\sqrt2\,I/6\) |
| \(\frac12[[D,S_1],S_1]\) | \(\sqrt2\,I/6\) |
| \(\frac13[[O,S_1],S_1]\) | \(-\sqrt2\,I/2-i\sqrt2\,K/6\) |

Each of the three matrices changes sign for \(N_{23}\). Thus the actual antisymmetric short source uses

$$
N_{12}-N_{23}
=\sqrt2\,\gamma^u\left(I-\frac{i}{3}K\right).
\tag{4}
$$

This is a full decorated input map, rather than a bosonic-only contribution.

## Normalized actual column

Put

$$
R_\mu^\dagger
=F^\dagger_{12,\mu}C_{23,z}
-C_{12,z}F^\dagger_{23,\mu},
\qquad
J=\gamma^u\gamma^z|_{S_-},
\qquad
L=\gamma^z:S_+\to S_-.
$$

The actual normalized positive-cycle source columns are

$$
\begin{aligned}
S_{RC}
&=-\frac14\sum_{\mu,\nu}J_{\mu\nu}
R_\mu^\dagger C_{31,z}\Omega\otimes c_{C_+,\nu},\\
S_{RE}
&=-\frac14\sum_{\mu,\nu}L_{\mu\nu}
R_\mu^\dagger C_{31,z}\Omega\otimes c_{E_-,\nu}.
\end{aligned}
\tag{5}
$$

Here \(\|J\|_{\mathrm F}^2=\|L\|_{\mathrm F}^2=8\), and each \(R_\mu^\dagger C_{31,z}\Omega\) has squared norm two. Consequently both vectors in (5) have norm one. Their matrices obey \(KJ=iJ\) and \(KL=iL\); (4) therefore acts on the entire actual rank-four spin image as \((4\sqrt2/3)\gamma^u\).

For the unit output basis

$$
\Xi^A_{\lambda\nu}
=F^\dagger_{31,\lambda}C_{13,u}C_{13,z}C_{31,z}
\Omega\otimes c_{A,\nu},
\qquad A=C_+\ \text{or}\ E_-,
\tag{6}
$$

the two selected outputs are

$$
\begin{aligned}
\Pi_{\Xi^{C_+}}b_{3,\mathrm{static}}S_{RC}
&=-\frac{\sqrt2}{3}\sum_{\lambda,\nu}
(\gamma^uJ)_{\lambda\nu}\Xi^{C_+}_{\lambda\nu},\\
\Pi_{\Xi^{E_-}}b_{3,\mathrm{static}}S_{RE}
&=-\frac{\sqrt2}{3}\sum_{\lambda,\nu}
(\gamma^uL)_{\lambda\nu}\Xi^{E_-}_{\lambda\nu}.
\end{aligned}
\tag{7}
$$

No extra oscillator factorial occurs in (6): the two \(13\)-bosons have orthogonal polarizations \(u,z\). Each output in (7) has squared norm \((2/9)\cdot8=16/9\), hence norm \(4/3\). The two Cartan factors are orthogonal.

Under a common rescaling of center distances by \(s\), \(H_1\) scales as \(s^{-1/2}\), \(H_2\) as \(s^{-2}\), and \(S_1\) as \(s^{-3/2}\). Therefore the coefficient in (7) scales as \(s^{-7/2}\).

In the exact transported original source, the coefficients of (5) are \(-x_Rx_C\) and \(-x_Rx_E\), with leading terms

$$
-x_Rx_C=\frac{2\sqrt{3a_0}}v+O(v^{-3}),
\qquad
-x_Rx_E=\frac{2\sqrt{a_0}(\sqrt2-1)}v+O(v^{-3}).
$$

For this target, the \(CL/EL\) source terms can retain their long \(31\)-fermion, so they must not be discarded by an external-leg argument. Their coefficients are \(O(v^{-3})\), whereas the computed \(RC/RE\) terms are \(O(v^{-1})\). The opposite triangle has odd Cartan factors \(C_-,E_+\), orthogonal to the fixed factors in (6). In the unit-fiber convention, the positive \(RC\) projection therefore has leading norm

$$
\frac{8\sqrt{3a_0}}{3v}\,s_*^{-7/2}+O(v^{-3}).
\tag{8}
$$

Any common angular embedding normalization is external to (8).

The detector in (6) is annihilated by the bosonic cross-root trace \(Q_B=\sum_iA_{13,i}A_{31,i}\), because \(u\cdot z=z\cdot z=0\), and by the fermionic cross-root pair annihilator, because it contains no \(13\)-fermion. The complete geometric inventory, principal radiation consequence, and propagation qualification are recorded in [the principal radiation note](binary-principal-radiation-tensor.md). Equation (7) itself is the exact static coefficient and does not by itself prove a captured current.

## Preceding trace-difference cancellation

The other all-bosonic harmonic candidate considered in this batch was

$$
q_{\rm raw}
=T_{13,W}^\dagger C_{31,z}^{\,2}
-C_{13,z}^{\,2}T_{31,W}^\dagger,
\qquad
T_{\rho,W}^\dagger=\sum_{j=1}^7C_{\rho,f_j}^{\,2}.
$$

Its squared norm is 56. The separate fresh calculation contracts the full original short source
\(u_{12}z_{23}+z_{12}u_{23}-\frac12J_{\mu\nu}F^\dagger_{12,\mu}F^\dagger_{23,\nu}\)
against both terms of \(q_{\rm raw}\), including the same Cartan Hamiltonian. Before the common oscillator-overlap factor four, it gives

| Target contraction | Bosonic source | Two-fermion source | Sum |
| --- | ---: | ---: | ---: |
| \(T_{13,W}^\dagger C_{31,z}^{\,2}\) | \(10/3\) | \(-2\) | \(4/3\) |
| \(C_{13,z}^{\,2}T_{31,W}^\dagger\) | \(1\) | \(1/3\) | \(4/3\) |
| Difference | \(7/3\) | \(-7/3\) | \(0\) |

The nested terms in (1) vanish in these contractions. This candidate is dark only after the full source is included; its bosonic part alone is nonzero.

## Run scope

Both linked text records preserve their already-successful new prototype invocations. The durable scripts differ only by a portable helper-file path and were not rerun after the instruction to freeze. The computations establish the matrices and contractions stated above; they do not compute the other three symmetry-allowed odd covariant coefficients or the complete outgoing \(P_{004}\) image.
