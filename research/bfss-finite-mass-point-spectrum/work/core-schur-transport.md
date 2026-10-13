# Scalar coefficient control of the core Schur matrix

## Result

The actual BFSS scalar identity $B^2=2V$ improves the normalized Hermitian/skew commutator to $O_\rho(N^{-3/2})$ in the graph norm of the skew block. This is smaller than the $O(N^{-1})$ near-critical window required by the [retained radial coercivity criterion](core-chiral-coercivity.md#retained-radial-coercivity). It gives two normal forms for the actual positive Schur matrix, with that same error: one uses only the scalar potential and the skew block; the other exposes the difference between the same-branch Yukawa square and the scalar potential.

A sharp angular cutoff has a large boundary defect, which is retained explicitly. After sandwiching by a degree projection separated from the cutoff by $m\asymp N^2$, its contribution is exponentially small in $N^{3/2}$. This is the angular buffer available in the established [Dirichlet spectral transfer](core-chiral-coercivity.md#finite-angular-dirichlet-spectrum).

There is also a conditional count reduction: any near-critical Schur subspace supported behind that buffer injects into a subspace on which the compressed actual scalar potential has Rayleigh quotient $O_\rho(N^{-1})$. No rank-uniform bound on the dimension of this potential subspace is proved. The result therefore constrains the actual coefficient problem without establishing a core low-level count, controlling radial transport of near-critical directions, or deciding the existence of positive spectral atoms. These are thirty-first-batch derivations.

## Angular coefficient

Use the conventions and exact angular algebra of [Angular transfer in the natural core](core-angular-transfer.md#chiral-angular-pencil). Fix a real unit charge label and put

$$
d=N^2-1,\qquad a=\frac{9d-1}{2},\qquad
\mathfrak s_N=\sqrt d\,N^{-1/6},\qquad
\kappa_N=4\sqrt{2Nd}.
\tag{1}
$$

Initially use the entire positive angular branch, before any finite compression. Its paired representation is

$$
A=\begin{pmatrix}T&0\\0&-T\end{pmatrix},\qquad
B=\begin{pmatrix}P&Z\\-Z&-P\end{pmatrix},\qquad
T=a+L,\quad L\in\{0,1,\ldots\},
\tag{2}
$$

where $P^*=P$, $Z^*=-Z$, and

$$
\|P\|\le p_0:=\frac{\kappa_N}{a+1},\qquad
\|Z\|\le\frac{2\sqrt2}{3},\qquad
P^2-Z^2=2V_d,\qquad [P,Z]=2V_o.
\tag{3}
$$

Here $V_d=\Pi_+V\Pi_+$ and $V_o=\Pi_+VC\Pi_+$; the scalar multiplier $V$ commutes with the radial Clifford involution $C$. The degree shifts of $P,Z,V_d$ are respectively $\{\pm1\}$, $\{0,\pm2\}$ and $\{0,\pm2,\pm4\}$. In particular $P$ changes monogenic parity and $Z,V_d$ preserve it. Throughout the note, numerical constants are independent of rank and charge label; constants marked $\rho$ may depend on the fixed radius ratio.

The BFSS potential, in the Hilbert--Schmidt normalization used here, is

$$
V(n)=\frac12\sum_{i<j}\|[n_i,n_j]\|_{\mathrm{HS}}^2,
\qquad \sum_i\|n_i\|_{\mathrm{HS}}^2=1.
\tag{4}
$$

For an ambient variation $w$, Cauchy--Schwarz and $\|[X,Y]\|_{\mathrm{HS}}\le\sqrt2\|X\|_{\mathrm{HS}}\|Y\|_{\mathrm{HS}}$ give

$$
|DV(n)[w]|\le2\sqrt{2V(n)}\,\|w\|,
\qquad |\nabla_SV(n)|^2\le8V(n).
\tag{5}
$$

For example, the squared norm of the linearized commutator tuple is at most
$4\|n\|^2\|w\|^2$; the squared norm of the original tuple is $2V(n)$. The actual polar formula $A=a-C\Gamma\cdot\nabla_S$ then gives the bounded commutator

$$
[A,V]=-C\Gamma\cdot\nabla_SV,
\qquad
\|[A,V]u\|\le2\sqrt2\|V^{1/2}u\|.
\tag{6}
$$

Clifford multiplication by a real tangent covector has squared norm equal to the squared length of that covector. Thus (6) is an actual potential-weighted estimate, rather than an unweighted bound on arbitrary angular matrices.

## Weighted Sylvester estimate

Set $G=\Pi_+[A,V]C\Pi_+$. Equations (2) and (6) imply

$$
TV_o+V_oT=G,\qquad
\|Gx\|\le2\sqrt2\|V_d^{1/2}x\|,
\qquad
V_o=\int_0^\infty e^{-sT}Ge^{-sT}\,ds.
\tag{7}
$$

The weighted bound can be passed through this integral using the finite bandwidth and positivity of $V_d$. Let $(V_d)_q$ be its degree-$q$ shift. On finite degree vectors one has

$$
\frac{LV_d+V_dL}{2}
=\sum_{m\ge1}\mathbf1_{\{L\ge m\}}V_d\mathbf1_{\{L\ge m\}}
+\frac12\sum_{q\in\{0,\pm2,\pm4\}}|q|(V_d)_q
\ge-CI.
\tag{8}
$$

The identity is the scalar equality $(j+k)/2=\min(j,k)+|j-k|/2$ on matrix blocks. The first sum is positive, and each fixed shift has norm at most $\|V_d\|\le4/9$. Applying (8) to $e^{-sT}x$ and integrating its differential inequality proves

$$
\|V_d^{1/2}e^{-sT}x\|^2
\le e^{-2as}\left(\|V_d^{1/2}x\|^2+Cs\|x\|^2\right).
\tag{9}
$$

Finite degree approximation, followed by the positive semigroup, justifies this on the full angular space. Substitution into (7), followed by (3), yields

$$
\boxed{\begin{aligned}
\|[P,Z]x\|
&\le Ca^{-1}\|V_d^{1/2}x\|+Ca^{-3/2}\|x\|\\
&\le Ca^{-1}\bigl(p_0\|x\|+\|Zx\|\bigr)+Ca^{-3/2}\|x\|.
\end{aligned}}
\tag{10}
$$

In the relevant region $\|Zx\|=O(N^{-1/2})\|x\|$, this is $O(N^{-5/2})\|x\|$. An unweighted use of (6) would give only $O(N^{-2})\|x\|$.

## Normalized commutator

Define bounded operators

$$
S=T^{-1/2}PT^{-1/2},\qquad U=T^{-1/2}ZT^{-1/2},\qquad
X=tS,\quad Y=tU,\quad 0\le t\le\rho^3\mathfrak s_N^3.
\tag{11}
$$

Thus $X^*=X$, $Y^*=-Y$, and

$$
h:=\|X\|\le\frac{tp_0}{a}=O_\rho(1),\qquad
\|Y\|\le\frac{2\sqrt2t}{3a}=O_\rho(N^{1/2}).
\tag{12}
$$

For every bounded degree-$q$ shift $M_q$, the difference of the scalar values of $T^{-1}$ on its input and output is at most $|q|/a^2$. Consequently

$$
\|[T^{-1},Z]\|\le Ca^{-2},\qquad
\|[T^{-1},P]\|\le Cp_0a^{-2}.
\tag{13}
$$

The exact operator order is

$$
[S,U]=T^{-1/2}\left([P,Z]T^{-1}
+P[T^{-1},Z]-Z[T^{-1},P]\right)T^{-1/2}.
\tag{14}
$$

For the first term use (10) with $w=T^{-3/2}z$ and observe

$$
Zw=T^{-1/2}Uz+[Z,T^{-1}]T^{-1/2}z.
\tag{15}
$$

Combining (10), (13)--(15) gives, without an upper bound on $T$,

$$
\|[S,U]z\|
\le C(p_0a^{-3}+a^{-7/2})\|z\|+Ca^{-2}\|Uz\|.
\tag{16}
$$

In particular

$$
\boxed{\begin{gathered}
\|[X,Y]z\|\le\varepsilon_N(t)(\|z\|+\|Yz\|),\\
\varepsilon_N(t)=C\left(\frac{t^2p_0}{a^3}
+\frac{t^2}{a^{7/2}}+\frac{t}{a^2}\right)
\le C_\rho N^{-3/2}.
\end{gathered}}
\tag{17}
$$

The graph norm in (17) matters: replacing it by $(1+\|Y\|)\|z\|$ would lose the improvement needed below.

## Schur normal form

Let

$$
f=(I-Y^2)^{-1/2},\qquad
\mathscr R=X(I-Y^2)^{-1}X.
\tag{18}
$$

Both operators preserve monogenic parity. The even block of $\mathscr R$ is exactly the positive Schur matrix $\mathcal R(t)$ from [Chiral coercivity](core-chiral-coercivity.md#positive-schur-matrix). Skew-adjointness gives $\|(I+sY)^{-1}\|\le1$ and $\|sY(I+sY)^{-1}\|\le1$ for real $s$. Hence (17) implies

$$
\|[X,(I+sY)^{-1}]\|\le2\varepsilon_N(t)
\qquad (|s|\le1).
\tag{19}
$$

Spectral calculus gives the norm-convergent identity

$$
f=\frac1\pi\int_0^\pi(I+\cos\theta\,Y)^{-1}\,d\theta.
\tag{20}
$$

For a spectral value $iy$ it is the scalar integral $(1+y^2)^{-1/2}$. Thus $\|[X,f]\|\le2\varepsilon_N(t)$, and

$$
\boxed{\quad
\|\mathscr R-fX^2f\|\le4h\varepsilon_N(t)
\le C_\rho N^{-3/2}.
\quad}
\tag{21}
$$

To use the scalar square, finite bandwidth also gives

$$
\|S-PT^{-1}\|\le Cp_0a^{-2},\qquad
\|U-ZT^{-1}\|\le Ca^{-2}.
\tag{22}
$$

Comparing the corresponding squared norms, for every $v$ and either sign,

$$
\left|\langle v,(S^2\pm U^2)v\rangle
-\langle T^{-1}v,(P^2\pm Z^2)T^{-1}v\rangle\right|
\le C(p_0^2a^{-3}+a^{-4})\|v\|^2
+Ca^{-2}\|v\|\|Uv\|.
\tag{23}
$$

Apply this to $v=fx$, using $\|f\|\le1$ and $\|Yf\|\le1$. The resulting self-adjoint operator error is bounded by

$$
\eta_N(t)=C\left(\frac{t^2p_0^2}{a^3}
+\frac{t}{a^2}+\frac{t^2}{a^4}\right)
\le C_\rho N^{-3/2}.
\tag{24}
$$

The statement at $t=0$ follows directly, without dividing by $t$. Since $f(I-Y^2)f=I$, equations (3), (21)--(24) prove both actual normal forms

$$
\boxed{\begin{aligned}
\mathscr R+I
&=f\left[I+2t^2T^{-1}V_dT^{-1}\right]f+\mathcal E_+(t),\\
\mathscr R-I
&=f\left[2t^2T^{-1}(P^2-V_d)T^{-1}-I\right]f
+\mathcal E_-(t),\\
\|\mathcal E_\pm(t)\|
&\le4h\varepsilon_N(t)+\eta_N(t)
\le C_\rho N^{-3/2}.
\end{aligned}}
\tag{25}
$$

The first line eliminates the Hermitian drift from the displayed coefficient. The second line expresses near-criticality through the actual difference $P^2-V_d$. Neither line imposes a sign on that difference.

## Finite cutoff and buffer

Let $E=\mathbf1_{\{L\le J\}}$, use subscript $J$ for compression to its range, and put $Q_{\mathrm{top}}=\mathbf1_{\{L\in\{J-1,J\}\}}$. Take $J\ge2$. Compression does not preserve the unmodified scalar square. Its exact defect is

$$
\begin{gathered}
L_P=(I-E)PE,\qquad L_Z=(I-E)ZE,\\
\Lambda_J=L_P^*L_P+L_Z^*L_Z\ge0,\qquad
\Lambda_J=Q_{\mathrm{top}}\Lambda_JQ_{\mathrm{top}},\\
2V_{d,J}=P_J^2-Z_J^2+\Lambda_J,
\qquad \|\Lambda_J\|\le p_0^2+8/9.
\end{gathered}
\tag{26}
$$

Moreover

$$
[S_J,U_J]=E[S,U]E-ES(I-E)UE+EU(I-E)SE.
\tag{27}
$$

The outgoing part of $UE$ is also supported on $Q_{\mathrm{top}}$. Equations (16) and (27) therefore imply

$$
\begin{gathered}
\|[X_J,Y_J]z\|
\le\varepsilon_N(t)(\|z\|+\|Y_Jz\|)
+\beta_N(t)\|Q_{\mathrm{top}}z\|,\\
\beta_N(t)=Ct^2(p_0a^{-2}+a^{-3})
\le C_\rho N^{1/2}.
\end{gathered}
\tag{28}
$$

Thus a uniform $O(N^{-3/2})$ commutator on the entire finite block is not asserted.

For $m\ge3$, set $E_{\mathrm{in}}=\mathbf1_{\{L\le J-m\}}$ and

$$
\tau=\frac{c}{1+\|Y_J\|}\ge c_\rho N^{-1/2},\qquad
q_m=e^{-\tau(m-2)}.
\tag{29}
$$

For a sufficiently small numerical $c>0$, conjugation by $e^{\tau L}$ changes $Y_J$ by an operator of norm at most $1/2$: its degree shifts are $0,\pm2$. Applying the inverse resolvent bound after this conjugation proves, uniformly for real $|s|\le1$,

$$
\|Q_{\mathrm{top}}(I+sY_J)^{-1}E_{\mathrm{in}}\|
\le2q_m,
\qquad
\|Q_{\mathrm{top}}f_JE_{\mathrm{in}}\|\le2q_m.
\tag{30}
$$

Use (28) inside the resolvent commutator and integrate as in (20). This gives

$$
\|[X_J,f_J]E_{\mathrm{in}}\|
\le2\varepsilon_N(t)+C\beta_N(t)q_m.
\tag{31}
$$

The commutator $[X_J,f_J]$ is skew-adjoint, so (31) also bounds its left restriction. Consequently

$$
\|E_{\mathrm{in}}(\mathscr R_J-f_JX_J^2f_J)E_{\mathrm{in}}\|
\le4h\varepsilon_N(t)+Ch\beta_N(t)q_m.
\tag{32}
$$

Before discarding any defect, the respective scalar coefficients in the finite version of (25) are exactly

$$
\begin{aligned}
I+2t^2T_J^{-1}V_{d,J}T_J^{-1}
&-t^2T_J^{-1}\Lambda_JT_J^{-1},\\
2t^2T_J^{-1}(P_J^2-V_{d,J})T_J^{-1}-I
&+t^2T_J^{-1}\Lambda_JT_J^{-1}.
\end{aligned}
\tag{33}
$$

The opposite signs follow directly from (26). Each expression is surrounded by $f_J$, and the equality is controlled after sandwiching by $E_{\mathrm{in}}$, as in (32). Equations (26) and (30) bound the sandwiched defect by $Ct^2a^{-2}(1+p_0^2)q_m^2$. Therefore the two displayed normal forms in (25), with all symbols compressed and the defect omitted, are valid after this sandwich with error at most

$$
\boxed{\quad
4h\varepsilon_N(t)+\eta_N(t)
+Ch\beta_N(t)q_m
+Ct^2a^{-2}(1+p_0^2)q_m^2.
\quad}
\tag{34}
$$

If $m\ge c_1d$ and $J=O_\rho(d)$, this is $C_\rho N^{-3/2}+C_\rho e^{-c_\rho N^{3/2}}$. Every statement remains valid in either monogenic parity. The buffer is essential: (34) is a statement on the interior sandwich, not on arbitrary eigenvectors of the full finite Schur matrix. To use it for an actual radial state, its angular localization must be tracked through the transformations involved; the established exponential angular tail supplies that localization for finite-band truncation, but does not by itself localize every near-critical Schur eigenvector.

## Conditional potential count

The same estimates give a precise remaining count problem. Suppose $J\le C_0a$, $m\ge c_1d$, and a linear subspace $\mathcal W\subset\operatorname{Ran}E_{\mathrm{in}}$ satisfies

$$
\langle x,\mathscr R_J(t)x\rangle\ge(1-\delta)\|x\|^2
\quad(x\in\mathcal W),\qquad 0\le\delta\le\frac12.
\tag{35}
$$

At sufficiently large rank, (32) has error at most $1/4$. Write $H=tp_0/a\ge\|X_J\|$ and set $v=f_Jx$, $z=T_J^{-1}v$. Then

$$
\|v\|^2\ge\frac{\|x\|^2}{4H^2},\qquad
\|x\|^2\le4H^2(a+J)^2\|z\|^2.
\tag{36}
$$

The case $H=0$ admits no nonzero subspace in (35). For $t>0$, equations (22) and (30) give

$$
\|Z_Jz\|\le(t^{-1}+Ca^{-2})\|x\|,
\qquad
\langle z,\Lambda_Jz\rangle
\le Ca^{-2}(1+p_0^2)q_m^2\|x\|^2.
\tag{37}
$$

Using (26), (36)--(37), $H\le C_\rho$, and $H^2/t^2=p_0^2/a^2$ now proves

$$
\langle z,V_{d,J}z\rangle
\le C_{\rho,C_0,c_1}(p_0^2+a^{-2}+q_m^2)\|z\|^2
\le\frac{C_{\rho,C_0,c_1}}N\|z\|^2.
\tag{38}
$$

The map $x\mapsto T_J^{-1}f_Jx$ is injective. Min--max therefore yields the actual coefficient count reduction

$$
\boxed{\quad
\dim\mathcal W\le
n_{[0,C_{\rho,C_0,c_1}/N]}(V_{d,J}).
\quad}
\tag{39}
$$

This retains every direction of $\mathcal W$ simultaneously. It does not assert that the count on the right is small. In particular it neither supplies a rank-independent number such as 255 nor replaces the outgoing charge column in the physical retained Hamiltonian. The new input is the potential-weighted BFSS commutator and its subcritical error scale; the unresolved step is a dimension or radial-mass bound using further actual coefficient structure, potentially the compatibility of the sixteen charges.

The thirty-second-batch [explicit potential multiplicity](core-potential-multiplicity.md) makes this distinction quantitative. In any retained interval containing degree $2k\asymp d$, it constructs a $(d+1)^3$-dimensional physical positive-branch subspace with potential Rayleigh quotient $N(36d+30k)/[(9d+4k)(9d+4k+2)]$. Its Schur Rayleigh quotient is nevertheless $O_\rho(d^{-1})$, and its restricted radial energy is of order $N^{7/3}$. Thus a scalar count at the stated thresholds is large without providing near-critical directions or low-energy BFSS states.
