# Local charge rigidity

Date: 2026-10-12. Status: new BFSS operator-algebra deduction, pending independent review. The unit [ENTRY.md](../ENTRY.md), current [STATUS.md](../STATUS.md), [absence-route.md](absence-route.md), and [analytic-coupled-counterexample.md](analytic-coupled-counterexample.md) were read for this continuation. This note studies additional local conserved charges and exact energy ladders. It gives an obstruction within a specified differential class; it proves neither a positive eigenstate nor bounded positive point spectrum.

## Result

Let $H=T+V_4+V_F$ be the actual massless SU($N$) BFSS Hamiltonian, $N\ge2$, on its physical smooth compactly supported core. Consider an odd gauge-equivariant first-order operator

$$
A=\sum_i\theta(C_i)\cdot p_i+M(X),
\qquad C_i\in\mathbb C^{16},
\tag{1}
$$

where the kinetic coefficients are constant and linear in the BFSS Majorana generators. The multiplication matrix $M$ may be any smooth Clifford-valued function on the full Cartesian configuration space; it need not be polynomial or linear in the fermions. No Spin(9) covariance type is prescribed for $A$.

If, for a constant $\omega\in\mathbb C$,

$$
[H,A]=\omega A
\tag{2}
$$

on the physical core, then

$$
\boxed{
\omega=0\ \Longrightarrow\ A=Q_v\text{ for some }v\in\mathbb C^{16},
\qquad
\omega\ne0\ \Longrightarrow\ A=0.
}
\tag{3}
$$

Thus this entire smooth-multiplier class supplies exactly the existing sixteen supersymmetries and no nonzero operator that shifts energy by a fixed nonzero amount. In particular SU(3)'s symmetric color tensor cannot supply an extra quadratic charge in this class. The proof does not assume a list of possible invariant quadratic multipliers: conservation determines the multiplier directly.

An extension below permits the bracket and traceless-Jordan terms in an affine Euclidean Killing principal symbol. Its conclusion is the same on the physical Hilbert space, modulo operators that vanish by the Gauss constraint. This includes the natural fermion-linear gauge-angular terms. It is not a classification of every differential symmetry after gauge reduction.

## Exact coefficient calculation

Use the accepted real bracket $[X,Y]=(XY-YX)/i$, the CAR normalization $\theta(w)^2=|w|^2/2$, and real symmetric spatial gamma matrices. The [source charge algebra](../input/openai/threshold-bound-state/sections/02-algebra.tex) gives

$$
Q_v=K_v+B_v,
\quad
K_v=\sum_i\theta(\gamma^iv)\cdot p_i,
\quad
B_v=-\sum_{i<j}\theta(\gamma^{ij}v)\cdot[X_i,X_j],
$$

$$
V_F=-\frac i2\theta^t\bigl(\operatorname{ad}(X_j)\otimes\gamma^j\bigr)\theta.
\tag{4}
$$

The first-order part of $[H,A]-\omega A$ is

$$
-i\sum_{i,a}\left[
\partial_{X_i^a}M
+\sum_j\theta(\gamma^jC_i)\cdot[X_j,e_a]
-i\omega\theta(C_i)^a
\right]p_i^a.
\tag{5}
$$

Here $(e_a)$ is an orthonormal color basis. Formula (5) follows from

$$
[T,M]=-i\nabla M\cdot p-\tfrac12\Delta M,
\qquad
[V_F,\theta(C_i)^a]
=-i\sum_j\theta(\gamma^jC_i)\cdot[X_j,e_a].
$$

All other terms are of differential order zero. The scalar quartic potential contributes only at that lower differential order.

