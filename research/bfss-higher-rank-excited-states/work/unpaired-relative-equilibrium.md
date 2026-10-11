# Unpaired relative equilibrium

Date: 2026-10-12. Status: a new explicit classical construction, pending independent review. This note addresses the remaining kinetic limitation of [four-color-obstruction.md](four-color-obstruction.md). It shows that Gauss law and the relative-equilibrium equations do not themselves force paired coordinate and momentum planes, even with four positive angular singular values. The constructed family nevertheless has a strict quantitative energy excess over breakup.

## Color frame

Use the two trace-orthogonal Cartan planes constructed from the SU(3) clock and shift matrices in [four-color-obstruction.md](four-color-obstruction.md), with orthonormal Hermitian bases $(A_0,A_1)$ and $(B_0,B_1)$. Within each pair the matrices commute. Their cross commutators obey

$$
\|[A_i,B_j]\|_{\mathrm{HS}}^2=1,
\qquad i,j\in\{0,1\},
$$

and the stronger linear identities

$$
\sum_{j=0}^1[B_j,[B_j,A_i]]=2A_i,
\qquad
\sum_{i=0}^1[A_i,[A_i,B_j]]=2B_j.
\tag{1}
$$

For example, with $X$ the cyclic shift and $B_0=(X+X^\dagger)/\sqrt6$, $B_1=(X-X^\dagger)/(i\sqrt6)$, the first sum is

$$
\frac23\bigl(2A_i-XA_iX^\dagger-X^\dagger A_iX\bigr)=2A_i,
$$

because the three cyclic permutations of a traceless diagonal matrix sum to zero. The other identity follows in the Fourier-conjugate basis.

## Configuration

Split eight spatial directions into orthogonal four-dimensional spaces $U_A\oplus U_B$. Let $J_A,J_B$ be orthogonal complex structures on these spaces. Choose orthonormal spatial vectors $u_A,v_A\in U_A$ and $u_B,v_B\in U_B$, and choose $q_A,q_B>0$.

The nine spatial matrices are specified by their color columns:

$$
X=\sqrt{q_A}(u_A A_0+v_A A_1)
 +\sqrt{q_B}(u_B B_0+v_B B_1),
\qquad
P=\Omega X,
$$

where the ninth spatial component is zero and

$$
\Omega=\omega_AJ_A\oplus\omega_BJ_B\oplus0,
\qquad
\omega_A=\sqrt{2q_B},\qquad
\omega_B=\sqrt{2q_A}.
\tag{2}
$$

The notation treats $X$ as a spatial vector with matrix entries; $\Omega$ acts only on the spatial index. Orthogonality of $U_A$ and $U_B$ prevents mixed Cartan contributions to Gauss law. Each remaining commutator lies within one commuting pair, so

$$
\sum_i[X_i,P_i]=0.
$$

The squared norms of the four orthogonal color columns are $(q_A,q_A,q_B,q_B)$. Hence $V=2q_Aq_B$. By (1), the force is $2q_BX_A+2q_AX_B$, and therefore

$$
\ddot X=\Omega^2X=-\nabla V(X).
$$

Thus $X(t)=e^{t\Omega}X(0)$, $P(t)=\Omega X(t)$ is an exact classical relative equilibrium of the undeformed bosonic model, with no compensating gauge rotation needed. Its kinetic and total energies are

$$
T=q_A\omega_A^2+q_B\omega_B^2=4q_Aq_B,
\qquad H=6q_Aq_B.
\tag{3}
$$

## Angular spectrum

Define the two absolute Kähler angles by

$$
\kappa_A=|u_A\cdot J_Av_A|\in[0,1],
\qquad
\kappa_B=|u_B\cdot J_Bv_B|\in[0,1].
$$

The angular two-form on $U_A$ has nonnegative skew singular values

$$
q_A\omega_A(1+\kappa_A),
\qquad q_A\omega_A(1-\kappa_A),
\tag{4}
$$

and similarly on $U_B$. For a direct calculation, take $u_A=e_1$ and $v_A=\kappa_Ae_2+\sqrt{1-\kappa_A^2}e_3$, with $J_Ae_1=e_2$, $J_Ae_3=e_4$. The squared-singular-value sum is $2q_A^2\omega_A^2(1+\kappa_A^2)$ and the product is $q_A^2\omega_A^2(1-\kappa_A^2)$, which gives (4).

When either $\kappa$ is nonzero, $X^TP$ has a nonzero antisymmetric entry within the corresponding Cartan pair. For example its absolute off-diagonal entry is $q_A\omega_A\kappa_A$. The paired ansatz has $X^TP=0$. The nonzero norm of this matrix is preserved under spatial rotations and color gauge transformations, so these configurations cannot be transformed into paired configurations at that instant. The property persists along the entire relative equilibrium.

Taking $0\le\kappa_A,\kappa_B<1$ gives four positive angular singular values. This supplies an explicit reason that a proposed reduction based only on Gauss law and stationarity is insufficient.

## Energy comparison

Let $S_A$ and $S_B$ be the sums of the two angular values assigned to the corresponding Cartan groups. Equation (4) gives

$$
S_A=2\sqrt2\,q_A\sqrt{q_B},
\qquad
S_B=2\sqrt2\,q_B\sqrt{q_A}.
$$

Any positive pair sums and any nonnegative distribution inside each pair can be realized by choosing $q_A,q_B$ and the Kähler angles. Eliminating the radii in (3) yields

$$
\boxed{E_{\mathrm{Cartan}}=\frac32(S_AS_B)^{2/3}.}
\tag{5}
$$

For ordered angular values $a\ge b\ge c\ge d\ge0$, the smallest product of pair sums is $(a+b)(c+d)$. Indeed the other two products exceed it by $(a-d)(b-c)$ and $(a-c)(b-d)$. Therefore every grouping in this family has

$$
E_{\mathrm{Cartan}}
\ge\frac32[(a+b)(c+d)]^{2/3}
\ge\frac3{2^{1/3}}[b(c+d)]^{2/3}.
$$

The sharp scalar upper estimate on the SU(2) function proved in [anisotropic-binding.md](anisotropic-binding.md) is

$$
F(b,c,d)\le\frac94[b(c+d)]^{2/3}
\qquad(b\ge c,d).
$$

Consequently, whenever the breakup threshold is positive,

$$
\boxed{
\frac{E_{\mathrm{Cartan}}}{F(b,c,d)}
\ge\frac{2^{5/3}}3\simeq1.058267>1.
}
\tag{6}
$$

Equality in the ratio requires $a=b=c=d$, where both Kähler angles vanish and the familiar paired equal-four finite well is recovered. Thus these additional stationary solutions provide no binding candidate. They show that a proof of the full classical obstruction must use a minimizing or energy comparison property beyond the relative-equilibrium equations alone.

No claim is made that this family exhausts unpaired relative equilibria, that every full minimizer has coordinate rank four, or that the full SU(3) energy always lies above breakup. Those remain distinct questions.
