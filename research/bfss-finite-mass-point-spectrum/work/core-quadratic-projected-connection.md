# Coupled projected connection in the quadratic slice

## Result

The leading diagonal connection of the actual quadratic slice has a useful cancellation, but commuting cancellation alone does not improve the accepted canonical transfer to the original mass scale. This note computes the complete order-$h$ diagonal zeroth coefficient, combining the full Gauss generator, density, graph Spin derivative and quadratic curvature potential before estimating them. That coefficient vanishes at every commuting background, including the Berry contribution in the accepted global equivariant phase. A fixed-rank Pauli family then gives a nonzero linear-curvature coefficient: the Berry contribution $6$ and quadratic curvature contribution $-2$ leave $4$, in the normalization calculated below. This rules out stronger unweighted coefficient cancellation; it is not a physical mass-window counterexample.

The result concerns a coefficient in the normal Taylor expansion of the actual charge. It does not replace the complete remainder estimate in [canonical slow transfer](core-quadratic-slow-transfer.md). In particular, the currently established physical conclusion remains

$$
q_{\rm slow}^{h,s}(\eta)
\le C_a\bigl(q_{\rm phys}(\psi)+N^{-2}\|\psi\|^2\bigr).
\tag{1}
$$

All constants here are for a fixed quadratic observation parameter $a$ and fixed buffered selected-symbol gap. There is no assertion that the connection bounds below are uniform on a shrinking-$a$ family. The separate [shrinking capture calculation](core-quadratic-shrinking-capture.md) concerns norm capture.

Use the accepted actual slice, graph rotation and modified selected fast charge from [actual quadratic capture](core-quadratic-capture.md), with

$$
h=(N^2-1)^{-1},\qquad
s=\sqrt{(N^2-1)/N},\qquad
\varepsilon=\frac hs,\qquad
\lambda=hs,\qquad
m=2k\ell,\qquad 1\le k\le K.
\tag{2}
$$

The slow radius, quadratic gap and active selected-symbol gap are fixed. The actual small-curvature bound is denoted by $\kappa$; its operator-norm version suffices for the commuting modulus. On the retained physical support it is $O(s^{-1})$. The selected spinor $v=v_g$ and its frame label $g$ remain fixed during slow differentiation. No average of sixteen frozen squares is used.

Write $\Omega'=\Omega'_v$ for the actual modified fast vacuum, with the global equivariant Gaussian and Slater phase of the accepted transfer theorem, and write

$$
(J\eta)(b,t)=\Omega'(b,t)\eta(b),\qquad P'=JJ^*.
\tag{3}
$$

The physical vacuum lift is $j^{-1/2}U_{\rm graph}^*J\eta$. Thus $J^*\widetilde Q_vJ$ below already means compression of the actual density-flattened, graph-rotated charge. It is not compression of a charge with the Gauss term omitted.

## Leading trace formula

Keep the notation $L,V,\mathcal A_0,E_b,Z,C_s,C_f$ of the actual capture note and set

$$
H=L^*\mathcal A_0^{-*},\qquad
\ell_v=C_fH,\qquad
T_v(z)=-C_fHZ(z)^*C_s^*.
\tag{4}
$$

The symbol $\ell_v$ is a map; the unadorned integer $\ell$ remains the large block rank. The real Clifford normalization is

$$
\{\theta(e_\mu),\theta(e_\nu)\}=\delta_{\mu\nu}I.
\tag{5}
$$

Dilate $t=\sqrt\varepsilon x$ and write the normalized fast Gaussian as

$$
\Omega'_B(x)=c_B\exp\left[-\frac12x^t(R+iI)x\right],
\qquad R=R^t>0,\quad I=I^t,
\qquad \Sigma=\mathbb E(xx^t)=\frac12R^{-1}.
\tag{6}
$$

Here $I$ denotes the imaginary quadratic coefficient, not the identity matrix. The actual selected fermion covariance is the real skew matrix $K$ defined by

