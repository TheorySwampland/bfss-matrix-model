# Extremal physical fermion seed

Date: 2026-10-12. Status: a new explicit research construction, not independently reviewed. This note supplies a constant physical fermionic highest vector and exact Yukawa contractions for a finite quantum trial. The vector becomes a normalizable trial only after multiplication by a spatial amplitude. No BFSS eigenstate is claimed.

## Construction

Use the [specified normalization](../input/69-bfss-higher-rank-excited-states.md), put $d=N^2-1$, and write the real symmetric spinor matrices as $\gamma^i$. Let

$$
A_1=\gamma^{12},\qquad A_2=\gamma^{34},\qquad A_3=\gamma^{56},
\qquad A=A_1+A_2+A_3,\qquad P=A_1A_2A_3.
$$

The three $A_p$ commute and square to $-I$. Their simultaneous eigenvalues are $i\epsilon_p$, with $\epsilon_p=\pm1$; each triple occurs twice in the complexified sixteen-dimensional spinor. Thus $A$ has eigenvalues $\pm3i$ of multiplicity two and $\pm i$ of multiplicity six. Direct multiplication gives

$$
A^3=-7A+6P,\qquad
J=A(-A^2)^{-1/2}=\frac12(A+P),\qquad
J^t=-J,\qquad J^2=-I.
\tag{1}
$$

For every color, choose the fermionic vacuum whose annihilator coefficient space is the $+i$ eigenspace of $J$. There are eight annihilators per color. The resulting unit vector $s_N\in F_N$, unique up to phase, has covariance

$$
\boxed{
\langle s_N,\theta_\alpha^a\theta_\beta^b s_N\rangle
=\delta_{ab}C_{\alpha\beta},
\qquad
C=\frac12(I+iJ).
}
\tag{2}
$$

All higher contractions obey the finite-dimensional fermionic Wick rule. This constructs the state without storing a vector of dimension $2^{8d}$.

The annihilator space is a tensor product of a spinor subspace and the complexified color space. Every real orthogonal color transformation preserves it. In particular, the lifted SU($N$) adjoint action preserves the vacuum line. SU($N$) is connected and has no nontrivial one-dimensional continuous character, so it acts trivially on this line. Therefore

$$
s_N\in F_N^{SU(N)}.
\tag{3}
$$

In fact the same statement holds for the color SO($d$) action: its sixteen-fold action on the Majorana space admits an honest Clifford lift, and its vacuum character is trivial. Only SU($N$) invariance is required below.

## Exact rotation type

Choose the fermionic Cartan convention

$$
M_{ij}=-\frac i4\sum_a
\theta_\alpha^a\gamma^{ij}_{\alpha\beta}\theta_\beta^a.
\tag{4}
$$

It gives the usual Spin(9) action on the Clifford module. For a real skew spinor matrix with positive skew eigenvalues $\nu_j$, the corresponding operator in (4) has maximum eigenvalue $\frac14\sum_j\nu_j$ per color. Equation (1) therefore shows that $M_{12}+M_{34}+M_{56}$ has a unique maximum eigenline, with eigenvalue $3d$, and that this line is exactly $\mathbb C s_N$.

The individual Cartan weights follow directly from (2):

$$
\langle M_{ij}\rangle=-\frac d8\operatorname{Tr}(\gamma^{ij}J),
$$

so they are $(d,d,d,0)$ for the planes $(12),(34),(56),(78)$. The state is a common eigenvector because these Cartan actions preserve its one-dimensional vacuum line.

The functional $(1,1,1,0)$ is dominant. Every positive root has nonnegative value on it. A raising operator with positive value kills a maximum eigenvector. A raising operator with value zero also kills $s_N$, since otherwise it would produce a different weight vector in the same unique maximum eigenspace. Hence

$$
\boxed{s_N\text{ is a physical highest vector of weight }(d,d,d,0).}
\tag{5}
$$

This also identifies the familiar highest three-form weight for one color, but the proof does not require the full one-color decomposition. At SU(3), it gives the exact constant physical type $(8,8,8,0)$, whose third row exceeds the ordinary exterior threshold cutoff.

## Yukawa contraction

Write

$$
B(X)=\sum_{a,i}X_i^a B_i^a,
\qquad
B_i^a=\frac i2 f_{abc}
\gamma^i_{\alpha\beta}\theta_\alpha^b\theta_\beta^c.
\tag{6}
$$

This is the fermionic multiplication term of the specified Hamiltonian. The trace-orthonormal generator convention gives

$$
\sum_{b,c}f_{abc}f_{ebc}=2N\delta_{ae}.
$$

The one-point expectation of $B_i^a$ vanishes, because (2) contracts the antisymmetric color tensor with $\delta_{bc}$. In the four-point Wick contraction the remaining two pairings agree. Consequently

