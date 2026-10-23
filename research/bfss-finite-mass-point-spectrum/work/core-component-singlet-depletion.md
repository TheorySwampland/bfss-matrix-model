# Actual color-singlet depletion and a mass-preserving Schur reduction

## Result

An actual small-form source on a bounded native domain has only $O(h)$ squared mass in the full fermion color-singlet sector. This is a consequence of a uniform scalar bosonic gap and an explicit $O(\sqrt h)$ Yukawa coupling to its complement. It is not a source-capture assumption. In particular it depletes the diagonal singlets on which the pair curvature in [the component operator square](core-component-operator-square.md) vanishes.

The complement carries an exact Schur operator with the original Dirichlet bosonic resolvent and complete current interaction. The projected source retains its original mass-order form energy for this operator, and its Gram loses only $O(h)$. The eliminated component is reconstructed from the retained source up to an error of the original energy scale. No full-Fock trace norm or instantaneous scalar fermion replacement is used.

A sharper coupling constant holds on the separate half-color singlet sector, which is the Fock part of the exact component-annihilator kernel. Its Schur counterterm acts only in a specified adjoint output sector. The companion [nested-current bound](core-component-nested-current-bound.md) treats a different part of the same operator-square problem. These batch-86 results are pending independent review; no positive gap for the remaining Schur operator or point-spectrum exclusion is proved.

The [buffered low-Casimir observation](core-low-casimir-buffered-observation.md) additionally removes a fixed positive Casimir band while retaining the original native form scale $O(e_N)+e^{-cN}$; the sharper singlet constants and exact Schur reconstruction here remain separate results.

## Native domain and the two constant projections

All uses of $H\ge0$, including Schur positivity, are on the original physical Dirichlet space with its Gauss constraint. No nonnegativity of an ambient ungauged Hamiltonian is asserted. The finite-Fock compression identities themselves retain the full Fock module.

Let $D$ be the actual bounded native Dirichlet domain, with $|x|\le R$, and use

$$
\begin{gathered}
d=N^2-1,\qquad h=d^{-1},\qquad\delta=(Nd)^{-1/2},\\
H=H_B+V\ge0,\qquad
H_B=-h^2\Delta+2U,\qquad V=2\Phi,
\qquad J_{ia}=\partial_{x_i^a}V,\\
G_a=Q(I_{16}\otimes D_a),\qquad
C_G=\sum_aG_a^2,\qquad
P_G=\mathbf1_{\{C_G=0\}}.
\end{gathered}
\tag{1}
$$

The full Fock module is retained. Fix direction nine and let $K_a^\pm=Q((I\pm\gamma_9)D_a/2)$, with the tensor product between spin and color understood. Let $P_\pm$ be their color-singlet projectors on the two half Fock factors, and define

$$
P_{\rm sep}=P_+P_-\le P_G,
\qquad
J_{9a}=2\delta(K_a^+-K_a^-),
\qquad J_{9a}P_{\rm sep}=0.
\tag{2}
$$

Both projections are constant Fock operators. They commute with the scalar kinetic operator, $U$, and restriction to the actual Dirichlet domain. They also commute with the total color action, so they preserve a physical source wherever the physical native Dirichlet space is used. The full color-singlet projector additionally commutes with Spin(9). None of these statements identifies a physical source with a pointwise fermion singlet.

## Full color-singlet coupling

The currents transform in the color adjoint representation. Color averaging, including every singlet multiplicity, gives

$$
\begin{gathered}
P_GJ_{ia}P_G=0,\\
P_GJ_{ia}J_{jb}P_G
=\frac{\delta_{ab}}d
P_G\sum_cJ_{ic}J_{jc}P_G.
\end{gathered}
\tag{3}
$$

For the second identity, every matrix element between two color singlets is an invariant two-index adjoint tensor. It is proportional to $\delta_{ab}$; summing $a=b$ determines its coefficient. Thus no preferred singlet vector or rank-one projection is used.

Diagonalize the positive spatial Gram matrix $\langle x_i,x_j\rangle$ by an $SO(9)$ rotation. Its Spin(9) lift commutes with $P_G$. The accepted sharp component bound $\sum_aJ_{ia}^2\le320I/3$ then proves