$$
\langle\Omega'_F,\theta_{f,\mu}\theta_{f,\nu}\Omega'_F\rangle
=\frac12\delta_{\mu\nu}+\frac i2K_{\mu\nu}.
\tag{7}
$$

The accepted selected root matrix contains its Gauss scalar shift; (7) uses its actual occupied sign projector and the actual curvature modification $-T_vB_{s0}$.

Let $A^{\rm intr}(\beta)=\langle\Omega',\nabla^{\rm intr}_\beta\Omega'\rangle$ be the Berry covector using only the intrinsic moving-boson-frame derivative. The linear shear is assigned separately below. This convention avoids counting its expectation twice. The coefficient of order $h$, of degree zero in the ordinary slow momentum, is

$$
\boxed{
c_v=-iC_sA^{\rm intr}+a_G+C_sa_Y+a_V+a_{\rm gr}.
}
\tag{8}
$$

In particular its contribution to the compressed charge is $h\theta_s(c_v)$. With the average quadratic slow metric and all higher normal terms retained explicitly, the normal expansion reads

$$
J^*\widetilde Q_vJ
=D_{s,v}+h\theta_s(c_v)
+\mathcal R_{\rm met}+\mathcal R_{\rm higher}.
\tag{9}
$$

Equation (9) specifies the leading coefficient; it is not an estimate of the last two operators at mass order. The metric term includes its derivatives acting on the vacuum. The ordinary selected slow charge $D_{s,v}$ uses the inherited parent parameters $h,s$.

For the Gauss contribution, let $j_\sigma:\mathfrak n\to\mathcal F_f$ insert the $\sigma$-th fast spin component, and put

$$
B_\sigma=\ell_vj_\sigma^*,\qquad
R_c^{\rm tot}=I_{16}\otimes\operatorname{ad}(c)|_{\mathfrak n},
\qquad c\in\mathfrak k.
\tag{10}
$$

The density and ordering terms must first be combined with the full Gauss generator. To see the cancellation directly, let $e_j$ be an ambient configuration orthonormal basis, $\Theta_j=\theta(C_ve_j)$, and let $q_j,W_j$ be its exact gauge and slice components from the momentum formula in [the exact slice](core-quadratic-slice.md). Flat slice divergence satisfies

$$
\sum_j[\Theta_j,G(q_j)]
+i\sum_j\Theta_j\bigl(\operatorname{div}W_j+W_j\log j\bigr)=0.
\tag{10a}
$$

This is the coarea divergence identity with the infinitesimal fermion color action retained. It is also the formal symmetry identity for the exact raw momentum. Consequently, after removing the common kinetic factor $h$,

$$
\begin{aligned}
&\sum_j\Theta_j\left(-iW_j+G(q_j)+\frac i2W_j\log j\right)\\
&\qquad=-i\sum_j\Theta_j\left(W_j+\frac12\operatorname{div}W_j\right)
+\frac12\sum_j\{\Theta_j,G(q_j)\}.
\end{aligned}
\tag{10b}
$$

The anticommutator is pure Clifford degree three: its degree-one contractions cancel. The symmetric kinetic part is included in (9). At $z=0$, the remaining cubic has one slow and two fast Clifford factors. Its vacuum contraction gives

$$
\boxed{
(a_G)_{\sigma c}
=-\frac14\operatorname{Tr}_{\mathcal F_f}
\left[(B_\sigma R_c^{\rm tot}+R_c^{\rm tot}B_\sigma^*)K\right].
}
\tag{11}
$$

The coefficient matrix inside the trace is real skew. The sign in (11) is fixed by

$$
\left\langle-\frac i2\theta_f^tA\theta_f\right\rangle
=-\frac14\operatorname{Tr}(AK),\qquad A^t=-A.
\tag{12}
$$

The linear Clifford contraction of the original Gauss cubic is already combined with the half-density derivative in this symmetric formula. Adding a separate density multiplier to (11) would count it twice.

The pre-graph linear shear is

$$
J_{{\rm old},z}^*
=-R_z^*\mathcal A_0^{-*}V^*E_b,
\qquad
J_{{\rm old},E_bx}\beta=J_{{\rm old},\beta}x.
\tag{13}
$$

