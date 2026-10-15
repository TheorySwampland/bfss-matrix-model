# Corrected vacuum compatibility and actual weighted curvature

## Result

The same actual low-energy packet is compatible with the first corrected selected-vacuum family at a smaller norm error than its bare vacuum capture. This compatibility forces the actual modified Gaussian–Slater lines to have small dispersion. A new Hilbert–Schmidt coercivity identity then turns the transverse-curvature observable into the full rank-weighted internal curvature.

Write the two diagonal blocks as $A_i\in\operatorname{Herm}(k)$ and $B_i\in\operatorname{Herm}(\ell)$, with $k+\ell=N$ and $k\le K_a$. Use the inherited parameters

$$
h=(N^2-1)^{-1},\qquad s^2=(N^2-1)/N,\qquad
\lambda=hs,\qquad \varepsilon=h/s.
\tag{1}
$$

For the actual fixed-$a$ quadratic scalar observation, including its accepted fixed potential and force-width collars, define

$$
\mathfrak W(b)=
\ell\sum_{i<j}\|[A_i,A_j]\|_{\rm HS}^2
+k\sum_{i<j}\|[B_i,B_j]\|_{\rm HS}^2.
\tag{2}
$$

The new actual observation theorem is

$$
\boxed{
\sum_\alpha\int\mathfrak W(b)
\|\Psi_\alpha(b)\|_{t,f,s}^2\,db
\le C_a\left(Q_a/\lambda+s^{-2}M_a\right).
}
\tag{3}
$$

Here $\Psi_\alpha$ is the original scalar output in common density-flat slice coordinates, before any selected graph rotation, and $Q_a,M_a$ are the actual selected-spinor refined row form and norm defined below. At mass-order row energy the right side has floor $O_a(s^{-2})=O_a(N^{-1})$. The theorem concerns the original physical scalar output. It does not transfer the same curvature moment to a spectrally filtered canonical coefficient.

The mechanism includes the strengthened actual capture

$$
\boxed{
\sum_\alpha\int dg\,
\|(I-\widehat P_{\alpha,g})f_{\alpha,g}\Psi_\alpha\|^2
\le C_a\left(Q_a/\lambda+s^{-2}M_a\right),
}
\tag{4}
$$

where $\widehat P_g$ is the physical orthogonal projection onto the corrected column $\mathsf U_g^{-1}(J_g-Y_{0,g})$. All actual graph Spin matrices and full slow spinor factors remain in this projection. Neither (3) nor (4) asserts an exact common vacuum or a positive original observed norm.

This is a fifty-seventh-batch derivation. The [preceding mass transfer](core-quadratic-pair-metric.md) is already closed and is used without re-audit. The new [spinor-curvature source](core-quadratic-spinor-curvature.md) supplies the scalar-dispersion lower bound for the actual transverse curvature. The corrected physical capture, graph comparison, parity argument and full-curvature coercivity are recorded here.

## Common actual fiber

Fix one scalar observation label $\alpha$ and suppress it temporarily. Use the same slice $\ker L$, the same rectangular color space and the same slow fermion module for every selected spinor. The density unitary $\mathcal D$ is independent of $g$. Write

$$
\Psi=\mathcal D\psi,\qquad
\mathsf U_g=e^{G_g},\qquad
\mathcal U_g=\mathsf U_g\mathcal D,
\qquad u_g=\mathsf U_g\Psi.
\tag{5}
$$

$G_g$ is the actual graph Spin logarithm. The isometry $J_g$ tensors a slow spinor with the normalized actual modified fast vacuum, with the accepted interior fast cutoff. Its Gaussian phase and Slater polarization are retained. The fast parity of $J_g$ is even.

Let $f_g(b)$ be the scalar selected-spinor frame and set

$$
w_g=f_g^2,\qquad \int w_g(b)\,dg=1,
\qquad \int|\nabla_bf_g|^2dg\le C_a.
\tag{6}
$$

Haar measure is normalized. The identities using (6) are applied on the actual input support. The accepted extension outside this region is contractive. Every slow derivative holds $g$ fixed. For the full scalar row, with its original label integration understood, put

$$
M_a=\sum_\alpha\int\|f_{\alpha,g}\psi_\alpha\|^2dg
=\sum_\alpha\|\psi_\alpha\|^2,
\qquad
Q_a=\sum_\alpha\int q_{\rm phys}[f_{\alpha,g}\psi_\alpha]dg.
\tag{7}
$$

