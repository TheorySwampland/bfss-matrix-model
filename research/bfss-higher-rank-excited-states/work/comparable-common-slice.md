# Comparable common slice

Date: 2026-10-16. Batch: 045. The unit [ENTRY](../ENTRY.md) was reread fully. This note constructs a common perpendicular-orbit coordinate system and its exact covariant transfer. The accepted input is the actual operator and orbit action used in [comparable orbit transfer](comparable-orbit-transfer.md). The new [finite-cluster construction](comparable-finite-cluster.md) supplies a subgroup-fixed critical center and disjoint component supports. The growing quadratic block and logarithmic estimate from batch 044 are not reproved.

## Result

Fix a perpendicular tripod $b_0$ with squared amplitude $\|b_0\|^2=3t$, where $t$ ranges over a compact positive interval. Put

$$
K_0=\operatorname{Spin}(3)\times\operatorname{Spin}(6),\qquad
H_b=\operatorname{Stab}_{K_0}(b_0),\qquad
O_b=T_{b_0}(K_0b_0),\qquad N_b=O_b^\perp.
$$

Both $O_b$ and $N_b$ have dimension fifteen. Before taking a finite component, enlarge $H_b$ to the compact extended stabilizer $\widehat H_b$ that also contains the inherited conjugation and half-return actions, compensated by an element of $K_0$ to fix $b_0$. Their orthogonal configuration actions preserve the perpendicular orbit; their complete unitary fiber actions include the prescribed conjugation and half-return signs. The identity component remains the unused spatial rotation group. Its action on $c$ is trivial, so the effective image $\Gamma$ of $\widehat H_b$ on $E_c$ is finite. Its order is left as $N=|\Gamma|$; no order-twenty-four bound is assumed for this extended physical group.

The geometric bundle below still uses $H_b\subset K_0$. The extra covariance is imposed on its fiber through $\widehat H_b$. Write $E_v=E_s\oplus E_c\oplus E_a$, of dimension $5+7+3=15$, and

$$
W=N_b\oplus E_v,\qquad \dim W=30.
\tag{1}
$$

The Euclidean tube of the **single perpendicular orbit** gives an injective map

$$
K_0\times_{H_b}\bigl(N_b^{\rho}\oplus E_v\bigr)
\longrightarrow E_b\oplus E_v,
\qquad [k,(u_b,v)]\longmapsto k(b_0+u_b,v),
\tag{2}
$$

where $N_b^{\rho}=\{|u_b|<\rho\}$. The radius $\rho>0$ is independent of $v$ and can be chosen uniformly for the allowed $t$. In particular it is independent of the relative orientation of a spin-three center. No tubular radius of the full orbit $K_0(b_0,c)$ enters this construction.

Let $c_0$ be a comparable critical spin-three profile fixed by a subgroup $H_*\subset\widehat H_b$ containing the kernel of the action on $c$, and set $\omega_0=(b_0,0,c_0,0)$. For a compact smooth $H_*$-covariant component profile $\psi$ on $W$, assume that its distinct $\widehat H_b/H_*$ translates in the common slice have disjoint supports. There is then an exact isometry $\mathcal U_{R,*}$ to physical test sections with all inherited covariance, and an exact residual identity

$$
\boxed{\quad
\|(K-\lambda)\mathcal U_{R,*}\psi\|
=\|(K_{R,0}-\lambda)\psi\|,
\qquad \lambda\in\mathbb R.
\quad}
\tag{3}
$$

It is enough that the perpendicular profile support obeys $|z_b|<\rho R^{3/2}$; the remaining coordinates have no geometric chart restriction. The transferred operator has the form

$$
\boxed{\quad
K_{R,0}=RQ_{W,0}+R^{-1/2}E_{3,0}+R^{-2}E_{4,R,0},
\quad}
\tag{4}
$$

with the same polynomial and smooth-coefficient remainder class as the preceding orbit transfer. Its leading quadratic is the actual symplectic quotient written in the oblique complement $W$. All coefficient bounds are uniform on compact comparable families, including enhanced finite isotropy and degeneracy of the kinetic compression. Thus the uniform quadratic multiplier may be averaged over $H_*$ and applied to the component in (3). There is no need for an injective full-orbit tube around $\omega_0$.

## Injective common coordinate

The ordinary perpendicular tubular map

$$
K_0\times_{H_b}N_b^{\rho}\longrightarrow E_b,
\qquad [k,u_b]\longmapsto k(b_0+u_b)
\tag{5}
$$

is injective for sufficiently small $\rho$. Given its image $b$, the nearest orbit point determines $kH_b$ and then $u_b$ up to the same stabilizer action. Attaching $v\in E_v$ introduces no further ambiguity: once $k$ is chosen, $v=k^{-1}v_{\rm physical}$ is determined. This proves (2), even for arbitrarily large $|v|$.

