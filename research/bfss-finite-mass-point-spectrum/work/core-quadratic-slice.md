# Physical slice for the quadratic color radius

## Result

The quadratic-radius split has an exact local physical slice, an explicit Faddeev–Popov density, and an exact momentum lift retaining the fermionic Gauss generator. Its frozen fast charge is a real linear Dirac oscillator on eight off-block coordinates per color. The component-gauge selected-line theorem does not transfer from a quadratic-radius gap alone: an explicit Clifford background below has a singular selected-charge symbol for every spinor. This counterexample has substantial internal curvature and does not decide the additional small-curvature regime supplied by [quadratic block extraction](core-quadratic-block.md).

The following is a forty-eighth-batch direct derivation, pending independent review. The new useful result is the actual slice formula, including its frame connection and density. No line-capture estimate is asserted.

## Geometric setup

Use the real Hermitian bracket $[a,b]=-i(ab-ba)$ and a fixed decomposition $\mathbb C^N=P\mathbb C^N\oplus Q\mathbb C^N$. Let $\mathfrak k=\mathfrak s(\mathfrak u(n)\oplus\mathfrak u(N-n))$ and let $\mathfrak n$ be its orthogonal off-block complement, of real dimension $m=2n(N-n)$. Write

$$
y_i=b_i+z_i,\qquad b_i\in\mathfrak k,\qquad z_i\in\mathfrak n,
\qquad S(y)=\sum_i y_i^2.
\tag{1}
$$

On the spectral patch where $P$ is the high spectral projection of $S(y)$, the slice equation is exactly

$$
F(y):=\pi_{\mathfrak n}S(y)=L_bz=0,
\qquad L_bz=\sum_i\{b_i,z_i\}.
\tag{2}
$$

The anticommutator in (2) is the ordinary matrix anticommutator. For a block-diagonal variation $\beta$ and an off-block variation $w$, put

$$
R_z\beta=\sum_i\{\beta_i,z_i\},
\qquad DF_y(\beta+w)=R_z\beta+L_bw.
\tag{3}
$$

Let $V_yq=([q,y_i])_i$ be the infinitesimal gauge orbit for $q\in\mathfrak n$. Gauge covariance of $S$ gives the exact Faddeev–Popov map

$$
\mathcal A_yq:=DF_yV_yq=[q,S(y)]\in\mathfrak n.
\tag{4}
$$

Write $S_P=PSP$ and $S_Q=QSQ$. On the rectangular complex space $\operatorname{Hom}(Q\mathbb C^N,P\mathbb C^N)$, define

$$
\Delta_Sw=S_Pw-wS_Q.
\tag{5}
$$

Then $\mathcal A_y=i\Delta_S$. In particular, if the high and low spectra have distance at least $\gamma>0$,

$$
\|\mathcal A_y^{-1}\|\le\gamma^{-1},
\qquad |\det_{\mathbb R}\mathcal A_y|=(\det_{\mathbb C}\Delta_S)^2.
\tag{6}
$$

At $z=0$, write $V_bq=([q,b_i])_i$ and $\mathcal A_0=L_bV_b$. With $A_i=Pb_iP$, $B_i=Qb_iQ$, its complex form is

$$
\mathcal A_0=i\mathsf T,
\qquad \mathsf T=\left(\sum_iA_i^2\right)_{\rm left}
-\left(\sum_iB_i^2\right)_{\rm right}.
\tag{7}
$$

The difference $\Delta_S-\mathsf T$ is quadratic in $z$. Thus $\mathsf T\ge(\gamma-C|z|^2)I$. Whenever $C|z|^2<\gamma$, $L_b$ is surjective and its kernel has real dimension $8m$. Choose a local smooth orthonormal frame

$$
E_b:\mathbb R^{8m}\longrightarrow\ker L_b,
\qquad z=E_bt,
\qquad C_b=L_bL_b^*.
\tag{8}
$$

These are actual local coordinates on the physical slice. Its admissible coordinate domain still includes the inequalities ordering the spectra of $S(b+E_bt)$; the complete $t$ fiber is not automatically contained in the spectral patch.

## Exact measure

Up to the fixed Haar normalization of $SU(N)/K$, Cartesian measure disintegrates as

