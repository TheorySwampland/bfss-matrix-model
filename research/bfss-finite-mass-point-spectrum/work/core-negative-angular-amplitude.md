# Vacuum concentration of the actual angular defect

## Result

On the established negative-endpoint branch, the complete actual raw response is asymptotically a vacuum vector for all sixteen selected canonical modes:

$$
\boxed{
\|\beta_i k_\alpha\|\longrightarrow0,
\qquad
\|(1-P_0)\zeta k_\alpha\|\longrightarrow0
\quad(1\le i,\alpha\le16).
}
\tag{1}
$$

The scalar cutoff and localized meaning of the annihilators in (1) are specified below. This strengthens the occupation cutoff in the [scaled-defect theorem](core-negative-scaled-defect.md) to occupation zero. All unselected fermion modes remain present. The proof uses the actual covariant gradient, the moving vacuum and the complete physical raw operator.

Consequently the mean and all $135$ trace-free angular responses have asymptotically exactly one selected occupation. The mean response alone detects the whole actual excess. If $H_F\ge cI$ on the carrying good-CAR region, with $0<c\le1$, then

$$
\boxed{
\frac c{16}\mathfrak E_h-o(1)
\le\|\overline X\|^2
\le\frac{2-c}{16}\mathfrak E_h+o(1).
}
\tag{2}
$$

Thus $\mathfrak E_h\to0$ is equivalent to $\overline X\to0$. This is an actual response estimate, rather than a lower bound on the unrestricted Fock space. It does not prove either limit. The surviving vacuum amplitude may still have angular and unselected-fermion dependence at diverging physical Hamiltonian energy.

These sixty-fifth-batch derivations are pending independent review. They use the original global physical realization or its native full Dirichlet realization and impose no positive lower bound on the observation norm.

## Actual interface

Use the accepted notation of the [excess-coupling theorem](core-negative-excess-coupling.md) and the scaled-defect theorem:

$$
\begin{gathered}
d=N^2-1,\quad h=d^{-1},\quad s=\sqrt{d/N},\quad
\mathsf A=L/h,\quad S_\alpha=Q_\alpha/\sqrt h,\\
t=g u,\quad
u\in\operatorname{Ran}\mathbf1_{[0,\varepsilon]}(L),\quad
\|u\|=1,\quad\varepsilon\le C_0h^{5/3},\\
P_\alpha=c(B_\alpha),\quad B_\alpha=B_y e_\alpha^{\rm ext},\quad
R_\alpha=c(E_y e_\alpha^{\rm ext}),\quad
e_\alpha=R_\alpha/x=c(U_\alpha),\\
U_\alpha=E_y e_\alpha^{\rm ext}/x,\quad
W_\alpha=c(E(\nabla U)e_\alpha^{\rm ext}),\quad
\nu_o=\sqrt{2U},\quad\nu_d=\nu_o/x,\quad a=3\nu_d^2,\\
K_\alpha^\perp=K_\alpha+iaR_\alpha,\quad
k_\alpha=K_\alpha^\perp t,\quad
K_\alpha^\perp=-h\sum_j C_{\alpha j}\partial_j+D_\alpha,\\
C_{\alpha j}=c(DB_\alpha e_j)=\partial_jP_\alpha,
\qquad D_\alpha=-iW_\alpha+iaR_\alpha.
\end{gathered}
\tag{3}
$$

The coordinate label $j$ ranges over $9d$ directions; $e_j$ in a derivative is a coordinate basis vector, not the radial Clifford multiplier $e_\alpha$. The last line of (3) is the complete physical identity from the [physical-gradient transfer](core-diffuse-physical-gradient-transfer.md), which already includes the Gauss cancellation in its derivation.

All actual observations and buffers lie in fixed compact balanced annuli. There $x$ and $\nu_o$ are bounded above and below, $s\|\mathcal A_y\|\le M$, and the scalar observation has $|\nabla g|\le Cs$. No second derivative of $g$ is assumed. The accepted input is

