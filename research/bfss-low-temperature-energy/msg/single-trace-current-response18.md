# Cubic fermion-current estimate

This note answers the current and force part of the [single-trace moment task](single-trace-moment-task18.md), with the Hamiltonian and all sixteen Majoranas of the [problem](../input/problem.md). It does not bound the Gibbs kinetic stress and therefore does not prove the requested fourth-moment theorem.

## Statement

Write

\[
F_I(Y)=-\frac12\sum_{\alpha,\beta}\Gamma^I_{\alpha\beta}\operatorname{Tr}\bigl(\psi_\alpha[Y,\psi_\beta]\bigr),\qquad
f_I(X)=X_I^3-\frac{\operatorname{Tr}X_I^3}{N}\mathbf1,
\]

and let \(\delta_f F=\sum_I F_I(f_I)\). At every bosonic configuration, on the complete fermion space,

\[
-8(N-1)\sum_I\operatorname{Tr}|X_I|^3\,\mathbf1
\le\delta_fF\le
8(N-1)\sum_I\operatorname{Tr}|X_I|^3\,\mathbf1.
\tag{1}
\]

No singlet restriction or fermion occupation cutoff is used. Consequently the same multiplication-operator form bound holds on singlets. The scalar trace correction in \(f_I\) drops out exactly.

A sharper version, with \(S_4=\sum_I\operatorname{Tr}X_I^4\), is

\[
\|\delta_fF\|
\le 8\,9^{1/4}
\left[\frac{N(N^2-1)(3N^2-7)}{15}\right]^{1/4}
S_4^{3/4}
\le 8(9/5)^{1/4}N^{5/4}S_4^{3/4}.
\tag{2}
\]

## Normalization

For any Hermitian \(Y\), diagonalize it with eigenvalues \(y_1,\ldots,y_N\). Color conjugation is unitarily implemented on the full fermion representation. For each root pair \(i<j\), choose the orthonormal Hermitian generators

\[
t^{(1)}_{ij}=\frac{E_{ij}+E_{ji}}{\sqrt2},\qquad
t^{(2)}_{ij}=\frac{-i(E_{ij}-E_{ji})}{\sqrt2}.
\]

Their Majorana coefficients \(\xi_\alpha,\eta_\alpha\) satisfy \(\{\xi_\alpha,\xi_\beta\}=\{\eta_\alpha,\eta_\beta\}=\delta_{\alpha\beta}\), with mixed anticommutators zero. Hence

\[
c_\alpha=\frac{\xi_\alpha+i\eta_\alpha}{\sqrt2},\qquad
\{c_\alpha,c_\beta^\dagger\}=\delta_{\alpha\beta},
\]

and \(\psi_{\alpha,ij}=c_\alpha^\dagger\), \(\psi_{\alpha,ji}=c_\alpha\). Direct substitution into the original coefficient \(-1/2\) gives the root contribution

\[
F_{I,ij}(Y)=(y_i-y_j)c^\dagger\Gamma^Ic.
\tag{3}
\]

Every \(\Gamma^I\) has eight eigenvalues \(+1\) and eight eigenvalues \(-1\): it squares to the identity and anticommutes with any other \(\Gamma^J\), which exchanges the two eigenspaces. In particular \(\operatorname{tr}\Gamma^I=0\), so the centered and uncentered number forms in (3) agree. Thus one root has spectral extrema \(\pm8|y_i-y_j|\). Distinct roots involve disjoint complex CAR modes; their even bilinears commute, and their extreme occupations can be chosen simultaneously. The Cartan fermions do not occur. Therefore

\[
\boxed{\|F_I(Y)\|=8\sum_{i<j}|y_i-y_j|.}
\tag{4}
\]

This computation retains \(16\binom N2\) complex root modes and \(16(N-1)\) real Cartan modes, exactly the \(16(N^2-1)\) real Majoranas in the problem. It has also been checked independently by a separate root-CAR derivation.

For \(Y=f_I\), differences are \(x_i^3-x_j^3\); hence

\[
\sum_{i<j}|x_i^3-x_j^3|
\le\sum_{i<j}(|x_i|^3+|x_j|^3)
=(N-1)\operatorname{Tr}|X_I|^3.
\]

Taking the triangle inequality over the nine directions proves (1).

## Sharp fourth-moment refinement

Order \(x_1\le\cdots\le x_N\), and put \(w_k=2k-N-1\). Monotonicity of the scalar cube gives

\[
\sum_{i<j}|x_i^3-x_j^3|=\sum_{k=1}^Nw_kx_k^3.
\]

Hölder's inequality and the fourth-power sum give

\[
\sum_kw_kx_k^3
\le\left(\sum_kw_k^4\right)^{1/4}
\left(\sum_kx_k^4\right)^{3/4},\qquad
\sum_kw_k^4=\frac{N(N^2-1)(3N^2-7)}{15}.
\tag{5}
\]