$$
\boxed{
P_GVP_G=0,
\qquad
P_GV(x)^2P_G\le\frac{320}{3d}|x|^2P_G,
\qquad
\|V(x)P_G\|^2\le\frac{320}{3d}|x|^2.
}
\tag{4}
$$

There is no extra factor nine. For a single nonzero spatial component this coefficient is sharp, since the accepted maximizer of the component variance is itself a diagonal color singlet. The output is diagonal-color adjoint:

$$
\boxed{C_GV(x)P_G=2N\,V(x)P_G.}
\tag{5}
$$

Equations (4)–(5) describe an upper coupling and its exact representation support. A strictly positive coupling on every singlet vector is neither assumed nor needed.

## Sharper separate-half compression

Write $\xi=(x_1,\ldots,x_8)$ and $V_\xi=2\Phi(0,\xi)$. In the $\gamma_9$ eigenspace decomposition, let

$$
\gamma_j=\begin{pmatrix}0&R_j\\R_j^T&0\end{pmatrix},\qquad
R_jR_j^T=I_8,\qquad
M_{su}^\pm=\sum_a c_{\pm,s,a}c_{\pm,u,a},\qquad
S_{su}^\pm=\frac i2M_{su}^\pm\quad(s<u).
\tag{6}
$$

The half-color average is

$$
P_\pm c_{\pm,s,a}c_{\pm,u,b}P_\pm
=\frac{\delta_{ab}}dM_{su}^\pm P_\pm.
\tag{7}
$$

Expanding the two off-diagonal Majorana currents and applying (7) on both halves gives the exact compressed square, with $P=P_{\rm sep}$,

$$
\boxed{
PV_\xi^2P
=\frac2{d^3}\sum_{j,k}\langle\xi_j,\xi_k\rangle
\sum_{s,t,u,v}(R_j)_{st}(R_k)_{uv}
M^+_{su}M^-_{tv}P.
}
\tag{8}
$$

The normalization uses $\operatorname{Tr}_{\rm color}(D_aD_b)=2N\delta_{ab}$ and the factor $\delta$ in the off-diagonal current $J_{ja}=\delta\sum(R_j)_{st}(D_a)_{bc}c_{+,s,b}c_{-,t,c}$. The Majorana interchange and the skew color matrix give the positive sign in (8).

Each half spin action has Cartan weights in $[-d/2,d/2]^4$. With $D_4$ Weyl vector $(3,2,1,0)$, its quadratic Casimir therefore obeys

$$
\sum_{s<u}(S_{su}^\pm)^2\le d(d+6)I.
\tag{9}
$$

For one retained direction, rotate the minus spin basis by $R_j$. Equation (8) becomes

$$
PV_j(H)^2P
=\frac{16|H|^2}{d^3}
\left[d^2I-\sum_{s<u}S_{su}^+S_{su}^-\right]P
\le\left(\frac{32}{d}+\frac{96}{d^2}\right)|H|^2P.
\tag{10}
$$

The inequality follows from positivity of the total spin Casimir and (9). Diagonalizing the retained spatial Gram by Spin(8), which fixes $\gamma_9$ and commutes with $P_{\rm sep}$, gives the full bound

$$
\boxed{
P_{\rm sep}VP_{\rm sep}=0,
\qquad
\|V(x)P_{\rm sep}\|^2
=\|V_\xi P_{\rm sep}\|^2
\le\left(\frac{32}{d}+\frac{96}{d^2}\right)|\xi|^2.
}
\tag{11}
$$

Again there is no factor eight. The single-direction constant is sharp: a half-color-singlet spin-polarized vacuum generates the Spin(8) representation with highest weight $(d/2,d/2,d/2,d/2)$ and Casimir $d(d+6)$. This representation is self-dual, so the two halves contain a diagonal-spin singlet attaining equality in (10). No simultaneous sharpness is claimed for arbitrary retained tuples.

Let $C_\pm=\sum_a(K_a^\pm)^2$ and $V_9=\sum_aJ_{9a}^2$. Each retained current creates an adjoint in both half-color factors and in their diagonal color action. Consequently

