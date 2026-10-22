# Cubic completion on an off diagonal fiber

The bosonic cubic interaction about a fully abelian background has an exact annihilation-square representation. Its divergence vanishes because every contributing color monomial is a triangle of three distinct roots. This retains the bosonic vacuum cancellation and gives a rank-uniform interaction remainder of order \(N^2L^2/R\) on an operator-norm tube of width \(L\), with minimum fast frequency \(R\). Thus \(L=o(\sqrt R)\) is sufficient for a decaying remainder per \(N^2\).

The result applies to a frozen full-vector normal fiber, to the flat transverse fiber of an exact single-matrix spectral slice, and to the stated frozen cone metric. It does not identify their moving kinetic forms. The scalar regulator is retained, and any angular vacuum deficit in the flat spectral fiber is displayed separately.

## Frozen polynomial

Let \(C_I=\operatorname{diag}(c_{1,I},\ldots,c_{N,I})\) be a fixed commuting background and let every \(Y_I\) be strictly off diagonal. The allowed real coordinates may satisfy fixed linear conditions within each root pair; examples are \(r_{ab}\cdot Y_{ab}=0\) and \(Y_{1,ab}=0\). Write \(x=\sqrt N\,Y\), using orthonormal real coordinates for the chosen fiber. Define, for \(I<J\),

\[
(\mathcal Lx)_{IJ}
=\frac{[C_I,x_J]-[C_J,x_I]}i,
\qquad
\mathcal Q_{IJ}(x)=\frac{[x_I,x_J]}{i\sqrt N}.
\tag{1}
\]

All norms in the range of these maps sum the matrix Hilbert–Schmidt norm over \(I<J\). The prescribed potential expands exactly as

\[
\frac N2\sum_{I<J}\|[C_I+Y_I,C_J+Y_J]/i\|_{\mathrm{HS}}^2
=V_2+V_3+V_4,
\tag{2}
\]

where

\[
V_2=\frac12|\mathcal Lx|^2,
\qquad V_3=\langle\mathcal Lx,\mathcal Q(x)\rangle,
\qquad V_4=\frac12|\mathcal Q(x)|^2.
\tag{3}
\]

The adjoint \(\mathcal L^*\) is taken on the chosen fiber, so it includes its fixed transverse projection.

## Metric completion

Let \(M,A\) be positive real symmetric matrices on the fast coordinate space, constant at the frozen background and block diagonal by root. Suppose

\[
\mathcal L^*\mathcal L\le AMA.
\tag{4}
\]

The quadratic oscillator and its excitation form are

\[
\begin{aligned}
H_{b,\mathrm{quad}}
&=\frac12p^{\mathsf T}Mp+\frac12x^{\mathsf T}AMA x,\\
E_b&=\frac12\operatorname{Tr}(MA),&
K_b&=H_{b,\mathrm{quad}}-E_b
=\frac12D^*MD,\qquad D=\nabla+Ax.
\end{aligned}
\tag{5}
\]

Define the real quadratic coefficient field

\[
F(x)=A^{-1}\mathcal L^*\mathcal Q(x).
\tag{6}
\]

Then

\[
\langle Ax,F(x)\rangle=V_3,
\qquad
F^{\mathsf T}M^{-1}F\le|\mathcal Q|^2=2V_4.
\tag{7}
\]

For the second statement, (4) says that \(\mathcal L A^{-1}M^{-1/2}\) is a contraction.

The decisive identity is

\[
\boxed{\operatorname{div}F=0.}
\tag{8}
\]

Indeed, the off-diagonal color entry of the quadratic map is

\[
[x_I,x_J]_{ab}
=\sum_{c\ne a,b}
\bigl(x_{I,ac}x_{J,cb}-x_{J,ac}x_{I,cb}\bigr).
\tag{9}
\]

It is independent of every coordinate of the root pair \(ab\). Both \(\mathcal L^*\) and \(A^{-1}\) act within that same output root. Thus each component of \(F\) is independent of its own entire root coordinate block, proving (8), also after a fixed normal projection. Strict off diagonality is essential here; internal block variables would add terms to (9).

Integration by parts on the compact smooth core gives

\[
V_3=\frac12\sum_j(D_j^*F_j+F_jD_j).
\tag{10}
\]

Consequently there is a global identity on this frozen fiber:

