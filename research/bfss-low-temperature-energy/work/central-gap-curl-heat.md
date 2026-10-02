# Central-gap curl heat bound

For a central ordered gap and eight arbitrary transverse block differences, the positive linear-commutator oscillator has enough zero-point energy to cover the exact fast fermion minimum. A finite Clifford average and a trace monotonicity lemma prove this without a commutator or amplitude restriction. The resulting coefficient-frozen heat bound is uniform in those amplitudes and in every finite external charge, apart from the dimension of its coefficient space. When only two transverse differences are active, a separate Hermitian linearization gives a stronger comparison with the scalar inertia.

The [entry](../ENTRY.md) and [problem](../input/problem.md) fix the physical normalization. The [exact oblique kinetic form](ordered-oblique-block-kinetic.md) supplies the frozen metric and charged momentum completion. The [ordered scalar block energy](ordered-scalar-block-energy.md) distinguishes the positive linear-commutator square used here from the complete quadratic Hessian. This distinction remains essential for a live comparison.

All thirty-three equations, their closed-form domains, and the charged heat argument passed the [independent review](central-gap-curl-heat-review.md).

## Algebraic setting

Let \(\mathcal H\) be a complex Hilbert space of dimension \(h\), and let \(D_2,\ldots,D_9\) be arbitrary Hermitian operators on it. Fix \(r>0\), and put

\[
D_1=rI,\qquad S=r^2I+\sum_{j=2}^9D_j^2.
\tag{1}
\]

For physical blocks of sizes \(p,q\), take \(\mathcal H=\operatorname{Hom}(\mathbb C^q,\mathbb C^p)\), \(h=pq\), and \(D_I Z=B_I^+Z-ZB_I^-\). In particular, \(D_1=rI\) is realized by scalar first blocks with difference \(r\). All full block matrices can obey the total-trace constraint. The algebra below holds for arbitrary Hermitian transverse operators, a class larger than the difference operators required by that realization.

For \(Y=(Y_2,\ldots,Y_9)\in\mathcal H^8\), define \(D:\mathcal H\to\mathcal H^8\) by \(Du=(D_2u,\ldots,D_9u)\), and set

\[
G=I+r^{-2}DD^*,\qquad
\langle Y,K_0Y\rangle
=r^2\|Y\|^2+\sum_{2\le i<j\le9}\|D_iY_j-D_jY_i\|^2,
\]
\[
(K_0)_{ij}=\delta_{ij}S-D_jD_i,
\qquad K_0\ge r^2I,\qquad G\ge I.
\tag{2}
\]

The order \(D_jD_i\) in the matrix entry follows by expanding each square and using Hermiticity. It cannot be exchanged for \(D_iD_j\) when the transverse operators do not commute. The oscillator frequency operator and its bosonic zero point are

\[
\Omega=(G^{1/2}K_0G^{1/2})^{1/2},\qquad
E_{\rm B}=\frac12\operatorname{Tr}_{\mathbb R}\Omega
=\operatorname{Tr}_{\mathcal H^8}\Omega,
\qquad \Omega\ge rI.
\tag{3}
\]

Here the real operator is the realification of the complex operator, so each complex eigenvalue occurs twice in the real trace. The gap follows directly from \(G^{1/2}K_0G^{1/2}\ge r^2G\ge r^2I\). This normalization corresponds to kinetic coefficient \(1/(2N)\) and potential coefficient \(N/2\); its frequency does not depend on \(N\).

## Clifford average

Use the real symmetric gamma matrices from the problem. An orthogonal change of spin basis puts them in the form

\[
\Gamma^1=\begin{pmatrix}I_8&0\\0&-I_8\end{pmatrix},\qquad
\Gamma^{a+1}=\begin{pmatrix}0&c_a\\c_a^{\mathsf T}&0\end{pmatrix},
\quad 1\le a\le8,
\]
\[
c_ac_b^{\mathsf T}+c_bc_a^{\mathsf T}
=c_a^{\mathsf T}c_b+c_b^{\mathsf T}c_a=2\delta_{ab}I_8.
\tag{4}
\]

The two eigenspaces of \(\Gamma^1\) have equal dimension because any other gamma interchanges them. Its anticommutation with the other gamma matrices gives the off-diagonal form in (4).

For \(s=1,\ldots,8\), let \(U_s\) have column \(a\) equal to \(c_ae_s\), where \(e_s\) is the standard real basis. The following identities include all repeated-index cases:

