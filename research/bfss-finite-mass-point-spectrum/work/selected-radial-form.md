# The complete selected radial form

Status: the positive sum of all three selected leading forms has derivative Gram matrix exactly equal to the identity. Its actual singlet rows admit an explicit Hermitian radial connection and an exact orthogonal square completion. The normal cubic coefficient has a strictly positive lower bound independent of rank. Consequently the complete actual selected leading kernel, rather than just the pure $K_8$ witness, is zero at almost every configuration after the radial derivative has been eliminated. On a fixed radial interval and a compact angular region separated from the cubic zero set, the resulting radial form has a positive lower bound even with free endpoints. The constants in this last bound are not controlled as rank changes. The explicit quantitative estimate retains a fermion contribution of order $(N^2-1)/r$ and supplies no order-$N^{-1}$ energy bound. Written 2026-10-12; this is a new dynamical derivation without a separate independent review.

## Actual row and weight

Use the actual BFSS zero state and notation of [the actual kernel transport](selected-kernel-transport.md):

$$
d=N^2-1,\qquad D=9d,\qquad
X=rn,\qquad
\Phi(r,n)=r^{(D-1)/2}\Omega(rn),\qquad
C_\alpha=\sqrt2c_\alpha/r.
\tag{1}
$$

The radial Clifford module is $44\oplus84\oplus128$. Let $A_{j,a}$, $1\leq a\leq n_j$, be the Hilbert--Schmidt orthonormal selected Cartan basis on branch $j$, where $(n_{44},n_{84},n_{128})=(450,1980,3900)$. Put

$$
M_{\alpha,j,a}=[C_\alpha,A_{j,a}],\qquad
\mathcal P(B)=\sum_j\frac j{n_j}\sum_a A_{j,a}^*BA_{j,a}.
\tag{2}
$$