Its symmetric Gaussian expectation is

$$
\boxed{
a_Y(\beta)
=-\frac12\operatorname{Tr}
\left(J_{{\rm old},\beta}^tIR^{-1}\right).
}
\tag{14}
$$

Indeed direct Gaussian differentiation gives

$$
\left\langle(Jx)\cdot\partial_x+\frac12\operatorname{tr}J\right\rangle
=-\frac i2\operatorname{Tr}(J^tIR^{-1}).
\tag{15}
$$

Write the unrotated curvature as $B_s=B_{s0}+B_{s2}(z)$, $B_f=B_{f1}(z)$, and set $B_0=B_{s0}(b)$. Its direct quadratic contribution is

$$
\boxed{
a_V=\mathbb E_\Sigma[B_{s2}(E_bx)].
}
\tag{16}
$$

For example, if $B_{s2}(E_bx)=\sum_{a,b}x_ax_b b_{ab}$, then $a_V=\sum_{a,b}\Sigma_{ab}b_{ab}$. Finally the combined graph contribution is

$$
\boxed{
a_{\rm gr}
=\frac12\mathbb E_\Sigma[T_v(E_bx)^*T_v(E_bx)]B_0.
}
\tag{17}
$$

All terms in (8) are real slow fermion coefficient vectors: $A^{\rm intr}$ is imaginary, while the other terms are real. The formula also retains components outside $\operatorname{ran}C_s$; those components cannot be represented by a scalar Berry covector.

## Graph cancellation

The factor $1/2$ and the positive sign in (17) require keeping three graph effects together. Let $S_1(x)$ be the first, linear-in-$x$ term of the canonical graph Spin generator. In the dilated variables, let $\widehat E_0$ be the old frozen charge and $\widehat E'$ the actual modified frozen charge, both with the common factor $\sqrt{hs}$ removed. The correction in the accepted capture theorem is exactly

$$
\widehat E'=\widehat E_0+[S_1,\theta_s(B_0)].
\tag{18}
$$

At order $h$, graph conjugation contributes

$$
[S_1,\widehat E_0]
+\frac12[S_1,[S_1,\theta_s(B_0)]].
\tag{19}
$$

The first commutator includes the fast derivative of the Spin lift, the associated linear shear, and the rotation of the linear fast curvature into the slow Clifford space. Since $\widehat E'\Omega'=0$,

$$
P'[S_1,\widehat E']P'=0.
\tag{20}
$$

Replacing $\widehat E_0$ by (18) in (19), its compression therefore equals

$$
-\frac12P'[S_1,[S_1,\theta_s(B_0)]]P'
=\frac12\theta_s\left(
\mathbb E_\Sigma[T_v(E_bx)^*T_v(E_bx)]B_0
\right)P'.
\tag{21}
$$

This is (17). The individual graph terms can have order-$hN$ bounds; such separate bounds discard (20). The modified fast vacuum is essential here. Substituting the vacuum of $\widehat E_0$ when $B_0\ne0$ would change this calculation.

## Commuting cancellation

At a commuting background, the entire coefficient (8) vanishes:

$$
\boxed{c_v(b)=0\qquad([b_i,b_j]=0).}
\tag{22}
$$

To check the Gauss part, simultaneously diagonalize the two blocks. On a rectangular root with position difference $r$ and sum $l$, the inverse row and actual fermion covariance have the forms

$$
H_\alpha=J_{\rm col}\frac{l}{l\cdot r},\qquad
K_\alpha=\pm J_{\rm col}\otimes\gamma(\widehat r).
\tag{23}
$$

The sign follows the fixed occupied convention. The selected scalar Gauss shift changes the two eigenvalue magnitudes but not the sign space on an active channel. A slow Cartan adjoint action is also $J_{\rm col}$ times a real root weight. The contraction in (11) therefore has color trace proportional to

$$
\operatorname{Tr}(J_{\rm col}^tJ_{\rm col}J_{\rm col})
=\operatorname{Tr}J_{\rm col}=0.
\tag{24}
$$

