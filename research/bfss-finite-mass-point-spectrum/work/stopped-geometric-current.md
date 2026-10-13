# Radial redistribution in the stopped geometric current

## Result and scope

The order-one scalar geometric current has a favorable radial part. For a canonical product consisting of retained interacting coordinates $y$, released free coordinates $z$, and all other spectator coordinates $s$, its physical contraction obeys

$$
\mathcal J_{\rm rad}
\le-c_\kappa\|\sqrt b\,A_z\eta\|^2
+C_\rho E_y+C_\rho\delta^2E_{\rm sp}
+C_\rho\delta^{-2}R_0^{-2}\|\eta\|^2
+C_\rho\|g\|_{\rm rms}^2.
\tag{1}
$$

Here $g$ is the actual full canonical forcing, the floor is exactly $R_c(s)=\sqrt{R_0^2+\delta^2|s|^2}$, and $b\ge0$ is the radial transition coefficient defined below. The free radial square has the favorable sign. The retained/free mixed term costs interacting charge energy, without estimating an unweighted interacting gradient through the Yukawa potential. The moving-floor cross term costs only $\delta^2$ times spectator energy. Constants in this canonical-product statement have no additional rank power.

There is also an exact BFSS Ward identity for every gauge-invariant scalar cutoff, charge by charge. It removes a potential multiplier from an anticommutator, but it does **not** eliminate the angular directional derivative produced by different stopped coordinate fields. The scalar angular tensor and the actual future suffix therefore remain explicit obligations. In particular, (1) is not yet a bound on the full correction current in [Stopped-child current and internal energy](stopped-child-current.md).

This is a thirty-first-batch derivation, pending independent review. The entry was reread in full. The source and suffix convention is that of the preceding note. No coefficient is assumed to be a child eigenstate or to lie in a canonical spectral band.

## Exact scalar partition current

Work first on a common physical coordinate space with the scalar isometry

$$
Vu=(a_ju)_j,\qquad \sum_ja_j^2=1.
\tag{2}
$$

Let $p_\mu=-i\partial_\mu$, $Q_\alpha=c_\alpha^\mu p_\mu+M_\alpha$, and normalize the fixed-charge principal Clifford matrices by

$$
\{c_\alpha^\mu,c_\alpha^\nu\}
=2\kappa\delta_{\mu\nu}.
\tag{3}
$$

For real vector fields $f_j$ put

$$
A_j=A_{f_j}=\tfrac12\{f_j^\nu,p_\nu\},\qquad
f_{\rm eff}=\sum_ja_j^2f_j,\qquad
A_{\rm eff}=V^*\operatorname{diag}(A_j)V=A_{f_{\rm eff}}.
\tag{4}
$$

All the following identities initially hold on compact smooth cores. Define $L_j=[Q_\alpha,a_j]=-ic_\alpha(da_j)$, the scalar connection $\mathcal C_\alpha=LV^*+VL^*$, and $X=AV-VA_{\rm eff}$. Since $V^*L=0$,

$$
V^*i[\mathcal C_\alpha,A]V=i(L^*X-X^*L).
\tag{5}
$$

The physical retained insertion has the opposite sign, $B_{\rm geo}=-\mathcal C$. Expanding (5), including its divergence terms, gives the exact current

$$
\boxed{
\begin{aligned}
J_{B,\alpha}
&=V^*i[B_{{\rm geo},\alpha},A]V
=\tfrac12c_\alpha^\mu\{E_{\mu\nu},p_\nu\}\\
&=\sum_j\{a_jc_\alpha(da_j),A_{f_j}\},\\
E_{\mu\nu}
&=\partial_\mu f_{\rm eff}^{\nu}
-\sum_ja_j^2\partial_\mu f_j^\nu
=\sum_j\partial_\mu(a_j^2)f_j^\nu.
\end{aligned}
}
\tag{6}
$$

There is no omitted scalar zeroth-order term in (6). The expression through the anticommutator already includes it. In particular, the Hamiltonian principal form of $\operatorname{Re}\langle Q_\alpha u,J_{B,\alpha}u\rangle$ is

$$
\kappa\,p_\mu E_{(\mu\nu)}p_\nu.
\tag{7}
$$

This scalar Clifford contribution survives the sixteen-charge average. Smallness of $\mathcal C$ in operator norm does not make (6) small.

For the actual radial/root partition before fast contraction, write

$$
a_0^2=w,\qquad a_j^2=(1-w)\chi_j^2,\qquad
\sum_j\chi_j^2=1,\qquad
\bar f=\sum_j\chi_j^2f_j.
\tag{8}
$$

Then the exact tensor splits as

