# Diffuse binary charge reduction

This batch obtains two actual-charge statements. A regularized log-determinant multiplier localizes arbitrary fast tuples to a region where only a small fraction of their singular values can exceed a prescribed operator scale. The scalar localization includes its complete moving-projector IMS cost. Separately, a smooth overlapping color frame represents the full BFSS charge without any boundary spectral gap. Its uncompressed scalar realization has an actual IMS coefficient of order $N^2$; retaining the compatible image removes that loss but retains the moving Gram constraint and connection.

The first statement is conditional on an explicit slow spectral-quantile and child-operator cylinder. Entry into that cylinder is not established here. Neither statement supplies the remaining bridge-charge coercivity, a global natural-scale channel cover, or positive point spectrum.

## Convention

Work on the original Cartesian space $\mathfrak{su}(N)^9$, realized as traceless Hermitian matrices with the real Hilbert–Schmidt inner product. Write

\[
r^2=\sum_{i=1}^9\operatorname{Tr}X_i^2,
\qquad
R^2=\left\|\sum_{i=1}^9X_i^2\right\|_{\mathrm{op}},
\qquad [U,V]_{\mathrm H}=-i(UV-VU).
\tag{1}
\]

For a fixed orthonormal spin basis $v_\alpha$, let $Q_{\tau,\alpha}$ be the complete sixteen BFSS charges, with the kinetic and quadratic potential rows retained. Choose the fixed CAR normalization

\[
\{\theta(s;u),\theta(t;v)\}
=\langle s,t\rangle\langle u,v\rangle I,
\qquad
q_\tau[\psi]=\frac1{16}\sum_{\alpha=1}^{16}
\|Q_{\tau,\alpha}\psi\|^2.
\tag{2}
\]

Fixed changes of BFSS normalization only change the constants below. For an actual physical vector, the usual common-square relation identifies this form with its physical Hamiltonian form. Arguments are first on compact physical cores and then on their actual charge-graph closure. All scalar cutoffs used for the first result are gauge invariant.

## Quantile cylinder

Take $N=2m$, $A=X_9$, and the upper/lower rank-$m$ spectral projections $P,Q$ of $A$. In their moving frame write

\[
A=\begin{pmatrix}A_+&0\\0&A_-\end{pmatrix},
\qquad
X_i=\begin{pmatrix}B_i&Z_i\\Z_i^*&D_i\end{pmatrix},
\qquad 1\le i\le8.
\tag{3}
\]

Fix $K\ge1$ and $d>0$. Suppose that a cut $t$, with eigenvalues ordered outward from it, satisfies

\[
\alpha_j-t\ge\frac{dj}{Km},
\qquad
t-\beta_j\ge\frac{dj}{Km},
\qquad 1\le j\le m,
\tag{4}
\]

and that

\[
\sum_{i=1}^8
\bigl(\|B_i\|_{\mathrm{op}}+\|D_i\|_{\mathrm{op}}\bigr)
\le Kd.
\tag{5}
\]

There is no upper-diameter condition on either axis spectral group and no assumption on the fast tuple $Z=(Z_i)$. Internal eigenvalue degeneracies are permitted; the separating projection is smooth because (4) gives a positive intergroup gap. The estimates refer to the entire cylinder (4)–(5), rather than a flat-fast neighborhood.

Define

\[
\mathcal L_A Z=A_+Z-ZA_-.
\]

In eigenbases of $A_+,A_-$, the gaps $g_{jk}=\alpha_j-\beta_k$ obey

\[
g_{jk}\ge\frac{d(j+k)}{Km},
\qquad
\sum_{j,k=1}^m\frac1{g_{jk}}\le\frac{C_Km^2}{d}.
\tag{6}
\]

Here and below $\|\cdot\|_1$ for a linear map means its real Hilbert-space nuclear norm. The real/complex factor in the Sylvester inverse is fixed, so (6) bounds $\|\mathcal L_A^{-1}\|_1$. The moving-frame shear

\[
\mathcal T_XH
=\bigl(B_i\mathcal L_A^{-1}H-
\mathcal L_A^{-1}H D_i\bigr)_{i=1}^8
\]

satisfies

\[
\|\mathcal T_X\|_1\le C_Km^2.
\tag{7}
\]