All scalar derivatives, including those of $f_g$, already belong to $Q_a$. Its whole-packet spectral bound retains the operator norm of the complete actual row, as in the preceding theorem. No individual scalar output is assumed to remain a spectral vector.

## Native corrected capture

For one actual selected output, use the accepted native objects

$$
P=JJ^*,\quad Q=I-P,\quad
C=QD|_{\mathcal V},\quad K=C^\dagger,\quad
KC=I\text{ on }\mathcal V,\quad
\|K\|\le C\lambda^{-1/2}.
\tag{8}
$$

$D$ is the complete transformed physical selected charge and $\mathcal V$ is its original minimal complementary domain. Let $Y=Y_0$ be the finite odd boson–fermion trial from the accepted source calculation. Retain $B=QDJ=B_0+b$ and set $B_1=B_0-CY$. For $u=\mathcal U_g\psi$, $\eta=J^*u$, and $w=Qu$, the exact complementary equation gives

$$
\boxed{
u-(J-Y)\eta
=KQDu-Kb\eta-KB_1\eta.
}
\tag{9}
$$

Indeed $w=KCw$ and $KCY\eta=Y\eta$ on the original domain. No surjectivity of $C$, range-defect deletion or new complementary realization is used.

Write $\mathcal Q=\|Du\|^2$, $\mathcal M=\|u\|^2$, and $d=\|S\eta\|$, where $S$ is the ordinary physical canonical slow charge. The accepted bounds needed for this new consequence are

$$
\begin{gathered}
d\le C(\sqrt{\mathcal Q}+\sqrt h\,s^{-1}\sqrt{\mathcal M}),
\qquad \|Y\|\le Cs^{-1/2},\\
\|b\eta\|\le CN^{-3/2}d+CN^{-7/4}\sqrt{\mathcal M},\\
\|(B_0-FY)\eta\|\le Ch\sqrt{\mathcal M},\qquad
\|AY\eta\|\le Cs^{-1/2}d+C\sqrt{h/s}\sqrt{\mathcal M},
\qquad C=F+A.
\end{gathered}
\tag{10}
$$

Here $F=C_-$ and $A=C_+$ denote the odd and even parts in fast parity. Inserting (10) into (9) proves

$$
\boxed{
\|u-(J-Y)\eta\|
\le C\left(\sqrt{\mathcal Q/\lambda}
+s^{-1}\sqrt{\mathcal M}\right).
}
\tag{11}
$$

The leading additive term is $\lambda^{-1/2}\sqrt{h/s}=s^{-1}$. The intermediate canonical floor contributes only
$\lambda^{-1/2}s^{-1/2}(\sqrt h/s)=s^{-2}$ to this norm. All other displayed terms are smaller. Thus the squared norm floor improves from the bare $s^{-1}$ to $s^{-2}$.

In the common density-flat fiber define

$$
\begin{gathered}
W_g=\mathsf U_g^{-1}(J_g-Y_g),\qquad
L_g=Y_g^*Y_g,\qquad N_g=I+L_g,\\
\widehat V_g=W_gN_g^{-1/2},\qquad
\widehat P_g=\widehat V_g\widehat V_g^*.
\end{gathered}
\tag{12}
$$

Fast parity gives $J_g^*Y_g=0$ exactly, including the common cutoff. Therefore

$$
W_g^*W_g=N_g,\qquad
0\le L_g\le C/s,\qquad
\widehat V_g^*\widehat V_g=I.
\tag{13}
$$

Best orthogonal approximation and (11), applied to $f_g\psi_\alpha$ and summed, prove (4). These are projections in one common actual fiber; the selected graph rotation has not been removed from their definition.

## Canonical coefficient and reconstruction

Let $\xi_{\alpha,g}$ be the mass-order ordinary canonical coefficient of the preceding theorem, formed from $f_g\psi_\alpha$, and let $\eta_{\alpha,g}=J_g^*\mathcal U_g(f_g\psi_\alpha)$. Then

$$
\begin{aligned}
\sum_\alpha\int q_s[\xi_{\alpha,g}]dg
&\le2Q_a+F(a)h s^{-3}M_a,\\
\sum_\alpha\int\|\xi_{\alpha,g}-\eta_{\alpha,g}\|^2dg
&\le C_a(Q_a/h+s^{-2}M_a).
\end{aligned}
\tag{14}
$$