$$
\boxed{
\langle s_N,B_i^aB_j^b s_N\rangle
=N\delta_{ab}
\operatorname{Tr}\!\left(\gamma^i C\gamma^j C^t\right).
}
\tag{7}
$$

For $i=j$, the trace is

$$
\operatorname{Tr}(\gamma^i C\gamma^i C^t)
=\frac14\left[16+\operatorname{Tr}(\gamma^iJ\gamma^iJ)\right].
$$

If $i\leq6$, conjugation by $\gamma^i$ changes the sign of the one $A_p$ containing $i$ and of $P$. The trace of the product with $J$ is zero. If $i\geq7$, conjugation leaves $J$ unchanged and the trace is $-16$. For a first-three-plane pair $(i,j)=(2p-1,2p)$, the imaginary part in (7) is

$$
-\frac i2\operatorname{Tr}(\gamma^i\gamma^jJ)=4i.
$$

Its real part vanishes. Cross terms between distinct such planes vanish by Clifford trace orthogonality. Thus each nonzero $2\times2$ spatial block of the Gram matrix in (7) is

$$
4N\delta_{ab}
\begin{pmatrix}1&i\\-i&1\end{pmatrix},
\tag{8}
$$

and all rows or columns from directions $7,8,9$ are zero. In particular,

$$
\boxed{
\|B(X)s_N\|^2
=4N\sum_{p=1}^3\sum_a
\big[(X_{2p-1}^a)^2+(X_{2p}^a)^2\big].
}
\tag{9}
$$

The rank-one block (8) gives the stronger vector identity

$$
B_{2p}^a s_N=i B_{2p-1}^a s_N,\qquad
B_i^a s_N=0\quad(i=7,8,9).
$$

Therefore, with $z_p^a=X_{2p-1}^a+iX_{2p}^a$,

$$
B(X)s_N=\sum_{p,a}z_p^a B_{2p-1}^a s_N.
\tag{10}
$$

This is holomorphic in the same isotropic variables used for the highest-weight bosonic polynomials. If $P(z)$ is such a polynomial, both $P(z)s_N$ and $P(z)B(X)s_N$ are harmonic vector-valued polynomials. Since the complete Yukawa multiplication $B(X)$ is gauge and rotation invariant, it preserves the exact total representation carried by $P(z)s_N$. These facts allow its kinetic energy to be evaluated without an approximate angular projection.

## Gaussian two-state form

Let $D=9d$, choose $\omega>0$, and normalize

$$
f_\omega(X)=\left(\frac{\omega}{\pi}\right)^{D/4}
e^{-\omega|X|^2/2}s_N,\qquad
g_\omega=\frac{Bf_\omega}{\|Bf_\omega\|}.
$$

They are orthogonal because the scalar Gaussian density is even and $B$ is linear. Both are smooth rapidly decreasing physical vectors of the exact type (5), and compact cutoffs approximate them in the Hamiltonian form domain.

Equation (9) gives

$$
S:=\|Bf_\omega\|^2=\frac{12Nd}{\omega}.
\tag{11}
$$

The quartic Gaussian expectation follows from its two independent spatial rows and the color Casimir contraction:

$$
\langle f_\omega,V_4 f_\omega\rangle
=\frac{9Nd}{\omega^2}.
\tag{12}
$$

The spatially invariant quartic potential weights every coordinate quadratic moment equally. Its degree four and radial Gaussian integration give

$$
\frac{\langle f_\omega,V_4B^2f_\omega\rangle}{S}
=\left(1+\frac4D\right)\frac{9Nd}{\omega^2}.
\tag{13}
$$

The homogeneous degrees of the two harmonic polynomials are zero and one. Their kinetic expectations are $D\omega/4$ and $(D+2)\omega/4$. Diagonal Yukawa expectations vanish by spatial parity, and the off-diagonal scalar kinetic/potential terms vanish for the same reason. The off-diagonal Yukawa term is $\sqrt S$. Thus the exact compressed quadratic form is

$$
\boxed{
\begin{pmatrix}
\dfrac{D\omega}{4}+\dfrac{9Nd}{\omega^2}
&
\sqrt{\dfrac{12Nd}{\omega}}
\\[6pt]
\sqrt{\dfrac{12Nd}{\omega}}
&
\dfrac{(D+2)\omega}{4}
+\dfrac{9Nd(1+4/D)}{\omega^2}
\end{pmatrix}.
}
\tag{14}
$$

For SU(3), its entries are

$$
a=18\omega+\frac{216}{\omega^2},\qquad
d_1=18.5\omega+\frac{228}{\omega^2},\qquad
b=\sqrt{\frac{288}{\omega}}.
$$

The least matrix eigenvalue is a rigorous sector ground-energy upper bound. The required lower bound on the actual sector essential threshold is a separate quantity. Neither the presence of a positive threshold nor this upper bound alone proves an eigenvalue below it. Radial and higher-polynomial extensions, numerical optimization, and the threshold comparison are developed separately in the finite quantum trial calculation.