A second estimate controls an operator-norm input without inserting the largest inverse gap:

\[
\boxed{\displaystyle
\|\mathcal L_A^{-1}Y\|_{\mathrm{HS}}
\le C_K\frac m d\,\|Y\|_{\mathrm{op}}.}
\tag{8}
\]

Indeed, the squared norm is bounded by

\[
\sum_j\frac{\sum_k|Y_{jk}|^2}{(\min_k g_{jk})^2}
\le \|Y\|_{\mathrm{op}}^2
\frac{K^2m^2}{d^2}\sum_{j\ge1}\frac1{(j+1)^2}.
\]

This is the estimate that pays the full derivative of the scalar localization below.

## Log-determinant entry

Let $0<a\le d$, and form the horizontal and vertical stacks

\[
Z_h=(Z_1\ \cdots\ Z_8),
\qquad
Z_v=(Z_1^T\ \cdots\ Z_8^T)^T.
\]

Define the smooth functions

\[
\begin{aligned}
\Phi_h&=\frac a{2m}\operatorname{Tr}
\log(I+Z_hZ_h^*/a^2),
&p_h&=\frac1m\operatorname{Tr}
\frac{Z_hZ_h^*}{a^2+Z_hZ_h^*},\\
\Phi_v&=\frac a{2m}\operatorname{Tr}
\log(I+Z_v^*Z_v/a^2),
&p_v&=\frac1m\operatorname{Tr}
\frac{Z_v^*Z_v}{a^2+Z_v^*Z_v},\\
\Phi&=\tfrac12(\Phi_h+\Phi_v),
&p&=\tfrac12(p_h+p_v).
\end{aligned}
\tag{9}
\]

In particular $0\le p\le1$. These functions require no fast singular-value separation.

**Entry statement.** There are positive constants depending only on $K$ such that, for $0<p_0\le1/4$,

\[
\tau a^2d\,p_0^2\ge C_Km
\tag{10}
\]

implies the following estimate for every actual physical graph vector supported in (4)–(5):

\[
\boxed{\displaystyle
\|1_{\{p\ge p_0\}}\psi\|^2
\le C_Ke^{-s}\|\psi\|^2
+\frac{C_K}{m\tau^2a^2d^2p_0^3}\,q_\tau[\psi],
\qquad
s=c_K\tau a^2d\sqrt m\,p_0^{5/2}.}
\tag{11}
\]

There is a smooth gauge-invariant quadratic angle partition whose retained component is supported in $p<2p_0$, with complete ambient IMS cost

\[
\boxed{\displaystyle
D_p[\psi]
\le \frac{C_Ke^{-s}}{a^2p_0^2}\|\psi\|^2
+\frac{C_K}{m\tau^2a^4d^2p_0^5}\,q_\tau[\psi].}
\tag{12}
\]

Here $D_p$ is the sum of charge localization errors; with (2), its density is one half the sum of squared scalar gradients. In particular this is an actual scalar entry estimate from unrestricted fast tuples. No fast support condition has been added as an unpaid premise.

### Complete derivative

Use the real fast metric $2\operatorname{Re}\sum_i\operatorname{Tr}\delta Z_i^*\delta W_i$, and let $L=D_Z\Phi$ in this metric. For the horizontal term its block row is

\[
(L_h)_h=\frac a{2m}(a^2+Z_hZ_h^*)^{-1}Z_h.
\tag{13}
\]

The analogous vertical formula is obtained on the right. Let $J_P L$ denote the Hermitian off-diagonal field with upper blocks $-iL_i$, and set $G=J_PL$. The phase makes its pairing with $[A,X_i]_{\mathrm H}$ equal to the directional derivative of $\Phi$ along $\mathcal L_AZ$. Singular-value calculus gives, for all $Z$,

\[
\max_i\|L_i\|_{\mathrm{op}}\le C/m,
\qquad |G|_{\mathrm{HS}}^2\le Cp/m,
\qquad
\|D_Z^2\Phi\|_{\mathrm{op}}\le C/(ma).
\tag{14}
\]

For the last estimate, differentiate $U(Z)=(a^2+ZZ^*)^{-1}Z$. With $R_Z=(a^2+ZZ^*)^{-1}$,

\[
DU[H]=R_ZH-R_Z(HZ^*+ZH^*)R_ZZ.
\]