Since $\|W_g\|\le1+C/s$, (11) also yields the new actual reconstruction bound

$$
\boxed{
\sum_\alpha\int
\|f_g\Psi_\alpha-W_g\xi_{\alpha,g}\|^2dg
\le C_a(Q_a/h+s^{-2}M_a).
}
\tag{15}
$$

The normalized coordinates for $\widehat V_g$ in this reconstruction are $N_g^{1/2}\xi_g$. Only $\xi_g$ has the canonical energy bound (14). Multiplication by $N_g^{1/2}$ has a derivative, so no canonical energy assertion for those normalized coordinates is inferred from (13)–(15).

For example the physical synthesis $\widetilde\Psi_\alpha=\int f_gW_g\xi_{\alpha,g}\,dg$ obeys the same squared norm bound by Cauchy–Schwarz and the contractive frame extension. This is a norm reconstruction, not a physical mass-energy estimate for the synthesized vector.

## Quantitative graph comparison

The actual graph map is linear in $z$ and satisfies

$$
T_g(z)=-C_{f,g}L^*\mathcal A_0^{-*}Z(z)^*C_{s,g}^*,
\qquad
\|T_g(z)\|\le C|z|,\qquad
\|T_g(z)\|_{\rm HS}^2\le CN|z|^2.
\tag{16}
$$

Let $G_{1,g}$ be the linear Spin generator of this graph. The canonical graph logarithm is purely mixed between fast and slow fermions. Its one-particle coefficient has Hilbert–Schmidt norm at most $C\sqrt N|z|$, and the difference from its linear coefficient has norm at most $C\sqrt N|z|^3$. This follows from the singular-value formula with angle $\arctan T$ and $|\arctan x-x|\le C|x|^3$.

Here a pointwise fixed-fast-fermion estimate gives a short dimension-independent bound. For a real mixed coefficient $T$, write its Spin generator in the actual quasiparticle variables as
$\sum_\nu(f_\nu^*B_\nu+f_\nu C_\nu)$, with $B_\nu,C_\nu$ linear slow Clifford coefficients. On fast fermion number $r$, the creation row has norm $\sqrt{r+1}$ and the annihilation column has norm $\sqrt r$. The corresponding slow coefficient column and row have norm at most $C\|T\|_{\rm HS}$, by the complex Clifford bound and the summed squared coefficient norm. Consequently

$$
\|G(T)\Pi_{f,r}\|\le C_r\|T\|_{\rm HS}.
\tag{17}
$$

There is no slow-spin dimension factor. Boson coordinates are fixed while applying (17).

Define algebraically

$$
Y_{r,g}=Y_g+G_{1,g}J_g.
\tag{18}
$$

It is an odd one-boson/one-fermion column before the cutoff, with norm at most $Cs^{-1/2}$. The complete source ledger identifies the linear graph contribution in $Y_g$ as $-G_{1,g}J_g$, but the algebraic definition (18) suffices below. All remaining phase, Gauss, shear and curvature contributions remain in $Y_{r,g}$.

The actual Gaussian covariance has fixed lower and upper bounds after scaling $z=\sqrt\varepsilon\,\Sigma x$, and $m=O_K(N)$. Equations (16)–(17) and its finite moments imply

$$
\begin{aligned}
\|G_g^2J_g\|&\le CN(\mathbb E|z|^4)^{1/2}
\le C\varepsilon N^2\le C/s,\\
\|(G_g-G_{1,g})J_g\|
&\le C\sqrt N(\mathbb E|z|^6)^{1/2}
\le C\varepsilon^{3/2}N^2=O(N^{-7/4}),\\
\|G_gY_{r,g}\|^2
&\le CN\||z|Y_{r,g}\|^2
\le C\varepsilon N^2\|Y_{r,g}\|^2\le C/s^2.
\end{aligned}
\tag{19}
$$

For the last line, the exact one-boson multiplication form satisfies
$P_1|z|^2P_1\le C\varepsilon(m+2)P_1$; hence this estimate also holds for an operator-valued column on the entire slow spinor module. The Gaussian phase cancels in these position moments.

Since $G_g$ is skew-adjoint, the exact unitary identities give

