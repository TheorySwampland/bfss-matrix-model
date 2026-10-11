# Polynomial exponential state

Research date: 2026-10-12. This note tests an exact eigenfunction ansatz with coordinate-dependent fermion correlations. It concerns individual on-shell states and makes no whole-sector intertwining assumption. The original all-rank assertion remains unresolved; the new deductions below remain subject to review.

## Candidate and result

A possible algebraic construction would use

$$
\Psi(X)=e^{-W(X)}P(X),
$$

where $W$ is a scalar polynomial and $P$ is a polynomial with values in the full BFSS Clifford module. This includes Gaussian oscillator states with arbitrary finite polynomial dressing, and polynomial coordinate-dependent fermion pairing: in a creation-operator polarization,

$$
e^{-W(X)}\exp\!\left(\frac12 Z_{ab}(X)c_a^\dagger c_b^\dagger\right)
R(X,c^\dagger)|0\rangle
$$

has the displayed form when $Z$ and $R$ are polynomial, because the fermion exponential terminates. The amplitude may contain both parities and need not select a fixed fermion vector or a separate fast vacuum.

**No nonzero normalizable eigenstate of this form exists for the specified BFSS Hamiltonian, for any complex polynomial $W$, any polynomial Clifford-valued $P$, any energy, and any rank $N\ge2$.** The proof below handles complex polynomial phases, including the possibility of a null complex gradient at the highest degree.

Two related results make the scope more precise:

* Even an arbitrary smooth coordinate-dependent fermion orientation cannot turn a polynomial times a Gaussian *modulus* into an exact eigenstate.
* A real gauge-invariant cubic scalar superpotential cannot match the nine-matrix quartic potential, even formally. The required spatial three-form would give a ten-dimensional representation of eight anticommuting Clifford generators, whose dimension must be divisible by sixteen.

These statements remove a finite algebraic eigenfunction construction. They are not absence results for general BFSS eigenfunctions, which need not have a polynomial exponent or polynomial fermion amplitudes. In particular they apply at $N=2$ as well, where the supplied paper establishes positive eigenstates by a different argument.

## Exact conjugated equation

Write the specified Hamiltonian on the full coordinate space as

$$
h_N=-\frac12\Delta+V_4(X)\mathbf1+V_F(X),
\qquad
V_4(X)=\frac12\sum_{i<j}\|[X_i,X_j]\|^2.
$$

The bracket is $(AB-BA)/i$, and the norm is the trace norm. The scalar $V_4$ is a nonzero nonnegative homogeneous quartic polynomial. The Hermitian fermion matrix $V_F$ is homogeneous of degree one and satisfies $\|V_F(X)\|\le C_N|X|$. These facts follow directly from the normalization in [the specified question](../input/69-bfss-higher-rank-excited-states.md).

Substituting the candidate into the full eigenvalue equation gives the polynomial identity

$$
-\frac12\Delta P+\nabla W\cdot\nabla P
+\left(
V_4+V_F+\frac12\Delta W
-\frac12\nabla W\cdot\nabla W-E
\right)P=0.
\tag{1}
$$

For complex $W$, the gradient square in (1) is bilinear, with no complex conjugation. Let $m=\deg W$, let $W_m$ be its highest homogeneous part, and let $P_s\ne0$ be the highest homogeneous part of $P$.

If $m>3$, the unique highest degree in (1) is $s+2m-2$, and

$$
(\nabla W_m\cdot\nabla W_m)P_s=0
\quad\Longrightarrow\quad
\nabla W_m\cdot\nabla W_m=0.
\tag{2}
$$

If $m=3$, the highest degree instead gives

$$
\nabla W_3\cdot\nabla W_3=2V_4.
\tag{3}
$$

If $m\le2$, the nonzero scalar polynomial $V_4$ times $P_s$ is the unique highest-degree term, which is impossible. Matrix-valued coefficients in $P$ do not change these conclusions: select any nonzero scalar component of $P_s$ and use that the polynomial ring has no zero divisors.

## Complex null-gradient lemma

The high-degree alternative (2) cannot be discarded by replacing the bilinear square with a positive norm. A separate argument is needed.

Let $f$ be a complex polynomial satisfying $\nabla f\cdot\nabla f=0$. Define the polynomial derivation

$$
\mathcal D=\sum_j(\partial_jf)\partial_j.
$$

Differentiating the null-gradient identity gives

$$
\mathcal D(\partial_jf)=0\qquad\text{for every }j.
$$

Thus $\mathcal D$ annihilates its own coefficient functions. For any polynomial $g$, its $k$-th iterate is a sum of products of $k$ such coefficients times $k$-th derivatives of $g$, and hence vanishes for $k>\deg g$. Therefore $\exp(t\mathcal D)$ is a polynomial automorphism, explicitly