$$
dy=j(b,t)\,db\,dt\,d\dot g,
\qquad
\boxed{\quad
j(b,t)=\frac{|\det_{\mathbb R}\mathcal A_{b+E_bt}|}
{\sqrt{\det_{\mathbb R}C_b}}.
\quad}
\tag{9}
$$

There is no omitted metric determinant depending on $\partial_bE_b$. To prove this, the coarea denominator for $F=0$ is

$$
\sqrt{\det(DF_yDF_y^*)}
=\sqrt{\det(C_b+R_zR_z^*)}.
\tag{10}
$$

Differentiating $L_bE_bt=0$ gives

$$
(I-E_bE_b^*)(\partial_\beta E_b)t
=-L_b^*C_b^{-1}R_z\beta.
\tag{11}
$$

In the Gram determinant of $(b,t)\mapsto b+E_bt$, eliminate the tangential frame component $E_b^*(\partial_\beta E_b)t$ by a triangular change of the $dt$ coordinate. The induced slice density is then

$$
\sqrt{\det(I+R_z^*C_b^{-1}R_z)}
=\sqrt{\frac{\det(C_b+R_zR_z^*)}{\det C_b}}.
\tag{12}
$$

Multiplying (12), the Faddeev–Popov determinant, and the inverse of (10) proves (9). Equivalently, in rectangular complex notation,

$$
\boxed{\qquad
j(b,t)=\frac{(\det_{\mathbb C}\Delta_S)^2}
{\det_{\mathbb C}\!\left(\sum_iL_i^2\right)},
\qquad L_iw=A_iw+wB_i.
\qquad}
\tag{13}
$$

The denominator in (13) is positive. The numerator generally depends on $t$. Therefore the component-slice assertion that the density depends only on one slow component does not carry over.

## Exact physical momentum

Let

$$
\mathcal B_b(\beta)=E_b^*(\partial_\beta E_b),
\qquad \mathcal B_b(\beta)^*=-\mathcal B_b(\beta)
\tag{14}
$$

be the connection of the chosen orthonormal fast frame. For any fixed ambient Cartesian direction $h=h_0+h_f\in\mathfrak k^9\oplus\mathfrak n^9$, define

$$
\begin{aligned}
q_h&=\mathcal A_y^{-1}(R_zh_0+L_bh_f),\\
\beta_h&=h_0-([q_h,z_i])_i,\\
\eta_h&=E_b^*(h_f-V_bq_h)-\mathcal B_b(\beta_h)t,\\
W_h&=\beta_h\cdot\partial_b+\eta_h\cdot\partial_t.
\end{aligned}
\tag{15}
$$

The brackets in the second line are block diagonal by the binary symmetric-pair identity. Direct substitution gives

$$
h=V_yq_h+\beta_h+E_b\eta_h+(\partial_{\beta_h}E_b)t.
\tag{16}
$$

Thus (15) is the exact decomposition of an ambient displacement into a gauge displacement and a slice displacement.

Use the fermion gauge convention $U(g_q(s))=e^{isG(q)}$, where $g_q(s)=e^{-isq}$ has bosonic derivative $V_yq$. A physical wavefunction satisfies $\Psi(gyg^{-1})=U(g)\Psi(y)$. On the unflattened slice, its ambient momentum is therefore

$$
p_h\longmapsto-iW_h+G(q_h).
\tag{17}
$$

After the unitary density transformation $u=j^{1/2}\Psi|_{\rm slice}$, the exact formula is

$$
\boxed{\qquad
p_h\longmapsto-iW_h+G(q_h)+\frac i2W_h\log j.
\qquad}
\tag{18}
$$

Equations (15) and (18), inserted into the Cartesian charge, give its actual slice representative. More explicitly, for an orthonormal Cartesian basis $(h_\lambda)$ with kinetic Clifford coefficients $\Theta_v(h_\lambda)=\sum_i\theta( h_{\lambda,i})\gamma^iv$,

$$
UQ_vU^{-1}
=\sum_\lambda\Theta_v(h_\lambda)
\left(-iW_{h_\lambda}+G(q_{h_\lambda})
+\frac i2W_{h_\lambda}\log j\right)
-\sum_{i<j}\theta(\gamma^{ij}v)\cdot[y_i,y_j].
\tag{19}
$$

