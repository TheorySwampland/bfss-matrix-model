# SU(2) one-loop Gauss coercivity

Date: 2026-10-23. Batch: 088. Status: an exact positive square decomposition of the leading bosonic one-loop coefficient for all nine SU(2) child matrices, subject to the physical bosonic Gauss constraint. The lower constant is uniform, including degenerate and arbitrarily anisotropic child configurations, but is not claimed optimal. This is a classical-background effective-action statement, not an inequality for the full quantum Clifford operator. The unit [ENTRY](../ENTRY.md) was read fully.

The [two-Pauli radial symbol](survivor-one-loop-radial-symbol.md) supplied the interaction convention and a sharp energy bound on its specified invariant sector. The present calculation removes that spatial/color restriction at zero relative center velocity. Its [symbolic source](su2-one-loop-gauss-coercivity.py) and [record](su2-one-loop-gauss-coercivity.json) verify the new Lorentz and Gauss square identities without rerunning a Floquet expansion.

## Physical input

Write the nine traceless Hermitian child matrices and their velocities as

$$
B_i=\sum_{a=1}^3X_{ia}\sigma_a,\qquad
\dot B_i=\sum_{a=1}^3P_{ia}\sigma_a,
\qquad X,P\in\mathbb R^{9\times3}.
\tag{1}
$$

Here $P$ denotes the velocity matrix; the canonical scalar momenta in this Pauli convention are twice these entries. Set $G=X^TX$, $K=P^TP$. The bosonic child energy and Gauss constraint are

$$
H_{\mathrm c}=\operatorname{tr}K+4\operatorname{tr}(\operatorname{adj}G),
\qquad X^TP=P^TX.
\tag{2}
$$

No periodicity, rank assumption on $X$, or compact child region is imposed. Equation (2) is the zero-classical-fermion Gauss law. The quantum Gauss law also contains fermionic generators.

For a static rank-one spectator at separation $m$, the leading bosonic on-shell one-loop term is

$$
\mathcal V_1=-\frac{15}{16m^7}\mathcal I_{\mathrm c},
\qquad
\mathcal I_{\mathrm c}=\operatorname{STr}\left(
F^\mu{}_{\nu}F^\nu{}_{\lambda}F^\lambda{}_{\sigma}F^\sigma{}_{\mu}
-\frac14(F_{\mu\nu}F^{\mu\nu})^2\right),
\tag{3}
$$