Use $\|R_Z\|\le a^{-2}$, $\|R_ZZ\|\le(2a)^{-1}$, and $\|Z^*R_ZZ\|\le1$. The factor $a/m$ in (13) then proves (14). Convexity of $\Phi$ is not required.

For a full Cartesian variation $H$, put $S=\mathcal L_A^{-1}(H_9)_{+-}$, and let $K_A(H_9)$ be the corresponding anti-Hermitian off-diagonal frame generator. In a horizontal frame the exact fast-coordinate variation is

\[
(\mathcal V_XH)_i=(H_i)_{+-}-B_iS+SD_i.
\]

The ambient derivative of the physical field is therefore

\[
DG_i[H]=[K_A(H_9),G_i]
+J_P(D_Z^2\Phi\,\mathcal V_XH)_i.
\tag{15}
\]

For the frame term, sum the Hilbert–Schmidt norms of its root-input columns. Each column is bounded by $C/(mg_{jk})$, using the operator bound in (14). Equation (6) gives $C_Km/d$. The second term is bounded by its Hessian operator norm times the nuclear norm of the direct fast input and the shear (7):

\[
\|D_Z^2\Phi\,\mathcal V_X\|_1
\le\frac C{ma}(16m^2+C\|\mathcal T_X\|_1).
\]

Consequently

\[
\boxed{\|DG\|_1\le C_Km/a.}
\tag{16}
\]

It remains to control the scalar $p$, rather than only the field $G$. Its fast gradient has operator norm at most $C/(ma)$ in each matrix component, and Hilbert–Schmidt norm at most $C/(a\sqrt m)$. If those components are denoted by $H_i^{(p)}$, the entire axis contribution is the adjoint shear

\[
\mathcal T_X^*H^{(p)}
=\mathcal L_A^{-1}\sum_i
(B_iH_i^{(p)}-H_i^{(p)}D_i).
\]

The argument of $\mathcal L_A^{-1}$ has operator norm at most $C_Kd/(ma)$. Equations (5), (8) yield the full Cartesian estimate

\[
\boxed{|Dp|\le C_K/a.}
\tag{17}
\]

Thus no separating-projector derivative is omitted from (12).

### Force

For the horizontal term define

\[
M=\frac1mZ_hZ_h^*(a^2+Z_hZ_h^*)^{-1},
\qquad
N_h=\frac1mZ_h^*(a^2+Z_hZ_h^*)^{-1}Z_h.
\]

Then $0\le M\le I/m$, $0\le N_h\le I/m$, and both traces equal $p_h$. Writing $A_-^{(8)}$ for eight copies of $A_-$, the exact force is

\[
\mathcal F_h
=D_Z\Phi_h[\mathcal L_AZ]
=a\left[\operatorname{Tr}(A_+M)
-\operatorname{Tr}(A_-^{(8)}N_h)\right].
\tag{18}
\]

Subtracting $t$ cancels between the two traces. The lower-block contribution is nonnegative. To bound the upper contribution below, distribute mass $p_h$ over ordered levels $\alpha_j-t\ge dj/(Km)$, each with capacity $1/m$. Filling the nearest levels minimizes the result and gives

\[
\operatorname{Tr}((A_+-t)M)\ge c_Kd\,p_h^2.
\tag{19}
\]

This also holds when $p_h<1/m$, since then the linear lowest-level bound is stronger than the quadratic bound. For the vertical force apply the same capacity argument to the lower group. Averaging the two terms proves the global estimate

\[
\boxed{\displaystyle
\mathcal F_\Phi
=\sum_{i=1}^8\langle[A,X_i]_{\mathrm H},G_i\rangle
\ge c_Kad\,p^2.}
\tag{20}
\]

No sign assumption on the Hessian or isotropy of $Z$ enters this inequality.

### Charge identity and localization

For a nonnegative scalar $g$, contract the complete charges with the fermionic multipliers having spin factors $\gamma^{i9}v_\alpha$ and color fields $gG_i$, and sum all sixteen spin rows. The first-order part vanishes by the spin trace between a one-gamma and a two-gamma factor. The potential trace selects exactly the eight $[A,X_i]_{\mathrm H}$ rows. The remaining multiplication operator is a fixed Clifford contraction of $D(gG)$, hence is bounded by $C\|D(gG)\|_1$. The resulting Ward estimate is