An off-diagonal slow color connects different root spaces, and its vacuum contraction is zero. Thus $a_G=0$ as an entire slow coefficient vector.

The commuting vacuum is a real centered root Gaussian, so $I=0$ and $a_Y=0$. Its position covariance has the identity on each real two-dimensional root color plane. Consequently $\mathbb E[z_i,z_j]=0$ and $a_V=0$. Also $B_0=0$, which gives $a_{\rm gr}=0$ directly.

The intrinsic Berry covector vanishes in every slow direction, not just in directions tangent to the commuting locus. For a diagonal variation, the Gaussian stays real and positive at zero. In the fixed real gamma representation, the root Slater graph is real; its Berry trace is therefore zero. Every off-diagonal slow variation has nontrivial weight under the diagonal color torus fixing the background. Equivariance of the global vacuum makes its scalar Berry covector invariant under that torus, so the Berry covector annihilates such a variation. This argument also covers coincident joint eigenvalues: the diagonal torus still lies in the stabilizer. These diagonal and off-diagonal variations span the complete slow tangent space.

The same reasoning proves vanishing of the Berry covector that includes the accepted linear shear, because its commuting Gaussian expectation is zero. Thus (22) is a statement about the complete coupled order-$h$ coefficient with a specified ordinary equivariant phase.

## Pauli family

The commuting zero in (22) does not extend to a quadratic-curvature zero of the full coefficient. Use Hermitian color matrices with real bracket

$$
[a,b]=-i(ab-ba),\qquad \langle a,b\rangle=\operatorname{Tr}(ab),
\tag{P1}
$$

and the Clifford convention (5). Fix $R>0$, let the peeled block have rank two, and set

$$
A_8=R\sigma_z,\qquad A_9=e\sigma_y,\qquad
A_i=0\ (i\ne8,9),\qquad B_i=0.
\tag{P2}
$$

The large block has arbitrary rank $\ell$. The squared radius is $2(R^2+e^2)$ and the quadratic gap is $R^2+e^2$, both independent of $\ell$. At $e=0$ every rectangular root is perpendicular to $n=e_9$, so the selected channel with $\gamma^9v=v$ has a uniform positive symbol gap. It remains active for sufficiently small $|e|$, independently of $\ell$.

Put $u=\gamma^8v$ and take the slow variation

$$
\beta_8=\sigma_x,\qquad \beta_i=0\ (i\ne8),\qquad
C_s\beta=u\otimes\sigma_x,\qquad |\beta|^2=2.
\tag{P3}
$$

It is an exact residual block-Gauss orbit direction for every $e$:

$$
q_A=\frac{\sigma_y}{2R},\qquad q_B=0,\qquad
\beta_i=[q,b_i].
\tag{P4}
$$

In particular $[q,A_9]=0$. This orbit fact is retained in interpreting the result below.

In upper-right complex rectangular notation, the slice equation is $A_8z_8+A_9z_9=0$. Hence

$$
z_8=i\frac eR\sigma_xz_9.
\tag{P5}
$$

At $e=0$, use real orthonormal Hilbert–Schmidt coordinates in slots $a\ne8$: each upper-right entry is $(x_R+ix_I)/\sqrt2$. The orthonormal parameterization of (P5) differs from this graph only at order $e^2$.

The first variation of the bosonic quadratic Hamiltonian has zero $pp$ and $tt$ blocks; its $pt$ block is the real skew color rotation $\operatorname{Real}(-i\sigma_y)$ repeated over the eight spatial slots. That rotation commutes with the base radial Gaussian. Consequently, in this orthonormal slice frame,

$$
R_B=R I_{8m}+O_R(e^2),\qquad I_B=O_R(e^2),\qquad
\Sigma_{xx}=\frac1{2R}I_{8m}+O_R(e^2).
\tag{P6}
$$

The bosonic vacuum has zero first variation. Its orbit Berry contribution therefore has no linear term. The old shear row and intrinsic frame correction in the direction $\beta$ vanish at $e=0$, since that direction is in slot $8$ and the base slice has $x_8=0$. Thus $a_Y(\beta)$ has no linear term either.