$$
\begin{gathered}
t_0=P_0\varphi t,\quad
\|t-t_0\|_{\mathcal H_{\mathsf A}}=o(1),\quad
q_{\mathsf A}[t]+q_{\mathsf A}[t_0]=o(1),\\
\|k_\alpha\|\le C,\quad
\|k_\alpha\|_{\mathcal H_{\mathsf A}'}\to0,\quad
K_\alpha^\perp:\mathcal H_{\mathsf A}\longrightarrow L^2
\text{ uniformly bounded},\\
\mathbf F=(g h\partial_j u)_j,
\qquad\|\mathbf F\|_{\mathcal H_{\rm cov}}\le C.
\end{gathered}
\tag{4}
$$

The last form is the positive covariant tensor form supplied by the full sixteen-charge trace. It is not a physical square identity for each separate coordinate component. The actual raw response remains the one in (3).

Let $\beta_i=c(z_i)$ be the sixteen canonical annihilators on the good-CAR region, $P_0$ their common vacuum projection and

$$
N_F=\sum_{i=1}^{16}\beta_i^*\beta_i,
\qquad\Pi_r=\mathbf1_{\{r\}}(N_F).
\tag{5}
$$

Choose $\zeta=1$ near $\operatorname{supp}\varphi$, supported inside a slightly larger good-CAR region, and a further buffer equal to one near $\operatorname{supp}\zeta$. These localized annihilators, their adjoints and $\Pi_r$ are uniformly bounded on the native form space and its dual. The accepted first-derivative bounds are

$$
\|DB_\alpha\|_{\rm op}+\|DU_i\|_{\rm op}
+\|Dz_i\|_{\rm op}\le C.
\tag{6}
$$

The canonical coefficients are finite scalar combinations of $e_i$ and $P_i$, with bounded coefficients and full scalar gradients. This follows from the fixed positive gap of $H_F$ and the bounded Fréchet derivative of its inverse square root. Locality and (4) give
$k_\alpha=K_\alpha^\perp t_0+o_{L^2}(1)$ and $(1-\zeta)k_\alpha=o_{L^2}(1)$.

## A scalar directional transfer

For one of the two real one-particle frames $f_i=U_i$ or $f_i=B_i$, put

$$
v_{i\alpha,j}=2\langle f_i,DB_\alpha e_j\rangle,
\qquad v_{i\alpha}=2(DB_\alpha)^{\mathsf T}f_i.
\tag{7}
$$

Both the vector and its full Jacobian have uniform bounds:

$$
\boxed{|v_{i\alpha}|+\|Dv_{i\alpha}\|_{\rm op}\le C.}
\tag{8}
$$

To see the second bound without an entrywise dimension loss, represent each spin component of $f_i$ by its color matrix. The balanced condition implies $\|y_j\|_{\rm op}\le C/s$. Hence every color-matrix component of $U_i$ has operator norm at most $C/s$. The same holds for $B_i$, whose components are fixed sums of $s[y_j,y_l]$. For arbitrary coordinate directions $\xi,\eta$, cyclicity of the color trace therefore gives

$$
|\langle f_i,D^2B_\alpha[\xi,\eta]\rangle|
\le Cs\max_\sigma\|(f_i)_\sigma\|_{\rm op}|\xi||\eta|
\le C|\xi||\eta|.
\tag{9}
$$

Only nine spatial and sixteen spin slots occur in this estimate. Differentiating (7) and using (6) proves (8). Bounded finite scalar combinations give the same conclusion for a canonical frame $z_i$ when needed.

For a real covariant scalar row $v$ satisfying (8), define $M_v\mathbf f=\sum_jv_jf_j$. This maps the tensor representation to the physical representation. The exact charge product rule is

$$
S_\beta M_v\mathbf f
=M_vS_\beta^{\rm cov}\mathbf f
-i\sqrt h\sum_{l,j}c(E_l e_\beta^{\rm ext})
(\partial_l v_j)f_j.
\tag{10}
$$

The last operator has norm at most
$C\sqrt h\sqrt{9d}\,\|Dv\|_{\rm op}\le C$.
The traced covariant form controls each fixed charge term in (10), so

$$
\|M_v\mathbf f\|_{\mathcal H_{\mathsf A}}
\le C\|\mathbf f\|_{\mathcal H_{\rm cov}}.
\tag{11}
$$

An enclosing scalar cutoff adds a rank-one Jacobian term $v\otimes\nabla\chi$. Its contribution in (10) is bounded directly by $C\sqrt h\,|v|\,|\nabla\chi|=O(h^{1/4})$, rather than by the coarse $\sqrt{9d}$ row bound. Thus (11) also holds for the buffered native operators.

In particular the actual derivative has the decomposition

$$
h v\cdot\nabla t=M_v\mathbf F+h(v\cdot\nabla g)u,
\qquad
\|M_v\mathbf F\|_{\mathcal H_{\mathsf A}}\le C,
\qquad
\|h(v\cdot\nabla g)u\|\le Chs=O(h^{3/4}).
\tag{12}
$$

The last error is used only in $L^2$. There is no requirement that it have bounded form energy.

## The moving-frame connection multiplier

For the same two choices of $f_i$, define the complete even Clifford multiplier

$$
\mathcal C_{i\alpha}
=h\sum_j c(DB_\alpha e_j)c(Df_i e_j).
\tag{13}
$$

It is uniformly bounded on the native form space:

$$
\boxed{
\|\mathcal C_{i\alpha}\psi\|_{\mathcal H_{\mathsf A}}
\le C\|\psi\|_{\mathcal H_{\mathsf A}}.
}
\tag{14}
$$

Here is a proof retaining the CAR scalar term. Set $A=DB_\alpha$, $F=Df_i$, $L_j=c(Ae_j)$ and $V_j=c(Fe_j)$. Their Clifford row and column norms are $O(\sqrt d)$. Consequently $\|\mathcal C_{i\alpha}\|\le C$. Its quadratic Clifford part has one-particle matrix proportional to $h(AF^{\mathsf T}-FA^{\mathsf T})$, whose operator norm is $O(h)$.

Differentiate (13) and reorder the second product by CAR. As a complete coordinate column this gives

$$
\begin{aligned}
(\partial_l\mathcal C_{i\alpha})_l
={}&h\operatorname{Hess}_{\rm Cl}(P_\alpha)(V_j)_j
-h\operatorname{Hess}_{\rm Cl}(c(f_i))(L_j)_j
+2h(\Gamma_l)_lI,\\
\Gamma_l={}&\sum_j
\langle DB_\alpha e_j,D^2f_i[e_l,e_j]\rangle.
\end{aligned}
\tag{15}
$$

The potential Clifford Hessian matrix has accepted operator bound $C\sqrt d$. For $f_i=U_i$, write $n=y/x$ and $\kappa_j=c(E_j e_i^{\rm ext})$. Its exact Clifford Hessian matrix is

$$
x^{-2}\{-n\otimes\kappa-\kappa\otimes n
+e_i(3nn^{\mathsf T}-I)\},
\tag{16}
$$

also of norm $O(\sqrt d)$. Thus the first two terms in (15) are bounded columns.

For every coordinate direction $\xi$, the scalar term obeys

$$
|\Gamma\cdot\xi|
\le\|DB_\alpha(y)\|_{\rm HS}
\|D^2f_i(y)[\xi,\cdot]\|_{\rm HS}.
\tag{17}
$$

For $f_i=B_i$, the two factors are $4\sqrt d\,x$ and $4\sqrt d\,|\xi|$, by the potential Jacobian identity and quadratic homogeneity. For $f_i=U_i$, its explicit radial Hessian gives the second factor at most $C\sqrt d\,|\xi|$. Multiplication by $h$ in either case gives a bounded scalar column. No symmetry or vanishing of a cross-spin trace has been assumed. We have proved

$$
\|\mathcal C_{i\alpha}\|
+\|(\partial_l\mathcal C_{i\alpha})_l\|_{\rm col}\le C.
\tag{18}
$$

Expand $[S_\beta,\mathcal C_{i\alpha}]$. The derivative of the multiplier is bounded by the product of $\sqrt h$ times the Clifford row of length $9d$ with the column in (18), and is therefore $O(1)$. The principal part uses the $O(h)$ one-particle matrix of the quadratic Clifford multiplier; its coefficient row is $O(\sqrt h)$ before division by $\sqrt h$, and is bounded by $C\|h\nabla\psi\|$. Finally $[P_\beta,\mathcal C_{i\alpha}]/\sqrt h=O(\sqrt h)$. The local kinetic estimate gives

$$
\|[S_\beta,\mathcal C_{i\alpha}]\psi\|
\le C\bigl(\|\psi\|+\sqrt h\sqrt{q_{\mathsf A}[\psi]}\bigr).
\tag{19}
$$

This proves (14) from the charge form. These contractions are gauge invariant and preserve physicality. A buffered extension is handled by the exact scalar product rule $[S_\beta,\chi]$, then by closure from the compact physical core. One does not apply the coarse Clifford row estimate to the derivative of a scalar buffer.

## Actual anticommutator tightness

Let $E_i=c(f_i)$ for either real frame. Since $K_\alpha^\perp$ has the complete expression (3), its exact anticommutator on the actual observation is

$$
\{E_i,K_\alpha^\perp\}t
=-h v_{i\alpha}\cdot\nabla t
-\mathcal C_{i\alpha}t
+\{E_i,D_\alpha\}t.
\tag{20}
$$

The last multiplier is scalar. It and its full first derivative are bounded: use (6), the accepted bounds for $\nabla U$ and $\operatorname{Hess}U$, and the scalar derivatives of $a$. It is consequently a uniform native form multiplier. Equations (12), (14) and (20) prove

$$
\{E_i,K_\alpha^\perp\}t=r_{i\alpha,h}+o_{L^2}(1),
\qquad
\|r_{i\alpha,h}\|_{\mathcal H_{\mathsf A}}\le C.
\tag{21}
$$

Each localized canonical annihilator is a finite sum $\beta_i=\sum_m m_{im}E_m$ of these two frame types. Its scalar coefficients have bounded first derivatives on the carrying patch; an enclosing cutoff can have gradient $Cs$. The exact product rule is

$$
\{mE,K_\alpha^\perp\}
=m\{E,K_\alpha^\perp\}+[K_\alpha^\perp,m]E,
\qquad
[K_\alpha^\perp,m]=-h\,c(DB_\alpha\nabla m).
\tag{22}
$$

The last multiplier is $O(h)$ for a canonical coefficient and at most $O(hs)=o(1)$ for an extension cutoff. It need not be form-bounded in this use. The scalar coefficient itself is a uniform form multiplier. Thus (21) holds with $E_i$ replaced by $\beta_i$.

The actual vacuum approximation gives $\|\beta_i t\|_{\mathcal H_{\mathsf A}}=o(1)$. Hence the bounded map in (4) gives $K_\alpha^\perp\beta_i t=o_{L^2}(1)$. Using the anticommutator identity,

$$
\beta_i k_\alpha=\widetilde r_{i\alpha,h}+o_{L^2}(1),
\qquad
\|\widetilde r_{i\alpha,h}\|_{\mathcal H_{\mathsf A}}\le C.
\tag{23}
$$

Meanwhile the dual multiplier bound and (4) imply
$\|\beta_i k_\alpha\|_{\mathcal H_{\mathsf A}'}\to0$.
Pair this with (23):

$$
\|\beta_i k_\alpha\|^2
=\langle\beta_i k_\alpha,\widetilde r_{i\alpha,h}\rangle+o(1)
\longrightarrow0.
\tag{24}
$$

This is a native form-dual argument. It neither asserts a bounded form energy for $k_\alpha$ nor commutes a covariant spectral projection with a physical one. Finally $N_F\ge1-P_0$ and the finite CAR identity yield (1).

## The whole angular response in one occupation

Set $\widetilde k_\alpha=P_0\zeta k_\alpha$. Equation (1) gives
$k_\alpha-\widetilde k_\alpha=o_{L^2}(1)$.
The accepted strong physical coupling is

$$
X_{\alpha\beta}
=-\frac{i\kappa}{2}
(e_\alpha k_\beta+e_\beta k_\alpha)+o_{L^2}(1),
\qquad \kappa=\nu_d^{-1}.
\tag{25}
$$

Each $e_\alpha$ lies in the real span of the selected annihilation and creation modes, so $e_\alpha P_0$ has exactly one selected occupation. Therefore

$$
\boxed{
\|(1-\Pi_1)\zeta X_{\alpha\beta}\|\to0.
}
\tag{26}
$$

Every fixed mean or trace-free response has the same property. The conclusion retains its complete unselected Fock amplitude. All bounded physical spectral pairings of the raw response can also be replaced by those of $\widetilde k_\alpha$, simply by norm closeness. In particular all the nonnegative occupation measures from the scaled-defect theorem other than occupation zero have vanishing total mass. The accepted radial profile remains a representative of this one surviving vacuum amplitude.

There is a further quantitative use of the sixteen-charge structure. Write $V_i=B_i/\nu_o$, $M_{ij}=\langle U_i,V_j\rangle$, and

$$
a_i=e_i-iP_i/\nu_o,
\qquad H_F=I+iM,
\qquad \{a_i,a_j^*\}=4(H_F)_{ij}.
\tag{27}
$$

Here $M$ is real skew-symmetric. The common vacuum of the $a_i$ is $P_0$, so

$$
P_0e_i e_jP_0=(H_F)_{ij}P_0.
\tag{28}
$$

On the good-CAR region $cI\le H_F\le(2-c)I$, because the eigenvalues of $iM$ occur in opposite pairs. Put $b_i=\kappa\widetilde k_i$. Then (25) and (28) give the actual mean formula

$$
\|\overline X\|^2
=\frac1{256}\int\sum_{i,j}
\langle b_i(y),(H_F(y))_{ij}b_j(y)\rangle\,dy+o(1),
\qquad
\overline X=\frac1{16}\sum_iX_{ii}.
\tag{29}
$$

The excess-coupling theorem gives $\sum_i\|b_i\|^2=16\mathfrak E_h+o(1)$, proving (2). In particular the mean cannot vanish while a positive trace-free excess remains. The previously established positive decomposition is

$$
\mathfrak E_h
=\|\overline X\|^2
+\frac1{144}\sum_{i,j}
\|X_{ij}-\delta_{ij}\overline X\|^2+o(1).
\tag{30}
$$

Thus its trace-free term is at least
$[1-(2-c)/16]\mathfrak E_h-o(1)$.
The imaginary antisymmetric response pairings entering (29) are retained; no individual occupation-wise spin isotropy has been assumed.

## A uniform high-occupation charge reduction

An additional local identity explains why the discarded high-occupation charge equations supply no leading new constraint. For any supported physical vacuum form vector $\psi=P_0\psi$, differentiate $\beta_i\psi=0$ and put

$$
v_{i\alpha,j}=\{\beta_i,C_{\alpha j}\},
\qquad A_{li,j}=\{\beta_l,\partial_j\beta_i\}.
$$

These complete scalar coordinate columns are bounded by (6). A direct application of two annihilators to (3) gives

$$
\beta_l\beta_iK_\alpha^\perp\psi
=h\,c\left(
Dz_l[v_{i\alpha}]-Dz_i[v_{l\alpha}]
+DB_\alpha[A_{li}]
\right)\psi.
\tag{31}
$$

The Clifford-linear zero-order term is killed by the two annihilators. Since the right side of (31) is bounded by $Ch\|\psi\|$, the CAR identity
$\sum_{i<l}\|\beta_l\beta_i f\|^2=\langle f,\binom{N_F}{2}f\rangle$
implies $\|\Pi_{\ge2}K_\alpha^\perp\psi\|\le Ch\|\psi\|$.
Replacing $DB_\alpha$ by the constant isometric charge coefficient $E_\alpha$ proves similarly

$$
\|\Pi_{\ge2}Q_\alpha\psi\|\le Ch\|\psi\|,
\qquad
0\le q_L[\psi]
-\frac1{16}\sum_\alpha
\bigl(\|\Pi_0Q_\alpha\psi\|^2+\|\Pi_1Q_\alpha\psi\|^2\bigr)
\le Ch^2\|\psi\|^2.
\tag{32}
$$

At the native $L/h$ scale the final error is $O(h)$. Thus the actual equations $Q_\alpha t_0=o(\sqrt h)$ contain their remaining leading information in occupations zero and one. Equation (32) is a positive form reduction, not a strict gap estimate.

## Remaining amplitude

The new theorem removes all selected nonvacuum mass from the raw defect and makes its mean angular response a quantitative test for the complete excess. It still leaves the actual zero-occupation amplitude. Put $D_j^{\rm vac}=P_0\partial_j$ and let $\pi_\perp$ be the inactive one-particle projection. The exact projected expression on $t_0$ is

$$
\begin{aligned}
P_0K_\alpha^\perp t_0
={}&-h\sum_jc(\pi_\perp DB_\alpha e_j)D_j^{\rm vac}t_0
-i c(\pi_\perp E(\nabla U)e_\alpha^{\rm ext})t_0
+\Gamma_\alpha t_0,\\
\Gamma_\alpha
={}&-h\sum_jP_0C_{\alpha j}(\partial_jP_0)P_0.
\end{aligned}
\tag{33}
$$

The original projected charge has its corresponding connection
$-ih\sum_jP_0c(E_j e_\alpha^{\rm ext})(\partial_jP_0)P_0$.
Neither connection is deleted or asserted to be small in (33).

One component of the frozen principal symbol does satisfy a bounded comparison. With $\mathcal A_\perp=\pi_\perp\mathcal A_y\pi_\perp$ and $Z_\alpha(\xi)=\pi_\perp E(\xi)e_\alpha^{\rm ext}$, the real Clifford norm identity gives

$$
\sum_\alpha\|c(s\mathcal A_\perp Z_\alpha(\xi))\psi\|^2
\le C\sum_\alpha\|c(Z_\alpha(\xi))\psi\|^2.
\tag{34}
$$

The full decomposition $DB_\alpha=-s\mathcal A_yE_\alpha+sG_y\otimes e_\alpha^{\rm ext}$ also contains its active-to-inactive part and the Gauss term. Turning (34) into an actual norm estimate requires controlling these contributions, the force and the covariant curvature. Their natural bounds do not vanish when the remaining fermion modes are unrestricted. No such coercive estimate is supplied here.

Accordingly, neither the vacuum raw mass nor $\mathfrak E_h$ is proved to vanish. The new equivalent target is the actual mean response $\overline X$, with its radial concentration and all previously established physical spectral bounds retained. A formal occupation cost or a frozen-symbol inequality does not resolve this target.

## Provenance

The new results are the directional transfer (7)--(12), moving-frame multiplier theorem (13)--(19), actual anticommutator and vacuum concentration (20)--(24), one-occupation angular response and mean detection (25)--(30), and the uniform charge reduction (31)--(32). The two existing helpers supplied the directional and Clifford connection calculations. Their finite zero-occupation check (33)--(34) is recorded only as an unresolved covariant-coercivity boundary. Accepted earlier proofs were used as inputs without an independent audit. No external source, search snippet, download, numerical research calculation, other research unit, local or linked partner derivation, additional helper, old-note edit, index edit, git action or forum action was used.

## Sixty-sixth-batch continuation

The sixty-sixth-batch [vacuum equation](core-negative-vacuum-equation.md) proves the remaining moving-vacuum connection is $O(h)$ by finite CAR contraction and expresses the actual response as a compressed physical commutator, with exact radial and antisymmetric equations. Its strong norm decay remains open.
