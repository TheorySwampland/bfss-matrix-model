# Weighted escape through the stopped forest

## Result and scope

The actual corrected escape form can be reduced to a growing *charge* current with an error bounded uniformly in the escape truncation. Its canonical part has a corresponding uniform lower bound by radius-weighted free energy minus radius-weighted stopped energy. The mixed derivative of the radius is controlled by stopped charges, without estimating an ordinary interacting gradient.

Let $\eta=\mathfrak F\Psi$ be the unchanged actual forest coefficient, $M=\|\Psi\|$, and

$$
(T_\alpha+B_\alpha)\eta=q\eta\Gamma_\alpha+s_\alpha,
\qquad
\Omega^2=R^2+|y|^2+|z|^2.
\tag{1}
$$

Here $y$ comprises every stopped interacting coordinate and $z$ every terminal free center. Put

$$
h_L(\Omega)=\frac{L\Omega}{L+\Omega},
\qquad L\ge R,
\qquad
F=-i(z\cdot\partial_z+d_z/2),
\qquad A_L^0=\tfrac12\{h_L,F\}.
\tag{2}
$$

All objects are diagonal over the original terminal products. The functions $h_L$ increase to $\Omega$ as $L\to\infty$. For any canonical vector $u$, define

$$
E_s^L[u]=\frac1{16}\sum_\alpha\|\sqrt{h_L}S_\alpha u\|^2,
\qquad
E_f^L[u]=\frac1{16}\sum_\alpha\|\sqrt{h_L}D_\alpha u\|^2,
\tag{3}
$$

where $T_\alpha=S_\alpha+D_\alpha$ is the original stopped/free decomposition. These are weighted charge energies, not ordinary interacting kinetic energies.

Take the fixed smooth canonical energy filter $P=f(H_{\rm can})$ from [Forest conjugate form](forest-conjugate-form.md), and write $v=P\eta$. The new conclusions, with constants independent of $L$, are

$$
\boxed{
\begin{aligned}
\mathfrak b_L[\eta]
&=2J_B(A_L^0;\eta)+O_{N,R,E_*}(M^2),\\
\mathfrak m_T(v;A_L^0)
&\ge2E_f^L[v]-C E_s^L[v]
-C_N\bigl(E_{\rm can}[v]+\|v\|^2\bigr),\\
\left|E_s^L[\eta]+E_f^L[\eta]
-q^2\|\sqrt{h_L}\eta\|^2\right|
&\le C_{N,R,E_*}M^2.
\end{aligned}
}
\tag{4}
$$

The correction form $\mathfrak b_L$ is the one in equation (24) of the conjugate-form note, interpreted by the spatial exhaustion specified below. Its current is

$$
J_B(A;\eta)
=-\frac{2q}{16}\sum_\alpha
\operatorname{Im}\langle B_\alpha\eta\Gamma_\alpha,A\eta\rangle.
\tag{5}
$$

For each fixed $L$, (5) is an ordinary weighted pairing. No moment of $\eta$ is presumed. The constants in the first line of (4) need not be small; their finiteness uniformly in $L$ is what a first-moment argument needs.

The actual local diagonal is absorbable into $\epsilon E_f^L[\eta]+C_{N,R,\epsilon}M^2$, while the copied-discard current is uniformly finite. The forward continuation below closes the original primitive angular current: for every $\theta>0$, suitable polynomial auxiliary parameters and a polynomial floor give $|\mathcal J_{{\rm ang},k}^L|\le\theta q^2\|\sqrt{h_L}\eta\|^2+K_{N,\theta}E_{{\rm stop},k}^{\eta,L}+C_{N,R,q,\theta}M^2$, uniformly in $L$. This includes the actual map/cut cancellation, later Clifford transport, and canonical coefficient replacement. The weighted radial and ancestor/spectator assembly into the complete correction $B$, and the condition $\sup_LE_s^L[\eta]<\infty$, remain open.

This is a forty-third-batch forward derivation, pending independent review. The entry was reread in full. The [completed unweighted angular theorem](stopped-free-principal-current.md) and [stopped-current assembly](stopped-current-assembly.md) are used at their published scope and are not audited. A focused helper supplied the weighted Ward/mixed calculation and the canonical radial-charge calculation. Only this new note is written; no numerical test or independent proof audit is added. The original spectral question remains unresolved.

## Domain and weighted filter

The accepted inputs are

$$
S_*:=\|\Omega^{5/2}s\|_{\rm rms}<\infty,
\qquad
\|\Omega^{p+1}B_\alpha\Omega^{-p}\|\le L_{N,p},
\qquad
\mathcal G_*:=R^{-3/2}S_*+L_{N,0}M.
\tag{6}
$$

The actual canonical source $g=s-B\eta$ therefore satisfies $\|\Omega g\|_{\rm rms}\le\mathcal G_*$. The accepted off-shell estimate, also with $f^2$ in place of $f$, gives

$$
\|\Omega(1-P^j)\eta\|
+E_{\rm can}[\Omega(1-P^j)\eta]^{1/2}
\le C_f\mathcal G_*\qquad(j=1,2).
\tag{7}
$$

The weight in (2) obeys

$$
0<h_L\le\min\{L,\Omega\},
\qquad |dh_L|\le1,
\qquad |D^j h_L|\le C_j\Omega^{1-j},
\qquad \Omega h_L'\le h_L.
\tag{8}
$$

The vector field $h_Lz$ grows linearly for fixed $L$, so its energy-filtered observable is not declared bounded. Instead, use a smooth radial cutoff $\chi(\Omega/K)$, equal to one below $K$ and zero above $2K$, and first set

$$
A_{L,K}^0=A_{\chi(\Omega/K)h_Lz},
\qquad A_{L,K}=P A_{L,K}^0P.
\tag{9}
$$

For fixed $L,K$, these are the bounded-energy observables admitted by the conjugate-form note. Their vector fields and divergences satisfy its uniform bounds $|a|\le C\Omega^2$ and $|\operatorname{div}a|\le C_N\Omega$, independently of $L,K$.

On a common core,

$$
C_L^0:=i[T_\alpha,A_L^0]
=\tfrac12\{h_L,D_\alpha\}
+\tfrac12\{c_\alpha(dh_L),F\}.
\tag{10}
$$

The derivative in the second term includes the stopped directions. It is a multiplier times a *free* derivative; no ordinary stopped derivative is required to bound (10). Thus