In a local section of $K_0/H_b$, the derivative of (2) is block triangular between the $b$ and $v$ variables. Its $b$ block is the derivative of (5), while its derivative in $v$ is the orthogonal action of $k$. The extra group derivative $\xi v$ lies in the off-diagonal block. Consequently the density is exactly

$$
dy=J_b(u_b)\,d\sigma_b(kH_b)\,du_b\,dv,
\qquad J_b(0)=1,
\tag{6}
$$

where $J_b$ is the perpendicular tube density and $d\sigma_b$ is the orbit volume at $b_0$. In particular the density has no $c_0$ dependence. It is smooth, positive and $\widehat H_b$-invariant on a fixed smaller ball, since the extended action is orthogonal and preserves the perpendicular orbit.

For $L=R^{3/2}$ and $z=(z_b,z_v)\in W$, use centered coordinates

$$
y=Rk\bigl(\omega_0+\iota_Wz/L\bigr),
\tag{7}
$$

where $\iota_W$ is the coordinate inclusion. The scale factor in the density is $R^{15}R^{-30/2}=1$. A change of representative by $h\in H_b$, and more generally the induced extended-stabilizer action for $h\in\widehat H_b$, acts on the centered fiber by

$$
\mathfrak a_hz
=hz+L(h\omega_0-\omega_0)
=\bigl(hz_b,hz_v+L(hc_0-c_0)\bigr).
\tag{8}
$$

Here and below the second component includes zero shifts in $s,a$. This action is affine for the whole $\widehat H_b$ and linear for $H_*$. Treating (8) as linear before recentering would discard the other finite sheets.

Let $\rho_{\mathscr F}$ be the complete finite-dimensional unitary action on $\operatorname{Hom}(V_{\lambda_0},\mathscr F)$, including the prescribed signs in its extended part. A full physical common-slice profile satisfies

$$
\phi(\mathfrak a_hz)=\rho_{\mathscr F}(h)\phi(z),\qquad h\in\widehat H_b.
\tag{9}
$$

With $v_b=\operatorname{Vol}(K_0b_0)$, define

$$
(U_{R,0}\phi)(y)
=v_b^{-1/2}J_b(z_b/L)^{-1/2}\rho_{\mathscr F}(k)\phi(z).
\tag{10}
$$

The $H_b$ part of (8)–(9) makes this independent of the representative, and (6) proves $\|U_{R,0}\phi\|=\|\phi\|$. The extended part gives the inherited conjugation and half-return conditions on the physical section. Compact support strictly inside the perpendicular tube gives a physical compact smooth section after extension by zero.

## Oblique principal metric

Choose a $\widehat H_b$-invariant complement $\mathfrak m$ to the Lie algebra of $H_b$ in the Lie algebra of $K_0$ and define

$$
A_0:\mathfrak m\longrightarrow O_b,\qquad A_0\xi=\xi b_0.
$$

It is invertible. The connected stabilizer consists of unused spatial rotations, which act trivially on every $c_0$. Therefore

$$
C_0:O_b\longrightarrow E_v,\qquad C_0(A_0\xi)=\xi c_0
\tag{11}
$$

is independent of the choice of infinitesimal representative. Its range lies in the three-dimensional color tangent to the spin-three orbit. In the splitting $E=O_b\oplus N_b\oplus E_v$, the full orbit tangent is the graph

$$
O_{\omega_0}=\{(o,0,C_0o):o\in O_b\}.
\tag{12}
$$

Zero leading orbit momentum sends a common-slice covector $p=(p_b,p_v)$ to the ambient covector

$$
T_0p=(-C_0^*p_v,p_b,p_v).
\tag{13}
$$

Thus the principal common-slice kinetic matrix is

$$
G_{W,0}=T_0^*GT_0,
\qquad
G=\operatorname{diag}\left(\tfrac12I_{30},I_5,-\mu I_7,-\tfrac{3\mu}{2}I_3\right).
\tag{14}
$$

For the tripod and tetrahedral critical families this gives the explicit formula

$$
\boxed{\quad
G_{W,0}=\operatorname{diag}\left(
\tfrac12I_{15},I_5,
-\mu I_7+3\frac{\gamma^2}{t}P_{T_{c_0}(\operatorname{SO}(3)c_0)},
-\tfrac{3\mu}{2}I_3
\right).
\quad}
\tag{15}
$$

Indeed, after eliminating the occupied spatial rotation, the three color derivatives of $b_0$ are mutually orthogonal with squared norm $4t$. The three spin-three color derivatives are mutually orthogonal with squared norm $24\gamma^2$. These are the accepted orbit norms from the preceding transfer, and color rotation preserves them at every relative orientation. Hence $C_0C_0^*=(6\gamma^2/t)P_{T_{c_0}(\operatorname{SO}(3)c_0)}$, proving (15). The metric may have a three-dimensional kernel at $\gamma^2/t=\mu/3$; its inverse is never used.