This formula is in the physical coupling-one convention of [the preceding slice calculation](block-line-projection.md#exact-slice). In normalized coordinates its kinetic terms, including the gauge-generator and density terms, receive the kinetic prefactor and its curvature receives the corresponding curvature prefactor. Formula (19) is an exact chain-rule identity on a smooth compactly supported chart core; it does not independently assign an operator boundary condition to a charge image.

The residual block Gauss constraint remains in force. For $k\in\mathfrak k$, its slice vector field is

$$
\mathcal V_k=([k,b_i])_i\cdot\partial_b
+\left(E_b^*([k,z_i])_i
-\mathcal B_b(([k,b_i])_i)t\right)\cdot\partial_t,
\tag{20}
$$

where $z=E_bt$. The density is block-gauge invariant, and the exact constraint is

$$
(-i\mathcal V_k-G(k))u=0.
\tag{21}
$$

In particular $G(q_h)$ in (18) is the full fast-plus-slow fermion generator. Discarding it, or replacing (21) by fast-sector neutrality alone, changes the physical problem.

## Frozen fast symbol

Freeze $b$ and take the leading off-block differential and linear-curvature terms at $t=0$. Set

$$
\mathcal R_b=E_b^*(I-V_b\mathcal A_0^{-1}L_b),
\qquad z=E_bt,
\qquad \pi=\mathcal R_b^*p.
\tag{22}
$$

Then

$$
\boxed{\qquad
\pi=(I-L_b^*\mathcal A_0^{-*}V_b^*)E_bp,
\qquad V_b^*\pi=0,
\qquad E_b^*\pi=p.
\qquad}
\tag{23}
$$

This is the unique momentum with the specified canonical covector $p$ and vanishing off-block orbital Gauss component. Its uniqueness follows because a difference lies in $\operatorname{ran}L_b^*$ and $V_b^*L_b^*=\mathcal A_0^*$ is invertible. In particular $|\pi|\ge|p|$.

Put $K_i=\operatorname{ad}(b_i)|_{\mathfrak n}$ and $M_{ij}=K_iz_j-K_jz_i$. The actual leading fast charge is

$$
\boxed{\qquad
E_v(b)=\theta_f\cdot\left(
\sum_i\gamma^iv\,\pi_i
-\sum_{i<j}\gamma^{ij}v\,M_{ij}\right).
\qquad}
\tag{24}
$$

Unlike a component slice, slow differentiation in (19) already contains the term $-\mathcal B_b(\beta)t\cdot\partial_t$. The $t$ dependence of $j$, the exact inverse $\mathcal A_y^{-1}$, and the full $G(q_h)$ are further terms required in an eventual remainder estimate. They are all explicit in (15)–(19).

The map in (24) is a square real map $\mathscr L_v(b):\mathbb R^{16m}\to\mathbb R^{16m}$. The algebraic oscillator normal form in [Ordered block fast line](block-fast-line.md#oscillator-diagonalization) applies exactly when $\mathscr L_v(b)$ is invertible. It then gives a one-dimensional Gaussian kernel and square gap at least $\sigma_{\min}(\mathscr L_v)^2$ in these canonical coordinates. The geometric hypotheses needed to establish that invertibility are a separate question.

## Explicit obstruction to a gap-only selected line

Take $N=17$, with $P$ of rank $16$, $Q$ of rank one, and let $(\Gamma_i)_{i=1}^9$ be real symmetric $16\times16$ Clifford matrices. Set

$$
A_i=r\Gamma_i,\qquad B_i=0,\qquad r>0.
\tag{25}
$$

Each matrix is traceless, and

$$
S_P=9r^2I_{16},\qquad S_Q=0.
\tag{26}
$$

Thus the quadratic-radius gap is strict. Identify the color Clifford representation $\Gamma$ with the spin representation $\gamma$. Choose a real unit $v$ with $\gamma^9v=v$ and real $h_1,\ldots,h_8$ with $\sum_ah_a=0$, not all zero. In rectangular notation define the following classical phase point:

$$
z_a=h_a\Gamma_av,\quad z_9=0,
\qquad \pi_a=-irz_a,\quad\pi_9=0,
\qquad a=1,\ldots,8.
\tag{27}
$$

Multiplication by $i$ is the ordinary complex structure of the rectangular color space, so both $z$ and $\pi$ are legitimate real Hermitian off-block tuples. The quadratic slice and orbital Gauss constraints hold:

$$
\sum_iL_iz_i=r\sum_ah_av=0,
\qquad
\sum_iK_i\pi_i=-r^2\sum_ah_av=0.
\tag{28}
$$

Because $\Gamma_9z_a=-z_a$ and $K_i=-ir\Gamma_i$, one has $\pi_a+K_9z_a=0$. Hence the kinetic coefficient cancels the curvature with one index $9$. The remaining coefficient is proportional to

$$
\sum_{a<b}(h_a+h_b)
(\gamma^{ab}v)\otimes(\Gamma^{ab}v).
\tag{29}
$$

For each fixed $a$, the seven vectors $\gamma^{ab}v$, $b\ne a$, form an orthonormal basis of the seven-dimensional space $\{v\}^{\perp}\cap\ker(\gamma^9-I)$. Consequently, after the identification $\Gamma=\gamma$, (29) equals

$$
\sum_a h_a
\sum_{b\ne a}(\gamma^{ab}v)\otimes(\gamma^{ab}v)
=\left(\sum_ah_a\right)I_7=0.
\tag{30}
$$

Thus $\mathscr L_v(b)$ has a nonzero kernel, despite the strict gap (26). The background (25) is covariant under simultaneous spatial Spin(9) rotation and its spin representation on the color block. Spin(9) acts transitively on real unit spinors, so the same degeneracy holds for every unit $v$ at this background.

A singular real phase-to-fermion map cannot have the full-space unique oscillator ground line and positive complement gap proved for the ordered component slice. Translation in a nonzero null phase direction commutes with the charge; a unique normalizable kernel would have to be a one-dimensional invariant subspace of a nontrivial Weyl translation group, which has no normalizable eigenvector. This is a failure of the full fast-space theorem. It does not by itself establish a failure after imposing the full coupled residual Gauss constraint (21).

The example has non-small $[b_i,b_j]$. In particular it is not a counterexample to a future theorem using the small-curvature and gap relation in [quadratic block extraction](core-quadratic-block.md#normal-identity-across-a-quadratic-radius-gap).

## Averaged alternative

There is a concrete elliptic alternative to a selected charge. Let $(v_\beta)_{\beta=1}^{16}$ be an orthonormal real spin basis, and let $\sigma_\beta(p,t)$ denote the fermion coefficient vector in (24). Clifford traces give exactly

$$
\frac1{16}\sum_{\beta=1}^{16}|\sigma_\beta(p,t)|^2
=|\pi|^2+\sum_{i<j}|M_{ij}|^2.
\tag{31}
$$

In the small-curvature regime where the quadratic normal identity gives $\sum_{i<j}|M_{ij}|^2\ge c_\rho\gamma^2|z|^2$, equations (8) and (23) imply

$$
\frac1{16}\sum_\beta|\sigma_\beta(p,t)|^2
\ge |p|^2+c_\rho\gamma^2|t|^2.
\tag{32}
$$

This is a genuine uniformly confining principal quadratic form for the average frozen square. More explicitly, write $\sigma_\beta=A_\beta p+B_\beta t$ with real constant matrices. Then

$$
\frac1{16}\sum_\beta E_{v_\beta}^2
=\frac12\left(|\pi|^2+\sum_{i<j}|M_{ij}|^2\right)
-\frac{i}{32}\sum_\beta
\theta_f^t(A_\beta B_\beta^t-B_\beta A_\beta^t)\theta_f.
\tag{33}
$$

The first term is a positive bosonic oscillator; the second is a constant finite-dimensional fermion operator. This supplies a precise general oscillator to analyze. Equation (32) alone neither makes its bottom energy zero nor proves that its fermionic ground eigenspace is one dimensional. Its physical low band, block-gauge character, and moving connection must still be determined before an actual line or band projection can replace the selected-line step.

## Frozen quantum continuation

The [forty-ninth-batch averaged-band calculation](core-quadratic-band.md) now determines the unique even full-stabilizer-trivial lowest line and an explicit dimension-independent excitation gap under the small-curvature hypothesis. Its ground energy need not be zero. A separate [selected spinor frame](core-quadratic-spinor-frame.md) gives exact selected-charge zero lines with bounded scalar derivative cost, at an implicit curvature threshold and fixed peeled rank. These are frozen-operator conclusions. The full moving quadratic-slice remainder and actual fast-line capture remain to be estimated.