For the actual modified selected fermion matrix, the linear calculation gives

$$
D(0)=R\gamma^8\otimes\sigma_z,\qquad
\dot D=L_v\otimes\sigma_y,\qquad
L_v=\gamma^9-I_{16}+4uu^t.
\tag{P7}
$$

A direct way to verify the actual selected coefficient in (P7) is to write its fast kinetic and linear-curvature matrices for $a\ne8$:

$$
\begin{aligned}
A_a(0)&=\gamma^av\otimes I_2,&
B_a(0)&=i\gamma^{8a}v\otimes R\sigma_z,\\
\dot A_9&=iu\otimes\sigma_x/R,&
\dot A_a&=0\quad(a\ne8,9),\\
\dot B_a&=-i\gamma^av\otimes\sigma_y\quad(a\ne8,9),&
\dot B_9&=0.
\end{aligned}
\tag{P8}
$$

These are the coefficients of the selected oscillator, rather than an average over spinors. The graph modification has zero first variation for this family, as checked below. Set

$$
M_v=L_v+\gamma^8L_v\gamma^8
=-2I_{16}+4(uu^t+vv^t).
\tag{P9}
$$

Differentiating the sign projector at the two eigenvalues $\pm R$ gives

$$
\operatorname{sign}D(0)=\gamma^8\otimes\sigma_z,\qquad
\frac d{de}\operatorname{sign}D\bigg|_0
=\frac1{2R}M_v\otimes\sigma_y,\qquad
\dot\Pi_+=\frac1{4R}M_v\otimes\sigma_y.
\tag{P10}
$$

Since $\operatorname{Tr}M_v=-24$ and $\operatorname{Tr}\sigma_y^2=2$,

$$
\operatorname{Tr}\left(\dot\Pi_+\frac{\sigma_y}{2R}\right)
=-\frac6{R^2}
\tag{P11}
$$

per bulk column. In the positive-$D$ occupied convention, the centered Fock generator is $G_F(q)=-d\Gamma(q)+8\operatorname{Tr}q$. The accepted equivariant phase and (P4) imply

$$
A_F(\beta)=i\langle G_F(q)\rangle
=-i\operatorname{Tr}(\Pi_+q)
=\frac{6i\ell e}{R^2}+O_R(\ell e^2).
\tag{P12}
$$

Thus the Berry contribution to the real coefficient is $+6\ell e/R^2$.

For the Gauss part, $H_i=iA_i/(R^2+e^2)$ and $\operatorname{ad}(\sigma_x)|_{\mathfrak n}=-i\sigma_x$. Pairing (11) with $u\otimes\sigma_x$ reduces it to

$$
\langle C_s\beta,a_G\rangle
=\frac\ell{R^2+e^2}
\operatorname{Im}\operatorname{Tr}_{\mathbb C}
\left[W(I_{16}\otimes\sigma_x)\operatorname{sign}D\right],
\qquad
W=Ruu^t\otimes\sigma_z+evu^t\otimes\sigma_y.
\tag{P13}
$$

Its two linear trace contributions cancel:

$$
\begin{aligned}
\operatorname{Tr}(vu^t\gamma^8)
\operatorname{Tr}(\sigma_y\sigma_x\sigma_z)&=-2i,\\
\frac12(u^tM_vu)
\operatorname{Tr}(\sigma_z\sigma_x\sigma_y)&=+2i.
\end{aligned}
\tag{P14}
$$

Therefore $\langle C_s\beta,a_G\rangle=O_R(\ell e^2)$. The density contribution has already been combined in (11); there is no additional density term in this ledger.

The base Gaussian satisfies $\mathbb E(z_9z_9^*)=\ell I_2/(2R)$. By (P5), the two block components of the real bracket are

$$
[z_8,z_9]_A=\frac eR\{\sigma_x,z_9z_9^*\},\qquad
[z_8,z_9]_B=-\frac{2e}R z_9^*\sigma_xz_9.
\tag{P15}
$$