$$
\begin{aligned}
e^{-G_g}(I+G_g)J_g-J_g
&=-\int_0^1t e^{-tG_g}G_g^2J_g\,dt,\\
\|(e^{-G_g}-I)Y_{r,g}\|&\le\|G_gY_{r,g}\|.
\end{aligned}
\tag{20}
$$

Using $J_g-Y_g=J_g+G_{1,g}J_g-Y_{r,g}$ now proves

$$
\|e^{-G_g}(J_g-Y_g)-(J_g-Y_{r,g})\|\le C/s.
\tag{21}
$$

Both positive Gram normalization factors differ from the identity by $O(s^{-1})$. Thus the benchmark isometry

$$
R_g=(J_g-Y_{r,g})(I+Y_{r,g}^*Y_{r,g})^{-1/2}
\quad\hbox{satisfies}\quad
\boxed{\|\widehat V_g-R_g\|\le C/s.}
\tag{22}
$$

The common interior fast cutoff commutes with graph multiplication and fast parity. It changes these finite moments and Gram factors by exponentially small terms, which are absorbed in (19)–(22). This proves an actual operator-norm comparison, not just a formal cancellation of the linear graph term.

## Scalar vacuum dispersion

Let $\Omega'_g$ now denote the uncut actual modified Gaussian–Slater vacuum in the common fast coordinates, and define

$$
\Phi_0(b)=\int w_g(b)|\Omega'_g(b)\rangle\langle\Omega'_g(b)|\,dg,
\qquad d_0(b)=1-\|\Phi_0(b)\|.
\tag{23}
$$

$\Phi_0$ has trace one. Its scalar pairwise dispersion is

$$
\begin{aligned}
D_2(b)&=\iint w_gw_h
\left(1-|\langle\Omega'_g,\Omega'_h\rangle|^2\right)dg\,dh\\
&=1-\operatorname{Tr}\Phi_0^2,
\qquad d_0\le D_2\le2d_0.
\end{aligned}
\tag{24}
$$

The inequalities follow from $\|\Phi_0\|^2\le\operatorname{Tr}\Phi_0^2\le\|\Phi_0\|$. This dispersion retains the bosonic complex phase and fermionic Slater overlap. In particular it is not defined from an averaged or unmodified fast operator.

The small graph comparison alone would not suffice if estimated at the bare $O(s^{-1/2})$ norm scale. Fast parity supplies the needed coercivity. Let $\widetilde d_0$ denote the same dispersion using the normalized cut vacua $J_g$; it differs from $d_0$ by the accepted exponential tail. Write $v=v_++v_-$ and

$$
\delta_R(v)=\int w_g\|(I-R_gR_g^*)v\|^2dg.
\tag{25}
$$

The even part of every vector in $\operatorname{ran}R_g$ lies in $\operatorname{ran}J_g$. Hence, for $P_{0,g}=J_gJ_g^*$,

$$
(I-P_{0,g})\mathsf E_+(I-R_gR_g^*)v
=(I-P_{0,g})v_+,
\qquad \delta_R(v)\ge\widetilde d_0\|v_+\|^2.
\tag{26}
$$

The odd component of $R_g$ has norm at most $Cs^{-1/2}$. If $\|v_+\|^2\ge\|v\|^2/2$, (26) gives the desired lower bound directly. In the complementary case,
$\|R_g^*v\|\le\|v_+\|+Cs^{-1/2}\|v_-\|$, so for large $N$ the defect is at least a fixed positive multiple of $\|v\|^2$. Since $\widetilde d_0\le1$, both cases give

$$
\delta_R(v)\ge c\widetilde d_0\|v\|^2.
\tag{27}
$$

Apply (22) and the triangle inequality in the weighted label integral. With $\widehat\delta(v)=\int w_g\|(I-\widehat P_g)v\|^2dg$ this yields

$$
\boxed{
\widetilde d_0(b)\|v\|^2
\le C\widehat\delta(v)+Cs^{-2}\|v\|^2.
}
\tag{28}
$$

The cut and uncut $d_0$ differ only by the accepted exponential tail. Combining (28) with the actual corrected capture (4) proves

$$
\boxed{
\sum_\alpha\int d_0(b)\|\Psi_\alpha(b)\|^2db
+\sum_\alpha\int D_2(b)\|\Psi_\alpha(b)\|^2db
\le C_a(Q_a/\lambda+s^{-2}M_a).
}
\tag{29}
$$