\[
U_s^{\mathsf T}U_s=I_8,\qquad
\frac18\operatorname{Tr}
(c_a^{\mathsf T}c_i c_j^{\mathsf T}c_b)
=\delta_{ai}\delta_{jb}-\delta_{aj}\delta_{ib}
+\delta_{ab}\delta_{ij}.
\tag{5}
\]

For the first identity, \(c_a^{\mathsf T}c_b\) is skew when \(a\ne b\), by (4). For the second, write \(\gamma_a=\Gamma^{a+1}\). The indicated trace is the lower chiral trace of \(\gamma_a\gamma_i\gamma_j\gamma_b\). The full sixteen-dimensional trace is \(16\) times the displayed delta combination, by Clifford anticommutation and cyclicity. Its correction involving \(\Gamma^1\) vanishes: choose \(k\) outside \(\{a,i,j,b\}\) and conjugate the product \(\Gamma^1\gamma_a\gamma_i\gamma_j\gamma_b\) by \(\gamma_k\). The five sign changes negate its trace. Thus the chiral trace is half the full trace, proving (5).

For this section only, abbreviate \(A_a=D_{a+1}\). Define

\[
F=\sum_{a=1}^8c_a\otimes A_a,\qquad
\mathscr D=\sum_{I=1}^9\Gamma^I\otimes D_I
=\begin{pmatrix}rI&F\\F^*&-rI\end{pmatrix},
\]
\[
\frac12\operatorname{Tr}|\mathscr D|
=\operatorname{Tr}\sqrt{r^2I+FF^*}.
\tag{6}
\]

Indeed the square of the displayed block matrix has diagonal blocks \(r^2I+FF^*\) and \(r^2I+F^*F\), which have the same spectrum since \(F\) is square.

Put \(Q=DD^*\), so \(Q_{ab}=A_aA_b\), and define a finite average of orthogonal conjugations by

\[
\Phi(X)=\frac18\sum_{s=1}^8
(U_s^{\mathsf T}\otimes I)X(U_s\otimes I).
\]
\[
\Phi(r^2I+FF^*)_{ab}
=\delta_{ab}S+A_aA_b-A_bA_a
=(K_0+Q)_{ab}.
\tag{7}
\]

This follows by substituting (5) into the matrix entries of the average. The average preserves the trace and the identity.

For every positive \(X\) and positive invertible \(R\), expansion of a Hilbert--Schmidt square gives

\[
\operatorname{Tr}X^{1/2}
\le\frac12\operatorname{Tr}(XR^{-1}+R),
\qquad
0\le\|R^{-1/2}X^{1/2}-R^{1/2}\|_{\rm HS}^2.
\tag{8}
\]

Apply (8) to each conjugate of \(X=r^2I+FF^*\), with the common \(R=\Phi(X)^{1/2}\), and average. The left side is unchanged by every conjugation, while the right side becomes \(\operatorname{Tr}\Phi(X)^{1/2}\). Equations (6)–(7) therefore prove

\[
\boxed{\quad
\frac12\operatorname{Tr}|\mathscr D|
\le\operatorname{Tr}\sqrt{K_0+Q}.
\quad}
\tag{9}
\]

## Trace monotonicity

The second ingredient is a general finite-dimensional trace inequality. For any \(K\ge r^2I\) and \(Q\ge0\),

\[
\operatorname{Tr}\sqrt{K+Q}
\le\operatorname{Tr}\sqrt{K^{1/2}(I+Q/r^2)K^{1/2}}.
\tag{10}
\]

Here is a direct proof. Write \(K=r^2A^2\), with \(A\ge I\), and \(Q=r^2B\), with \(B\ge0\). For \(0\le t\le1\), set

\[
A_t=I+t(A-I),\quad
P_t=A_tBA_t,\quad M_t=A^2+P_t,\quad
C_t=(A-I)A_t^{-1}\ge0.
\tag{11}
\]

The matrix \(C_t\) commutes with \(A\), and \(\dot P_t=C_tP_t+P_tC_t\). Differentiating the trace of the positive square root and using trace cyclicity gives

\[
\begin{aligned}
\frac{d}{dt}\operatorname{Tr}\sqrt{M_t}
&=\frac12\operatorname{Tr}
\bigl[M_t^{-1/2}(C_tP_t+P_tC_t)\bigr]\\
&=\operatorname{Tr}C_t
\bigl(M_t^{1/2}-A M_t^{-1/2}A\bigr)\ge0.
\end{aligned}
\tag{12}
\]

For the last inequality, \(M_t\ge A^2\) implies \(M_t^{1/2}\ge A\) and \(M_t^{-1/2}\le A^{-1}\); hence the operator in parentheses is positive. Its product with \(C_t\ge0\) has nonnegative trace. At the endpoints, \(M_0=A^2+B\) and \(M_1=A(I+B)A\). Multiplication by \(r\) now proves (10). No comparison in the operator order between the two matrices inside the square roots of (10) is required.