Their expectations are $\ell e\sigma_x/R^2$ and zero, respectively. Every other spatial pair has zero linear covariance. Since the actual curvature convention is

$$
B_{s2}(z)=-\sum_{i<j}\gamma^{ij}v\otimes[z_i,z_j],
\qquad \gamma^{89}v=u,
\tag{P16}
$$

equation (16) gives

$$
a_V=-u\otimes\frac{\ell e}{R^2}\sigma_x+O_R(\ell e^2),
\qquad
\langle C_s\beta,a_V\rangle
=-\frac{2\ell e}{R^2}+O_R(\ell e^2).
\tag{P17}
$$

Finally $B_0=2Re\,u\otimes\sigma_x$. At the base, $C_s^*\dot B_0=2R\beta$ is supported only in slot $8$, while $x_8=0$. Thus

$$
Z_x^*\beta=0,\qquad T_0(x)\dot B_0=0.
\tag{P18}
$$

The correction to the actual fast symbol consequently has zero first variation, and (17) has no linear term. This uses the combined graph formula (21), including the Spin derivative; it does not merely discard that derivative.

Collecting all five contributions proves

$$
\boxed{
\langle C_s\beta,c_v(b(e))\rangle
=\frac{4\ell e}{R^2}+O_R(\ell e^3).
}
\tag{P19}
$$

The coefficient of the compressed charge is $h$ times this expression. Analyticity on the fixed selected gap first gives an $O_R(\ell e^2)$ remainder. Conjugation by $i\sigma_z$ maps $(e,\beta)$ to $(-e,-\beta)$; exact covariance makes the pairing odd, giving the displayed cubic remainder. Replication over the bulk columns is exact, so its constants do not depend on $\ell$.

For comparison, the single nonzero internal curvature has

$$
\kappa_{\rm op}=2R|e|,\qquad
\kappa_{\rm HS}=2\sqrt2R|e|.
\tag{P20}
$$

Consequently (P19) rules out a uniform bound $|c_v|\le CN\kappa_{\rm op}^2$, and also a uniform bound $|c_v|\le C\sqrt N\kappa_{\rm HS}$, for the complete coefficient in this phase. At $e\asymp s^{-1}$ its squared $h$-weighted size is of order $N^{-3}$. Every alternative block-equivariant vacuum phase differs by an invariant phase $e^{i\phi(b)}$, for which $d\phi(\beta)=0$ on the orbit (P4). Thus this orbit pairing cannot be removed by an admissible phase change.

This is still a coefficient statement. The direction is an actual Gauss orbit, so the retained ordinary slow Gauss derivative must be included in any physical use. There is also a separate potential-energy reason not to infer an obstruction to mass-scale transfer. The curvature in (P2) is entirely in the fixed peeled block. If a future full estimate controls the relevant coefficient by $CN\kappa_A$, its square can be bounded using the finite-rank canonical potential:

$$
s^2\|\kappa_A\eta\|^2
\le C_K\bigl(q_A^{h,s}(\eta)+hs\|\eta\|^2\bigr).
\tag{P21}
$$

At bounded radius the fixed-rank fermion term is at most $C_Khs$, which proves (P21). It would give

$$
h^2N^2\|\kappa_A\eta\|^2
\le C_KN^{-3}q_A^{h,s}(\eta)
+C_KN^{-9/2}\|\eta\|^2.
\tag{P22}
$$

The form term is absorbable and the mass term is smaller than $N^{-10/3}$. A general curvature-weighted coefficient estimate, including the bulk curvature and the actual differential response, has not been proved here. Equations (P19)–(P22) therefore exclude stronger unweighted cancellation without excluding a sharper physical form transfer.

## Quantitative centering

On a fixed buffered selected channel, the coefficient in (8) obeys

$$
\boxed{
|c_v(b)|
\le C_{\rho,\gamma,K,a}\,
m\operatorname{dist}_{\rm op}
\bigl(b,\{\text{commuting tuples}\}\bigr).
}
\tag{25}
$$