$$
\begin{gathered}
C_+VP_{\rm sep}=C_-VP_{\rm sep}=C_GVP_{\rm sep}=2N\,VP_{\rm sep},\\
\boxed{V_9VP_{\rm sep}=\frac{24}{d}VP_{\rm sep}.}
\end{gathered}
\tag{12}
$$

The last identity uses the accepted exact formula $V_9=4\delta^2[2(C_++C_-)-C_G]$. These equalities permit zero outflow. Their role is to retain the exact current sector, not to impose a favorable occupation on the source.

## Exact positive block completion

Choose either $P=P_G$ or $P=P_{\rm sep}$, put $Q=I-P$, and set

$$
\begin{gathered}
A=PHP=H_B|_P,\qquad B=QHP=VP,\qquad H_Q=QHQ,\\
\gamma_N=\frac{(9-2h)^2}{4},\qquad
A\ge\frac{\gamma_N}{|x|^2}P\ge c_RP,
\qquad c_R=\gamma_N/R^2,\\
\|B\|^2\le b_N^2,
\qquad
b_N^2=
\begin{cases}
320R^2/(3d),&P=P_G,\\
(32/d+96/d^2)R^2,&P=P_{\rm sep}.
\end{cases}
\end{gathered}
\tag{13}
$$

The scalar Hardy inequality is applied to the original $9d$ coordinates and its actual Dirichlet form. Since $A\ge c_R>0$, its inverse is bounded. The off-diagonal block is only the original multiplication current, with no derivative or new boundary term. Define the nonlocal matrix counterterm and exact Schur form by

$$
\boxed{
\Sigma=BA^{-1}B^*,\qquad
H_{\rm eff}=H_Q-\Sigma\ge0,
\qquad
0\le\Sigma\le\frac{b_N^2}{c_R}Q.
}
\tag{14}
$$

The positivity follows from $H\ge0$ and the exact form completion

$$
\boxed{
q_H[p+q]
=\|A^{1/2}p+A^{-1/2}B^*q\|^2
+q_{\rm eff}[q],
\qquad p=P(p+q),\quad q=Q(p+q).
}
\tag{15}
$$

Here and below $q_{\rm eff}$ denotes the form of $H_{\rm eff}$. Equation (15) first holds on the common form domain and extends because the correction in (14) is bounded. No complementary spectral gap is needed. The scalar inverse in (14) is the inverse of the actual Dirichlet bosonic operator, not an unbounded-fiber oscillator inverse.

The counterterm also retains a local upper comparison and exact representation support. Let $\Pi$ denote the color-adjoint output projector for $P_G$, or the joint $(C_+,C_-,C_G)=(2N,2N,2N)$ projector for $P_{\rm sep}$. Then

$$
\begin{gathered}
\Sigma=\Pi\Sigma\Pi,\qquad
\Sigma\le\gamma_N^{-1}B|x|^2B^*,\\
\Sigma\le
\begin{cases}
\dfrac{320}{3d\gamma_N}|x|^4\Pi,&P=P_G,\\[2mm]
\dfrac{32/d+96/d^2}{\gamma_N}|x|^2|\xi|^2\Pi,
&P=P_{\rm sep},
\end{cases}
\qquad
P=P_{\rm sep}:\quad V_9\Sigma=\dfrac{24}{d}\Sigma.
\end{gathered}
\tag{16}
$$

Order inversion of $A\ge\gamma_N/|x|^2$ proves the first upper comparison. It is a bound on the exact nonlocal counterterm; the resolvent and its current correlations remain in (14).

## Depletion of the actual source

Let the original source satisfy

$$
\|X\|\le1,\qquad X^*X\ge aI,\qquad
q_H[Xf]\le e_N\|f\|^2,
\qquad e_N=O(m),\quad m=hN^{-4/3},\quad a>0.
\tag{17}
$$

Equation (15) gives an actual quantitative estimate, without selecting any source sector in advance:

$$
\boxed{
\|PX\|\le\sqrt{e_N/c_R}+\frac{b_N}{c_R},
\qquad
X^*PX\le\varepsilon_N I,
\quad
\varepsilon_N:=\left(\sqrt{e_N/c_R}+\frac{b_N}{c_R}\right)^2=O(h).
}
\tag{18}
$$