Thus the scalar frozen-line dispersion is controlled on the original actual packet while all graph Spin and slow-spin terms have been accounted for. No exact equality of those lines is inferred from a small positive right side.

## Transverse-curvature input

The new [spinor-curvature calculation](core-quadratic-spinor-curvature.md) proves, in the same fixed small-curvature geometric region,

$$
d_0\ge c_a\min\{1,\mathfrak C\},\qquad
\mathfrak C\le C_a d_0\quad(d_0\le d_*),
\qquad d_*>0,
\tag{30}
$$

where

$$
\mathfrak C(b)=\sum_j
\|x\longmapsto Z(E_bx)^*\mathcal F_j\|_{\rm HS}^2,
\qquad (\mathcal F_j)_i=-[b_i,b_j].
\tag{31}
$$

This uses the degree-one and degree-three dependence of the actual modified selected charge, bounded scalar weights, Gaussian–Slater fidelity versus oscillator occupation, and the actual cubic spinor coefficient. In particular it does not treat $E'_v$ as a linear function of $v$ or infer an unbounded charge norm from an arbitrary vector's projection defect.

The following new algebra identifies the observable (31) with the full weighted curvature in the present small-curvature region.

## Full-curvature coercivity

On the complex rectangular color space, regarded also as a real Hilbert space, write

$$
L_i z=A_i z+zB_i,\qquad
L(z_1,\ldots,z_9)=\sum_iL_i z_i,\qquad
S_L=LL^*=\sum_iL_i^2\ge a_0^2I.
\tag{32}
$$

The lower bound follows from the fixed quadratic separation. The $L_i$ are self-adjoint, have uniformly bounded operator norms, and obey $\max_{i,j}\|[L_i,L_j]\|\le C\kappa$ for the fixed small internal-curvature threshold $\kappa$. Put $P_{\rm n}=P_{\ker L}$ and

$$
D_{ij}=[L_i,L_j],\qquad D_j=(D_{ij})_i,
\qquad E_j=D_jP_{\rm n},\qquad
R_j=D_jL^*S_L^{-1}.
\tag{33}
$$

With the real compact-bracket convention, $Z(z)^*\mathcal F_j=D_jz$ up to a common unitary scalar and sign. Those factors do not change the Hilbert–Schmidt norm or the normal slice. Thus

$$
\mathfrak C=\sum_j\|E_j\|_{\rm HS}^2,
\qquad D_{ij}=R_jL_i+E_{ji},
\tag{34}
$$

where $E_{ji}$ denotes the $i$th component of the row $E_j$. Antisymmetry $D_{ij}=-D_{ji}$ gives

$$
R_jL_i+R_iL_j=-(E_{ji}+E_{ij}).
\tag{35}
$$

For arbitrary operators $R_i$, a direct Hilbert–Schmidt expansion gives the exact identity

$$
\boxed{
\begin{aligned}
\sum_{i,j}\|R_jL_i+R_iL_j\|_{\rm HS}^2
={}&2\sum_j\operatorname{Tr}(R_j^*R_j S_L)
+2\left\|\sum_iR_iL_i\right\|_{\rm HS}^2\\
&+2\operatorname{Re}\sum_{i,j}
\operatorname{Tr}(R_i^*R_j[L_i,L_j]).
\end{aligned}
}
\tag{36}
$$

To check the cross order, the first square produces
$\operatorname{Re}\sum\operatorname{Tr}(R_i^*R_jL_iL_j)$, while the middle term on the right uses $L_jL_i$ after cyclicity of the ordinary finite-dimensional trace. Their difference is exactly the last term. No operator-valued partial trace is used.

The last term has absolute value at most
$C\kappa\sum_i\|R_i\|_{\rm HS}^2$ by Hilbert–Schmidt Cauchy–Schwarz. There are only nine spatial indices. Decrease the fixed curvature threshold so that this is absorbed by $2a_0^2\sum_i\|R_i\|_{\rm HS}^2$. Equations (35)–(36) imply

$$
\sum_i\|R_i\|_{\rm HS}^2
\le C_a\sum_j\|E_j\|_{\rm HS}^2,
\qquad
\sum_{i,j}\|D_{ij}\|_{\rm HS}^2
\le C_a\mathfrak C.
\tag{37}
$$

The reverse inequality follows because $P_{\rm n}$ is an orthogonal projection. This proof uses only the actual small commutators and the fixed lower bound in (32), with no rank factor and no commuting-approximation theorem for general $L_i$.