$$
F_t(x)=x+t\nabla f(x),
\qquad F_t^{-1}=F_{-t}.
$$

The determinant of its Jacobian is a unit in $\mathbb C[x,t]$, since the inverse is polynomial in the same variables. Evaluating at $t=0$ gives

$$
\det\bigl(1+t\operatorname{Hess}f(x)\bigr)=1.
$$

The coefficient of $t$ is $\Delta f$. Consequently

$$
\boxed{\quad\nabla f\cdot\nabla f=0
\quad\Longrightarrow\quad\Delta f=0
\quad\text{for polynomial }f.\quad}
\tag{4}
$$

This proof uses a finite polynomial flow, not an assumption that $f$ is holomorphic in a preferred subset of the coordinates.

## Normalizability obstruction

For a nonzero polynomial vector $P$, square-integrability of $e^{-W}P$ forces

$$
\operatorname{Re}W_m(\omega)\ge0
\qquad\text{on the real unit sphere}.
\tag{5}
$$

If the leading real part were negative at one direction, it would be negative on an open cone. A nonzero polynomial vector cannot vanish on that cone; choose a smaller cone where one leading nonzero component is bounded below by a power of the radius. The exponential then grows and the norm integral diverges. Lower-degree terms in $W$ cannot remove this divergence.

For $m>3$, (2) and (4) make $\operatorname{Re}W_m$ a homogeneous harmonic polynomial of positive degree. Its average on the unit sphere is its value at the origin, namely zero. Together with (5), this forces $\operatorname{Re}W_m=0$. Write $W_m=iS_m$ with $S_m$ real. Equation (2) becomes

$$
-\sum_j(\partial_jS_m)^2=0,
$$

so $S_m=0$, contradicting the definition of the highest degree.

For $m=3$, oddness and (5) already force $\operatorname{Re}W_3=0$. Equation (3) then reads

$$
-\sum_j(\partial_jS_3)^2=2V_4,
$$

which is impossible because $V_4$ is nonnegative and not identically zero. The case $m\le2$ was excluded directly by (1). This proves the normalizable-ansatz result for every complex polynomial exponent. No gauge or rotation restriction was needed for this part.

## Gaussian modulus with arbitrary fermion orientation

Polynomial fermion amplitudes are not necessary for a Gaussian-modulus obstruction. On any region where an eigenfunction is nonzero, write

$$
\Psi(X)=R(X)\chi(X),\qquad
R=\|\Psi\|>0,\qquad \langle\chi,\chi\rangle=1.
$$

Take the real part of its eigenvalue equation after contraction with $\chi$. Differentiating the normalization gives $\operatorname{Re}\langle\chi,\partial_j\chi\rangle=0$ and $\operatorname{Re}\langle\chi,\Delta\chi\rangle=-\|\nabla\chi\|^2$. Therefore

$$
-\frac12\Delta R+
\left(
V_4+\langle\chi,V_F\chi\rangle
+\frac12\|\nabla\chi\|^2
\right)R=ER.
\tag{6}
$$

This is an exact scalar identity; $\chi$ may have arbitrary smooth coordinate dependence and arbitrary phase. Fermion rotation contributes a nonnegative term to (6).

Suppose $R=e^{-U}\|P\|$, where $U$ is a real polynomial of degree at most two and $P$ is a nonzero polynomial vector. Choose a cone on which $V_4(r\omega)\ge cr^4$ and the leading component of $P$ is nonzero. Such a cone exists because neither nonzero polynomial vanishes on an open set. Uniformly on a smaller cone,

$$
\frac{\Delta R}{R}=O(r^2).
$$

But (6) requires

$$
\frac{\Delta R}{2R}
\ge cr^4-C_Nr-E,
$$

a contradiction. Hence arbitrary unitary fermion rotations of a polynomial-Gaussian amplitude cannot produce an exact state. Pointwise normalizing a coordinate-dependent fermion coherent state while retaining a Gaussian bosonic modulus is excluded as well. The statement does not apply to non-Gaussian moduli with different behavior along commuting valleys and noncommuting cones.

## Formal cubic superpotential

There is an additional model-specific obstruction before normalizability is imposed. A real polynomial exponent in a physical formal solution of (1) must be cubic at its highest degree: real sums of squares exclude $m>3$, and $m\le2$ cannot cancel $V_4$.

The Gauss law also forces $W$ to be gauge invariant. If $L_\xi$ is the degree-preserving orbital gauge derivation and $\rho_\xi$ its constant fermion action, then