\[
\boxed{
K_b+V_3+V_4
=\frac12(D+M^{-1}F)^*M(D+M^{-1}F)
+\frac12\bigl(|\mathcal Q|^2-F^{\mathsf T}M^{-1}F\bigr)
\ge0.
}
\tag{11}
\]

In particular, the completion creates no negative multiple of the bosonic zero-point energy \(E_b\). To retain a positive fraction of \(K_b\), weighted Cauchy–Schwarz in (10) gives, for \(0<\varepsilon<1\),

\[
\boxed{
V_3+V_4
\ge-\varepsilon K_b
-\frac{1-\varepsilon}{\varepsilon}V_4.
}
\tag{12}
\]

These identities and inequalities also hold with an arbitrary fermionic or spectator tensor factor.

## Operator norm tube

Impose the pointwise tube condition

\[
\left\|\sum_IY_I^2\right\|_{\mathrm{op}}\le L^2.
\tag{13}
\]

The stronger condition \(\sum_I\|Y_I\|_{\mathrm{op}}^2\le L^2\) also suffices. Put \(S_Y=\sum_IY_I^2\). The elementary commutator estimate gives

\[
\begin{aligned}
\sum_{I<J}\|[Y_I,Y_J]\|_{\mathrm{HS}}^2
&\le2\operatorname{Tr}S_Y^2\\
&\le2L^2\operatorname{Tr}S_Y.
\end{aligned}
\]

Therefore, on (13),

\[
\boxed{V_4\le L^2|x|^2.}
\tag{14}
\]

If the oscillator position inequality is

\[
|x|^2\le a_RK_b+b_R,
\tag{15}
\]

then (12)–(15) prove the tube form estimate

\[
\boxed{
V_3+V_4
\ge-\left[\varepsilon+
\frac{1-\varepsilon}{\varepsilon}a_RL^2\right]K_b
-\frac{1-\varepsilon}{\varepsilon}b_RL^2.
}
\tag{16}
\]

The statement first holds for wavefunctions compactly supported inside the tube and extends to its Dirichlet form domain. The polynomial completion is performed before using the tube bound, so no derivative of the tube boundary or cutoff is hidden in (16). A later localization still has its ordinary IMS cost.

## Full vector normal fiber

Let \(r_{ab}=c_a-c_b\), assume \(|r_{ab}|\ge R\), and impose \(r_{ab}\cdot Y_{ab}=0\). There are

\[
d_f=8N(N-1)
\]

real fast coordinates. On each root, \(\mathcal L^*\mathcal L=|r_{ab}|^2I\). For squared regulator mass \(s\ge0\), take

\[
M=I,\qquad A=\Omega,
\qquad \Omega_{ab}=\sqrt{|r_{ab}|^2+s}.
\]

Thus \(H_{b,\mathrm{quad}}=T_f+V_2+s|x|^2/2\). The individual oscillator inequality yields

\[
|x|^2\le\frac{2K_b}{R^2}+\frac{d_f}{R}.
\tag{17}
\]

Combining (16) and (17) gives

\[
\boxed{
V_3+V_4
\ge-
\left[\varepsilon+
\frac{2(1-\varepsilon)L^2}{\varepsilon R^2}\right]K_b
-\frac{d_f(1-\varepsilon)L^2}{\varepsilon R}.
}
\tag{18}
\]

The remainder divided by \(N^2\) is at most

\[
\frac{8(1-\varepsilon)L^2}{\varepsilon R}.
\tag{19}
\]

For fixed \(\varepsilon\), any \(L=o(\sqrt R)\) makes (19) vanish. In particular, \(L=R^\alpha\) is allowed for every \(\alpha<1/2\). No upper bound on the ratio of the largest and smallest gap appears.

The corresponding fermionic background has ground energy \(-\tfrac12\sum_j|r_j|\). Its addition leaves the original positive regulator ground shift \(\tfrac12\sum_j(\Omega_j-|r_j|)\). Neither this scalar nor the BFSS energy zero is redefined by using \(K_b\) in the comparison.

## Flat spectral fiber

Alternatively, keep \(X_1=C_1\) diagonal, set \(Y_1=0\), and let

\[
r_{ab}=(\lambda_{ab},b_{ab}),\qquad
\lambda_{ab}=c_{a,1}-c_{b,1},\qquad
|\lambda_{ab}|\ge R.
\]