Finally, the complex Hilbert–Schmidt norm of a left-minus-right action is

$$
\|X(\cdot)-(\cdot)Y\|_{\rm HS(\operatorname{Hom})}^2
=\ell\|X\|_{\rm HS}^2+k\|Y\|_{\rm HS}^2
-2\operatorname{Re}\left(\overline{\operatorname{Tr}X}\operatorname{Tr}Y\right).
\tag{38}
$$

Here $X=[A_i,A_j]$ and $Y=[B_i,B_j]$ have zero trace. Passing to real coordinates multiplies the squared norm by two; summing both ordered spatial pairs contributes another fixed factor. Thus, with the stated Hilbert–Schmidt convention,

$$
\sum_{i,j}\|D_{ij}\|_{\rm HS,real}^2=4\mathfrak W,
\qquad
\boxed{c_a\mathfrak W\le\mathfrak C\le C_a\mathfrak W.}
\tag{39}
$$

The harmless unitary factor converting ordinary matrix commutators to the real compact bracket changes none of these norms. This closes the full-curvature identification in the fixed small-curvature quadratic region.

## Frozen and actual curvature scope

Combining (30) and (39) gives the frozen geometric statements

$$
\boxed{
d_0\ge c_a\min\{1,\mathfrak W\},\qquad
\mathfrak W\le C_a d_0\quad(d_0\le d_*).
}
\tag{40}
$$

Hence (29) first gives the truncated full-curvature moment and the untruncated moment on $\{d_0\le d_*\}$. On all frozen backgrounds no untruncated global bound is asserted.

For the original physical scalar output, its existing support removes that truncation. Write the actual matrices as $y_i=b_i+z_i$, with $b_i$ block diagonal and $z_i$ off diagonal. The pinching identity and Hilbert–Schmidt contraction give

$$
[b_i,b_j]=\operatorname{pinch}([y_i,y_j]-[z_i,z_j]),
\qquad
\sum_{i<j}\|[b_i,b_j]\|_{\rm HS}^2
\le C\bigl(v(y)+|z|^4\bigr).
\tag{41}
$$

The original scalar row has the accepted fixed potential collar $s^2v(y)\le T$ and force-width support $|z|\le C_a s^{-3/2}$. Therefore every background carrying this original output satisfies

$$
\mathfrak W(b)
\le CN\bigl(Ts^{-2}+C_as^{-6}\bigr)\le C_a,
\tag{42}
$$

since $N/s^2$ is bounded. On that support $\mathfrak W\le C_a\min\{1,\mathfrak W\}$, so (40) and (29) prove the untruncated actual theorem (3). The optional potential collar changes the preceding uncollared observation only by its accepted exponential norm and form error; it is included before applying (41)–(42).

This use of support is specific to the original physical scalar output. Neither the canonical spectral filter nor a new spectral projection of an averaged band is assumed to preserve it. In particular (3) is not an unproved positive-potential estimate on a filtered child coefficient.

## Actual frame compatibility

The corrected relative overlap is the full slow-spinor operator

$$
\widehat K_{gh}
=N_g^{-1/2}(J_g^*-Y_g^*)
\mathsf U_g\mathsf U_h^{-1}(J_h-Y_h)N_h^{-1/2}.
\tag{43}
$$

It cannot be replaced by the scalar Gaussian–Slater overlap. Define the positive contraction
$\widehat A(b)=\int w_g\widehat P_g\,dg$ and
$\widehat\Delta(v)=\langle v,(I-\widehat A)v\rangle$.
An exact expansion gives

$$
\boxed{
\widehat\Delta(v)
=\|v-\widehat Av\|^2
+\tfrac12\iint w_gw_h
\|(\widehat P_g-\widehat P_h)v\|^2dg\,dh.
}
\tag{44}
$$

Thus (4) controls both a common physical reconstruction and the dispersion of its selected projections. For $a_g=\widehat V_g^*v$, the occupied coefficient mismatch satisfies

$$
\iint w_gw_h\|a_g-\widehat K_{gh}a_h\|^2dg\,dh
\le\widehat\Delta(v).
\tag{45}
$$

In weighted coefficients this is the norm of
$f_h(f_ga_g)-f_g\widehat K_{gh}(f_ha_h)$; no division by a vanishing weight is required. These identities control the coefficients occupied by the actual input, not the operator-norm unitarity of every overlap.

