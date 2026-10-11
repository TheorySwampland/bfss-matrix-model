# Quadrupole ground lift

Status: exact obstruction to obtaining an eigenvector by multiplying the accepted BFSS zero mode by a nonzero homogeneous quadratic $f_T=\operatorname{Tr}(TG)$, including every quadrupole. This is an obstruction to this specific lift, not a point-spectrum exclusion theorem and not a vanishing theorem for quadrupole spectral weight. Written 2026-10-12. The new derivation has not received a separate independent review.

## Statement and domain

Fix $N\geq2$, let $d=N^2-1$ and $D=9d$, and write the canonical physical Hamiltonian as

$$
H=-\frac12\Delta+V(X)+Y(X),\qquad
Y(X)=\sum_{I,a}x_I^aY_I^a,
\qquad
V(X)=\frac12\sum_{I<J}\|[X_I,X_J]\|_{\mathrm{HS}}^2\geq0.
\tag{1}
$$

Use the normalized zero mode $\Omega$ and its total Spin(9) singlet property from the accepted [threshold theorem](../input/openai/threshold-bound-state/sections/01-introduction.tex), Theorem `thm:main`, at the authority specified in [the input register](../input/README.md). Let

$$
G_{IJ}(X)=\operatorname{Tr}(X_IX_J),\qquad
f_T(X)=\operatorname{Tr}(TG(X)),\qquad T=T^t\in M_9(\mathbb R).
\tag{2}
$$

**Proposition.** For every nonzero $T$ there is no $\varepsilon\in\mathbb R$ such that

$$
f_T\Omega\in D(H),\qquad H(f_T\Omega)=\varepsilon f_T\Omega.
\tag{3}
$$

The [finite fourth moment](ground-measure.md) already ensures that $f_T\Omega$ is a nonzero physical form-domain vector. The contradiction below needs only the operator-domain and eigen-equation hypotheses in (3), the $L^2$ zero mode, its symmetry, and the exact differential expression. It does not assume an additional moment bound, a pointwise-real zero mode, or a vanishing probability current. Elliptic regularity supplies the local smoothness used below.

## Tracefree reduction

First assume $T$ is tracefree and nonzero. Let $U_R$ be the total rotation action, consisting of the spatial rotation and its fermion action. Since $U_R\Omega=\Omega$, $U_R$ preserves $D(H)$, and $U_RH=HU_R$, rotating (3) gives the same eigen-equation for every tensor in the orbit of $T$. The real span of that orbit is the irreducible space $\operatorname{Sym}^2_0(\mathbb R^9)$ of dimension 44. Therefore

$$
H(f_S\Omega)=\varepsilon f_S\Omega
\quad\text{for every }S\in\operatorname{Sym}^2_0(\mathbb R^9).
\tag{4}
$$

Put

$$
L_S=\sum_{I,J,a}S_{IJ}x_J^a\partial_{x_I^a}.
\tag{5}
$$