To identify the actual quotient, put $N_0=O_{\omega_0}^\perp$ and

$$
S_0=P_{N_0}\iota_W:W\longrightarrow N_0.
$$

The graph description (12) implies that $S_0$ is invertible and

$$
\|S_0\|\le1,\qquad
\|S_0^{-1}\|\le\sqrt{1+\|C_0\|^2},\qquad
T_0=\iota_{N_0}S_0^{-\mathsf T}.
\tag{16}
$$

Let $H_{\omega_0}$ be the full scalar Hessian and $H_{W,0}=\iota_W^*H_{\omega_0}\iota_W$. Criticality along the full orbit gives $H_{\omega_0}O_{\omega_0}=0$, so

$$
G_{W,0}=S_0^{-1}G_{N,0}S_0^{-\mathsf T},\qquad
H_{W,0}=S_0^{\mathsf T}H_{N,0}S_0.
\tag{17}
$$

The canonical map $(q,p)\mapsto(S_0q,S_0^{-\mathsf T}p)$ therefore identifies the two reduced quadratics exactly. This map and its inverse are uniformly bounded on the compact comparable family. It preserves every nonzero Hamiltonian exponent and permits the established uniform logarithmic estimate without a nondegeneracy assumption on $G_{W,0}$.

## Exact gradient

Write $u_b=z_b/L$ and set

$$
A(u_b)\xi=P_{O_b}\xi(b_0+u_b),\qquad
\widehat C_0\xi=\xi c_0,\qquad
\mathcal C_z\xi=(P_{N_b}\xi z_b,\xi z_v).
\tag{18}
$$

The map $A(u_b)$ stays invertible on the fixed perpendicular tube. Let $\mathcal T\psi$ denote the $\mathfrak m^*$-valued finite charge obtained by differentiating the complete fiber covariance. Put

$$
d_b(u_b)=\left(\frac i2\nabla_{u_b}\log J_b(u_b),0\right)\in W_{\mathbb C}.
$$

After removing the scalar factor in (10), the $W$ component of the ambient gradient is exactly

$$
p_W=R^{1/2}D_z\psi+R^{-1}d_b(u_b)\psi.
\tag{19}
$$

Differentiating the orbit covariance gives

$$
RA(u_b)^*p_{O_b}
=\mathcal T\psi-R\widehat C_0^*p_v
-R^{-1/2}\mathcal C_z^*p_W.
\tag{20}
$$

These equations retain all finite charges and all orbit-fiber cross terms. In particular the leading solution of (20) is the orbit component in (13), rather than zero.

Expanding only the inverse $A(u_b)^{-*}$ around $u_b=0$, equations (19)–(20) give the exact vector-valued gradient operator

$$
\mathcal L_{R,0}=R^{1/2}T_0D_z+R^{-1}\mathcal B_{R,0}(z,D_z).
\tag{21}
$$

The coefficients of $\mathcal B_{R,0}$ are smooth functions of $z_b/L$, uniformly bounded with their derivatives, multiplying finite fiber matrices or words of total phase-space degree at most two. The latter include $z_jD_{z_k}$. Terms arising from $A(u_b)^{-*}-A_0^{-*}$ have a factor $z_b/L$; its scale combines with $R^{1/2}$ to produce precisely $R^{-1}z_b$. Density terms of the form $L^{-1}\mathcal C_z^*d_b$ only involve $z_b/L$, since $d_b$ has no $v$ component. Thus they also belong to the stated coefficient class. These bounds hold for all $z_v$, with the displayed polynomial growth, because the common chart itself has no $v$ restriction.

The correct kinetic identity is the gradient-form identity

$$
K_{R,0,\mathrm{kin}}=\frac12\mathcal L_{R,0}^*G\mathcal L_{R,0}.
\tag{22}
$$

It follows from the physical gradient pairing and (10); it does not apply individual ambient derivatives as operators on a scalar covariant profile space. Integration by parts uses the flat $dz$ measure after the half-density transformation. The complete Clifford fiber remains in $\mathcal T$ and in the multiplication operator $F$.

## Uniform remainder

The integral Taylor formula in $z_b/L$ yields

$$
\mathcal B_{R,0}=\mathcal B_{0,0}+L^{-1}\mathcal B_{1,R,0},
\tag{23}
$$

where $\mathcal B_{0,0}$ is a polynomial differential operator of total degree at most two and $\mathcal B_{1,R,0}$ is a finite sum of words of degree at most three times bounded smooth functions of $z_b/L$. The coefficients are uniform in $t,c_0$ on the compact family. Equations (21)–(23) give the leading kinetic term $RD_z^{\mathsf T}G_{W,0}D_z/2$, the cubic cross term of size $R^{-1/2}$, and a remainder of size $R^{-2}$.