The transverse eight-dimensional real spatial block satisfies

\[
\mathcal L^*\mathcal L
=|r_{ab}|^2I_8-b_{ab}b_{ab}^{\mathsf T}.
\tag{20}
\]

Its eigenvalues are \(|r_{ab}|^2\), with multiplicity seven, and \(\lambda_{ab}^2\), with multiplicity one. Take the flat kinetic metric \(M=I\) and

\[
A=\left(\mathcal L^*\mathcal L+sI\right)^{1/2}.
\]

Every oscillator frequency is at least \(R\), so (17) and (18) hold verbatim. The root-triangle divergence cancellation is unaffected by the non-scalar spatial matrix \(A\).

The boson–fermion scalar shift is different from the normal-fiber shift. For one unordered root, write \(r=|r_{ab}|\), \(\lambda=|\lambda_{ab}|\), and \(\Omega_u=\sqrt{u^2+s}\). Then

\[
7\Omega_r+\Omega_\lambda-8r
=\underbrace{7(\Omega_r-r)+(\Omega_\lambda-\lambda)}_{E_{\mathrm{reg},ab}\ge0}
-\underbrace{(r-\lambda)}_{D_{\mathrm{angle},ab}}.
\tag{21}
\]

If the transverse center diameter is at most \(B\), then

\[
\sum_{a<b}D_{\mathrm{angle},ab}
=\sum_{a<b}\frac{|b_{ab}|^2}{|r_{ab}|+|\lambda_{ab}|}
\le\frac{N(N-1)B^2}{4R}.
\tag{22}
\]

Thus the flat spectral specialization supports an actual lower comparison after retaining this explicit angular deficit and the remaining nonnegative slice forms. The cubic completion alone does not cancel (22).

## Frozen cone metric

For the same spectral coordinates, suppose \(|\lambda_{ab}|\ge\kappa|r_{ab}|\) with fixed \(\kappa>0\). The frozen root metric

\[
M=I_8+\frac{b_{ab}b_{ab}^{\mathsf T}}{\lambda_{ab}^2},
\qquad A=|r_{ab}|M^{-1}
\tag{23}
\]

satisfies \(AMA=\mathcal L^*\mathcal L\). Its massless oscillator frequencies are all \(|r_{ab}|\). Here \(K_b\) is the massless excitation operator; the scalar term \(s|x|^2/2\) is retained separately as a nonnegative potential. Since \(\kappa^2I\le M^{-1}\le I\), the rootwise position inequality gives

\[
|x|^2\le\frac{2\kappa^{-2}K_b}{R^2}
+\frac{\kappa^{-2}d_f}{R},
\qquad |r_{ab}|\ge R.
\tag{24}
\]

The resulting cubic comparison is

\[
\boxed{
V_3+V_4
\ge-
\left[\varepsilon+
\frac{2\kappa^{-2}(1-\varepsilon)L^2}{\varepsilon R^2}\right]K_b
-\frac{\kappa^{-2}d_f(1-\varepsilon)L^2}{\varepsilon R}.
}
\tag{25}
\]

This is a statement for the specified frozen metric. Its insertion into the exact moving slice must account for the coordinate-dependent metric and orbit terms separately.

## Block rectangle extension

The cubic argument does not require every block to have rank one. Let

\[
X_I=C_I+A_I+Y_I,
\]

where \(C_I\) is scalar on each block, \(A_I\) is block diagonal, and \(Y_I\) is strictly off block. Define \(\mathcal L_C\) and \(\mathcal L_A\) as in (1), with backgrounds \(C\) and \(A\). The cubic term in \(Y\) is

\[
V_3=\langle(\mathcal L_C+\mathcal L_A)x,\mathcal Q(x)\rangle.
\tag{25a}
\]

Both linear maps preserve each rectangular block pair. Moreover,

\[
[x_I,x_J]_{pq}
=\sum_{u\ne p,q}
\bigl(x_{I,pu}x_{J,uq}-x_{J,pu}x_{I,uq}\bigr),
\qquad p\ne q,
\]

is independent of the entire rectangle pair \(pq\). Thus the divergence cancellation persists for

\[
F=\Omega^{-1}(\mathcal L_C+\mathcal L_A)^*\mathcal Q
\]