Indeed the first square in (15) has norm at most $\sqrt{e_N}\|f\|$, while $\|A^{-1/2}B^*QXf\|\le b_N\|f\|/\sqrt{c_R}$. This proves the claim on the original input space. For $P_G$, the entire pointwise fermion-color-singlet sector is depleted. For $P_{\rm sep}$, any component Gaussian observation taking values in the exact annihilator Fock kernel is likewise depleted, since its squared norm is bounded by $X^*P_{\rm sep}X$.

The actual complementary source $Y=QX$ satisfies

$$
\boxed{
\|Y\|\le1,\qquad
Y^*Y\ge(a-\varepsilon_N)I,
\qquad
q_{\rm eff}[Yf]\le e_N\|f\|^2.
}
\tag{19}
$$

Thus the exact Schur operator retains the original mass-order energy. In contrast, omitting its counterterm proves only

$$
q_H[Yf]=q_{H_Q}[Yf]
\le\left(e_N+\frac{b_N^2}{c_R}\right)\|f\|^2=O(h)\|f\|^2.
\tag{20}
$$

The latter energy is larger than $m$ and is not silently substituted into (19). The full observation $X\mapsto(PX,QX)$ is isometric and retains every covariance block. The retained covariance is exactly $QXX^*Q$, while the removed and mixed blocks remain explicitly determined by $PX$ and $QX$; no block-diagonal source approximation is made.

## Reconstruction and covariance

There is an exact source reconstruction with a mass-order error. Define the Schur lift and error by

$$
\mathcal Lq=q-A^{-1}B^*q,
\qquad
E=PX+A^{-1}B^*Y,
\qquad X=\mathcal LY+E.
\tag{21}
$$

The two components are orthogonal in the original energy form, and (15) gives

$$
\boxed{
q_H[\mathcal LYf]=q_{\rm eff}[Yf],\qquad
q_H[Ef]=\|A^{1/2}Ef\|^2,\qquad
q_H[Xf]=q_H[\mathcal LYf]+q_H[Ef],\qquad
\|E\|\le\sqrt{e_N/c_R}.
}
\tag{22}
$$

Thus the weak singlet component is slaved to the actual complementary current source through the original Dirichlet resolvent, up to the displayed error. The lift has $\|\mathcal L\|\le\sqrt{1+b_N^2/c_R^2}$. In particular the complete original covariance obeys

$$
\begin{gathered}
XX^*=\mathcal LYY^*\mathcal L^*
+\mathcal LY E^*+E Y^*\mathcal L^*+EE^*,\\
\left\|XX^*-\mathcal LYY^*\mathcal L^*\right\|
\le2\sqrt{1+b_N^2/c_R^2}\sqrt{e_N/c_R}+e_N/c_R.
\end{gathered}
\tag{23}
$$

The input-space Gram comparison is sharper because the common $Q$ component is orthogonal to $E$:

$$
\boxed{
\left\|X^*X-(\mathcal LY)^*(\mathcal LY)\right\|
\le\frac{2b_N}{c_R}\sqrt{\frac{e_N}{c_R}}
+\frac{e_N}{c_R}=o(h).
}
\tag{24}
$$

All matrix phases and cross correlations are retained in these equalities. Neither $Y$ nor the Schur lift is asserted to remain an exact spectral vector of $H$; the claims are the stated actual form, Gram and covariance estimates.

## Remaining estimate and provenance

The exact component-annihilator kernel and the entire diagonal color-singlet blind sector cannot carry a fixed fraction of an actual bounded-radius small-form source. Their weak coupling permits a genuine mass-preserving Schur reduction. The remaining task is a useful lower bound or heat-capacity estimate for $H_{\rm eff}$ on the actual source (19). Its negative counterterm is only $O(h)$ and has the exact support (16), but $m=o(h)$, so discarding that interaction loses the required scale. No new lower gap for the complementary operator is proved here.

The unit entry was reread in full. A focused helper derived the complete color and spin compression, sharp single-direction coefficient and output sectors; its derivation was read in full and combined with the actual source and covariance reconstruction. The accepted component-current variance, scalar Hardy inequality and positivity of the original native form were not reaudited. No other research unit, forum, partner material, AGENTS2.md, external premise, numerical spectrum, metadata, old proof or commit was used or changed. These new results await independent review, and the original finite-mass point-spectrum problem remains unresolved.