\[
\tau\int g\mathcal F_\Phi|\psi|^2
\le C\sqrt{q_\tau[\psi]}
\left(\int g^2|G|^2|\psi|^2\right)^{1/2}
+C\int\|D(gG)\|_1|\psi|^2.
\tag{21}
\]

This uses the original charge and Cartesian measure. There is no change of orbit density or deletion of transverse potential rows before taking the exact spin trace.

Choose

\[
g(p)=\exp\{\kappa(\min(p,p_0)-p_0)\},
\qquad
\kappa=c_K\tau a^2d\sqrt m\,p_0^{3/2}.
\tag{22}
\]

The bounded Lipschitz function can be obtained as a limit of smooth caps. Its nonconstant derivative is supported in $p<p_0$. Equations (14), (16), (17) give

\[
\|D(gG)\|_1
\le C_Kg\frac m a
+\frac{C_K\kappa}{a}\,g\,1_{p<p_0}\sqrt{p/m}.
\tag{23}
\]

On $p\ge p_0/2$, condition (10) absorbs the first term into (20); choosing the constant in $\kappa$ sufficiently small absorbs the second. On $p<p_0/2$, $g\le e^{-s}$, where $s=\kappa p_0/2$, after a harmless adjustment of $c_K$.

Put $M_\psi=\|\psi\|^2$ and

\[
x=\int_{p\ge p_0/2}gp^2|\psi|^2.
\]

Keeping the $p/m$ factor in the source bound (14) gives

\[
\int g^2|G|^2|\psi|^2
\le\frac{C}{mp_0}
\left(x+p_0^2e^{-2s}M_\psi\right).
\]

Thus (21) becomes

\[
\tau ad\,x
\le C_K\tau ad\,p_0^2e^{-s}M_\psi
+C_K\sqrt{\frac{q_\tau[\psi]}{mp_0}}
\sqrt{x+p_0^2e^{-2s}M_\psi}.
\tag{24}
\]

Young's inequality and $g=1$, $p^2\ge p_0^2$ on $p\ge p_0$ prove (11). In particular the energy coefficient is $p_0^{-3}$.

Take a fixed smooth angle $\beta$ that equals zero on $(-\infty,1]$ and $\pi/2$ on $[2,\infty)$, and define

\[
\chi_{\mathrm{keep}}=\cos\beta(p/p_0),
\qquad
\chi_{\mathrm{tail}}=\sin\beta(p/p_0).
\tag{25}
\]

Their squared sum is one, and their derivatives are supported in $p\ge p_0$. Equation (17) bounds the IMS density by $C_K/(a^2p_0^2)$ on that set; (11) proves (12). The tail component also has the mass bound (11). Local extensions to a slightly larger slow cylinder and graph closure establish the statements for the specified actual physical domain. This step does not assign a cost to entering (4)–(5).

On a fixed annulus $0<r_-\le r\le r_+<\infty$, the corresponding weighted bounds follow from $q_\tau\le r_-^{-2}\mathcal E_\tau$ and $D_p^{(r)}\le r_+^2D_p$, where $\mathcal E_\tau=16^{-1}\sum_\alpha\|rQ_{\tau,\alpha}\psi\|^2$.

## Retained geometry

For pointwise geometric description only, let

\[
E_+=1_{[a^2,\infty)}(Z_hZ_h^*),
\qquad E_-=1_{[a^2,\infty)}(Z_v^*Z_v).
\tag{26}
\]

On the retained region $p<2p_0$, each of $p_h,p_v$ is less than $4p_0$. Every singular value counted by (26) contributes at least $1/2$ to the corresponding regularized trace. Therefore

\[
\operatorname{rank}E_\pm\le8p_0m.
\tag{27}
\]

The good fast tuple

\[
Z_i^{\mathrm{good}}=(1-E_+)Z_i(1-E_-)
\]

has both horizontal and vertical operator norm at most $a$. The combined color bridge $E=E_+\oplus E_-$ has rank at most $8p_0N$. In the actual diffuse region $R\le Lr/\sqrt N$, it also obeys

\[
\operatorname{Tr}\!\left(E\sum_iX_i^2\right)
\le \operatorname{rank}(E)R^2
\le 8L^2p_0r^2.
\tag{28}
\]