For $0<\sigma<1$, the decomposable projection
$\mathbb E_\sigma=\mathbf1_{[1-\sigma,1]}(\widehat A)$ gives a precise nearly common band:

$$
\|(I-\mathbb E_\sigma)v\|^2\le\sigma^{-1}\widehat\Delta(v),
\qquad
\int w_g\|(I-\widehat P_g)\mathbb E_\sigma v\|^2dg
\le\sigma\|\mathbb E_\sigma v\|^2.
\tag{46}
$$

For example, $\sigma=s^{-1}$ and (4) give integrated norm loss $C_a(Q_a/h+s^{-1}M_a)$. No smoothness, fixed rank, canonical energy bound or exact intersection is inferred for $\mathbb E_\sigma$. These statements differentiate neither the weights nor its spectral projector.

## Same-lift charge boundary

There is also an actual all-charge estimate on the same corrected lift, with a larger energy floor. For the full transformed charge $D=D_++D_-$, the exact source decomposition gives

$$
D(J-Y)f
=JA_0f+bf+(B_0-D_-Y)f-D_+Yf.
\tag{47}
$$

The accepted fixed-occupation estimate for $D_--E'$ and $E'Y=B_0$ imply $\|B_0-D_-Y\|\le Ch$, including its vacuum row. Fast parity gives $J^*D_+Y=0$, so the even-trial bound in (10) controls the last term. The diagonal and source bounds therefore yield

$$
\boxed{
q_{\rm phys}[\mathcal D^{-1}W_g f]
\le C_a\left(q_s[f]+\frac h s\|f\|^2\right).
}
\tag{48}
$$

The lift is equivariant and obeys the full physical Gauss condition. The physical supersymmetry identity therefore makes the energies of all sixteen original selected charges on this same lifted vector equal to its physical form; (48) applies to each of them. This supplies actual charge-graph control, not a comparison of sixteen frozen kernels.

For a mass-order canonical $\xi_g$, the lift floor $h/s\asymp N^{-5/2}$ remains above the mass scale $h^{5/3}\asymp N^{-10/3}$. The new $s^{-2}$ norm capture cannot be promoted to a physical mass-order lift by norm closeness alone. Likewise the already known canonical identity $\|S_\beta\xi_g\|^2=q_s[\xi_g]$ bounds all canonical selected charges but gives no additional geometric conclusion by itself.

## Scope and source

The new closed conclusions are the corrected native capture (11), its actual scalar-family form (4), the graph/parity transfer to Gaussian–Slater dispersion (29), the full-curvature coercivity (39), and the untruncated weighted-curvature observation (3) on the original collared physical output. The corrected family also has the norm compatibility (44)–(46) and the separate physical charge boundary (48).

All constants are uniform at fixed observation threshold and fixed geometric buffers. These results do not provide a positive original annular or high-frequency observed norm, a quantitative shrinking-threshold range, a physical mass-order reconstructed state, or an exact point-spectrum atom. The original finite-mass accumulation question remains open.

The exact unit ENTRY was reread in full. One existing helper was reused for the packet/frame algebra and native corrected reconstruction; it spawned no helper. Its full temporary derivation was read. The collaborating spinor-budget route's full new graph/overlap/parity derivation and the root's complete new spinor-curvature source were read before synthesis. The pointwise fixed-fast-fermion graph estimate and the Hilbert–Schmidt symmetric-row identity above are recorded explicitly. Accepted unchanged proofs were used only at their stated interfaces.

This task made no external retrieval or numerical research computation and used no other research unit, partner-local or partner-linked source, excluded batch-30 input, or forum exchange. The linked root source records its own primary reference for the Spin(9) representation fact. This task edited only this new note. The new direct derivation remains subject to independent review.

## Fifty-eighth-batch continuation

The [paid curvature collar](core-quadratic-curvature-collar.md) transfers the original weighted moment to a newly cut canonical coefficient with shrinking curvature support and form energy at most the original row energy plus an error below mass order. The [native physical lift](core-quadratic-curvature-lift.md) separately closes actual all-charge physical reconstruction through an additional slow correction and the original minimal complementary inverse. That new physical lift does not automatically preserve the shrinking curvature collar. The earlier finite trial and its larger charge floor retain their stated scope.