$$
\boxed{
E=dw\otimes(f_0-\bar f)
+(1-w)\sum_jd(\chi_j^2)\otimes(f_j-\bar f).
}
\tag{9}
$$

The second term is the angular partition current. It vanishes when all copied partial fields agree, but normalization alone does not remove it when different labels stop different coordinate subsets.

## Gauge Ward identity

For every real gauge-invariant scalar $a$ on flat BFSS matrix coordinates,

$$
\boxed{
\{M_\alpha,c_\alpha(da)\}=0,\qquad
\{Q_\alpha,c_\alpha(da)\}=2\kappa A_{\nabla a}.
}
\tag{10}
$$

These are identities for each fixed $\alpha$. To see the first, contract the fermionic anticommutator in the standard quadratic multiplier with $c_\alpha(da)$. The spinor contraction is proportional to $(\gamma^{ij}\gamma^k)_{\alpha\alpha}$. The totally antisymmetric three-gamma term has zero diagonal, since the real $\mathrm{SO}(9)$ gamma matrices are symmetric and the three-gamma product is antisymmetric. The remaining terms are proportional to

$$
\sum_i(\gamma^i)_{\alpha\alpha}
\operatorname{tr}\!\left(X_i\sum_j[X_j,\partial_j a]\right)=0.
\tag{11}
$$

The last equality is scalar gauge invariance. The kinetic anticommutator in (10) is $2\kappa\nabla a\cdot p-i\kappa\Delta a$, exactly $2\kappa A_{\nabla a}$. This proof also applies to a canonical product with separate gauge-invariant factors and free centers.

## Canonical moving-floor radial theorem

Split the coordinates as $x=(y,z)$ and $s$, with $r=|x|$, and let

$$
T_\alpha=S_{y,\alpha}+D_{z,\alpha}+T_{{\rm sp},\alpha}.
\tag{12}
$$

The first term is the graded sum of retained interacting BFSS charges, the second is free, and the third contains every spectator charge, both interacting and free. Distinct factors anticommute. All dimensions are included in the self-adjoint dilation generators $A_y,A_z,A_s$. Write $C_{x,\alpha}=c_\alpha(x)$ and similarly for $y,s$. Their norms are $\sqrt\kappa$ times the corresponding radii, independent of dimension. The radial charge identities are

$$
\{S_{y,\alpha},C_{y,\alpha}\}=2\kappa A_y,
\qquad
\{T_{{\rm sp},\alpha},C_{s,\alpha}\}=2\kappa A_s.
\tag{13}
$$

Let $w_0$ be a fixed smooth nonincreasing function equal to one below $1$ and zero above $2$. Put

$$
\begin{aligned}
R_c(s)&=\sqrt{R_0^2+\delta^2|s|^2},&
t&=r/R_c(s),& w&=w_0(t),\\
b&=-\frac{w_0'(t)}{rR_c(s)}\ge0,&
\beta&=b\delta^2\frac{r^2}{R_c(s)^2},&
0&<\delta\le1.
\end{aligned}
\tag{14}
$$

The derivative of the actual moving floor is retained exactly:

$$
dw=-b\,x\cdot dx+\beta\,s\cdot ds,
\qquad
h_\alpha:=c_\alpha(dw)=-bC_{x,\alpha}+\beta C_{s,\alpha}.
\tag{15}
$$

Suppose the two partial fields agree except that the core field also dilates $z$. Then their difference is the free vector field $(0,z,0)$, and (6) gives

$$
J_{{\rm rad},\alpha}=\tfrac12\{h_\alpha,A_z\}.
\tag{16}
$$

Let the actual multiplet obey a forced equation

$$
T_\alpha\eta=q\eta\Gamma_\alpha+g_\alpha,
\qquad \Gamma_\alpha^*=\Gamma_\alpha,\quad \Gamma_\alpha^2=1,
\tag{17}
$$

where right multiplication by $\Gamma_\alpha$ commutes with all physical-coordinate operators. Set

$$
E_y=\|S_{y,\alpha}\eta\|^2,\quad
E_{\rm sp}=\|T_{{\rm sp},\alpha}\eta\|^2,\quad
Z=\|\sqrt b\,A_z\eta\|,\quad M=\|\eta\|.
\tag{18}
$$

The canonical energy quantities in (18) are independent of the charge index. No equation for an individual retained factor is imposed.

For constants depending only on the fixed profile and charge normalization,

$$
\boxed{
\frac q{16}\sum_\alpha
\operatorname{Re}\langle\eta\Gamma_\alpha,J_{{\rm rad},\alpha}\eta\rangle
\le-c_\kappa Z^2+C_\rho E_y+C_\rho\delta^2E_{\rm sp}
+C_\rho\delta^{-2}R_0^{-2}M^2+C_\rho\|g\|_{\rm rms}^2.
}
\tag{19}
$$

At the actual forest choice $\delta=(8\sqrt N)^{-1}$, the spectator-energy coefficient in this local estimate is $C_\rho/(64N)$, and the scalar norm remainder is $64C_\rho N/R_0^2$. This observation does not replace the actual forest summation and transport estimates.

## Proof of the radial estimate

For a fixed charge suppress $\alpha$. The full Ward identity (10), together with $[T,A_z]=-iD_z$, gives

$$
\begin{aligned}
\operatorname{Re}\langle T\eta,J_{\rm rad}\eta\rangle
&=\tfrac12\langle\eta,\{T,J_{\rm rad}\}\eta\rangle\\
&=\kappa\operatorname{Re}\langle A_{\nabla w}\eta,A_z\eta\rangle
-\frac i4\langle\eta,[D_z,h]\eta\rangle,\\
A_{\nabla w}
&=-\tfrac12\{b,A_y+A_z\}+\tfrac12\{\beta,A_s\}.
\end{aligned}
\tag{20}
$$

Expanding only the scalar coefficient derivatives, the first term in (20) is

$$
-\kappa Z^2
-\kappa\operatorname{Re}\langle A_y\eta,bA_z\eta\rangle
+\kappa\operatorname{Re}\langle A_s\eta,\beta A_z\eta\rangle
+\mathcal R_0,
\qquad |\mathcal R_0|\le C_\rho R_0^{-1}MZ.
\tag{21}
$$

Here and below, quotients by $\sqrt b$ mean their continuous bounded extensions on the transition support. Smooth nonnegativity of $-w_0'$ gives $|w_0''|^2\le C_\rho(-w_0')$; this follows from a bounded third derivative. It supplies the derivative estimates used in (21).