The hard projections (26) have not acted on the state and have not been differentiated. The actual state partition is (25), with its cost already in (12). A subsequent Hilbert-space splitting based on (26) would still have to control the bridge charge and its moving projection.

For the natural dilated annulus, put

\[
\mathfrak s_N=N^{5/6},
\qquad d=N^{-1/2},\qquad a=\theta d,
\qquad \tau=(A\mathfrak s_N)^3.
\tag{29}
\]

Then (10) is $A^3\theta^2p_0^2\ge C_K$, and the quantitative coefficients become

\[
\begin{aligned}
\text{tail energy coefficient}
&=\frac{C_K}{A^6\theta^2p_0^3N^4},\\
\text{IMS energy coefficient}
&=\frac{C_K}{A^6\theta^4p_0^5N^3},\\
s&\asymp_K A^3\theta^2p_0^{5/2}N^{3/2}.
\end{aligned}
\tag{30}
\]

Thus fixed small $p_0,\theta$, followed by a sufficiently large fixed $A$, gives a paid entry into the low-rank-spike region at the natural scale, within the stated slow cylinder.

A separate discrete-rank consequence is obtained from $p_0=1/(16m)$. Equation (27) then forces both ranks to vanish, so the entire fast row and column have operator norm less than $a$. The required condition is $\tau a^2d\ge C_Km^3$, corresponding to $A\gtrsim_K N^{2/3}$ for fixed $\theta$, or physical radius of order $N^{3/2}$. At that threshold the exponential is at most $e^{-c_KN}$ and the IMS energy coefficient is $O_K(N^{-2})$. This remains a result inside (4)–(5), and supplies no global radius theorem.

## Smooth overlapping color frame

The second construction handles a different part of the remaining splitting problem. It removes the boundary spectral-gap requirement from the exact charge representation while displaying the couplings that must be retained.

Fix an axis $e$, and, on $r>0$, let

\[
S=\frac{\sqrt N X_e}{r},
\qquad f(s)=(f_1(s),\ldots,f_k(s)),
\qquad \sum_{j=1}^kf_j(s)^2=1,
\qquad \|f'(s)\|_{\ell^2}\le C/h.
\tag{31}
\]

Here $k$ is fixed and the functions are smooth and real. The parameter $h>0$ is the soft-profile width in this section; it is unrelated to the semiclassical parameter denoted by $h$ in other notes. Define

\[
V=\begin{pmatrix}f_1(S)\\\vdots\\f_k(S)\end{pmatrix},
\qquad V^*V=I,
\qquad T_X(U)=VUV^*,
\qquad Y_i=T_X(X_i).
\tag{32}
\]

The map $T_X$ from traceless Hermitian $N\times N$ matrices into traceless Hermitian $kN\times kN$ matrices preserves both the Hilbert–Schmidt inner product and the Hermitian Lie bracket:

\[
\langle T_XU,T_XW\rangle=\langle U,W\rangle,
\qquad [T_XU,T_XW]_{\mathrm H}=T_X[U,W]_{\mathrm H}.
\tag{33}
\]

Let $E_A$ be a fixed real Hilbert–Schmidt orthonormal basis in the enlarged traceless color space and put $u_A=T_X^*E_A$, with the original traceless projection included in $T_X^*$. Then

\[
\sum_Au_A\otimes u_A=I_{\mathfrak{su}(N)}.
\tag{34}
\]

Define symmetric moving-frame momenta

\[
P_{iA}=-i\left(u_A\cdot\partial_{X_i}
+\tfrac12\operatorname{div}_i u_A\right).
\]

The full charge has the exact expression

\[
\boxed{\displaystyle
Q_{\tau,\alpha}
=\frac12\sum_{i,A}
\{\theta(\gamma^iv_\alpha;u_A),P_{iA}\}
-\tau\sum_{i<j,A}
\theta(\gamma^{ij}v_\alpha;u_A)
\langle E_A,[Y_i,Y_j]_{\mathrm H}\rangle .}
\tag{35}
\]

Indeed, the principal kinetic symbol is the original symbol by (34). Every derivative of $u_A$, including all $Df_j$ terms, is included by the anticommutator. Their summed zeroth-order term vanishes exactly because