$$
(L_\xi W)P=(L_\xi+\rho_\xi)P.
$$

The right side has degree at most $s$. Comparison with the highest nonzero homogeneous part of $L_\xi W$ makes that part vanish; descent shows $L_\xi W=0$. Its possible constant part is zero because an orbital gauge vector field vanishes at the origin.

For $N\ge3$, a gauge-invariant real cubic has the form

$$
W_3=\frac16 t_{ijk}\langle X_i,[X_j,X_k]\rangle
+\frac16 s_{ijk}d(X_i,X_j,X_k),
\tag{7}
$$

where $t$ is alternating, $s$ is symmetric, and

$$
d(A,B,C)=\left\langle A,
\frac12(BC+CB)-\frac{\operatorname{Tr}(BC)}N\mathbf1
\right\rangle.
$$

One way to see completeness is to complexify an invariant trilinear form, extend it from traceless matrices to all matrices by taking traceless parts, and pair its indices with an endomorphism of $(\mathbb C^N)^{\otimes3}$. A commuting endomorphism is a linear combination of permutation operators: torus invariance identifies its value on three independent basis vectors with their six permutations; equivariance then determines its value on every independent triple, and polynomial density determines it everywhere. On traceless inputs, the only surviving contractions are $\operatorname{Tr}(ABC)$ and $\operatorname{Tr}(ACB)$. They give the two tensors in (7). For $N=2$, the adjoint is the three-dimensional rotation representation and only the alternating tensor remains.

Set $X_i=x_iH$ with a fixed traceless Hermitian $H$. The quartic potential vanishes because these matrices commute. Reality and (3) force every gradient of $W_3$ to vanish there. The alternating part already vanishes, while the symmetric part has gradient

$$
\nabla_iW_3=\frac12s_{ijk}x_jx_k
\left(H^2-\frac{\operatorname{Tr}(H^2)}N\mathbf1\right).
$$

For $N\ge3$, take $H=\operatorname{diag}(1,-1,0,\ldots,0)$; its displayed traceless square is nonzero. Thus $s=0$. This positivity step is restricted to real $W_3$. A complex symmetric cubic can have null gradient, for example $\operatorname{Tr}(X_1+iX_2)^3$, so the same argument must not be applied to arbitrary complex cubics.

Choose noncommuting color matrices $A,B$ and set $X_i=u_iA+v_iB$. For the remaining alternating term,

$$
\nabla_iW_3=t_{ijk}u_jv_k[A,B].
$$

Canceling $\|[A,B]\|^2$ in (3) requires an alternating spatial operation $(u\times v)_i=t_{ijk}u_jv_k$ with

$$
|u\times v|^2=|u|^2|v|^2-(u\cdot v)^2.
\tag{8}
$$

Such an operation cannot exist on nine-dimensional space. Define $A_uv=u\times v$. Alternation and polarization of (8) give

$$
A_u^T=-A_u,\qquad
A_u^2=uu^T-|u|^2\mathbf1.
$$

On the ten-dimensional complexified space $\mathbb C\oplus\mathbb C^9$, set

$$
J_u(a,v)=(-u\cdot v,au+A_uv).
$$

Then $J_uJ_v+J_vJ_u=-2(u\cdot v)\mathbf1$. From eight orthonormal vectors form four commuting involutions

$$
K_r=iJ_{e_{2r-1}}J_{e_{2r}},\qquad r=1,\ldots,4.
$$

Their sixteen joint eigenspaces have the same dimension: the invertible $J_{e_{2r-1}}$ flips the $r$-th eigenvalue and preserves the other three. Hence the total dimension must be divisible by sixteen, contradicting dimension ten. This proves the formal real cubic obstruction without invoking a classification of spatial cross products.

For comparison, the three-spatial-matrix expression $W=\langle X_1,[X_2,X_3]\rangle$ does satisfy the corresponding gradient-square identity. The calculation above identifies the obstruction to carrying that scalar-superpotential mechanism into the actual nine-matrix Hamiltonian. It does not obstruct the matrix-valued sixteen-supercharge factorization that BFSS already possesses.

## Boundary of the result

No eigenvalue has been established or excluded outside the stated ansatz. In particular, infinite oscillator expansions, nonpolynomial exponents, and more general coordinate-dependent fermion amplitudes remain available. An exact state could have rapid decay in noncommuting cones and very different behavior in cluster valleys; a global Gaussian algebraic form cannot encode the required equation.

The useful next target for this route is therefore a genuinely nonpolynomial on-shell construction with explicit global regularity and channel behavior. Replacing the scalar exponent by a polynomial phase, or adding finitely many polynomial fermion correlations, does not supply that construction.