Here the distance allows the same prescribed two-block decomposition and preserved traces. A sufficiently close commuting approximant remains in a slightly larger buffered channel.

For (25), finite matrix inversion and the gapped Gaussian and sign-projector functional calculus have uniform first and mixed derivative bounds in operator norm. The same is true of the bounded Slater graph used for the global phase. Pair each coefficient with one arbitrary unit slow fermion vector, or pair its covector part with one arbitrary unit slow tangent vector. Every expression in (11), (14), (16), (17), and the Gaussian and Slater Berry formulas is a finite sum of traces on spaces of dimension $O(m)$, with uniformly bounded factors. Replacing $b$ by $b'$ changes each factor by $O(\|b-b'\|_{\rm op})$, including the directional derivative factors in the Berry formulas. Hence the whole dual pairing changes by at most $Cm\|b-b'\|_{\rm op}$. Taking the supremum over the single test vector gives the norm of the entire coefficient; there is no additional factor from the $O(N^2)$ slow coordinate count. Combine this Lipschitz bound with (22).

The accepted [nine-matrix commuting modulus](core-quadratic-commuting-modulus.md) has exponent $\beta=64/383$. At bounded Hilbert–Schmidt radius it gives

$$
|c_v(b)|\le C_aN\kappa^{64/383},
\qquad
\|h\theta_s(c_v)\|^2
\le C_a h^2N^2\kappa^{128/383}.
\tag{26}
$$

On $\kappa=O(s^{-1})$, the last scale is

$$
N^{-(2+64/383)}.
\tag{27}
$$

This improves the direct $N^{-2}$ bound for this diagonal coefficient. It does not establish (27) as the error in the physical estimate (1), because (9) still contains a differential remainder and the actual state has a complementary fast component.

## Mean metric and actual derivative

The average quadratic slow metric has a sharper rank count than its unaveraged row. For $c\in\mathfrak k$, define

$$
F(c)=\operatorname{ad}(c)|_{\mathfrak n},
\qquad F:\mathfrak k\longrightarrow\operatorname{HS}(\mathfrak n).
\tag{28}
$$

With the Hilbert–Schmidt color metric, $F^*F$ has eigenvalues $2\ell$ on $\mathfrak{su}(k)$, $2k$ on $\mathfrak{su}(\ell)$, and $2N$ on the relative center. Therefore

$$
\begin{aligned}
\|F\|_{S_4}^4
&=4\ell^2(k^2-1)+4k^2(\ell^2-1)+4N^2\\
&=8k\ell(k\ell+1).
\end{aligned}
\tag{29}
$$

The corresponding Jordan multiplication map has the same $O(kN)$ squared $S_4$ bound. For the relative center this follows directly from its single scalar action; the traceless block summands have the same two eigenvalue scales as above. Bounded spatial copies and the bounded inverse rows do not change that order.

After Gaussian contraction, each leading quadratic metric term has the form

$$
\varepsilon F_1^*MF_2,\qquad \|M\|\le C_a,
\tag{30}
$$

for such rectangular Lie or Jordan maps, with bounded coefficient maps on their indices. Schatten Hölder gives

$$
\|\varepsilon F_1^*MF_2\|_{\rm HS}
\le C_a\varepsilon kN.
\tag{31}
$$

Against only an order-one ordinary $h\nabla\eta$ budget, its direct squared cost is $O(N^{-3})$. This remains larger than $h^{5/3}\asymp N^{-10/3}$.

More importantly, (31) is a mean estimate. For the actual decomposition $u=J\eta+w$, the projected derivative row contains both

$$
\langle\Omega',M(z)\Omega'\rangle h\nabla\eta
\quad\text{and}\quad
\langle M(z)^*\Omega',h\nabla w\rangle,
\tag{32}
$$

together with the derivatives of the vacuum and coefficient. A small $L^2$ norm of $w$ alone does not bound the second term.

The discrepancy between the mean and the full row already occurs for a rectangular commutator tensor. For $k=1$, identify one complex rectangular component with $z\in\mathbb C^\ell$. The map $Z_z:q\mapsto[q,z]$ has, up to the fixed Hilbert–Schmidt normalization, $O(\ell)$ nonzero squared singular values of order $|z|^2$. Hence