\[
\sum_A\left((u_A\cdot\partial_i)u_A
+(\operatorname{div}_i u_A)u_A\right)
=\operatorname{div}_i\!\left(\sum_Au_A\otimes u_A\right)=0.
\tag{36}
\]

The potential expression follows from (33) and Parseval. In particular every cross-label block of $Y_i$ and every original potential row is retained.

These rows are constrained by the moving Gram projection

\[
\mathcal G_{AB}=\langle u_A,u_B\rangle=(T_XT_X^*)_{AB},
\qquad \operatorname{rank}\mathcal G=N^2-1.
\tag{37}
\]

It enters the Clifford anticommutator and the principal symbol. The enlarged matrices also obey $Y_i=(VV^*)Y_i(VV^*)$. The construction is equivariant under the original gauge action, represented as $\operatorname{diag}(g,\ldots,g)$ in enlarged color space. It does not create independent child Gauss constraints.

For reference, divided differences of the matrix functions give

\[
\begin{aligned}
\|DV[H]\|_{\mathrm{HS}}&\le C h^{-1}\|DS[H]\|_{\mathrm{HS}},\\
\|DT[H]\|_{\mathrm{HS}(\mathrm{color}\to\mathrm{wide})}^2
&\le CN\|DV[H]\|_{\mathrm{HS}}^2,\\
\sum_\mu\|DT[H_\mu]\|_{\mathrm{HS}}^2
&\le \frac{CN^4}{h^2r^2},
\end{aligned}
\tag{38}
\]

where $H_\mu$ is an orthonormal Cartesian basis. These bounds do not contain a boundary gap. Formula (35) itself incurs no IMS error because (36) is exact; the derivative bound alone is not a decoupling estimate.

## Actual scalar lift

An explicit scalar realization shows what is paid if one keeps the enlarged labels without their compatible-image compression. Let $F_a$ be a real Hilbert–Schmidt orthonormal basis of all Hermitian $N\times N$ matrices, including the identity direction, and define real scalar multipliers

\[
J_{j,a}(X)=N^{-1/2}\langle F_a,f_j(S)\rangle.
\tag{39}
\]

Then

\[
J^*J=1,\qquad J^*\partial_\mu J=0.
\tag{40}
\]

Let $Q_{\tau,\alpha}^{\mathrm{ext}}=I_{\mathrm{label}}\otimes Q_{\tau,\alpha}$ act componentwise, and set

\[
R_\alpha=Q_{\tau,\alpha}^{\mathrm{ext}}J-JQ_{\tau,\alpha}.
\tag{41}
\]

The potential commutes exactly with the scalar multipliers, so $R_\alpha=-ic_\alpha(DJ)$ contains only the full Cartesian derivative. Since $J$ is real, the derivative Gram matrix is real symmetric; the CAR yield, for each fixed spin row,

\[
J^*R_\alpha=0,
\qquad R_\alpha^*R_\alpha
=\frac12\sum_\mu|\partial_\mu J|^2I.
\tag{42}
\]

Consequently the actual weighted charge energy satisfies the exact identity

\[
\boxed{\displaystyle
\|rQ_{\tau,\alpha}^{\mathrm{ext}}J\psi\|^2
=\|rQ_{\tau,\alpha}\psi\|^2+D_J[\psi],
\qquad
D_J[\psi]=\frac12\int r^2\sum_\mu|\partial_\mu J|^2|\psi|^2.}
\tag{43}
\]

The complete gradient obeys

\[
\sum_\mu|\partial_\mu J|^2
=\frac1N\sum_{j,\mu}\|Df_j(S)[DS[H_\mu]]\|_{\mathrm{HS}}^2
\le\frac{CN^2}{h^2r^2}.
\tag{44}
\]

Here $\sum_\mu\|DS[H_\mu]\|_{\mathrm{HS}}^2\le CN^3/r^2$; the normalization by $N^{-1/2}$ in (39) accounts for the remaining factor $N^{-1}$.

The order $N^2$ is attained at the level of this actual multiplier coefficient. Let $s_a$ be the eigenvalues of $S$. For every pair $a<b$, the two real Hilbert–Schmidt unit off-diagonal directions in the $X_e$ eigenframe satisfy $Dr=0$. Their exact divided-difference contributions give