Equation (2) implies that (5) annihilates every gauge-invariant scalar differential. Indeed, commute (2) with multiplication by such a scalar test. The resulting operator is precisely contraction of (5) with the scalar gradient. At a generic nine-matrix tuple the gauge stabilizer is the center and acts trivially on the Clifford module. Consequently a physical core section can have an arbitrary Clifford value at that tuple, as in the [constant-commutant argument](exact-intertwiner.md#constant-fermion-alternative). These contractions must therefore vanish as matrices. Continuity extends the resulting identities to all tuples. This argument requires neither arbitrary nonphysical jets nor vanishing of (5) in gauge directions.

### Radial identity

Apply (5) to the invariant scalar $\frac12\sum_i|X_i|^2$. With the Euler operator $\mathcal E_X=\sum_{i,a}X_i^a\partial_{X_i^a}$ and $S_C=\sum_i\theta(C_i)\cdot X_i$, one obtains

$$
\mathcal E_X M
=\sum_{i,j}\theta(\gamma^jC_i)\cdot[X_i,X_j]+i\omega S_C.
\tag{6}
$$

Define

$$
M_C=\frac12\sum_{i,j}\theta(\gamma^jC_i)\cdot[X_i,X_j].
$$

Then $\mathcal E_X(M-M_C-i\omega S_C)=0$. A function homogeneous of degree zero and continuous at the origin is constant. Thus the previously arbitrary multiplier is forced to be

$$
\boxed{M=M_C+i\omega S_C+C_0,}
\tag{7}
$$

with $C_0$ a constant Clifford matrix. This is where smoothness through the Cartesian origin enters. A singular degree-zero multiplier on a punctured or reduced chart lies outside the result.

### Gram identity

Put

$$
D_{ij}=\tfrac12(\gamma^iC_j-\gamma^jC_i),
\qquad
W_{ij}=\tfrac12(\gamma^jC_i+\gamma^iC_j).
$$

Since $D_{ij}=-D_{ji}$,

$$
M_C=-\tfrac12\sum_{i,j}\theta(D_{ij})\cdot[X_i,X_j].
$$

Substituting (7) into (5) cancels the $\omega$ term and leaves the first-order coefficient

$$
-i\sum_{i,j}\theta(W_{ij})\cdot[X_j,p_i].
\tag{8}
$$

Test first against $\frac12|X_k|^2$. For $j\ne k$, independently varying $X_j$ and $X_k$ forces $W_{kj}=0$: the color bracket is nonzero for suitable choices and the degree-one Clifford map is injective. Test next against $\langle X_k,X_l\rangle$. Equation (8) then gives

$$
\theta(W_{kk}-W_{ll})\cdot[X_k,X_l]=0,
$$

so all diagonal entries have one common spinor value $v$. Therefore

$$
\gamma^iC_i=v\quad\text{for every }i,
\qquad C_i=\gamma^iv,
\qquad D_{ij}=\gamma^{ij}v.
\tag{9}
$$

No summation is intended in the first identity. Equations (7) and (9) prove

$$
\boxed{A=Q_v+i\omega S_v+C_0,
\qquad S_v=\sum_i\theta(\gamma^iv)\cdot X_i.}
\tag{10}
$$

The surviving coefficient in (8) is the bosonic Gauss direction. Retaining it is essential: setting the full Cartesian coefficient to zero would incorrectly remove the actual supersymmetries themselves.

## Conservation and ladder obstruction

The exact [position-charge identity](global-matching-identity.md#charge-and-coupling), including its physical Gauss cancellation, is

$$
[H,Q_v]=0,
\qquad
[H,S_v]=i(2B_v-K_v).
\tag{11}
$$

Consequently the full residual of (10), not merely its principal part, is the multiplication operator

$$
\boxed{
[H,A]-\omega A
=-3\omega B_v-i\omega^2S_v+[V_F,C_0]-\omega C_0.
}
\tag{12}
$$

The constant matrix is gauge invariant because (1) is gauge equivariant and the origin is gauge fixed. Vanishing of (12) on the physical core is again a pointwise matrix identity on the generic set and hence everywhere.

If $\omega\ne0$, evaluating at $X=0$ gives $C_0=0$. The homogeneous quadratic part then gives $B_v=0$. Choose two noncommuting color matrices in any two spatial slots. Injectivity of the degree-one Clifford map and invertibility of $\gamma^{ij}$ imply $v=0$. This proves the nonzero-shift assertion in (3).

If $\omega=0$, equation (12) says $[V_F(X),C_0]=0$ for every $X$. The [BFSS Yukawa-algebra calculation](exact-intertwiner.md#constant-fermion-alternative) proves that its constant commutant is

$$
\mathbb C I\oplus\mathbb C(-1)^F.
$$

Both generators are even. Since $A$ and $Q_v$ are odd, $C_0$ is odd and must vanish. This proves the conservation assertion in (3). If the parity assumption is dropped while retaining the same kinetic term, the only additions at $\omega=0$ are those two constant even operators.

The factor $3$ in (12) retains the difference between the degree-two bracket charge and the kinetic charge. The tempting combination $Q_v+i\omega S_v$ therefore fails to be an energy ladder of the massless BFSS Hamiltonian. Changing its smooth multiplication correction cannot repair that failure within (1), since equations (6)–(10) already determined every such correction.

## Affine gauge-angular extension

Here is an explicit larger class for SU(3), also valid for SU($N\ge3$). Define the traceless Jordan product

$$
X\circ Y=XY+YX-\frac2N\operatorname{Tr}(XY)I.
$$

Allow the additional principal term

$$
L_{U,V}
=\sum_{i,j}\theta(U_{ij})\cdot[X_j,p_i]
+\sum_{i,j}\theta(V_{ij})\cdot(X_j\circ p_i),
\quad
U_{ij}=U_{ji},\quad V_{ij}=-V_{ji}.
\tag{13}
$$

These are affine Euclidean Killing symbols: the color bracket is skew and the Jordan product is symmetric, giving the displayed opposite spatial symmetries. Their Cartesian divergence is zero, and $[T,L_{U,V}]=0$. The coefficients are arbitrary spinors; they need not have a prescribed spatial covariance. For SU(2) the Jordan term is identically zero.

Suppose $A=K_C+L_{U,V}+M(X)$ satisfies (2). The radial contraction of the principal symbol of $L_{U,V}$ vanishes identically. Its contribution $[V_F,L_{U,V}]$ has the same property because $V_F$ commutes with the scalar radial coordinate. Equation (6) is therefore unchanged, and again $M=M_C+i\omega S_C+C_0$.

Under real Cartesian dilation, the only operator term of homogeneity four in $[H,A]-\omega A$ is the variation $[V_4,L_{U,V}]$. The physical core is dilation invariant, so the different powers of the dilation parameter must vanish separately; in particular this multiplication term vanishes on the physical core and hence pointwise. This separation does not discard a gauge derivative: the Gauss generator has homogeneity zero. For each Majorana component separately, the corresponding real linear flow thus preserves $V_4$, and hence preserves its zero set, the commuting tuples. Complex coefficients are treated by their real and imaginary parts.

Fix a spinor component, replace its formal color Majorana parameter by an arbitrary $w\in\mathfrak{su}(N)$, and take a commuting tuple with $X_i=X$, $X_j=tX$, and all other spatial components zero. Tangency to the commuting set gives

$$
\begin{aligned}
0={}&\left[t(U_{ii}-U_{jj})+(t^2-1)U_{ij}\right][[w,X],X]\\
&+(t^2+1)V_{ij}[w\circ X,X].
\end{aligned}
\tag{14}
$$

Here the $U,V$ entries denote that fixed spinor component. Comparing the constant, linear, and quadratic coefficients in $t$ shows

$$
U_{ij}=0\ (i\ne j),\qquad U_{ii}=u\text{ independent of }i,
\qquad V_{ij}=0.
\tag{15}
$$

The first double bracket is nonzero for some $w,X$ in every nonabelian color algebra. The second is nonzero for $N\ge3$: apart from the scalar trace subtraction, it is $[w,X^2]$, and a diagonal $X$ with unequal squared eigenvalues gives an explicit choice. Thus no Jordan term survives. The remaining operator is

$$
L_{U,0}=\sum_i\theta(u)\cdot[X_i,p_i].
\tag{16}
$$

By the exact Gauss identity in the source algebra, (16) is a constant cubic-fermion multiplication matrix on the physical core. Absorb that matrix into $C_0$ and apply the already proved constant-principal theorem. The resulting physical operator is $Q_v$ when $\omega=0$ and zero when $\omega\ne0$. Equivalently, the extra affine term can survive only as a multiple of the full Gauss constraint, which acts trivially on physical states.

This extension assumes the ambient Killing form (13). Conservation only after gauge reduction does not by itself justify imposing the ambient Cartesian Killing equation on an arbitrary first-order symbol. No such classification of quotient Killing fields is asserted here.

## Consequence and remaining route

The result removes two concrete BFSS constructions: an extra smooth local fermionic charge with the stated kinetic symbol, and an exact fixed-spacing raising operator of that form. The standard charge family also cannot select an additional positive-energy kernel for a real nonzero spinor, since $Q_v^2=|v|^2H$. Complex polarized combinations select the usual Clifford-multiplet subspaces; they provide no new independent charge beyond that existing family.

This does not produce an upper bound on positive point energies. An unbounded sequence need not be generated by a differential ladder. Likewise, the existing superspin is outside (1): its exact expression uses the normalized charges and inverse powers of $H$. The argument leaves open principal coefficients containing higher Clifford degrees, general gauge-reduced symbols, higher differential order, singular or nonlocal symmetries, and identities valid only on selected on-shell states.

The proof uses the actual BFSS Yukawa action, bracket homogeneity, Gauss constraint, and Clifford commutant. It therefore imposes a structural restriction absent from the analytic coupled counterexample. Its output is still an obstruction to a construction, not radiation injectivity. A global positive-point-spectrum theorem needs an additional mechanism acting on the fully dressed channel solution or an exact reducing structure outside the class proved rigid here.