The interacting radial cross is estimated by moving the interacting charge, rather than by estimating $\nabla_y\eta$. From (13) and $[S_y,A_z]=[C_y,A_z]=0$,

$$
\begin{aligned}
2\kappa\operatorname{Re}\langle A_y\eta,bA_z\eta\rangle
={}&2\operatorname{Re}\langle S_y\eta,bC_yA_z\eta\rangle\\
&+\operatorname{Re}\langle C_y\eta,[S_y,b]A_z\eta\rangle.
\end{aligned}
\tag{22}
$$

Since $|y|\le r$ on the transition,

$$
\|\sqrt b\,C_y\|\le C_\rho,
\qquad
\left\|\frac{|C_y|\,|\nabla_y b|}{\sqrt b}\right\|
\le C_\rho R_0^{-1}.
\tag{23}
$$

Thus the absolute value of (22) is bounded by $C_\rho E_y^{1/2}Z+C_\rho R_0^{-1}MZ$. The same calculation with $T_{\rm sp},C_s,\beta$ is valid because $A_z$ commutes with the spectator sector. The moving floor supplies the decisive factor

$$
\left\|\frac{\beta C_s}{\sqrt b}\right\|
\le C_\rho\delta,
\qquad
\left\|\frac{|C_s|\,|\nabla_s\beta|}{\sqrt b}\right\|
\le C_\rho\delta^2R_0^{-1},
\tag{24}
$$

using $\delta|s|\le R_c$. Consequently the spectator cross costs at most $C_\rho\delta E_{\rm sp}^{1/2}Z+C_\rho R_0^{-1}MZ$. Young's inequality absorbs all $Z$ cross terms into a fixed part of the negative square in (21), leaving $C_\rho E_y+C_\rho\delta^2E_{\rm sp}+C_\rho R_0^{-2}M^2$.

It remains to treat the Clifford commutator in (20). This is the point at which the actual sourced equation is useful:

$$
[D_z,h]=[T,h]-[S_y+T_{\rm sp},h].
\tag{25}
$$

In the expectation of $[T,h]$, the $q\eta\Gamma$ part of (17) cancels exactly because $h$ and right multiplication by $\Gamma$ commute and are self-adjoint. Also $\|h\|\le C_\rho/R_0$. Therefore

$$
\left|\langle\eta,[D_z,h]\eta\rangle\right|
\le \frac{C_\rho}{R_0}
\bigl(\|g\|+E_y^{1/2}+E_{\rm sp}^{1/2}\bigr)M.
\tag{26}
$$

Use Young's inequality with spectator parameter $\delta^2$. This gives the same energy costs as (19) and the additional $C_\rho\delta^{-2}R_0^{-2}M^2$ remainder.

Finally, the physical contraction differs from (20) by $-\operatorname{Re}\langle g,J_{\rm rad}\eta\rangle$. Directly from (15)--(16),