Apply (10) with \(K=K_0\) and \(Q=DD^*\). The positive matrices \(K_0^{1/2}GK_0^{1/2}\) and \(G^{1/2}K_0G^{1/2}\) have the same spectrum, as the two squared singular-value operators of \(G^{1/2}K_0^{1/2}\). Combining (3), (9), and (10) gives the required comparison for all eight transverse matrices:

\[
\boxed{\quad
E_{\rm B}
=\operatorname{Tr}\sqrt{G^{1/2}K_0G^{1/2}}
\ge\operatorname{Tr}\sqrt{K_0+DD^*}
\ge\frac12\operatorname{Tr}|\mathscr D|.
\quad}
\tag{13}
\]

## Two-direction strengthening

In this section impose the additional hypothesis \(D_2=a\), \(D_3=b\), and \(D_j=0\) for \(j\ge4\), where \(a,b\) are arbitrary Hermitian operators. Then \(S=r^2I+a^2+b^2\). The six inactive transverse components each contribute \(S^{1/2}\) to \(\Omega\). On the two active components, put

\[
d=\begin{pmatrix}a\\b\end{pmatrix},\qquad
J=\begin{pmatrix}0&I\\-I&0\end{pmatrix},\qquad
M=r^2I_{2h}+dd^*,\qquad C=[a,b].
\tag{14}
\]

Direct multiplication gives

\[
G_2=M/r^2,\qquad
K_{0,2}=JMJ^*
=\begin{pmatrix}r^2I+b^2&-ba\\-ab&r^2I+a^2\end{pmatrix}.
\tag{15}
\]

The operator

\[
H_1=\frac{i}{r}M^{1/2}JM^{1/2}=H_1^*,\qquad
H_1^2=G_2^{1/2}K_{0,2}G_2^{1/2}
\tag{16}
\]

therefore has absolute value equal to the active frequency operator.

Its characteristic polynomial has a smaller quadratic form. For \(\lambda\ne\pm r\), put \(A_\lambda=\lambda I_{2h}-irJ\). Since \(H_1\) is similar to \((i/r)JM\), the matrix determinant lemma and \(J^2=-I\) give

\[
\det A_\lambda=(\lambda^2-r^2)^h,\qquad
d^*A_\lambda^{-1}\frac{iJ}{r}d
=\frac{(i\lambda/r)C+a^2+b^2}{\lambda^2-r^2},
\tag{17}
\]
\[
\begin{aligned}
\det(\lambda I_{2h}-H_1)
&=\det A_\lambda\,
\det\left(I-d^*A_\lambda^{-1}\frac{iJ}{r}d\right)\\
&=\det\left(\lambda^2I-\frac{i\lambda}{r}C-S\right).
\end{aligned}
\tag{18}
\]

Both sides of (18) are polynomials, so the identity also holds at \(\lambda=\pm r\).

Now introduce the Hermitian operator

\[
H_2=\begin{pmatrix}iC/r&S^{1/2}\\S^{1/2}&0\end{pmatrix}=H_2^*.
\tag{19}
\]

For \(\lambda\ne0\), its lower-right Schur complement gives

\[
\det(\lambda I_{2h}-H_2)
=\lambda^h\det\left(\lambda I-\frac{i}{r}C-\frac{S}{\lambda}\right)
=\det\left(\lambda^2I-\frac{i\lambda}{r}C-S\right).
\tag{20}
\]

Polynomial continuation covers \(\lambda=0\). Thus \(H_1\) and \(H_2\) have the same real eigenvalues with multiplicity. With \(Z=\operatorname{diag}(I,-I)\), the triangle inequality and unitary invariance of the trace norm imply

\[
\operatorname{Tr}|H_1|=\|H_2\|_1
\ge\left\|\frac{H_2-ZH_2Z}{2}\right\|_1
=\left\|\begin{pmatrix}0&S^{1/2}\\S^{1/2}&0\end{pmatrix}\right\|_1
=2\operatorname{Tr}S^{1/2}.
\tag{21}
\]

Adding the six inactive components proves

\[
\boxed{\quad E_{\rm B}=\operatorname{Tr}\Omega
\ge8\operatorname{Tr}S^{1/2}.\quad}
\tag{22}
\]

There is no expansion in \(a/r\), \(b/r\), or \([a,b]/r^2\) in this argument.

## Fermion comparison