$$
\operatorname{Tr}(Z_z^*Z_z)^2\asymp\ell|z|^4.
\tag{33}
$$

For a fixed-gap Gaussian, $\mathbb E|z|^4\asymp\varepsilon^2\ell^2$, so this constituent has a full squared row of order $\varepsilon^2\ell^3$. Its Gaussian mean instead has squared Hilbert–Schmidt order $\varepsilon^2\ell^2$. This example does not assert a lower bound for the complete metric remainder, whose terms can interact; it shows why a mean estimate cannot be substituted for an actual projected derivative-row estimate.

## Graded second return

There is also an exact algebraic cancellation available for a future complementary-response argument. Let $\Gamma_f$ be the fixed fast fermion parity in the graph-rotated representation and split the complete actual charge into

$$
Q_+=\frac12(\widetilde Q_v+\Gamma_f\widetilde Q_v\Gamma_f),
\qquad
Q_-=\frac12(\widetilde Q_v-\Gamma_f\widetilde Q_v\Gamma_f).
\tag{34}
$$

The exact graph identity puts every slow derivative in $Q_+$. Thus $Q_-$ is fiberwise in the slow variable. The modified fast charge anticommutes with $\Gamma_f$, and its vacuum is even. Its complementary inverse

$$
G_f=(E'_v|_{(1-P')\mathcal H_f})^{-1}(1-P')
\tag{35}
$$

is odd, with $\|G_f\|\le C_a\lambda^{-1/2}$. If $C_+$ commutes with $\Gamma_f$, including when it contains ordinary slow derivatives on a common smooth core, then

$$
\boxed{P'C_+G_fC_+P'=0.}
\tag{36}
$$

The proof is parity: the expression maps the even fast vacuum into the odd fast sector before the final projection. Slow differentiation preserves fast parity because $\Gamma_f$ is fixed. This identity does not remove $Q_-$, control higher returns or justify a full Schur inverse containing unbounded slow differential operators. It is therefore an algebraic cancellation to retain, not a closed mass-order transfer estimate.

## Domain and remaining statement

The trace and commutator calculations first hold on the actual smooth physical chart core. A fixed small, smooth block-invariant fast cutoff $\chi(|z|/z_*)$ keeps the lift inside a slightly larger buffered quadratic chart. The Gaussian tails and their finitely many derivatives are bounded by

$$
\exp(C_am-c_a z_*^2/\varepsilon),
\tag{37}
$$

which is smaller than every required power of $N$. Both the global vacuum and the graph Spin lift are block equivariant, and the exact density is block invariant. Thus this localization preserves the complete residual Gauss constraint. It assigns no separate boundary condition to a charge image. The full-fiber identity (20) is exact; on the localized lift only the stated Gaussian tail enters its use.

The outstanding physical issue is a coupled bound for the differential metric row, higher normal terms and complementary response in the exact coefficient identity. The accepted estimate (1) remains valid and unchanged. Neither (22), (26), (31), nor the graded identity (36) by itself proves a remainder of order $h^{5/3}$. All calculations in this note concern the actual selected charge at fixed $a$.

This is a fifty-second-batch direct calculation. No external source or numerical computation was used. The Pauli calculation is analytic: one helper derived the complete trace ledger and a second independently checked its first variation with the same bracket, Clifford and centered Fock conventions. The preceding actual capture and canonical transfer are used as accepted inputs, without an independent audit.

## Fifty-third-batch continuation

The [complete curvature estimate](core-quadratic-curvature-absorption.md) proves $|c_v|\le C_K(N\kappa_A+\sqrt N\kappa_B)$ directly from the actual commutators, and the physical block potentials put its complete squared and canonical cross-term contribution below mass order. The nonzero Pauli coefficient here remains valid. The [returned-metric theorem](core-quadratic-returned-metric.md) controls further differential components but leaves the actual bulk/even return and cokernel explicit; the full quadratic canonical floor remains unchanged.