\[
r^2\sum_\mu|\partial_\mu J|^2
\ge\sum_{a\ne b}
\frac{\|f(s_a)-f(s_b)\|_{\ell^2}^2}{(s_a-s_b)^2},
\tag{45}
\]

with the continuous derivative interpretation when eigenvalues coincide. Suppose an event $\mathcal E$ has two spectral index sets $I,J$ with

\[
|I|,|J|\ge cN,
\qquad |s_a|\le L,
\qquad \|f(s_a)-f(s_b)\|_{\ell^2}\ge\kappa
\quad(a\in I,b\in J).
\tag{46}
\]

Counting both ordered cross-group pairs in (45), including the CAR factor $1/2$, proves

\[
\boxed{\displaystyle
D_J[\psi]\ge\frac{c^2\kappa^2N^2}{4L^2}
\|1_{\mathcal E}\psi\|^2.}
\tag{47}
\]

This is an actual lift-energy difference, rather than a distance between matrix tuples. It does not assume that a particular physical packet places nonzero mass in $\mathcal E$, and is not a lower bound on the original physical energy.

## Compatible image

Let $\Pi=JJ^*$. Equations (40)–(42) imply

\[
J^*Q_{\tau,\alpha}^{\mathrm{ext}}J=Q_{\tau,\alpha}.
\tag{48}
\]

Thus compression to the compatible image gives an exact copy of the original charge. An equivalent expression keeps the self-adjoint off-image connection

\[
K_\alpha=R_\alpha J^*+JR_\alpha^*,
\qquad
\widehat Q_{\tau,\alpha}
=Q_{\tau,\alpha}^{\mathrm{ext}}-K_\alpha.
\tag{49}
\]

On the core, and hence in the corresponding graph realization,

\[
\widehat Q_{\tau,\alpha}J=JQ_{\tau,\alpha},
\qquad [\widehat Q_{\tau,\alpha},\Pi]=0,
\qquad \|rK_\alpha\|\le CN/h.
\tag{50}
\]

In particular $\|K_\alpha\|\le CN/(ha_0)$ on $r\ge a_0>0$. At $a_0=A\mathfrak s_N$, this is $O(N^{1/6}/(Ah))$, so the available bound does not make the connection negligible at fixed natural-scale $A,h$.

The label basis in (39) transforms under the real adjoint representation. A lifted physical vector satisfies the Gauss law with this additional label action. Its individual scalar components need not belong to the original physical Hilbert space. Accordingly, (43) cannot be interpreted as the sum of energies of independent original physical channels, and the zero-loss statements (48)–(50) concern the compatible image with its connection and total Gauss constraint retained.

## Remaining obstruction

The log-determinant estimate supplies an actual, paid fast entry on the broad slow cylinder (4)–(5). Its natural-scale output consists of a uniformly small fast operator part and a small-rank bridge carrying at most the diffuse mass in (28). The hard bridge projection has deliberately not been promoted to a new state decomposition.

The smooth frame (35) provides an exact alternative to a hard boundary splitting and displays every potential, derivative, Gram, and Gauss coupling. Equations (43)–(47) identify an actual order-$N^2$ cost for its direct uncompressed scalar realization; equations (48)–(50) identify the exact connection that preserves the original charge on the compatible image.

The next missing estimate is coercivity for that full compatible charge, or an equivalent control of the small-rank bridge and moving splitting, together with paid entry into the slow quantile cylinder. None of the bounds here implies this estimate. The finite-mass accumulation problem therefore remains unresolved.

## Provenance

This is the new batch-55 derivation. It uses the fixed BFSS algebra and the already adopted Cartesian physical-charge framework; the previous flat-neighborhood statement was not re-audited. The two focused helper derivations supplied the log-determinant entry and the exact smooth-frame/lift formulas. No external source, numerical experiment, downloaded material, or neighboring research unit was used in this batch. All results above are analytical statements with their stated hypotheses, not a claim of an independently reviewed solution of the research problem.

## Fifty-sixth-batch continuation

The [cut-average observation](binary-quantile-observation.md) removes the slow quantile-cylinder premise on a fixed diffuse packet, retains the full moving-frame and crossing derivatives, and pays the actual scalar frame below original mass order. Initial diffuse-annulus capture, growing-cap coverage, the hard splitting and full low-energy bridge charge remain separate.