with $F_{0i}=\dot B_i$, $F_{ij}=i[B_i,B_j]$ and signature $(-,+,\ldots,+)$. The primary input is equation (21) of [Taylor–Van Raamsdonk, hep-th/9812239](https://arxiv.org/pdf/hep-th/9812239); the compatible Minkowski convention is recorded in equations (4)–(6) of [hep-th/9712159](https://arxiv.org/pdf/hep-th/9712159). Background-fermion terms occur at the same inverse-separation order. Only the displayed bosonic term is evaluated here.

## Color sphere and simple magnetic form

For a homogeneous degree-four polynomial in commuting color symbols, the Pauli symmetrized trace is exactly ten times normalized spherical averaging:

$$
\operatorname{STr}(\sigma_a\sigma_b\sigma_c\sigma_d)
=10\langle n_an_bn_cn_d\rangle_{S^2}
=\frac23(\delta_{ab}\delta_{cd}+\delta_{ac}\delta_{bd}+\delta_{ad}\delta_{bc}).
\tag{4}
$$

Let $X_a$ denote the columns of $X$. At a color direction $n$, the electric vector and magnetic two-form are

$$
E_n=Pn,\qquad
B_n=-2(n_1X_2\wedge X_3+n_2X_3\wedge X_1+n_3X_1\wedge X_2).
\tag{5}
$$

Every $B_n$ lies in the exterior square of a space of dimension at most three, so it is simple. For an electric vector $E$ and any such magnetic two-form $B$, the commuting Lorentz contraction in (3) equals

$$
\mathscr I(E,B)=(|B|^2-|E|^2)^2+4|E\wedge B|^2.
\tag{6}
$$

One may rotate $B$ into one coordinate two-plane and contract the tensor there, leaving all electric components present. The archived script instead checks (6) directly in ten Lorentz dimensions with all nine electric components and a general three-dimensional magnetic pseudovector. In particular, the scalar invariant is nonnegative even without Gauss; its coercivity in the energy requires more.

Use spatial and color rotations to put

$$
X=\begin{pmatrix}S\\0\end{pmatrix},\quad
S=\operatorname{diag}(x_1,x_2,x_3),\quad x_a\ge0,
\qquad P=\begin{pmatrix}A\\C\end{pmatrix},\quad C\in\mathbb R^{6\times3}.
\tag{7}
$$

This choice is possible with physical proper rotations; unused spatial directions accommodate a determinant correction. It remains valid when some $x_a=0$. Define

$$
\begin{gathered}
D=\operatorname{diag}(x_2x_3,x_3x_1,x_1x_2),\quad J=4D^2,\quad T=C^TC,\\
K=A^TA+T,\quad Q=\frac12(DA+A^TD),\quad
j=\operatorname{tr}J,\quad k=\operatorname{tr}K,\quad H_{\mathrm c}=j+k.
\end{gathered}
\tag{8}
$$

In these coordinates $|B_n|^2=n^TJn$, $|E_n|^2=n^TKn$, and

$$
|E_n\wedge B_n|^2=4(n^TQn)^2+(n^TTn)(n^TJn).
\tag{9}
$$

The first term keeps the component of $E_n$ normal to the magnetic plane inside the first three spatial directions; the second keeps all six perpendicular spatial directions. Applying

$$
15\langle(n^TLn)(n^TMn)\rangle
=\operatorname{tr}L\operatorname{tr}M+2\operatorname{tr}(LM)
\tag{10}
$$

to (6) gives the complete coefficient

$$
\begin{aligned}
\mathcal I_{\mathrm c}
={}&\frac23\big[(j-k)^2+2\operatorname{tr}(J-K)^2\big]\\
&+\frac{32}{3}\big[(\operatorname{tr}Q)^2+2\operatorname{tr}Q^2\big]
+\frac83\big[j\operatorname{tr}T+2\operatorname{tr}(TJ)\big].
\end{aligned}
\tag{11}
$$

Equation (11) includes every child velocity and every commutator. It does not use the equations of motion or Gauss yet.

## Exact coercive remainder

Put $d_a=D_{aa}$. The physical constraint in (2) says $x_aA_{ab}=x_bA_{ba}$, which implies

$$
d_bA_{ab}=d_aA_{ba}
\qquad(a\ne b).
\tag{12}
$$

There is no division by a singular value in this implication. Direct pairing of off-diagonal entries gives, under (12),

$$
\operatorname{tr}Q^2-\operatorname{tr}(D^2A^TA)
=\frac12\sum_{a<b}(d_aA_{ab}-d_bA_{ba})^2.
\tag{13}
$$

For arbitrary data the right side additionally contains $-\sum_{a<b}(d_bA_{ab}-d_aA_{ba})^2$. The script verifies this unconstrained polynomial identity and its exact incidence with the physical Gauss equations.

Substituting (13) into (11) and separating the trace of $J+K$ yields

$$
\boxed{
\begin{aligned}
\mathcal I_{\mathrm c}-\frac49H_{\mathrm c}^2
={}&\frac23(j-k)^2
+\frac43\left\|J+K-\frac{H_{\mathrm c}}3I_3\right\|_{\mathrm F}^2\\
&+\frac{32}{3}(\operatorname{tr}Q)^2
+\frac{32}{3}\sum_{a<b}(d_aA_{ab}-d_bA_{ba})^2
+\frac83j\operatorname{tr}T.
\end{aligned}}
\tag{14}
$$

All five terms are nonnegative. Thus the lower bound is uniform even on unbounded commuting valleys; no compactness of a normalized energy surface is needed. This also proves strict positivity at every positive bosonic energy.

For the upper bound, $|E\wedge B|^2\le|E|^2|B|^2$ gives $\mathscr I(E,B)\le(|E|^2+|B|^2)^2$. Since $J+K$ is positive semidefinite, (4) and (10) give

$$
\mathcal I_{\mathrm c}\le\frac23\big[H_{\mathrm c}^2+2\operatorname{tr}(J+K)^2\big]
\le2H_{\mathrm c}^2.
\tag{15}
$$

Consequently, for every physical bosonic SU(2) datum,

$$
\boxed{\frac49H_{\mathrm c}^2\le\mathcal I_{\mathrm c}\le2H_{\mathrm c}^2.}
\tag{16}
$$

The upper constant is attained by purely electric rank-one data with $X=0$. Optimality of the lower constant is not asserted. The sharper $10/21$ lower constant in the two-Pauli sector remains valid there and is not presumed universal.

Gauss cannot be dropped from the lower estimate. Take $X_1=e_1$, $X_2=e_2$, $X_3=0$ and let the only nonzero velocity column be $P_3=2e_1$. Then $J=K=\operatorname{diag}(0,0,4)$ and $Q=T=0$, so $\mathcal I_{\mathrm c}=0$ although $H_{\mathrm c}=8$. This datum violates $X^TP=P^TX$. It is included as an exact symbolic counterexample in the new record.

## Consequence and limit

At zero relative center velocity the specified leading potential therefore satisfies

$$
-\frac{15H_{\mathrm c}^2}{8m^7}
\le\mathcal V_1
\le-\frac{5H_{\mathrm c}^2}{12m^7}.
\tag{17}
$$

Thus its attractive sign is a property of the complete bosonic SU(2) Gauss surface, extending beyond a selected periodic orbit or two-Pauli invariant plane. The statement is instantaneous and needs no averaging. Its large-separation use still requires separation large compared with the actual child configuration and the applicable velocity scale.

This removes a possible sign failure in the bosonic leading coefficient, but it does not supply a radial force theorem for the full quantum state. Classical fermions have been set to zero, whereas the physical neutral Clifford fiber cannot be replaced by that operation. Fermionic terms at the same order, differential ordering, gauge corrections, higher loops and the long-time reconstruction error remain. A decaying attractive channel coefficient alone also does not construct a normalizable positive eigenstate amid open breakup channels. The original higher-rank spectral assertion remains unresolved.