Return to all eight arbitrary transverse operators from (1). Writing \(T=\sum_{j=2}^9\Gamma^j\otimes D_j\), its anticommutation with \(\Gamma^1\) gives

\[
\mathscr D^2=r^2I+T^2\ge r^2I,
\qquad |\mathscr D|\ge rI.
\tag{23}
\]

Apply (8) with \(X=\mathscr D^2\) and \(R=I_{16}\otimes S^{1/2}\). The spin trace of every \(\Gamma^i\Gamma^j\), \(i\ne j\), vanishes, giving the first inequality below. The middle identity is the complete cross-fermion minimum in the physical normalization, and (13) proves the last inequality:

\[
\operatorname{Tr}|\mathscr D|
\le16\operatorname{Tr}S^{1/2},\qquad
\epsilon_{\rm f}=-\frac12\operatorname{Tr}|\mathscr D|,
\qquad E_{\rm B}+\epsilon_{\rm f}\ge0.
\tag{24}
\]

The bound \(E_{\rm B}\ge8\operatorname{Tr}S^{1/2}\) proved in (22) has only the two-direction hypothesis. The general cancellation instead follows from the sharper fermion comparison (13), without asserting that stronger scalar-inertia bound.

There are \(16h\) complex fermion modes, and the fast Clifford module can be written as \(\mathcal F_{\rm f}=\Lambda(\mathbb C^{16}\otimes\mathcal H)\). Up to the fixed orientation convention, its Hamiltonian is \(F_{\rm f}=d\Gamma(\mathscr D)\); the scalar normal-ordering correction is zero because \(\operatorname{Tr}\mathscr D=0\). If \(\lambda_k\) are the eigenvalues of \(\mathscr D\), filling all negative modes yields

\[
F_{\rm f}=\epsilon_{\rm f}+F_{\rm exc},\qquad
F_{\rm exc}\ge0,\qquad
\operatorname{Tr}_{\mathcal F_{\rm f}}e^{-\beta F_{\rm f}}
=e^{-\beta\epsilon_{\rm f}}
\prod_{k=1}^{16h}(1+e^{-\beta|\lambda_k|}).
\tag{25}
\]

In particular all excitation frequencies in this product are at least \(r\).

## Frozen operator and charge

All coefficients in this section are fixed at the background (1), and the cross coordinate runs over the full real space \(\mathbb R^{16h}\). No block derivative is present. Use the same letters \(D,G,S,K_0,\Omega\) for their realifications when they act on real coordinate indices.

Let \(\mathcal E=\mathcal A\otimes\mathcal F_{\rm f}\), where \(\mathcal A\) is any finite-dimensional auxiliary space. Let \(\ell\) be any tuple of Hermitian operators on \(\mathcal E\), with one entry for each of the \(2h\) real orbital directions. Its entries can mix the auxiliary and fermion factors. Define the frozen operator by the closed oscillator form

\[
\begin{aligned}
q_{\rm fr}[f]={}&\frac1{2N}\left(
\|P_Yf\|^2+r^{-2}\|\ell f-D^*P_Yf\|^2\right)
+\frac N2\|K_0^{1/2}Yf\|^2
+\langle f,(I_{\mathcal A}\otimes F_{\rm f})f\rangle.
\end{aligned}
\tag{26}
\]

The coefficients are finite matrices, \(K_0>0\), and the potential is confining. This defines a semibounded Friedrichs operator \(H_{\rm fr}\) with compact resolvent on \(L^2(\mathbb R^{16h})\otimes\mathcal E\). The factor \(N>0\) may be any ambient coefficient.

The exact momentum completion from the oblique source gives

\[
\Pi=P_Y-DS^{-1}\ell,\qquad
\mathcal B=G^{1/2}\Pi-iN\Omega G^{-1/2}Y,
\tag{27}
\]
\[
\boxed{
H_{\rm fr}
=\frac1{2N}\mathcal B^*\mathcal B
+\frac1{2N}\ell^*S^{-1}\ell
+(E_{\rm B}+\epsilon_{\rm f})I
+I_{\mathcal A}\otimes F_{\rm exc}\ge0.
}
\tag{28}
\]

This is first an identity on the compact smooth core and then one of closed forms. Its oscillator calculation uses only \([\Pi_i,Y_j]=-i\delta_{ij}I\). The finite Hermitian components of \(DS^{-1}\ell\) need not commute with one another or with \(F_{\rm f}\). All four displayed terms in (28) are positive, by (13) and (24). In particular no external Casimir estimate is required.

## Frozen heat trace

First take no coefficient space or charge, and add the exact scalar fermion minimum. The scalar operator is