The one-direction constant is sharp even on traceless matrices: equality holds when \(x_k=cw_k\), \(c\ge0\). Applying (5) in each direction and \(\sum_I S_I^{3/4}\le9^{1/4}(\sum_I S_I)^{3/4}\) proves (2). Sharpness is claimed for the individual-direction estimate, not for the sum over distinct gamma directions.

For any \(\varepsilon>0\), (2) implies the convenient scalar bound

\[
\|\delta_fF\|
\le\varepsilon Nm^2S_4+
\frac{3888}{5\varepsilon^3m^6}N^2.
\tag{6}
\]

Indeed, \(b s^{3/4}\le a s+27b^4/(256a^3)\), and the fourth power of the last coefficient in (2) is \(4096(9/5)N^5\). Thus the fermion term has precisely the order needed to absorb into the cubic variation of the original mass term, with an \(O_m(N^2)\) remainder.

## Quartic force

The original bosonic quartic potential is

\[
V_4=-\frac N4\sum_{I,J}\operatorname{Tr}[X_I,X_J]^2.
\]

Its derivative in the nine cubic directions is

\[
\delta_fV_4
=N\sum_{I,J}\operatorname{Re}\operatorname{Tr}
\bigl([X_I,X_J]^*[X_I^3,X_J]\bigr)\ge0.
\tag{7}
\]

To check the coefficient, variation of the square supplies a factor two, and interchange of \(I,J\) makes the two varied commutators equal. To check the sign, diagonalize \(X_I\) separately for each ordered pair; that pair's summand becomes

\[
\sum_{a,b}(x_a-x_b)(x_a^3-x_b^3)|(X_J)_{ab}|^2
=\sum_{a,b}(x_a-x_b)^2(x_a^2+x_ax_b+x_b^2)|(X_J)_{ab}|^2\ge0.
\tag{8}
\]

The scalar subtraction in \(f_I\) again has no effect. The mass variation is exactly

\[
\delta_fV_m=Nm^2S_4,
\tag{9}
\]

because each \(X_I\) is traceless.

## Divergence and quantum correction

Take derivatives in the original Euclidean coordinates \(x_I^a\), with \(\operatorname{Tr}t^at^b=\delta_{ab}\). For one matrix,

\[
Df_X(A)=P_0(X^2A+XAX+AX^2),\qquad
P_0(B)=B-\frac{\operatorname{Tr}B}{N}\mathbf1.
\]

The completeness identities

\[
\sum_at^at^a=(N-1/N)\mathbf1,\qquad
\sum_at^aAt^a=\operatorname{Tr}(A)\mathbf1-A/N
\]

and \(\operatorname{Tr}X=0\) give

\[
\operatorname{div}f=(2N-3/N)\sum_I\operatorname{Tr}X_I^2,\qquad
\Delta\operatorname{div}f=18(2N-3/N)(N^2-1).
\tag{10}
\]

For the symmetric differential operator \(A_f=\tfrac12(f\cdot p+p\cdot f)\), the formal core identity is

\[
i[H_{N,m},A_f]
=\frac1N p_\mu(\partial_\mu f_\nu)p_\nu
-\frac1{4N}\Delta\operatorname{div}f
-\delta_fV_4-Nm^2S_4-\delta_fF.
\tag{11}
\]

Repeated real coordinate indices in (11) are summed. The Jacobian \(Df\) is symmetric because \(f\) is the gradient of \(\tfrac14\sum_I\operatorname{Tr}X_I^4\) on the traceless subspace. It is positive semidefinite: in a spectral basis its unrestricted entries have factors \(x_a^2+x_ax_b+x_b^2\ge0\), and restriction to the traceless subspace preserves the quadratic-form sign. Consequently the first term in (11) is a positive quadratic form. The correction \(-\Delta\operatorname{div}f/(4N)\) is an explicit scalar of order \(-N^2\).

Equation (11) is an algebraic identity on compactly supported smooth vectors. Passing to its Gibbs expectation requires an admissible cutoff argument; this note does not assume that an unbounded commutator automatically has zero thermal trace.

If such a Ward passage is justified and the additional bound

\[
\frac1N\left\langle p_\mu(\partial_\mu f_\nu)p_\nu\right\rangle
\le C_{m,\beta}N^2
\tag{12}
\]

holds uniformly in rank and in the prescribed compact inverse-temperature interval, then (6)–(11), with \(\varepsilon<1\), yield \(\langle S_4\rangle=O_{m,\beta}(N)\). The requested quantity obeys

\[
\operatorname{Tr}\left(\sum_IX_I^2\right)^2\le9\sum_I\operatorname{Tr}X_I^4=9S_4.
\]

The missing estimate is (12), together with the Ward-domain passage if it has not been supplied elsewhere. Fermion normalization, the traceless projection, the quartic force sign, and the quantum divergence correction introduce no further rank obstruction.

An independent algebra audit checked the Young constant in (6), the ordered-pair coefficient and sign in (7), both divergence formulas in (10), and the symmetrization and scalar correction in (11); no correction was needed.