whenever the flat background oscillator \(\Omega\) preserves these pairs. This includes the normal and flat spectral constructions with block-center minimum frequency \(R\). The diagonal-block part of \(\mathcal Q\) is killed by the adjoint maps; its positive contribution remains in \(V_4\).

Assume

\[
\left\|\sum_IA_I^2\right\|_{\mathrm{op}}\le a^2.
\]

The commutator inequality gives

\[
\|\mathcal L_Ax\|^2\le8a^2|x|^2,
\qquad
\|\Omega^{-1}\mathcal L_A^*\|\le\frac{2\sqrt2a}{R}.
\]

Consequently

\[
|F|^2\le c_a|\mathcal Q|^2,
\qquad
c_a=\left(1+\frac{2\sqrt2a}{R}\right)^2.
\tag{25b}
\]

Repeating (10)–(18) on the same tube proves

\[
\boxed{
V_3+V_4\ge
-\left[\varepsilon+
\frac{2(c_a/\varepsilon-1)L^2}{R^2}\right]K_b
-\frac{d_f(c_a/\varepsilon-1)L^2}{R},
}
\tag{25c}
\]

where now \(d_f=16\sum_{p<q}n_pn_q\le8N^2\). No factor counting the number or size of the blocks is lost. If \(a/R\) is bounded and \(L=o(\sqrt R)\), the normalized cubic remainder still vanishes.

This extension controls the complete cubic term in the cross coordinates. The internal background also generates quadratic fast terms and the quadratic term pairing \([A_I,A_J]\) with the diagonal-block part of \([Y_I,Y_J]\). Those terms are outside (25c); they must be retained in a complete block comparison. In particular, (25c) alone does not assert a Gaussian vacuum cancellation for the internal quadratic perturbation.

## Interaction and scope

An available Yukawa annihilation-square estimate of the form

\[
F_Y\ge-\varepsilon_fK_b
-\frac{C_YN^2}{\varepsilon_fR^2}
\tag{26}
\]

can be added directly to (18) or (25). Since \(K_b\le K_{\mathrm{fast}}\), this yields the requested relative lower bound with a positive coefficient of the complete fast excitation energy whenever the displayed total loss is less than one. For fixed loss parameters and fixed cone constant when applicable, its normalized remainder is

\[
O\!\left(\frac{L^2}{R}+\frac1{R^2}\right),
\]

with the additional \(B^2/R\) term when the flat spectral fiber uses (22). The full-vector construction removes that particular flat-fiber deficit only at the cost of controlling its own actual metric and connection terms.

No concentration theorem placing the actual Gibbs state in the tube is implied. The tube may be much wider than the individual oscillator fluctuation scale, but its probability and localization cost still require an actual-state estimate.

## Why a tube is needed for a strict loss

The global identity (11) gives coefficient one. A coefficient strictly below one with a decaying remainder cannot hold on the entire affine normal fiber. An explicit \(SU(3)\) configuration shows the distinction.

In two spatial directions, choose

\[
c_1=R(1,0),\qquad
c_2=R(-1/2,\sqrt3/2),\qquad
c_3=R(-1/2,-\sqrt3/2),
\]

and let \(Y_{ab}=2(c_a+c_b)\) be real symmetric with \(Y_{aa}=0\). Then \((c_a-c_b)\cdot Y_{ab}=0\), every background gap is \(\sqrt3R\), and direct multiplication gives

\[
V(C+zY)=36NR^4z^2(1-z)^2.
\tag{27}
\]

The point \(z=1\) is another commuting configuration. Equivalently, with \(J\) the all-ones matrix and \(U=I-2J/3\), one has \(C_I+Y_I=-3UC_IU^{\mathsf T}\).

At that point \(V_3+V_4=-V_2=-36NR^4\). Fixed-width smooth packets near it have \(K_b=36NR^4+o(R^4)\) and the same leading interaction expectation. Packets may also be averaged at the wavefunction level over the residual torus orbit. Therefore a global estimate

\[
V_3+V_4\ge-\eta K_b-D_R,\qquad \eta<1,
\]

would require \(D_R\ge(1-\eta)36NR^4+o(R^4)\). This is consistent with the coefficient-one completion (11) and explains why the tube condition is substantive for an excitation-energy comparison.