\[
H_{\rm sc}=\frac1{2N}P_Y^*GP_Y
+\frac N2\langle Y,K_0Y\rangle+\epsilon_{\rm f}.
\tag{29}
\]

Let \(\omega_1,\ldots,\omega_{16h}\) be the real oscillator frequencies, namely each eigenvalue of the complex \(\Omega\) twice. Since \(\omega_j\ge r\), its exact heat trace and bound are

\[
\operatorname{Tr}e^{-\beta H_{\rm sc}}
=e^{-\beta(E_{\rm B}+\epsilon_{\rm f})}
\prod_{j=1}^{16h}(1-e^{-\beta\omega_j})^{-1}
\le(1-e^{-\beta r})^{-16h},\qquad \beta>0.
\tag{30}
\]

The corresponding estimate for (26) retains the entire fast Fock space and arbitrary finite charge:

\[
\boxed{\quad
\operatorname{Tr}e^{-\beta H_{\rm fr}}
\le(\dim\mathcal A)\,
\coth(\beta r/2)^{16h}.
\quad}
\tag{31}
\]

Here is a heat argument that does not suppose the charge commutes with the fast Hamiltonian. Let \(H_A\) be the matrix oscillator with covariant kinetic term \(\Pi^*G\Pi/(2N)\) and scalar potential \(N\langle Y,K_0Y\rangle/2\), and let \(H_0\) be its scalar version with \(\Pi=P_Y\). The unitary-connection heat domination gives, for its diagonal kernel,

\[
0\le K_A(\beta;Y,Y)\le k_0(\beta;Y,Y)I_{\mathcal E}.
\tag{32}
\]

For completeness, a constant real linear coordinate change makes the kinetic metric Euclidean. Trotter subdivision into each one-dimensional covariant kinetic term expresses its heat transport as a scalar Gaussian kernel times a unitary matrix: along a coordinate line a constant Hermitian connection is removed by a unitary exponential. Multiplication by the scalar oscillator potential preserves the domination. The product formula therefore bounds the kernel norm by the scalar oscillator kernel. The diagonal matrix kernel is positive, as follows from the semigroup law and self-adjointness, which proves the operator inequality (32). This remains valid for noncommuting connection components.

The positive constant matrix \(\ell^*S^{-1}\ell/(2N)\) can be discarded for an upper heat trace bound by the min--max principle. Golden--Thompson followed by (32) then gives

\[
\begin{aligned}
\operatorname{Tr}e^{-\beta H_{\rm fr}}
&\le\operatorname{Tr}e^{-\beta(H_A+I_{\mathcal A}\otimes F_{\rm f})}\\
&\le\operatorname{Tr}\left(e^{-\beta H_A}e^{-\beta(I_{\mathcal A}\otimes F_{\rm f})}\right)\\
&\le\left(\operatorname{Tr}e^{-\beta H_0}\right)
(\dim\mathcal A)\operatorname{Tr}_{\mathcal F_{\rm f}}e^{-\beta F_{\rm f}}\\
&=(\dim\mathcal A)e^{-\beta(E_{\rm B}+\epsilon_{\rm f})}
\frac{\prod_{k=1}^{16h}(1+e^{-\beta|\lambda_k|})}
{\prod_{j=1}^{16h}(1-e^{-\beta\omega_j})}.
\end{aligned}
\tag{33}
\]

The finite coefficient matrix is bounded, and the oscillator heat operators are trace class, so the displayed Golden--Thompson inequality follows also by finite spectral exhaustion. Equation (31) now follows from (3), (23), and (24). It has no dependence on the norm of \(\ell\). For \(\ell=0\), the product in the last line is the exact full fast heat trace.

## Scope

Equations (13), (28), (30), and (31) hold for a central gap and all eight arbitrary Hermitian transverse differences. The stronger scalar-inertia estimate (22) requires at most two independent transverse differences; a fixed orthogonal rotation of the eight spatial coordinates puts that case into the displayed two-direction form. No corresponding stronger scalar-inertia bound for all eight directions is proved here. The trace monotonicity argument uses the scalar gap \(D_1=rI\); a noncentral positive \(D_1\) is outside this theorem.

The potential in (26) is the positive linear-commutator square \(V_{\rm lin}\). The actual quartic also contains the signed pairing of internal and cross commutators, as recorded in the scalar block source. Likewise, the actual oblique kinetic square contains \(C_Y^*P_B\); its annihilation expansion contains the moving divergence from the oblique kinetic source. Neither term is included in the frozen operator above. No lower bound for their combination, no coherent live child heat comparison, and no global thermal limit follows from (31).