$$
\|J_{\rm rad}\eta\|
\le C_\rho Z+C_\rho R_0^{-1}M.
\tag{27}
$$

Another fixed part of the negative square absorbs this source pairing at the cost $C_\rho\|g\|^2+C_\rho R_0^{-2}M^2$. Averaging the fixed-charge estimates proves (19). Only the normalized sixteen-charge average is used, so no number-of-label or number-of-coordinate factor has been introduced.

The formulas extend from compact cores to canonical form vectors satisfying (17). The only differentiated coordinate in $Z$ and $J_{\rm rad}$ is free, and its kinetic energy is a summand of the canonical form. The closed estimate therefore needs no outer spatial moment and no derivative of $g$.

For a constant floor, the same proof has no spectator term. More precisely, if $\theta=\sup_{\operatorname{supp}b}|y|/r$, then for every $\epsilon>0$ it gives

$$
\mathcal J_{\rm rad}
\le-c_\kappa Z^2+C_\rho(\theta^2+\epsilon)E_y
+C_\rho(1+\epsilon^{-1})R_0^{-2}M^2
+C_\rho\|g\|_{\rm rms}^2.
\tag{28}
$$

The relative-radius improvement in (28) is conditional on that geometry; the actual scalar partition by itself does not impose a small $\theta$.

## Angular residual and actual suffix

The Ward identity does not give an automatic analogue of (19) for the second tensor in (9). Even in a common canonical coordinate model with constant stopped projectors $P_j$, set

$$
C_j=c_\alpha(P_jx),\qquad
S_j=\text{the charge on those interacting factors},\qquad
h_j=a_jc_\alpha(da_j)=c_\alpha(db_j),\quad b_j=a_j^2/2.
\tag{29}
$$

Where $\{S_j,C_j\}=2\kappa A_j$, the exact algebra is

$$
\{h_j,\{S_j,C_j\}\}
=[S_j,[C_j,h_j]]+\{C_j,\{S_j,h_j\}\}.
\tag{30}
$$

The first term permits a charge pairing against the actual coefficient. The second retains a directional derivative. If $b_j$ is invariant under the gauge action of the stopped factors, its exact partial Ward identity is

$$
\begin{aligned}
\{S_j,h_j\}
&=2\kappa A_{P_j\nabla b_j}+R_{{\rm mix},j},\\
R_{{\rm mix},j}
&=-i\sum_{\mu\in\operatorname{ran}P_j,\ \nu\notin\operatorname{ran}P_j}
c_\alpha^\mu c_\alpha^\nu\partial_{\mu\nu}b_j.
\end{aligned}
\tag{31}
$$

The mixed Hessian is multiplication; the preceding directional derivative is not. Its Hamiltonian principal symbol contains the scalar symmetric tensor formed from $P_jx$ and $P_j\nabla b_j$. Sixteen-charge averaging preserves this tensor. Replacing a full-gradient Clifford multiplier by its stopped projection would remove the mixed Hessian but would change the current and would still leave this directional derivative.

There is an additional geometric distinction in the real forest. The radial term in (9) has field $f_0-\bar f$. The theorem above applies when this difference is the released free-center field, with the other fields common. Future stopping choices can change the spectator fields as well. A core branch retains the entire selected interacting child, whereas an exterior branch carries its actual descendant stopping construction. These differences are part of $f_0-\bar f$ and cannot be silently replaced by $z$.

More fundamentally, the actual fast maps are contractions and the actual future observable is the suffix compression, not an assigned scalar field. In the notation of the preceding note, the primitive quantity remains exactly

$$
-\frac{2q}{16}\lim_{\epsilon\downarrow0}
\sum_{k,\alpha}\operatorname{Im}\left\langle
U_{k,\alpha}\eta_{k+1}\Gamma_\alpha,
H_k^*A_\epsilon H_k\eta_{k+1}\right\rangle,
\qquad
U_k=W_k^{\rm loc}-K_k^{\rm loc}.
\tag{32}
$$

The already proved nonisometric compatibility remainder is separate and controlled. Equation (32) retains all core, fast, diagonal, and future suffix contributions. Neither the scalar isometry computation nor the radial theorem identifies $H_k^*A_\epsilon H_k$ with a canonical dilation; that transfer still requires a quantitative argument.

The new mechanism is thus a charge-energy estimate for the radial redistribution, including the actual moving-floor differential, and an exact reason why the same Ward manipulation does not settle the angular term. A full result would have to transfer (19) through the original fast/suffix maps and control the different-label angular tensor or combine it with a further coercive current. No bound on the full $\mathcal J_B^{\rm stop}$, macroscopic-child theorem, or decision of the finite-mass point-spectrum question is claimed here.