The matrix channel $\mathcal P$ is unital. Its two- and three-form coefficients are the finite representation coefficients in [the selected core response](selected-core-bound.md#exact-branch-coefficient). All Clifford traces below are on the $256$-dimensional factor; the operators extend by the identity on its multiplicity space.

Use the weighted target space $\mathscr Y=\bigoplus_{\alpha,j,a}\mathcal F_N$ with norm

$$
\|y\|_{\mathscr Y}^2
=\sum_j\frac j{16n_j}\sum_{\alpha,a}\|y_{\alpha,j,a}\|^2.
\tag{3}
$$

Thus the squared leading norm integrated against $\chi^2$ is precisely $\sum_jj\,\ell_j(\chi)^2$, with $\ell_j$ defined in [the selected Clifford trial, equation (44)](selected-clifford-trial.md). The positive branch weights in (3) are essential to the normalization below.

For increasing spatial two- or three-index sets $I$, write

$$
Z_I=C^t\gamma^IC,\qquad
W_I=Z_I+\mathcal P(Z_I),\qquad
R_{ij}=iZ_{ij}/8,\qquad
H_I=i\mathbb E(F_I).
\tag{4}
$$

Here $H_I$ is the Hermitian perpendicular-fermion multiplier, not the Hamiltonian. It commutes with the radial Clifford algebra. Set $\tau_I(n)=\langle[n_i,n_j],n_k\rangle$ for $|I|=3$, and $|\tau|^2=\sum_{|I|=3}\tau_I^2$. The exact singlet rows are

$$
\begin{aligned}
D_{\alpha\alpha}\Phi&=-\frac i{\sqrt2}\Phi',\\
D_{\alpha\beta}\Phi
&=\frac1{\sqrt2r}\left[
\sum_{|I|=2}(\gamma^I)_{\alpha\beta}
\left(-R_I-\frac9{16}H_I\right)
+\sum_{|I|=3}(\gamma^I)_{\alpha\beta}
\left(3r^3\tau_I+\frac3{16}H_I\right)
\right]\Phi,\qquad \alpha\ne\beta.
\end{aligned}
\tag{5}
$$

The replacement of the orbital rotation by $-R_I$ uses $J_I\Phi=0$. It is applied only to the actual singlet. The matrices in (4), and all coefficients introduced below, depend on $n$ but not on $r$.

## Derivative Gram matrix

Define maps from the physical fermion fiber to $\mathscr Y$ by

$$
\begin{aligned}
(\mathsf B\psi)_{\alpha,j,a}
&=-\frac i{\sqrt2}M_{\alpha,j,a}\psi,\\
(\mathsf V_I\psi)_{\alpha,j,a}
&=\frac1{\sqrt2}\sum_\beta
(\gamma^I)_{\alpha\beta}M_{\beta,j,a}\psi,\\
\mathsf C&=3\sum_{|I|=3}\tau_I\mathsf V_I,\\
\mathsf F&=\sum_{|I|=2}\mathsf V_I f_I
+\sum_{|I|=3}\mathsf V_I f_I,\\
f_I&=-R_I-9H_I/16\quad(|I|=2),\qquad
f_I=3H_I/16\quad(|I|=3).
\end{aligned}
\tag{6}
$$

Composition order in $\mathsf V_If_I$ is part of the definition. With the actual leading maps $\mathcal L_\alpha(A)$ from the selected trial, equation (5) gives the vector identity

$$
\boxed{
\mathsf L\Phi
:=\bigl(\mathcal L_\alpha(A_{j,a})\bigr)_{\alpha,j,a}
=\mathsf B\Phi'+(r^2\mathsf C+r^{-1}\mathsf F)\Phi.
}
\tag{7}
$$

There is a useful exact contraction for each pair of charge indices:

$$
\sum_{j,a}\frac j{n_j}
M_{\alpha,j,a}^*M_{\beta,j,a}
=C_\alpha C_\beta+\mathcal P(C_\alpha C_\beta).
\tag{8}
$$

Indeed, expansion gives two displayed terms and two middle terms containing $A_{j,a}^*C_\gamma A_{j,a}$. Each middle term is zero because $A_{j,a}$ is supported in one Clifford chirality and $C_\gamma$ reverses chirality. Unitality of $\mathcal P$ gives the remaining term $C_\alpha C_\beta$. In particular, the diagonal in (8) equals $2I$. Including the charge average in (3),

$$
\boxed{\mathsf B^*\mathsf B=I.}
\tag{9}
$$

For a real antisymmetric $16\times16$ matrix $\Gamma$, extend the notation by $Z_\Gamma=C^t\Gamma C$ and $W_\Gamma=Z_\Gamma+\mathcal P(Z_\Gamma)$. The same contraction gives

$$
\mathsf B^*\mathsf V_I=\frac i{32}W_I,
\qquad
\boxed{
\mathsf V_I^*\mathsf V_J
=\delta_{IJ}I-\frac1{64}W_{[\gamma^I,\gamma^J]}.
}
\tag{10}
$$

To see the second identity, contract the charge index first: $(\gamma^I)^t\gamma^J=-\gamma^I\gamma^J$. Its trace contributes $\delta_{IJ}I$, and its antisymmetric part is $-[\gamma^I,\gamma^J]/2$. The symmetric traceless part has zero contraction with the Clifford product. In particular, every $\mathsf V_I$ is an isometry.

## Exact square completion

Set

$$
\begin{aligned}
\mathsf A_3&=\mathsf B^*\mathsf C
=\frac{3i}{32}\sum_{|I|=3}\tau_IW_I,\\
\mathsf A_1&=\mathsf B^*\mathsf F
=\frac i{32}\sum_{|I|=2,3}W_If_I,\\
P_\perp&=I_{\mathscr Y}-\mathsf B\mathsf B^*,\\
\mathsf N_3&=P_\perp\mathsf C,\qquad
\mathsf N_1=P_\perp\mathsf F,\qquad
\mathsf A(r)=r^2\mathsf A_3+r^{-1}\mathsf A_1.
\end{aligned}
\tag{11}
$$

Both $\mathsf A_3$ and $\mathsf A_1$ are Hermitian. An explicit form for the latter is

$$
\boxed{
\mathsf A_1
=-\frac72\Pi_{44}-\frac{15}4(\Pi_{84}+\Pi_{128})
-\frac{9i}{512}\sum_{|I|=2}W_IH_I
+\frac{3i}{512}\sum_{|I|=3}W_IH_I.
}
\tag{12}
$$

The last two sums are Hermitian because $iW_I$ and $H_I$ are Hermitian and commute. For the rotation term, Spin(9) covariance and the selected Cartan Casimirs $(44,42,42)$ give

$$
\sum_{|I|=2}(R_I+\mathcal P(R_I))R_I
=14\Pi_{44}+15(\Pi_{84}+\Pi_{128}).
\tag{13}
$$

This can be obtained by expanding the Casimir identity $\sum_I[R_I,[R_I,A_{j,a}]]=C_{\mathrm{Cartan}(j)}A_{j,a}$, multiplying by $A_{j,a}^*$, and averaging as in (2); $\sum_IR_I^2=18I$. It also follows from the explicit two-form channel in the selected core response. Since $W_I=-8i(R_I+\mathcal P(R_I))$ on two-forms, (13) proves the scalar part of (12).

Equation (9) now supplies the exact orthogonal completion

$$
\boxed{
\|\mathsf L\Phi\|_{\mathscr Y}^2
=\|\Phi'+\mathsf A(r)\Phi\|^2
+\|(r^2\mathsf N_3+r^{-1}\mathsf N_1)\Phi\|_{\mathscr Y}^2.
}
\tag{14}
$$

The connection in (14) is Hermitian, so its parallel transport is generally nonunitary. No connection term has been discarded as a change of orthonormal frame. In particular, this identity does not assert that a small selected norm separately controls $\Phi'$.

## Explicit integrated potential

For a compactly supported radial fiber function $\psi$, integration of the cross derivative in the first square of (14) gives

$$
\boxed{
\int\|\mathsf L\psi\|_{\mathscr Y}^2dr
=\int\left[
\|\psi'\|^2+
\left\langle\psi,
\left(9r^4|\tau|^2I+r\mathsf U_1+r^{-2}\mathsf U_{-2}\right)\psi
\right\rangle
\right]dr,
}
\tag{15}
$$

where $\mathsf L$ on such a fiber function means the differential expression on the right of (7), and

$$
\boxed{
\mathsf U_1=\frac98\sum_{|I|=3}\tau_IH_I-20\mathsf A_3,
\qquad
\mathsf U_{-2}=\mathsf F^*\mathsf F+\mathsf A_1.
}
\tag{16}
$$

All coefficients are explicit finite matrix expressions. If desired, the last positive product can be evaluated without choosing a target-space basis:

$$
\mathsf F^*\mathsf F
=\sum_If_I^2
-\frac1{64}\sum_{I,J}f_IW_{[\gamma^I,\gamma^J]}f_J.
\tag{17}
$$

Here and below an unrestricted $I$ or $J$ runs over the 36 two-forms and 84 three-forms.

Two contractions prove (15)--(16). First, the real scalar cubic row obeys

$$
\boxed{\mathsf C^*\mathsf C=9|\tau|^2I,}
\tag{18}
$$

either directly from the CAR or from antisymmetry of the commutator term in (10). Second, (10) gives

$$
\mathsf C^*\mathsf F+\mathsf F^*\mathsf C
=6\sum_{|I|=3}\tau_If_I
-\frac3{64}\sum_{|I|=3,J}\tau_I
[W_{[\gamma^I,\gamma^J]},f_J].
\tag{19}
$$

Every $H_J$ commutes with $W$. Only the $-R_J$ contribution to the two-form $f_J$ remains in the commutator. Using

$$
[R_J,W_\Gamma]=\frac i2W_{[\gamma^J,\Gamma]},
\qquad
\sum_{|J|=2}[\gamma^J,[\gamma^I,\gamma^J]]=72\gamma^I
\quad(|I|=3),
\tag{20}
$$

reduces (19) to $(9/8)\sum\tau_IH_I-18\mathsf A_3$. Finally, differentiating $\mathsf A(r)$ contributes $-2r\mathsf A_3+r^{-2}\mathsf A_1$, proving (15)--(16).

For a real compact cutoff applied to the actual state, (14) itself can simply be multiplied by $\chi^2$ and integrated. If instead (15) is used with $\psi=\chi\Phi$, the extra term $\mathsf B\chi'\Phi$ must be retained: $\mathsf L(\chi\Phi)=\chi\mathsf L\Phi+\mathsf B\chi'\Phi$. Equation (15) does not silently identify these two localized forms.

## Strict normal cubic coefficient

The part of the cubic coefficient orthogonal to the derivative range is uniformly nondegenerate whenever $\tau\ne0$. This uses the actual selected channel, beyond the general Clifford contraction.

On the spatial three-form sector, the channel $\mathcal P$ has scalar coefficient $-1/20$ on the $84$ branch and, in the equally Hilbert--Schmidt normalized pair of three-form families on $128$, the matrix

$$
-\frac1{2310}
\begin{pmatrix}
55&3\sqrt{55}\\
3\sqrt{55}&117
\end{pmatrix}.
\tag{21}
$$

It vanishes on the $44$-diagonal and off-diagonal branch blocks. These are precisely the channel coefficients of [the selected response transfer](selected-response-transfer.md#exact-cartan-channel), multiplied by the branch weights in (2). Both the scalar coefficient and the matrix operator norm in (21) have magnitude less than $1/16$. Consequently, for $Z_\tau=\sum_{|I|=3}\tau_IZ_I$,

$$
\|\mathcal P(Z_\tau)\|_{\mathrm{HS}}
\leq\frac1{16}\|Z_\tau\|_{\mathrm{HS}},
\qquad
\|Z_\tau\|_{\mathrm{HS}}=64\sqrt2\,|\tau|,
\qquad
\|Z_\tau\|\leq16|\tau|.
\tag{22}
$$

The Hilbert--Schmidt identity follows from the Clifford trace and $\operatorname{Tr}((\gamma^I)^t\gamma^J)=16\delta_{IJ}$. For the operator bound, put the real antisymmetric $16\times16$ matrix $\sum_I\tau_I\gamma^I$ in skew normal form with singular values $\sigma_1,\ldots,\sigma_8$. Then $\|Z_\tau\|\leq2\sum_k\sigma_k$ and $\sum_k\sigma_k^2=8|\tau|^2$. Cauchy--Schwarz proves the last inequality in (22). The use of the $256$-dimensional Hilbert--Schmidt norm introduces no multiplicity or rank factor.

It follows that

$$
\|\mathsf A_3\|
\leq a_*|\tau|,
\qquad
a_*:=\frac32+\frac{3\sqrt2}{8}<3.
\tag{23}
$$

Combining (18), (23), and $\mathsf N_3^*\mathsf N_3=\mathsf C^*\mathsf C-\mathsf A_3^2$ gives

$$
\boxed{
\mathsf N_3^*\mathsf N_3
\geq\kappa_*|\tau|^2I,
\qquad
\kappa_*:=9-a_*^2
=\frac{207-36\sqrt2}{32}>4.87.
}
\tag{24}
$$

Thus radial derivative cancellation cannot remove the entire actual cubic row, even when every possible common radial diagonal is allowed.

## Complete actual joint kernel

Fix $N<\infty$ and an angle $n$ with $\tau(n)\ne0$. The matrix

$$
\mathsf V_\perp(r,n)
=(r^2\mathsf N_3+r^{-1}\mathsf N_1)^*
(r^2\mathsf N_3+r^{-1}\mathsf N_1)
\tag{25}
$$

is positive definite except at finitely many positive radii. Indeed, setting $t=r^3$, its singularity is equivalent to that of the finite square matrix

$$
\mathsf P_n(t)
=(t\mathsf N_3+\mathsf N_1)^*(t\mathsf N_3+\mathsf N_1).
\tag{26}
$$

The determinant is a polynomial with strictly positive leading coefficient $\det(\mathsf N_3^*\mathsf N_3)$ by (24), and hence has finitely many real roots. This remains true on the full physical fermion fiber, however large its finite multiplicity is.

For every $N\geq2$, $\tau_{123}$ is a nonzero polynomial, as an embedded $\mathfrak{su}(2)$ triple demonstrates. Its zero set on the unit sphere has measure zero. Fubini's theorem therefore implies that $\mathsf V_\perp(r,n)$ is positive definite at almost every nonzero configuration. In particular,

$$
\boxed{
\mathsf L\Phi=0\ \text{on an open configuration region}
\quad\Longrightarrow\quad
\Phi=0\ \text{there as a local }L^2\text{ field}.
}
\tag{27}
$$

This conclusion uses the normal square alone; it requires no assumption that the algebraic kernel is generated by $K_8$, and no preliminary estimate of the distance to that family. It treats the complete actual rows in (5), including the $128$ branch. The polynomial elliptic analyticity recorded in [the ground transform](ground-transform.md) then excludes such open-region vanishing for a nonzero global actual zero state.

Equation (27) is an exact-kernel assertion, not a uniform lower bound. The exceptional radii depend on the angle, rank, and perpendicular fermion matrices. No separation from those radii or from $\tau=0$ follows from the determinant argument.

## Quantitative residual

The remaining normal coefficient has an explicit elementary bound. The accepted estimates $\|R_I\|\leq2$, $\|H_I\|\leq8d$, together with the isometries in (10), give

$$
\|\mathsf N_1\|\leq\|\mathsf F\|
\leq36(2+9d/2)+84(3d/2)
=:C_N=72+288d.
\tag{28}
$$

The reverse triangle inequality in (14) and (24) yields the pointwise estimate

$$
\boxed{
\|\mathsf L\Phi\|_{\mathscr Y}^2
\geq\|\Phi'+\mathsf A(r)\Phi\|^2
+\left(\sqrt{\kappa_*}\,r^2|\tau(n)|-\frac{C_N}{r}\right)_+^2\|\Phi\|^2.
}
\tag{29}
$$

Equivalently, a bound retaining a signed lower-order term is

$$
\|\mathsf L\Phi\|_{\mathscr Y}^2
\geq\|\Phi'+\mathsf A(r)\Phi\|^2
+\left(\frac{\kappa_*}{2}r^4|\tau(n)|^2-\frac{C_N^2}{r^2}\right)\|\Phi\|^2.
\tag{30}
$$

There is also an actual radial-derivative estimate that does not assume closeness to any algebraic witness. The normal square and (24) imply $\sqrt{\kappa_*}\,r^2|\tau|\|\Phi\|\leq\|\mathsf L\Phi\|+r^{-1}\|\mathsf F\Phi\|$. Since $\|\mathsf A_1\Phi\|\leq\|\mathsf F\Phi\|$, the derivative square then gives

$$
\boxed{
\|\Phi'\|
\leq k_*\left(\|\mathsf L\Phi\|_{\mathscr Y}
+\frac{\|\mathsf F\Phi\|}{r}\right)
\leq k_*\left(\|\mathsf L\Phi\|_{\mathscr Y}
+\frac{C_N}{r}\|\Phi\|\right),
\qquad k_*:=1+\frac{a_*}{\sqrt{\kappa_*}}<2.
}
\tag{30a}
$$

For a compact radial cutoff, Minkowski's inequality therefore yields

$$
\|\chi\Phi'\|
\leq k_*\left[
\left(\sum_jj\,\ell_j(\chi)^2\right)^{1/2}
+\|\chi\mathsf F\Phi/r\|\right]
\leq k_*\left[
\left(\sum_jj\,\ell_j(\chi)^2\right)^{1/2}
+C_N\|\chi\Phi/r\|\right].
\tag{30b}
$$

The first inequality retains a concrete actual-state fermion norm. The second has a rank-dependent remainder; it is not the estimate with an $N$-independent inverse-radius error that would absorb the remaining polarization correlation at the desired scale.

In particular, on the explicit cubic region $r^3|\tau(n)|\geq2C_N/\sqrt{\kappa_*}$,

$$
\|\mathsf L\Phi\|_{\mathscr Y}^2
\geq\frac{\kappa_*}{4}r^4|\tau(n)|^2\|\Phi\|^2.
\tag{31}
$$

These inequalities retain the possible cancellation with the fermion normal row; they do not replace it by an assumed small error. The integrated potential has the complementary coefficient bounds

$$
\|\mathsf U_1\|
\leq(9\sqrt{84}\,d+20a_*)|\tau|,
\qquad
\|\mathsf U_{-2}\|\leq C_N^2+C_N.
\tag{32}
$$

At $r\asymp\mathfrak s_N=\sqrt{N^2-1}\,N^{-1/6}$, the adverse normal coefficient $C_N/r$ is of order $N^{7/6}$ and its squared bound is of order $N^{7/3}$. The cubic-dominance condition in (31) asks for $|\tau(n)|$ larger than a constant times $N^{-1/2}$. Neither this condition nor a positive angular lower bound for $|\tau|$ is established for the actual ground state. In particular, the measure-zero statement about the exact cubic zero set cannot be converted into such a bound. Commuting valleys approach it, and noncommuting configurations can also have all cubic invariants zero.

## Fixed-rank local coercivity

There is a rigorous local consequence beyond exact vanishing. Fix $N$, a compact radial interval $I=[r_-,r_+]\subset(0,\infty)$ of positive length, and $\tau_0>0$. Let $K$ be a compact angular set on which $|\tau(n)|\geq\tau_0$. Then there is a constant $c_{N,I,K}>0$ such that

$$
\boxed{
\int_I\|\mathsf B\psi'+(r^2\mathsf C+r^{-1}\mathsf F)\psi\|_{\mathscr Y}^2dr
\geq c_{N,I,K}\int_I\|\psi\|^2dr,
\quad n\in K,\quad \psi\in H^1(I;\mathcal F_N).
}
\tag{33}
$$

No endpoint condition is imposed. For a fixed angle, boundedness of the connection on $I$ makes the left side plus $\|\psi\|^2$ control the $H^1$ norm. Its form operator therefore has compact resolvent on this finite-dimensional fiber interval. A zero eigenvalue would force both squares in (14) to vanish. Equation (26) then makes $\psi$ zero almost everywhere, a contradiction. Thus the lowest eigenvalue is positive. Smooth dependence of the finite coefficients on $n$, uniform coefficient bounds on $I\times K$, and compactness of $K$ make its lower bound uniform there. Equivalently, one can argue by a convergent angular sequence and Rellich compactness in the radial variable.

Applied to the actual state and integrated in angle, (33) controls its mass on this fixed region by the complete selected leading norm there. It supplies no uniformity as $N\to\infty$, as $K$ approaches $\tau=0$, or as the radial interval changes with $N$. A quantitative estimate in those limits requires information about the actual state or sharper fermion correlations, not just positivity at almost every point.

## Domain and scope

All multipliers are physical and gauge equivariant. The selected matrices are polynomial expressions in the smooth degree-zero $C_\alpha(n)$, so no moving Schmidt basis or inverse Gram eigenvalue appears. The target norm in (3) is Spin(9) invariant, while (5) uses the singlet equation only before the radial form is defined. On each compact annulus the coefficient matrices are bounded and smooth at fixed rank; the actual zero state has the local regularity needed for its radial derivative. Consequently (7), (14), and their compactly localized integrals are valid in the ordinary local form sense. The one-dimensional integration in (15) is justified first for smooth compact radial functions and then by $H^1_0$ approximation. The free-endpoint form in (33) uses $H^1$ and the unintegrated squares, so no unrecorded boundary term is removed.

The new form excludes exact cancellation of every selected leading family by the actual multiplication rows on an open region, and it identifies an explicit normal cubic penalty. It does not exclude small selected output, control the actual angular mass near the cubic zero set, or construct a low-energy selected branch. The order-$N^{-1}$ variational premise and Physics Atlas #70 remain unresolved.