The potential and full Clifford expansions are exact:

$$
\begin{aligned}
V_4(R\omega_0+R^{-1/2}\iota_Wz)
&=\frac R2\langle z,H_{W,0}z\rangle
+\frac{R^{-1/2}}6D^3V_4(\omega_0)[\iota_Wz]^3
+R^{-2}V_4(\iota_Wz),\\
F(R\omega_0+R^{-1/2}\iota_Wz)
&=RF(\omega_0)+R^{-1/2}F(\iota_Wz).
\end{aligned}
\tag{24}
$$

Consequently

$$
Q_{W,0}=\frac12D_z^{\mathsf T}G_{W,0}D_z
+\frac12\langle z,H_{W,0}z\rangle+F(\omega_0),
\tag{25}
$$

and (4) follows. The operator $E_{3,0}$ is a matrix-valued Weyl polynomial of total degree at most three. After commuting derivatives across coefficients, $E_{4,R,0}$ is a finite sum of symmetrized terms

$$
p(z,D_z)b(z_b/L),\qquad \deg p\le4,
\tag{26}
$$

with uniformly bounded smooth coefficient functions, together with the polynomial quartic. One may extend the integral Taylor coefficients using a $\widehat H_b$-invariant cutoff in a slightly larger perpendicular ball and keep the symmetric gradient form (22). This defines a formally symmetric operator on all of $W$, agrees with the physical differential expression on the component support, and has the same uniform factorization. It is $H_*$-equivariant because $c_0$ is fixed by $H_*$. The extension is available even when a nonlocal multiplier takes the component outside its original support.

The uniform logarithmic construction in [comparable uniform quantum gap](comparable-uniform-quantum-gap.md) therefore applies through the bounded canonical map (16), with averaging over $H_*$ only. This statement uses its established growing-mode and commutator argument; it introduces no new growth proof. Moment bounds are imposed on the recentered component. The full sum of distant finite images need not obey a one-center moment bound.

## Finite component induction

Let $H_*\subset\widehat H_b$ be the full preimage of the finite component subgroup of $\Gamma$ supplied by [comparable finite cluster](comparable-finite-cluster.md), and write $n=[\widehat H_b:H_*]$. In particular all connected-stabilizer, Spin-center and prescribed finite covariance conditions remain represented. The component center $c_0$ is $H_*$-fixed. On centered profiles define the unitary action

$$
(\tau_h\psi)(z)=\rho_{\mathscr F}(h)\psi(\mathfrak a_h^{-1}z).
\tag{27}
$$

An $H_*$-covariant component is fixed by every $\tau_h$, $h\in H_*$, and this condition is linear in its centered variable. Its finite induction is

$$
I_*\psi=n^{-1/2}\sum_{h\in\widehat H_b/H_*}\tau_h\psi.
\tag{28}
$$

The sum runs over cosets $hH_*$. It is independent of representatives and is fixed by the full $\widehat H_b$ action, hence in particular by $H_b$. The cluster construction makes the supports of its distinct summands disjoint, so

$$
\|I_*\psi\|=\|\psi\|.
\tag{29}
$$

The exact common-slice differential expression commutes with (27) wherever $|z_b|<\rho L$, since it comes from the invariant physical operator and the $\widehat H_b$-invariant density. A differential operator does not enlarge support. Its residuals on the summands in (28) therefore remain disjoint, and

$$
\|(K_{R,0}-\lambda)I_*\psi\|^2
=\frac1n\sum_{h\in\widehat H_b/H_*}
\|\tau_h(K_{R,0}-\lambda)\psi\|^2
=\|(K_{R,0}-\lambda)\psi\|^2.
\tag{30}
$$

Here the operator on each summand is the exact local expression, or its agreeing symmetric extension on that summand's support. Set $\mathcal U_{R,*}=U_{R,0}I_*$. Equations (10), (29) and (30) prove (3).

The cluster cutoff equals one on a neighborhood of the selected strict support and zero near every other component; its transition meets no profile support. Its commutator with the actual differential operator thus vanishes on the profile exactly. This support statement is an input from the finite-cluster construction, not an assertion that arbitrary soft tails can be cut at zero cost. Averaging the quadratic multiplier over $H_*$ now preserves all inherited conditions on the component, and induction restores the complete extended covariance.

The common perpendicular slice removes the shrinking full-orbit reach restriction from the recentered finite-component transfer. It does not remove the strict cluster-support hypothesis or the phase-space moment bounds required by the quantum multiplier, and it does not assert a global approximate-spectrum exclusion.