$$
\|\Omega^{-1}C_L^0P\|\le C_{f,N},
\qquad
\|\Omega^{-1}[P,A_L^0]P\|\le C_{f,N},
\tag{11}
$$

uniformly in $L$. The same estimates hold with the spatial cutoff in (9), uniformly in $K$.

For the first estimate, the coefficients of the free derivatives in $C_L^0$ are $O(\Omega)$ and its multiplication coefficients are $O_N(1)$ by (8); the free derivative of $P$ is bounded by the canonical tensor-sum energy. For the second, write $P=\varphi(T_\alpha)$ and use Duhamel's formula for $[e^{itT_\alpha},A_L^0]P$. The operator $e^{isT_\alpha}P$ retains bounded canonical energy, and the accepted weighted propagation bound controls $\Omega^{-1}e^{i(t-s)T_\alpha}\Omega$. Integrating the resulting polynomial-in-$t$ bound against the Schwartz Fourier transform of $\varphi$ proves (11). This differentiates neither $B$ nor the source.

For fixed $L$, removing $K$ in the charge forms is justified by the canonical graph norm and the ordinary free gradient. The extra terms from $d\chi$ are bounded by $C_NL$ times the free gradient on an escaping annulus and tend to zero. In the source pairings, use the uniform five-halves-weight estimates from the conjugate-form note. In (5), use $\Omega B\eta\in L^2$ and

$$
\|\Omega^{-1}A_L^0\eta\|
\le C_NL\bigl(E_f[\eta]^{1/2}+R^{-1}M\bigr).
\tag{12}
$$

Consequently all limits used here are defined at each fixed $L$ and independent of the spatial exhaustion. Uniformity in $L$ is supplied by the estimates, not by treating $A_L^0$ as a bounded operator.

## Exact correction-current reduction

For a bounded self-adjoint regularization $A$ as in (9), substitution of $T\eta=q\eta\Gamma+s-B\eta$ into the retained correction form gives the exact identity

$$
\boxed{
\begin{aligned}
\mathfrak b(A)[\eta]
={}&2J_B(A;\eta)
+\frac2{16}\sum_\alpha
\operatorname{Re}\langle B_\alpha\eta,i[T_\alpha,A]\eta\rangle\\
&-\frac2{16}\sum_\alpha
\operatorname{Im}\langle s_\alpha,[B_\alpha,A]\eta\rangle.
\end{aligned}
}
\tag{13}
$$

Indeed the $B^2A$ term cancels on substituting the forced equation in the first slot. In the second slot use $TA=AT+[T,A]$. The expectation of $BAB$ is real, the two $q$ terms give $2J_B$, and the two source terms combine into the displayed commutator. This argument takes place at bounded $A$ and does not apply an unbounded observable to $s$.

Equation (11), weighted boundedness of $P$, and $\|\Omega B\eta\|\le L_{N,0}M$ bound the middle line of (13) by $C_{f,N}L_{N,0}M^2$. The source term is bounded by

$$
C_{f,N}(L_{N,0}+L_{N,5/2})R^{-3/2}S_*M.
\tag{14}
$$

For (14), use $\|\Omega^{-5/2}A\|\le C_{f,N}R^{-1/2}$, $\|B\eta\|\le L_{N,0}M/R$, and
$\|\Omega^{-5/2}B\Omega^{5/2}\|\le L_{N,5/2}/R$, the latter following by taking the adjoint of the accepted positive-weight estimate. All constants are independent of $L,K$.

It remains to remove the energy filter from the charge current, while retaining the actual coefficient. The algebraic identity is

$$
P A_L^0P-A_L^0
=A_L^0(P^2-I)+[P,A_L^0]P.
\tag{15}
$$

From $h_L\le\Omega$ and (7),

$$
\|\Omega^{-1}A_L^0(P^2-I)\eta\|
\le C_{f,N}\mathcal G_*.
\tag{16}
$$

Only the free derivative of the off-shell vector is used in (16). Combining (11), (15), and (16) gives

$$
|J_B(PA_L^0P;\eta)-J_B(A_L^0;\eta)|
\le C_{f,N}qL_{N,0}M(\mathcal G_*+M),
\tag{17}
$$

uniformly in $L$. Equations (13)--(17), after the spatial exhaustion, prove the first line of (4). In particular, equation (25) of the conjugate-form note becomes

$$
\boxed{
\mathfrak m_T(v;A_L^0)+2J_B(A_L^0;\eta)
=O_{N,R,E_*}(M^2)
}
\tag{18}
$$

uniformly in $L$. This is an actual-range reduction to the original correction $B$ and the original coefficient $\eta$. No spectral projection of a child, covariant identification of different products, or Gram inversion is involved.

## Canonical weighted coercivity

Suppress $L$ temporarily, set $\kappa$ to the fixed kinetic normalization, and put