Because $\Delta f_S=2d\operatorname{Tr}S=0$ and $\nabla f_S=2SX$, the exact [product identity](ground-transform.md#exact-scalar-identity) reduces (4) to

$$
L_S\Omega=-\frac\varepsilon2 f_S\Omega
\quad\text{for every tracefree symmetric }S.
\tag{6}
$$

This is a vector equation in the full fermion fiber. No scalar compression has been substituted for $H$.

## Rotation obstruction

For tracefree symmetric $S,T$, direct differentiation gives

$$
L_Sf_T=L_Tf_S=\operatorname{Tr}((ST+TS)G),
\qquad
[L_S,L_T]=L_{TS-ST}.
\tag{7}
$$

Apply the commutator to (6). The derivative terms cancel by the first identity in (7), and the terms proportional to $f_Sf_T$ cancel as well. Hence

$$
L_{TS-ST}\Omega=0.
\tag{8}
$$

Commutators of tracefree symmetric matrices span $\mathfrak{so}(9)$. For example, the commutator of a diagonal tracefree matrix with $E_{ij}+E_{ji}$ produces a nonzero multiple of $E_{ij}-E_{ji}$ whenever its $i$th and $j$th entries differ. Equation (8), integrated along the complete linear rotation flows, therefore makes $\Omega$ invariant under rotations of the coordinates alone.

Write the total rotation action as

$$
(U_R\Psi)(X)=S_R\Psi(R^{-1}X),
\tag{9}
$$

where $S_R$ acts only in the finite fermion module. Coordinate invariance and $U_R\Omega=\Omega$ imply

$$
S_R\Omega(X)=\Omega(X)
\quad\text{for all }R\in\operatorname{Spin}(9),\ X\in\mathbb R^D.
\tag{10}
$$

Let $P_{\mathrm f}$ be the orthogonal projector onto the fermion-only Spin(9) singlet subspace. Each collection $(Y_I^a)_{I=1}^9$ transforms as the vector representation under conjugation by $S_R$, since its spinor coefficient is $\Gamma^I$. It follows that

$$
P_{\mathrm f}Y_I^aP_{\mathrm f}=0.
\tag{11}
$$

Indeed, a matrix element of these nine operators between any two fermion singlets would be an invariant vector in $\mathbb R^9$, and that representation has no nonzero invariant vector. Since $P_{\mathrm f}\Omega=\Omega$ and $P_{\mathrm f}$ commutes with the scalar differential operator, projection of $H\Omega=0$ gives

$$
\left(-\frac12\Delta+V\right)\Omega=0.
\tag{12}
$$

This contradicts $\Omega\neq0$ in $L^2$. For a real cutoff $\chi_R$ equal to one on the ball of radius $R$, zero outside the ball of radius $2R$, and with $|\nabla\chi_R|\leq C/R$, local integration by parts in (12) yields

$$
\frac12\int|\nabla(\chi_R\Omega)|^2
+\int V|\chi_R\Omega|^2
=\frac12\int|\nabla\chi_R|^2|\Omega|^2
\leq\frac{C^2}{2R^2}\|\Omega\|_2^2.
\tag{13}
$$

On every fixed ball, the derivative energy tends to zero. Thus $\Omega$ is constant, and square integrability forces it to be zero. This proves the proposition for nonzero tracefree $T$.

The key obstruction is separate rotational invariance, which the first-order equations (6) impose in addition to the accepted total rotational invariance. In the actual zero mode, the orbital and fermion dependence cannot separate in that way.

## Symmetric extension

If $T$ has a nonzero tracefree part, it is not a scalar matrix. Choose a rotation for which $RTR^t-T\neq0$. The difference is tracefree. Subtracting the corresponding two rotated versions of (3) gives an exact eigen-equation for this nonzero tracefree multiplier, already ruled out above.

It remains to consider $T=cI$, $c\neq0$. After dividing by $c$, (3) becomes $H(r^2\Omega)=\varepsilon r^2\Omega$, where $r^2=\sum_I\|X_I\|^2$. The product rule gives

$$
-D\Omega-2r\partial_r\Omega=\varepsilon r^2\Omega.
\tag{14}
$$

Along every ray with $r>0$ this has the solution

$$
\Omega(r,\omega)
=r^{-D/2}e^{-\varepsilon r^2/4}a(\omega).
\tag{15}
$$

Its radial squared norm near zero is proportional to $\int_0^\delta r^{-1}e^{-\varepsilon r^2/2}\,dr$, which diverges. A nonzero smooth $\Omega$ would have $a\neq0$ on an angular set of positive measure. Therefore (15) is incompatible with a nonzero $L^2$ zero mode. This completes the extension to every nonzero real symmetric $T$.

## Diagonal scaling identity

There is also a direct coefficient version of the tracefree obstruction. It records why a Gaussian factor suggested by (6) cannot repair the lift. Define

$$
Z(X)=e^{\varepsilon r^2/4}\Omega(X).
\tag{16}
$$

Then $L_SZ=0$ for every tracefree symmetric $S$. Their Lie closure is $\mathfrak{sl}(9,\mathbb R)$, so $Z$ is invariant under the connected coordinate-only $SL(9,\mathbb R)$ action, with the fermion fiber held fixed. The following calculation needs only the subgroup

$$
g_t=\operatorname{diag}(e^{t_1},\ldots,e^{t_9}),
\qquad \sum_It_I=0.
\tag{17}
$$

Conjugating the ground equation by the Gaussian gives the pointwise identity

$$
-\frac12\Delta Z+\frac\varepsilon2\mathcal EZ
+\frac{\varepsilon D}{4}Z
-\frac{\varepsilon^2r^2}{8}Z
+VZ+YZ=0,
\qquad
\mathcal E=\sum_{I,a}x_I^a\partial_{x_I^a}.
\tag{18}
$$

From $Z(g_tX)=Z(X)$ one obtains $\Delta_IZ(g_tX)=e^{-2t_I}\Delta_IZ(X)$ and $\mathcal EZ(g_tX)=\mathcal EZ(X)$. Evaluate (18) at $g_tX$ and hold $X$ fixed. Its characters on the hyperplane $\sum t_I=0$ are

$$
-2e_I,\qquad 0,\qquad 2e_I,\qquad 2e_I+2e_J\ (I<J),\qquad e_I,
\tag{19}
$$

from the kinetic, constant, Gaussian quadratic, quartic, and Yukawa terms respectively. These characters are all distinct modulo multiples of $(1,\ldots,1)$. A difference has support in at most four coordinates, so in nine dimensions it cannot be a nonzero multiple of that vector; ordinary equality gives only the identical listed term. Distinct exponential characters are linearly independent, also with coefficients in a finite-dimensional fermion module. Hence each coefficient vanishes. In particular,

$$
\varepsilon^2\|X_I\|^2Z(X)=0,
\qquad
\|[X_I,X_J]\|_{\mathrm{HS}}^2Z(X)=0.
\tag{20}
$$

The first condition forces $\varepsilon=0$ for a nonzero continuous $Z$. The second already contradicts such a $Z$ for any value of $\varepsilon$: the commuting locus has empty interior for $N\geq2$, whereas the nonzero set of a nonzero continuous function is open. Thus the Gaussian transform introduces no solution of the ground equation. This calculation is local and requires no integrability of $Z$ at infinity.

## Spectral scope

The tracefree trial space

$$
\mathcal Q_\Omega
=\{f_T\Omega:T\in\operatorname{Sym}^2_0(\mathbb R^9)\}
\tag{21}
$$

has dimension 44 and is an irreducible total Spin(9) representation. Its dimension follows because a nonzero quadratic polynomial cannot vanish on the nonempty open set where $\Omega\neq0$. If it were a finite-dimensional invariant Hamiltonian sector with the required operator-domain inclusion, Schur's lemma would make the restriction of $H$ scalar, contradicting the proposition. Thus even this particular finite trial multiplet fails to close under the exact Hamiltonian.

For $\operatorname{Tr}T^2=1$, [the ground-measure calculation](ground-measure.md) gives the valid form-domain Rayleigh quotient

$$
\frac{q(f_T\Omega)}{\|f_T\Omega\|^2}
=\frac{88M_2}{9S_2},\qquad
M_2=\int r^2|\Omega|^2,
\quad
S_2=\int\left(\operatorname{Tr}G^2-\frac{r^4}{9}\right)|\Omega|^2>0.
\tag{22}
$$

The new proposition says that the vector producing this quotient is never itself an exact eigenvector. Equivalently, its normalized spectral measure is not a single atom. It may still have nonzero atomic spectral weight, and no claim is made about the number, existence, or location of such atoms.

This multiplier is an unbounded quadratic observable. It is not the bounded fixed probe in #71. The result therefore does not negate #71, does not exclude other vectors in the total rotation type 44, and does not settle the finite-mass point-spectrum problem #70. A successful quadrupole construction would need a nontrivial change in the wavefunction beyond multiplication of $\Omega_N$ by $f_T$.