$$
a(\Omega)=\frac{h'(\Omega)}{\Omega}
=\frac{L^2}{\Omega(L+\Omega)^2},
\qquad F_y=-i(y\cdot\partial_y+d_y/2),
\qquad Z_a=\|\sqrt a\,Fv\|.
\tag{19}
$$

The original stopped radial-charge relation is

$$
\{S_\alpha,c_\alpha(y)\}=2\kappa F_y.
\tag{20}
$$

Since $H_{\rm can}=H_y+H_z$, $i[H,F]=2H_z$ and $i[H,h]=2\kappa V_h$, where $V_h=\tfrac12\{a,F_y+F\}$. Therefore the exact core form is

$$
\mathfrak m_T(v;A_h)
=\langle v,\{h,H_z\}v\rangle
+\kappa\langle v,\{V_h,F\}v\rangle.
\tag{21}
$$

The first term is

$$
2E_f^L[v]
+\frac2{16}\sum_\alpha
\operatorname{Re}\langle D_\alpha v,[D_\alpha,h]v\rangle.
\tag{22}
$$

Its second summand has absolute value at most $C E_{\rm can}[v]^{1/2}\|v\|$, because $|dh|\le1$.

Expanding the second term in (21) gives

$$
\kappa\langle v,\{V_h,F\}v\rangle
=2\kappa Z_a^2+2\kappa\operatorname{Re}\langle F_yv,aFv\rangle+\mathcal R_0,
\tag{23}
$$

where

$$
|\mathcal R_0|
\le\kappa\left\|\frac{x\cdot\nabla a}{\sqrt a}v\right\|Z_a
\le3\kappa\|\Omega^{-1/2}v\|Z_a,
\qquad x=(y,z).
\tag{24}
$$

The mixed term is reduced with (20). Writing $C_y=c_\alpha(y)$, the exact identity, including its coefficient derivative, is

$$
\boxed{
\begin{aligned}
2\kappa\operatorname{Re}\langle F_yv,aFv\rangle
={}&2\operatorname{Re}\langle S_\alpha v,aC_yFv\rangle\\
&+\operatorname{Re}\langle C_yv,[S_\alpha,a]Fv\rangle
+\operatorname{Re}\langle[F,a]C_yv,S_\alpha v\rangle.
\end{aligned}
}
\tag{25}
$$

To obtain (25), expand $\{S,C_y\}$ in its first slot, move $S$ in one summand, and then move $F$ back across $aC_y$. The last term records that final product rule; it is not discarded.

The coefficient bounds needed for (25) are

$$
a|y|^2\le h,
\qquad
\frac{|C_y|\,|c_y(da)|}{\sqrt a}\le C\Omega^{-1/2},
\qquad
|(z\cdot\nabla_z a)C_y|\le C.
\tag{26}
$$

They follow from $\Omega h'\le h$, $|\Omega a'|\le3a$, and $|C_y|=\sqrt\kappa|y|$. The first two terms on the right of (25) are thus bounded by
$C(E_s^L[v])^{1/2}Z_a+C\|\Omega^{-1/2}v\|Z_a$.
The last is bounded by $C E_{\rm can}[v]^{1/2}\|v\|$. Absorbing the terms linear in $Z_a$ into part of $2\kappa Z_a^2$ proves

$$
\boxed{
\mathfrak m_T(v;A_L^0)
\ge2E_f^L[v]+\kappa Z_a^2
-C E_s^L[v]
-C\|\Omega^{-1/2}v\|^2
-C E_{\rm can}[v]^{1/2}\|v\|.
}
\tag{27}
$$

This proves the second line of (4). No norm of $\nabla_yv$ occurs. For each fixed $L$, the terms after (25) are continuous on the canonical charge graph: $h$ is bounded, the free derivative is controlled, and the displayed coefficients are bounded relative to that graph. Hence the core identity and inequality extend to the actual bounded-energy vector $v$. The bounds remain uniform in $L$ even though individual unweighted dilation domains were never imposed.

## Actual weighted energy

Let $g=s-B\eta$ as in (6). On a core, graded anticommutation gives

$$
\begin{aligned}
2\operatorname{Re}\langle S_\alpha\eta,hD_\alpha\eta\rangle
=\langle\eta,
([S_\alpha,h]D_\alpha+[D_\alpha,h]S_\alpha)\eta\rangle.
\end{aligned}
\tag{28}
$$

By $|dh|\le1$, its absolute value is at most $C M E_{\rm can}[\eta]^{1/2}$. The identity extends by charge-graph approximation, since $h$ is bounded for fixed $L$ and its first derivative is bounded uniformly.

The forced charge equation yields

$$
\|\sqrt h T_\alpha\eta\|^2
=q^2\|\sqrt h\eta\|^2
+2q\operatorname{Re}\langle\eta\Gamma_\alpha,hg_\alpha\rangle
+\|\sqrt h g_\alpha\|^2.
\tag{29}
$$

Since $h\le\Omega$ and $\Omega\ge R$,

$$
\|hg\|_{\rm rms}\le\mathcal G_*,
\qquad
\|\sqrt h g\|_{\rm rms}^2\le R^{-1}\mathcal G_*^2.
\tag{30}
$$

Combining (28)--(30) proves the explicit uniform bound

$$
\boxed{
\left|E_s^L[\eta]+E_f^L[\eta]
-q^2\|\sqrt h\eta\|^2\right|
\le C M E_{\rm can}[\eta]^{1/2}
+2qM\mathcal G_*+R^{-1}\mathcal G_*^2.
}
\tag{31}
$$

The actual ordinary energy bound makes this $O_{N,R,E_*}(M^2)$. There is no factor of $L$.

The off-shell graph estimate (7) also gives, for $j=s,f$,

$$
\left|\sqrt{E_j^L[v]}-\sqrt{E_j^L[\eta]}\right|
\le C_fR^{-1/2}\mathcal G_*.
\tag{32}
$$

Indeed $\sqrt h\le\Omega/\sqrt R$, and every stopped or free charge is controlled by the canonical sum of squares after moving it across $\Omega$. Thus (27) can be returned to the actual coefficient with an arbitrarily small relative loss in its positive free-energy coefficient and a bounded additional error.

## Actual diagonal and discard

The original local diagonal estimate and suffix reconstruction give, with a polynomial $W_N$,

$$
\left\|\Omega^{7/4}\sum_k\mathcal W_{k,\alpha}\eta\right\|_{\rm rms}
\le W_NM.
\tag{33}
$$

The sum costs at most the original number of insertions. Every compatibility error row $e$ retained in the primitive correction has $\|\Omega^{5/2}e\|_{\rm rms}\le D_NM$. These are the same rows as in the accepted current-limit and angular-current notes.

The growing free field satisfies

$$
\begin{aligned}
\|\Omega^{-3/2}A_L^0\eta\|
&\le C(E_f^L[\eta])^{1/2}+C_NR^{-1/2}M,\\
\|\Omega^{-5/2}A_L^0\eta\|
&\le CR^{-1/2}E_f[\eta]^{1/2}+C_NR^{-3/2}M.
\end{aligned}
\tag{34}
$$

For the first line, the principal coefficient is $h z/\Omega^{3/2}$, whose norm is at most $\sqrt h$ because $h\le\Omega$. Its divergence term is bounded by $C_Nh/\Omega^{3/2}\le C_N R^{-1/2}$. The second line uses $h\le\Omega$ once more.

Therefore the actual diagonal current obeys

$$
\boxed{
|J_W(A_L^0;\eta)|
\le\epsilon E_f^L[\eta]
+C_{N,R,\epsilon,q}M^2
}
\tag{35}
$$

uniformly in $L$. More explicitly, its derivative term is at most $CqW_NR^{-1/4}M(E_f^L[\eta])^{1/2}$ before Young's inequality. The copied-discard and other five-halves errors satisfy

$$
q|\langle e\Gamma_\alpha,A_L^0\eta\rangle|
\le CqD_NM\left(R^{-1/2}E_f[\eta]^{1/2}+N R^{-3/2}M\right),
\tag{36}
$$

also uniformly in $L$. Thus neither the local diagonal nor the known nonisometric feedback requires a new outer moment to reach the growing-current problem.

## Weighted angular principal form

There is an additional multiplier in the weighted Ward identity. On one unchanged actual product, let $p$ be the smooth auxiliary first-cut scalar, $C_z=c_\alpha(z)$, and $B_p=c_\alpha(dp)$. Then

$$
\boxed{
A_h=\frac{\{T_\alpha,hC_z\}}{2\kappa}
+K_{h,\alpha},
\qquad
K_{h,\alpha}=\frac{i}{4\kappa}[c_\alpha(dh),C_z].
}
\tag{37}
$$

The full differential $dh$ includes stopped and spectator directions. For $T_\alpha\xi=q\xi\Gamma_\alpha+g_\alpha$ and $V_p=\tfrac12\{dp,p_{\rm mom}\}$, the core Ward calculation gives

$$
\begin{aligned}
q\operatorname{Re}\langle B_p\xi\Gamma_\alpha,A_h\xi\rangle
={}&q\operatorname{Re}\langle hC_z\xi\Gamma_\alpha,V_p\xi\rangle\\
&-\frac q{2\kappa}\operatorname{Re}
\langle g_\alpha,[B_p,hC_z]\xi\Gamma_\alpha\rangle
+q\operatorname{Re}\langle B_p\xi\Gamma_\alpha,K_{h,\alpha}\xi\rangle.
\end{aligned}
\tag{38}
$$

With $U=\|\xi\|$, $G=\|\Omega g\|_{\rm rms}$ and $|dp|\le P_N/\Omega$ on the original support, the last two terms cost at most $P_Nq(UG+U^2)$, uniformly in $L$. In particular the new $K_h$ term is not an uncontrolled first moment.

For the stopped-position/free-direction part, let $V_z=\tfrac12\{\nabla_zp,p_z\}$ and $W_z=\tfrac12\{h,V_z\}$. Define

$$
\mathcal M_h
=\frac q{16}\sum_\alpha
\operatorname{Re}\langle c_\alpha(y)\xi\Gamma_\alpha,W_z\xi\rangle,
\qquad U_h=\|\sqrt h\xi\|,
\qquad s_h^2=\frac1{16}\sum_\alpha\|\sqrt h S_\alpha\xi\|^2.
\tag{39}
$$

Applying the accepted mixed identity to $\chi=\sqrt h\xi$ retains the exact source

$$
k_\alpha=\sqrt h g_\alpha-i c_\alpha(d\sqrt h)\xi,
\qquad
\|k\|_{\rm rms}\le C(G+U)/\sqrt R.
\tag{40}
$$

The symmetric product rule gives $\mathcal M(\chi)=\mathcal M_h$; the scalar product-rule term has zero real part. Also

$$
\|S\chi\|_{\rm rms}\le s_h+CU/\sqrt R,
\quad
E_f[\chi]^{1/2}\le qU_h+C(G+U)/\sqrt R,
\quad
\|\Omega^{-1}\chi\|\le U/\sqrt R.
\tag{41}
$$

The old mixed identity only differentiates free coordinates after this substitution. Its source is paired with a bounded coefficient times a free derivative, so the ordinary bound in (40) suffices; $\Omega k\in L^2$ is not needed for this step. The auxiliary Hessian bound $|D^2p|\le P_N\varepsilon^{-2}\Omega^{-2}$ therefore gives

$$
\boxed{
|\mathcal M_h|
\le\mu q^2U_h^2+\frac{P_N}{\mu}s_h^2
+\frac{P_N\varepsilon^{-4}}{\mu R}(U+G)^2,
\qquad 0<\mu\le1.
}
\tag{42}
$$

For clarity, the exact commutator behind this estimate, with $A_\alpha=D_{z,\alpha}+O_\alpha$, is

$$
[A_\alpha,W_z]
=\tfrac12\{h,[A_\alpha,V_z]\}
-\tfrac i2\{c_{A,\alpha}(dh),V_z\}.
\tag{43}
$$

The spectator part of $c_A(dh)$ survives even though $[O,V_z]=0$. It is included in (40)--(42).

On the actual synthesized coefficient, the scalar row bound used in the unweighted theorem also gives directly

$$
s_h^2
\le2\tau^{-1}E_{{\rm stop},k}^{\eta,L}
+P_N\tau^{-3/2}R^{-1}M^2.
\tag{44}
$$

Here the first term is the original marked stopped charge with weight $h_L$ on its actual terminal row. For (44), apply its unchanged scalar synthesis row to $\sqrt h S\eta$; the derivative row has coefficient $O(P_N\tau^{-3/4}/\Omega)$, whose square after multiplication by $h\le\Omega$ costs $R^{-1}$. Thus the growing mixed principal current charges a radius-weighted stopped energy. The old unweighted $E_{{\rm stop},k}^{\eta}$ does not replace that quantity.

Equations (37)--(44) are local statements on the original actual coefficient and its actual products. They do not assert the complete weighted analogue of the cut-sum transport/cancellation theorem or its ancestor/spectator assembly.

## Remaining propagation target

Equations (18), (27), (32), (35), and (36) reduce the growing escape problem to the geometric part of the actual charge current. One sufficient quantitative target is a uniform lower bound

$$
\boxed{
2J_B(A_L^0;\eta)
\ge-\vartheta E_f^L[\eta]-K_NE_s^L[\eta]-C_NM^2,
\qquad \vartheta<2,
}
\tag{45}
$$

with enough strict margin for the harmless filter loss in (32). A version containing an additional sufficiently small multiple of $q^2\|\sqrt h\eta\|^2$ would also suffice, because (31) converts it to weighted free and stopped energies plus a bounded error. The complete actual weighted angular, radial and outside-current estimates needed for (45) are not supplied by an unweighted bound alone.

If (45) is established, these new estimates imply

$$
E_f^L[\eta]\le C_NE_s^L[\eta]+C_NM^2,
\qquad
q^2\|\sqrt{h_L}\eta\|^2\le C_NE_s^L[\eta]+C_NM^2,
\tag{46}
$$

uniformly in $L$. The next independent sufficient condition is then

$$
\boxed{\sup_{L\ge R}E_s^L[\eta]<\infty.}
\tag{47}
$$

Monotone convergence would give the first total-radius moment of $\eta$, and the accepted reconstruction/moment comparison would transfer it to the physical state. The old stopped-energy alternative gives a lower bound on unweighted $E_s$; it provides neither (45) nor (47).

The distinction in (47) is concrete. For a canonical product vector $u(y)\phi(z-be)$, translating a fixed free packet to $b\to\infty$ leaves its unweighted stopped and free energies unchanged, while its $\Omega$-weighted stopped energy grows like $bE_s[u]$ whenever $E_s[u]>0$. This is a comparison of canonical energy norms, not an asserted physical eigenstate or a counterexample on the actual analyzed range. It shows why an actual-range dynamical input is required to deduce (47).

The new result is therefore a uniform weighted canonical coercivity theorem and an actual corrected-current reduction, together with controlled diagonal/discard and weighted mixed-current terms. The remaining geometric assembly and weighted stopped-energy control are explicit. No global first-moment propagation, point-spectrum exclusion, or solution of the finite-mass accumulation problem is claimed.

## Uniform truncated weight on the actual range

The following forward continuation supplies the source and norm-capture inputs for a weighted angular extension. It works on the already analyzed coefficients. It does not apply an eigenstate extraction theorem to $\sqrt{h_L}\Psi$, whose newly differentiated physical source would not have the old five-halves weight.

For any positive multiplication radius $\Omega$, there is the exact quadratic interpolation identity

$$
\boxed{
\|\sqrt{h_L}\,u\|^2
=\inf_{u=u_0+u_1}
\left(\|\sqrt\Omega\,u_0\|^2+L\|u_1\|^2\right).
}
\tag{48}
$$

The minimizing pair is $u_0=L(L+\Omega)^{-1}u$, $u_1=\Omega(L+\Omega)^{-1}u$. The first vector belongs to $D(\sqrt\Omega)$ for every $u\in\mathcal H$, so (48) has no moment premise. If an actual map $X$ between two canonical spaces is bounded both without weights and from the input $\sqrt\Omega$ space to the output $\sqrt\Omega$ space, applying $X$ to each decomposition proves

$$
\|\sqrt{h_{{\rm out},L}}Xu\|
\le\max(C_0,C_{1/2})\|\sqrt{h_{{\rm in},L}}u\|.
\tag{49}
$$

In particular, apply (49) to $X=\Omega B_\alpha$. The accepted $p=0$ and $p=1/2$ bounds in (6) give

$$
\boxed{
\|\sqrt h\,\Omega B_\alpha u\|
\le C_N\|\sqrt h\,u\|,
}
\tag{50}
$$

uniformly in $L$. The same assertion applies to the actual prefix corrections and to all actual analysis and synthesis maps, with their respective radii. This argument uses two established weighted operator bounds, not a pointwise assertion about a nonlocal correction kernel.

For the already actual coefficient, (50) and the genuine source yield

$$
\boxed{
\|\sqrt h\,\Omega g\|_{\rm rms}
\le C_N\|\sqrt h\eta\|+R^{-1}S_*.
}
\tag{51}
$$

For $\psi=\sqrt h\eta$, the exact canonical source is
$g^\psi=\sqrt h g-i c(d\sqrt h)\eta$.
Since $\Omega|d\sqrt h|\le\sqrt h/2$, it obeys the same bound as (51), with an enlarged coefficient of $\|\sqrt h\eta\|$. The unknown weighted norm is retained on the right and can subsequently be given a small coefficient; it is finite for every fixed $L$.

There is also a uniform comparison of prefix and final weighted norms. On one original extraction kernel the orthogonal matrix decomposition gives exactly

$$
\Omega_{\rm in}^2=\Omega_{\rm out}^2+|t|^2.
\tag{52}
$$

All outside coordinates are unchanged, and the selected slow embedding is isometric. Thus $0\le\Omega_{\rm in}-\Omega_{\rm out}\le |t|^2/(2\Omega_{\rm out})$. The unchanged Gaussian second moment and the original gap collar give an order-$\Omega^{-2}$ analysis-kernel defect for multiplication by the total radius. Core operations have zero defect. Telescoping over an original suffix $H$ gives

$$
\|\Omega_{\rm out}^{2}(H\Omega_{\rm in}-\Omega_{\rm out}H)\|
\le C_N.
\tag{53}
$$

No transformation of the frame or stopping parameter is made in (52)--(53). For $K_H=H\Omega_{\rm in}-\Omega_{\rm out}H$, the resolvent identity gives exactly

$$
E_{H,L}:=Hh_{{\rm in},L}-h_{{\rm out},L}H
=\frac{L}{L+\Omega_{\rm out}}\,K_H\,
\frac{L}{L+\Omega_{\rm in}}.
\tag{54}
$$

Therefore (53) holds for $E_{H,L}$ as well, uniformly in $L$. Let $u$ be the actual prefix, $\eta=Hu$, and $D_H=I-H^*H$. The exact real identity is

$$
\|\sqrt{h_{\rm in}}u\|^2
-\|\sqrt{h_{\rm out}}\eta\|^2
=\operatorname{Re}\langle D_Hu,h_{\rm in}u\rangle
+\operatorname{Re}\langle Hu,E_{H,L}u\rangle.
\tag{55}
$$

The accepted actual suffix discard has $\|\Omega_{\rm in}^{3/2}D_Hu\|\le D_NM$. Since $h\le\Omega$, (53)--(55) prove

$$
\boxed{
\left|\|\sqrt{h_{\rm in}}u\|^2
-\|\sqrt{h_{\rm out}}\eta\|^2\right|
\le(D_NR^{-1/2}+C_NR^{-2})M^2.
}
\tag{56}
$$

This retains the contraction Gram defect. In particular, every original prefix weighted norm is bounded by the final actual weighted norm plus a finite error uniform in $L$.

## Weighted cancellation of the actual cut sum

Retain exactly the first-cut notation of the completed angular theorem: $P_c=H_c\Gamma_c$, $w=\rho u$, $\xi_c=P_cw$, $A_c=I-P_c^*P_c$, and the actual synthesis $\xi_{c,\tau}$. Write $\mathscr R_c$ and $\mathscr R_c^f$ for its bounded common-position Clifford multipliers before and after the unchanged extraction. All weights below are the total canonical radii on the indicated spaces. Put $M_L=\|\sqrt{h_L}\eta\|$ for the final actual coefficient.

The same original kernels give the weighted comparison

$$
\boxed{
\left\|\Omega_{\rm out}^{1/2}
\left(P_c h_{\rm in}\mathscr R_c
-h_{\rm out}\mathscr R_c^fP_c\right)_c\right\|
\le P_N\varepsilon^{-2}.
}
\tag{57}
$$

To see the power directly, at one extraction the established multiplier difference is $P_N\varepsilon^{-2}|t|/\Omega$. Multiplication by $h_{\rm out}\le\Omega$ leaves $P_N\varepsilon^{-2}|t|$, and the same Gaussian first moment has operator weight $1/2$. The additional weight mismatch has weight two by (54), multiplied by a bounded $\mathscr R_c$. Scalar branch factors commute with $h$, and the original weighted analysis telescopes these bounds. Thus (57) uses the actual kernel and does not infer a new transport theorem from an unweighted operator norm.

The accepted scalar difference and its adjoint row retain weight $3/2$ before taking the floor supremum. Together with the actual copied discard, this gives

$$
\|(\Omega_{\rm in}^{3/2}A_ca_{c\nu}w)_{c\nu}\|
+\|(\Omega_{\rm in}^{3/2}[A_c,a_{c\nu}]w)_{c\nu}\|
\le P_NM.
\tag{58}
$$

For precision, the row kernels have pointwise scalar difference $P_N|t|/\Omega$; their Gaussian first moment gives weight $3/2$ in both analysis and synthesis directions. Weighted synthesis transports the input weight in the adjoint row. The identity $[A_c,a]=-P_c^*(P_ca-a^fP_c)+(P_ca-a^fP_c)^*P_c$ and the original copied-discard decomposition prove (58). No smallness of $A_cw$ is asserted.

These facts imply the uniform weighted cut cancellation

$$
\boxed{
\left|\sum_c\langle\xi_{c,\tau},h_{\rm out}\mathscr R_c^f\xi_{c,\tau}\rangle\right|
\le P_N(\tau+\varepsilon)^{3/4}M_L^2
+C_{N,R,\tau,\varepsilon}M^2.
}
\tag{59}
$$

Here is the full localization argument. The original scalar mismatch is
$\xi_{c,\tau}=\beta(p_c^f/\tau)\xi_c+d_c$ with $\|\Omega^{3/2}d\|\le P_N\tau^{-1/2}M$.
Since $h\le\Omega$, each cross term containing $d$ is bounded by $P_N\tau^{-1/2}R^{-1/2}M^2$, and its square term is bounded by $P_N\tau^{-1}R^{-2}M^2$. Where $\beta^2\ne1$, the original Glaeser estimate gives $\|\mathscr R_c^f\|\le P_N(\tau+\varepsilon)^{3/4}$. Weighted analysis and (56) bound the remaining low-cut norm by $P_N(M_L^2+C_NM^2)$.

For the bare coefficient, (57) compares its expectation to

$$
\langle P_cw,P_ch_{\rm in}\mathscr R_cw\rangle
=\langle w,h_{\rm in}\mathscr R_cw\rangle
-\langle w,A_ch_{\rm in}\mathscr R_cw\rangle
\tag{60}
$$

with error $P_N\varepsilon^{-2}R^{-1/2}M^2$. Split $\mathscr R_c$ at the original $p_c\sim\tau$. The low part is bounded in the $h$-weighted space by (49), applied also to $P_c^*P_c$, so it costs $P_N(\tau+\varepsilon)^{3/4}\|\sqrt h w\|^2$. For the high part set

$$
K_c^L=\chi(p_c/\tau)h_{\rm in}\mathscr R_c/p_c.
\tag{61}
$$

The original square sum gives $h\mathscr R_c^{\rm hi}=\sum_\nu a_{c\nu}K_c^La_{c\nu}$ and

$$
\|(\Omega_{\rm in}^{-3/2}K_c^La_{c\nu}w)_{c\nu}\|
\le P_N\tau^{-1/2}R^{-1/2}M.
\tag{62}
$$

Commuting only $a_{c\nu}$ across $A_c$ and applying (58)--(62) bounds the high Gram term by $P_N\tau^{-1/2}R^{-1/2}M^2$. Finally,
$\sum_ch_{\rm in}\mathscr R_c=h_{\rm in}\sum_c\mathscr R_c=0$
on the single original ancestor input. This cancels the first term in (60) exactly. It does not identify different output products. This proves (59).

## Weighted scalar continuity and first-cut theorem

The moderate source estimate (51) resolves the additional source requirement for weighted scalar continuity. On the actual terminal row and its unchanged synthesis,

$$
\|\sqrt h\xi_\tau\|\le\tau^{-1/2}M_L,
\qquad
\|\Omega g^{\sqrt h\xi_\tau}\|_{\rm rms}
\le P_N\tau^{-3/4}(M_L+M).
\tag{63}
$$

The second inequality follows directly from the scalar synthesis row and its original first-derivative budget, (51), and $\Omega|d\sqrt h|\le\sqrt h/2$. Prefix versions use (56). No weighted physical eigenvector is extracted.

Let $\mathcal I_h[p]=(q/16)\sum_{\alpha,c}\operatorname{Re}\langle c_\alpha(dp)\xi_{c,\tau}\Gamma_\alpha,A_{h,c}\xi_{c,\tau}\rangle$. The symmetric product rule gives exactly $\mathcal I_h[p]=\mathcal I[p;\sqrt h\xi_\tau]$. The extra scalar term has zero real pairing with the self-adjoint multiplier $c_\alpha(dp)\Gamma_\alpha$. Apply the accepted scalar continuity identity to this actual reweighted canonical vector, using (63). Its original amplitude and dilation-derivative bounds give

$$
\boxed{
|\mathcal I_h[p]-\mathcal I_h[p^\varepsilon]|
\le P_N\left(\varepsilon\tau^{-5/4}q^2
+\frac{q}{\varepsilon\tau^{3/2}R}\right)M_L^2
+C_{N,R,q,\tau,\varepsilon}M^2.
}
\tag{64}
$$

Terms containing $M_LM$ are bounded by a constant times $M_L^2+M^2$. The coefficient of the unknown weighted norm in (64) is precisely the small amplitude/floor coefficient; it has not been treated as a finite error independent of $L$.

For the common-position principal form, the exact weighted factorization is

$$
\tfrac12\{h,\mathcal O_{x,p}\}
=\sum_\beta[T_\beta,hB_\beta(p)]
-\tfrac12\sum_\beta\{[T_\beta,h],B_\beta(p)\}
+h\mathcal C_p.
\tag{65}
$$

The extra multiplier has bounded norm, and $\|h\mathcal C_p\|\le P_N\varepsilon^{-2}$. In the forced equation the source is paired with $hB_\beta\xi$; $h\le\Omega$ therefore bounds it by $P_NGU$. Consequently the common-position current is $q^2\sum_c\langle\xi_{c,\tau},h\mathscr R_c^f\xi_{c,\tau}\rangle$ plus an error bounded by $P_Nq(GU+\varepsilon^{-2}U^2)$, uniformly in $L$. Apply (59).

The weighted stopped/free mixed form is controlled by (42)--(44). The stopped-direction part uses the same stopped-charge factorization on $\sqrt h\xi_\tau$; $[S,\sqrt h]$ contributes at most $CU/\sqrt R$ to its charge norm. Young's inequality, with its parameter multiplied by $\tau$ to account for (63), then gives the following completed theorem for the actual grouped first-cut current:

$$
\boxed{
|\mathcal J_{{\rm cut},k}^L(\tau)|
\le\left(\mu+P_N\tau^{1/4}
+\frac{P_N}{q\tau^3R}\right)q^2M_L^2
+\frac{P_N}{\mu\tau^2}E_{{\rm stop},k}^{\eta,L}
+C_{N,R,q,\mu,\tau}M^2.
}
\tag{66}
$$

Here $\varepsilon=\tau^{3/2}$, $0<\mu\le1$, and the original floors are retained. The constants are uniform in $L$ and polynomial in the displayed inverse auxiliary parameters and rank constants. The current in (66) uses the same grouped first-cut scalar and actual synthesis as the original theorem, with its descendant generator replaced by $A_{h,c}=\{h_L,F_c\}/2$.

Choosing $\mu$ and $\tau$ polynomially small and then $R$ polynomially large makes its weighted-mass coefficient arbitrarily small. Equation (66) closes the weighted common-position map/cut cancellation and weighted scalar continuity on the actual range. The following final continuation supplies the remaining later Clifford-current comparison and canonical coefficient replacement for the primitive angular current. The complete geometric target (45) also requires the weighted radial and ancestor/spectator assembly.

## Weighted later Clifford current

Put $r_L(\Omega)=\sqrt{h_L(\Omega)}$. There is an additional uniform bound for the original extraction kernels:

$$
|r_L'(\Omega)|\le\frac1{2\sqrt\Omega},
\qquad
\boxed{\|\Omega_{\rm out}^{5/2}(H r_{L,{\rm in}}-r_{L,{\rm out}}H)\|\le P_N.}
\tag{67}
$$

Indeed, (52) gives $|r_L(\Omega_{\rm in})-r_L(\Omega_{\rm out})|\le |t|^2/(4\Omega_{\rm out}^{3/2})$. The unchanged Gaussian second moment is $O(\Omega_{\rm out}^{-1})$. This proves (67) for one extraction; the original weighted analysis bounds telescope it over $H$. Core operations and scalar branch factors commute with $r_L$. No derivative of a chart or ordered eigenprojection occurs in (67).

Here is the precise use of an auxiliary reweighted input. Let $u$ be the original canonical prefix entering an angular insertion, set $\widetilde u=r_{L,{\rm in}}u$, and let the subsequent maps acting on $\widetilde u$ be exactly the old maps. For fixed $L$, bounded multiplication puts $\widetilde u$ in the canonical charge domain. The prefix versions of (51) and (56) imply, with $\mathcal U_L=(M_L^2+M^2)^{1/2}$,

$$
T_\alpha\widetilde u=q\widetilde u\Gamma_\alpha+\widetilde g_\alpha,
\qquad
\|\widetilde u\|+\|\Omega\widetilde g\|_{\rm rms}
+E_{\rm can}[\widetilde u]^{1/2}
\le P_N\mathcal U_L.
\tag{68}
$$

The source here has one radius weight. No five-halves-weight eigenstate extraction theorem is applied to $\widetilde u$. Instead, for every subsequent actual prefix $H_j$, use the accepted all-form canonical estimate

$$
\|\Omega_j(T^{(j)}H_j-H_jT)v\|_{\rm rms}
\le P_N\bigl(R^{-1/2}E_{\rm can}[v]^{1/2}+\|v\|\bigr).
\tag{69}
$$

Together with weighted analysis of $H_j\widetilde g$, this gives the one-power canonical source bound $P_N\mathcal U_L$ for every auxiliary actual row. It is a single all-form suffix estimate on $\widetilde u$; no stagewise multiplication of rank constants is needed. Restriction to a first-cut component retains the original scalar square-sum budget.

Now follow the existing local proof of [Later Clifford transport](stopped-clifford-transport.md) on these auxiliary rows. Its scalar mismatch estimate uses only the Hilbert norm of the input. Its bounded synthesis therefore has norm at most $P_N\tau^{-1/2}\mathcal U_L$ and one-power source at most $P_N\tau^{-3/4}\mathcal U_L$. The forced-child lemma, which expressly permits such a one-power source, gives the copied discard with weight $3/2$. The compression identity remains exactly $c(d\kappa)+r$, with $\Omega^{3/2}\kappa$ and $\Omega^{5/2}r$ bounded. Applying (69) to $\kappa$ times the extracted synthesized coefficient then gives the same scalar-derivative representation and bounds as equations (29)--(32) of that proof, with $M$ replaced by $P_N\mathcal U_L$.

Keep the second slot equal to

$$
\psi_{c\nu}=r_{L,{\rm out}}\eta_{c\nu},
\qquad
\|\Omega g^\psi\|_{\rm rms}\le P_N\mathcal U_L,
\qquad
E_f[\psi]^{1/2}+\|\Omega^{-1}F\psi\|
\le P_N(q+R^{-1})\mathcal U_L.
\tag{70}
$$

This is the original terminal coefficient multiplied after extraction. The charge integration identity only requires this slot to have its canonical source and free graph; it need not be the auxiliary extracted vector. Consequently no derivative of the commutator in (67) is required.

Let $\widetilde\Delta$ be the later Clifford defect formed by applying the original maps to $r_{L,{\rm in}}w$, while $\Delta$ is the actual defect in the original angular current. Commuting $r_L$ through its two defining terms with (67), and using the old $O(\Omega^{-1})$ Clifford rows, gives

$$
\|\Omega^{5/2}(r_{L,{\rm out}}\Delta-\widetilde\Delta)\|_{\rm rms}
\le P_NM.
\tag{71}
$$

This is solely a first-slot Hilbert estimate. Since $A_h=r_LFr_L$ exactly, the weighted current pairs $r_L\Delta$ with $F\psi$. Equations (70)--(71) bound their replacement error by $C_{N,R,q}M\mathcal U_L$, hence by $\epsilon q^2M_L^2+C_{N,R,q,\epsilon}M^2$ for any $\epsilon>0$. The unchanged charge integration calculation, low-synthesis replacement, and copied-discard estimate give the old bound on the auxiliary defect paired with (70). After the original floor $R\ge\tau^{-2/3}$, the result is

$$
\boxed{
|\mathcal J_{{\rm Cl},k}^L|
\le\left(P_N\tau^{1/4}+\frac{P_N}{q\tau R}+\epsilon\right)q^2M_L^2
+C_{N,R,q,\tau,\epsilon}M^2.
}
\tag{72}
$$

All auxiliary inputs above lie in already specified canonical products, and every extraction map is unchanged. The only extraction theorem applied to a reweighted input is the all-form bound (69), followed locally by the forced-child lemma with the verified one-power source. In particular, the growing physical-source moment that would be needed by an eigenstate-only forest theorem is never asserted.

## Weighted canonical replacement and angular conclusion

The remaining replacement can be done entirely after extraction. Write $\chi_c=r_L\xi_c$, $\chi_{c,\tau}=r_L\xi_{c,\tau}$, $e^h=r_Le$, and $z^h=\psi-a\chi_\tau=r_Lz$. Scalar synthesis commutes with $r_L$ exactly. The old weight-$3/2$ scalar mismatch gives $\|e^h\|\le P_NR^{-1}M$, while (49) and (56) bound $\|\chi\|$ by $P_NM_L+C_NM$. Thus

$$
\begin{aligned}
\|z^h\|&\le P_N\sqrt\tau M_L+C_{N,R,\tau}M,\\
\|(\Omega h^f_{\alpha,c\nu}(\chi_c-\chi_{c,\tau}))_{c\nu}\|
&\le P_N\tau^{1/4}M_L+C_{N,R,\tau}M,\\
\|(\Omega h^f_{\alpha,c\nu}\chi_{c,\tau})_{c\nu}\|
&\le P_NM_L+C_{N,R,\tau}M.
\end{aligned}
\tag{73}
$$

For the last line use the exact expression $\chi_\tau=\beta\chi+b_\tau a^*e^h$. Using only $\|\chi_\tau\|\le\tau^{-1/2}M_L$ would unnecessarily lose the small mismatch factor in the current. The source estimates (51) and (63), the exact forced equation for $z^h$, and the original synthesis derivative budget imply

$$
\|D_{\rm free}z^h\|
\le P_N\left(q\sqrt\tau+\frac{\tau^{-3/4}}R\right)M_L
+C_{N,R,q,\tau}M.
\tag{74}
$$

The first extraction's original weight-$5/2$ error remains an error with weight two after multiplication by $r_L\le\sqrt\Omega$. Pair it with $F\psi$ using (70), and absorb its mixed $MM_L$ term by Young's inequality. Replace the two canonical slots using (73)--(74), again keeping the same actual output product. The derivative of $a_\nu$ in $F(a_\nu\chi_\tau)$ still has zero real pairing with the self-adjoint left Clifford multiplier times its commuting right action. The identity $\sum_\nu a_\nu da_\nu=dp_c/2$ therefore gives exactly $\mathcal J_{{\rm cut},k}^L$, with no weight-derivative residue. Quantitatively,

$$
\boxed{
|\mathcal J_{{\rm ang},k}^L-\mathcal J_{{\rm cut},k}^L-\mathcal J_{{\rm Cl},k}^L|
\le\left(P_N\tau^{1/4}+\frac{P_N}{q\tau^{3/4}R}+\epsilon\right)q^2M_L^2
+C_{N,R,q,\tau,\epsilon}M^2.
}
\tag{75}
$$

Combining (66), (72), and (75), enlarging $P_N$, and choosing the Young parameters as fixed fractions of $\mu$ gives the completed weighted primitive angular theorem

$$
\boxed{
|\mathcal J_{{\rm ang},k}^L|
\le\left(\mu+P_N\tau^{1/4}+\frac{P_N}{q\tau^3R}\right)q^2M_L^2
+\frac{P_N}{\mu\tau^2}E_{{\rm stop},k}^{\eta,L}
+C_{N,R,q,\mu,\tau}M^2.
}
\tag{76}
$$

For every prescribed $\theta>0$, first choose $\mu$ and $\tau$ polynomially small and then impose a sufficiently large polynomial floor. Summing the at most $N$ original insertion stages only enlarges the rank polynomial. The weighted-mass coefficient in (76) is then at most $\theta$. All constants are uniform in $L$.

Equation (76) completes the actual weighted angular current, including its later Clifford transport, without changing the frame, stopping parameter, or canonical products. The present note stops here. To reach (45), the weighted radial and ancestor/spectator currents must still be assembled into the complete original correction $B$. Even if that yields (46), the separate weighted stopped-energy bound (47) is required for a first-moment conclusion. No such propagation or positive point-spectrum exclusion is claimed.

## Forty-fourth-batch continuation

The forty-fourth-batch [complete weighted assembly](stopped-weighted-assembly.md) closes the radial, ancestor, outside and diagonal contributions around the angular theorem here. The final unconditional inequality is $E_f^L+\mathcal Z^L\le K_NE_s^L+\mathcal S^L+CM^2$, with the actual spectator cost retained. The [stopped-band theorem](stopped-weighted-energy.md) controls high stopped energy and reduces the remaining sufficient propagation input to its actual positive spectral-band moment plus that spectator budget. Neither moment nor a spectator absorption margin is inferred.
