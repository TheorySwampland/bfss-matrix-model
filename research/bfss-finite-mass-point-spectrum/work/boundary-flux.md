# Boundary control for the exact eliminated column

## Result and setting

The exact closed-block resolvent has exponential decay in the slow distance from its source, including the weighted kinetic moment needed to control the signed Dirichlet boundary functional. No fast-level cutoff, full Hamiltonian operator-domain assumption for the inverse, or boundary normal trace is needed. With a fixed positive slow collar and polynomial cutoff derivatives, the boundary functional is $o(N^{-1})$ in the localized-state regime of [schur-dilation.md](schur-dilation.md), namely $\rho=N^p$, $\kappa=O(N^k)$, $p>(5k+17)/2$. In particular $p>11$ suffices for $\kappa=O(N)$.

A separate direct estimate, requiring no collar-weighted argument, is also recorded. It gives the coarser sufficient exponent $p>10k+31$.

The physical dilation source in the forced virial identity and global retention of a nonzero chart norm are separate requirements. The result below does not resolve either one.

Use the bounded separated scalar chart, whole neutral fast fiber, and Dirichlet form realization of [schur-dilation.md](schur-dilation.md). In its notation,

$$
C=QH_\Omega Q\ge a_0K_s+\Delta Q,\qquad
\Delta\asymp\rho,\qquad
\rho(c)\ge\rho,\qquad r_{\max}(c)\le\kappa\rho,
\tag{1}
$$

with $a_0>0$ independent of rank. We assume $\rho\ge1$, $\kappa\ge1$, and $0\le\varepsilon\le\Delta/4$. Let

$$
R_\varepsilon=(C-\varepsilon)^{-1},\quad
\gamma=\Delta-\varepsilon,\quad
C_0=4N(N-1)\kappa\rho+576N(N^2-1)\rho^{-2},
$$

$$
\beta=2\left(1+\frac{C_0}{\Delta}\right),
\qquad
\Lambda=\frac1{2\Delta}+\frac{4\beta}{\rho^4}.
\tag{2}
$$

The established kinetic-plus-potential comparison gives, for every $v\in QD(q)$,

$$
(K_{\rm phys}+V)[v]\le\beta q_C[v],\qquad
\||z|v\|^2\le\frac{2\beta}{\rho^2}q_C[v].
\tag{3}
$$

The norm and form estimates below use $q_C[v]=\|C^{1/2}v\|^2=q[v]$ on $Q$.

## Weighted closed-block resolvent

For a real bounded Lipschitz slow function $F(c)$, scalar multiplication by $e^F$ preserves $Q$ and the Dirichlet form domain. Indeed it commutes with the fiber projection, and the exact physical metric gives

$$
|dF|_{\rm phys}^2
=|\nabla_cF|^2+\|L_z(\nabla_cF,0)\|^2
\le|\nabla_cF|^2\left(1+\frac{4|z|^2}{\rho^2}\right).
\tag{4}
$$

The additional term is form controlled by (3). No bounded physical gradient on the whole fast fiber is asserted.

Let $h\in Q\mathcal H_\Omega$ have slow support in a closed set $S\subset\Omega$, and put $u=R_\varepsilon h$. If $F=0$ on $S$ and $\|\nabla_cF\|_\infty\le\alpha$, the exact IMS identity applied to the weak equation gives

$$
q_C[e^Fu]-\varepsilon\|e^Fu\|^2
=\operatorname{Re}\langle h,e^Fu\rangle
+\frac12\int |dF|_{\rm phys}^2|e^Fu|^2.
\tag{5}
$$

For $v=e^Fu$, equations (1), (3), and (4) imply

$$
\frac12\int|dF|_{\rm phys}^2|v|^2
\le\alpha^2\Lambda q_C[v].
\tag{6}
$$

Consequently, if $\vartheta:=\alpha^2\Lambda<1$ and

$$
\gamma_\alpha:=(1-\vartheta)\Delta-\varepsilon>0,
\tag{7}
$$

then

$$
\boxed{
\|C^{1/2}e^FR_\varepsilon h\|
\le\frac{\sqrt\Delta}{\gamma_\alpha}\|h\|,
\qquad
\|e^FR_\varepsilon h\|
\le\frac1{\gamma_\alpha}\|h\|.
}
\tag{8}
$$

To prove this, the left side of (5), after subtracting (6), is at least $(\gamma_\alpha/\Delta)q_C[v]$, whereas its source is at most $\|h\|q_C[v]^{1/2}/\sqrt\Delta$. This proves both inequalities. The argument takes place entirely in the restricted form domain of $C$; it does not identify $u$ with an element of $D(H_\Omega)$.

Choose, for example,

$$
\alpha=(8\Lambda)^{-1/2},\qquad
F(c)=\alpha\,\operatorname{dist}(c,S).
\tag{9}
$$

Since $\Omega$ is bounded, $F$ is bounded; smooth approximation of the distance proves (5) for this Lipschitz choice. Then $\gamma_\alpha\ge5\Delta/8$. In particular,

$$
\alpha\asymp
\min\left\{\sqrt\Delta,\frac{\rho^2}{\sqrt\beta}\right\}.
\tag{10}
$$

In the far-field regime $\eta=\kappa N^4\rho^{-3/2}\le1$, one has $\beta\le C\kappa N^2$ and $\rho^3\gg\kappa N^2$. Thus $\alpha\asymp\sqrt\rho$ with constants independent of rank.

## Collar form estimate

Let $\chi$ be a scalar slow cutoff, with $0\le\chi\le1$, $\|\nabla_c\chi\|_\infty\le b$, and $\operatorname{dist}(\operatorname{supp}\chi,S)\ge\ell>0$. Write $\chi u=(\chi e^{-F})v$ with $v=e^Fu$. The charge Leibniz rule and (6), applied to the multiplier $\chi e^{-F}$, give

$$
q_C[\chi u]
\le2e^{-2\alpha\ell}\bigl[1+\Lambda(b+\alpha)^2\bigr]q_C[v].
$$

Therefore

$$
\boxed{
\|C^{1/2}\chi R_\varepsilon h\|^2
\le
2e^{-2\alpha\ell}\bigl[1+\Lambda(b+\alpha)^2\bigr]
\frac{\Delta}{\gamma_\alpha^2}\|h\|^2.
}
\tag{11}
$$

All fast oscillator levels are retained in this estimate. The only commutation used is the exact commutation of a slow scalar multiplier with $P$ and $Q$.

## Boundary identity without a normal-trace assumption

Take a compactly supported smooth slow amplitude $a$, and use the columns of [schur-column.md](schur-column.md):

$$
h=r_\varepsilon a,\qquad
u=R_\varepsilon h,\qquad
Z_\varepsilon a=Ja-u.
\tag{12}
$$

Since $r_\varepsilon$ is a local differential column, $h$ has compact slow support. It lies in a fixed finite bosonic Hermite degree, independent of rank. The exact corrected generator is $A_d=A_c+A_z-L$, its slow compression is $A_s$, and its closed-block form commutator obeys

$$
|M_Q[v]|\le M_Cq_C[v],\qquad
M_Q=Qi[H,A_d]Q.
\tag{13}
$$

The signed boundary functional from equation (38) of [schur-dilation.md](schur-dilation.md) has the exact alternative expression

$$
\boxed{
\mathcal B_\Omega[a,a]
=M_Q[u]-2\operatorname{Im}\langle A_du,h\rangle.
}
\tag{14}
$$

The pairing on the right is defined by slow weak differentiation of $u$ and by transferring the fast derivative to $h$. In particular,

$$
\langle A_du,h\rangle
=\left\langle-i\left(c\cdot\nabla_c+\frac{n_s}{2}\right)u,h\right\rangle
+\langle u,A_zh\rangle-\langle Lu,h\rangle,
\quad n_s=9(N-1).
\tag{15}
$$

Every term is finite: $u$ has slow $H^1$ regularity by (1), $h$ has fixed Hermite degree, and $L$ is bounded. Thus (14) is meaningful without $A_du\in L^2$, without $u\in D(H_\Omega)$, and without a normal derivative trace for $u$.

Here is a direct derivation. Write the exact Schur form as $s_\varepsilon=g_\varepsilon-f_\varepsilon$, where $g_\varepsilon$ is the compactly supported graph form of $J$ and $f_\varepsilon[a,b]=\langle r_\varepsilon a,R_\varepsilon r_\varepsilon b\rangle$. The moving and fixed-domain dilation derivatives of $g_\varepsilon$ agree on the compact slow core. For $f_\varepsilon$, use $\delta r=i(rA_s-A_dr)$ and $\dot R=-RM_QR$. Its moving derivative is

$$
\dot f_\varepsilon[a,a]
=2\operatorname{Re}\langle\delta r_\varepsilon a,u\rangle-M_Q[u],
$$

whereas its fixed-domain commutator is

$$
i\bigl(f_\varepsilon[a,A_sa]-f_\varepsilon[A_sa,a]\bigr)
=2\operatorname{Re}\langle\delta r_\varepsilon a,u\rangle
+2\operatorname{Im}\langle A_dh,u\rangle.
$$

Subtracting, and transferring $A_d$ from the compact source, proves (14). This proof uses only the restricted inverse and local columns. By the estimates below, (14) extends continuously to compactly supported $H^2$ amplitudes. For lifts with the weighted trace regularity required in the preceding note, it agrees with the signed metric Rellich flux.

## Direct quantitative boundary bound

Let $R_c=\sup_{c\in\Omega}|c|$. On any fixed Hermite degree, $\|A_zh\|\le C N\|h\|$, and $\|L\|\le3N$. Equations (1) and (15) therefore imply

$$
|\langle A_du,h\rangle|
\le\left[C R_cq_C[u]^{1/2}+CN\|u\|\right]\|h\|.
\tag{16}
$$

Using $\|u\|\le\gamma^{-1}\|h\|$ and $q_C[u]^{1/2}\le\sqrt\Delta\,\gamma^{-1}\|h\|$ in (14) gives

$$
\boxed{
|\mathcal B_\Omega[a,a]|
\le\left[
\frac{M_C\Delta}{\gamma^2}
+\frac{C R_c\sqrt\Delta}{\gamma}
+\frac{CN}{\gamma}
\right]\|r_\varepsilon a\|^2.
}
\tag{17}
$$

This controls the signed boundary functional. It does not assert an absolute-value estimate for the integrand of the classical boundary flux on a chart that is not star shaped. No slow derivative of $h$ is needed in (16), so the estimate introduces no third derivative of $a$.

The trace-zero center identity $\sum_{a<b}|c_a-c_b|^2=N\sum_a|c_a|^2$ gives

$$
R_c\le\sqrt{\frac{N-1}{2}}\,\kappa\rho.
\tag{18}
$$

Together with $M_C\le C\kappa N^2$, $\Delta\asymp\gamma\asymp\rho$, and the actual localized-state residual $\|r_\varepsilon a\|\le C\kappa^2N^7\rho^{-1/2}$, this proves

$$
|\mathcal B_\Omega[a,a]|
\le C\left[
\kappa^5N^{16}\rho^{-2}
+\kappa^5N^{29/2}\rho^{-1/2}
+\kappa^4N^{15}\rho^{-2}
\right].
\tag{19}
$$

For $\kappa=O(N^k)$, $\rho=N^p$, $k\ge1$, the sufficient condition

$$
\boxed{p>10k+31}
\tag{20}
$$

makes (19) $o(N^{-1})$. In particular $p>41$ suffices for $\kappa=O(N)$. This deliberately coarse bound requires no further collar regularity. It is stronger separation than the $p>11$ required for the exact Schur dilation defect, and it can be improved if collar localization is combined with additional weighted kinetic control.

## Weighted kinetic moment on the restricted domain

The form decay (11) alone does not bound a localized dilation commutator. A slow cutoff has physical derivative of order $1+|z|/\rho$, while total dilation contains $z\cdot\nabla_z$. Their product requires one fast-coordinate-weighted kinetic moment. That moment follows directly from the restricted weak equation.

For this section strengthen (9), harmlessly, to

$$
\alpha=\min\{(8\Lambda)^{-1/2},\rho^2/8\},\qquad
F(c)=\alpha\operatorname{dist}(c,S),\qquad v=e^Fu.
\tag{21}
$$

This retains $\alpha\asymp\sqrt\rho$ in the far-field regime. Write $f(z)=(1+|z|^2)^{1/2}$ and first use the bounded radial approximants

$$
f_R(z)^2=\frac{1+|z|^2}{1+|z|^2/R^2},\qquad R\ge2.
\tag{22}
$$

Their Euclidean gradients have norm at most one. The missing-momentum contribution $L_z(0,\nabla_zf_R)$ vanishes exactly, since $\sum_r\langle[w_A,z_r],z_r\rangle=0$. The remaining fast metric has norm at most $1+\kappa^2$, so

$$
|df_R|_{\rm phys}^2\le1+\kappa^2.
\tag{23}
$$

The only correction caused by testing the restricted equation is a finite Gaussian moment column. Put $b_R=Pf_R^2v$. Because $Pv=0$, the constant part of $f_R^2$ drops out. The Gaussian moment and derivative bounds give

$$
\mu_0=C\kappa N^2/\rho,\qquad \mu_1=C\kappa N^3/\rho^2,
$$

$$
\|J_0^*b_R\|\le\mu_0\|v\|,\qquad
\|\nabla_c(J_0^*b_R)\|
\le\mu_0\|\nabla_cv\|+\mu_1\|v\|.
\tag{24}
$$

These bounds are uniform in $R$: $0\le f_R^2-1\le|z|^2$, and its slow derivatives vanish. On the $8N(N-1)$ real Gaussian modes, the covariance has norm at most $C\kappa/\rho$. The second moment and its slow derivative yield exactly the powers in (24).

With the vacuum-column coefficients $c_0=C\kappa^{1/2}N^3\rho^{-3/2}$ and $v_0=C\kappa N^4\rho^{-1}$, define

$$
M_2=C\left[(1+c_0)\left(\mu_0+\frac{\mu_1}{\sqrt\Delta}\right)
+\left(v_0+\frac{c_0N}{\rho}\right)\frac{\mu_0}{\sqrt\Delta}\right].
\tag{25}
$$

Then $\|Db_R\|\le M_2q_C[v]^{1/2}$. The additional differentiated exponential costs at most

$$
\|[D,F]b_R\|\le M_Fq_C[v]^{1/2},\qquad
M_F=C\alpha\frac{\mu_0}{\sqrt\Delta}
\left(1+\frac{\kappa N^2}{\rho^3}\right)^{1/2}.
\tag{26}
$$

Thus, on expanding the two charge factors,

$$
|q(e^{-F}v,e^Fb_R)|\le M_Pq_C[v],\qquad
M_P=(1+\alpha\sqrt\Lambda)(M_2+M_F).
\tag{27}
$$

Under $\eta\le1$, $M_P\le C\kappa N^2/\rho$.

Now test $(C-\varepsilon)u=h$ against $Qe^{2F}f_R^2u$. Every test belongs to the restricted form domain. The exact product identity is

$$
\begin{aligned}
q[f_Rv]={}&\varepsilon\|f_Rv\|^2
+\operatorname{Re}\langle h,f_R^2v\rangle
+\operatorname{Re}q(e^{-F}v,e^Fb_R)\\
&+\frac12\int|df_R+f_RdF|_{\rm phys}^2|v|^2.
\end{aligned}
\tag{28}
$$

The source equality uses $F=0$ on the support of $h$. From (21) and (23), its last term is at most

$$
(1+\kappa^2)\|v\|^2+\alpha^2\|f_Rv\|^2
+\frac{8\alpha^2}{\rho^4}V[f_Rv]
\le(1+\kappa^2)\|v\|^2+\alpha^2\|f_Rv\|^2+\frac18V[f_Rv].
\tag{29}
$$

Also $f_R^2-1\le |z|f_R$, and hence, writing $H_*=\|h\|$ only in this derivation,

$$
|\langle h,f_R^2v\rangle|
\le H_*\|v\|+\frac18V[f_Rv]+\frac{4H_*^2}{\rho^2}.
\tag{30}
$$

For the zeroth moment put

$$
S_0=1+\frac{4(\Delta+C_0)}{\rho^2}.
$$

The full-form fermion estimate and (8) imply

$$
\|f_Rv\|^2\le\|v\|^2+\frac4{\rho^2}(q[v]+C_0\|v\|^2)
\le\frac{S_0}{\gamma_\alpha^2}H_*^2.
\tag{31}
$$

Since $q[f_Rv]\ge K_{\rm phys}[f_Rv]+V[f_Rv]/2-C_0\|f_Rv\|^2$, equations (27)–(31) yield a uniform bound for $K_{\rm phys}[f_Rv]+V[f_Rv]/4$. Passing to $R\to\infty$ by weak form compactness proves $fv\in D(q)$ and

$$
\boxed{
K_{\rm phys}[fv]+V[fv]
\le \mathcal P H_*^2,
\qquad
\mathcal P=\frac C{\Delta^2}
\left[(C_0+\Delta)S_0+1+\kappa^2+M_P\Delta+\frac{\Delta^2}{\rho^2}\right].
}
\tag{32}
$$

The factor $C$ absorbs the fixed comparison between $\gamma_\alpha$ and $\Delta$. The Leibniz rule transfers the same estimate to $f$ times the physical covariant derivatives of $v$; the error is bounded by (23). Removing $e^F$ from those derivatives uses (29). Thus (32) controls the corresponding exponentially weighted kinetic moment of $u$ as well as $e^F|z|^2u$.

For orientation, under $\eta\le1$ this coefficient simplifies to

$$
\mathcal P\le C\left(\frac{\kappa N^2}{\rho}+\frac{\kappa^2N^4}{\rho^2}\right).
\tag{33}
$$

This derivation never assumes $u\in D(H_\Omega)$. The projection term in (28), rather than an unproved ambient equation, is what makes the estimate valid on $D(C)$.

## Exponentially small boundary functional

Assume there is a smooth slow cutoff $0\le\xi\le1$, compactly supported in $\Omega$, equal to one on a neighborhood of $S=\operatorname{supp}_c h$. Define

$$
E=\operatorname{supp}(1-\xi),\quad
\ell=\operatorname{dist}(E,S)>0,\quad
B_1=\|\nabla_c\xi\|_\infty,\quad
B_2=\|\nabla_c^2\xi\|_\infty,
$$

$$
\mathcal T=1+N\kappa\rho+R_c+B_1+B_2+\alpha.
\tag{34}
$$

Use the Hilbert–Schmidt Hessian norm in $B_2$, which also bounds its trace up to $\sqrt{n_s}$. All cutoff derivatives are supported in $E$.

The weighted moment (32) justifies the product formula on the actual restricted operator domain:

$$
w=\xi u\in D(C),\qquad
(C-\varepsilon)w=h+[C,\xi]u,
\qquad [C,\xi]u=Q[H,\xi]u\in L^2.
\tag{35}
$$

For completeness, write the missing momentum as $\mathcal M_A=-iX_A-J_A$, and put $\phi_A=L_z(\nabla_c\xi,0)_A$. On the chart core,

$$
[H,\xi]u
=-i\nabla_c\xi\cdot p_cu-i\sum_A\phi_A\mathcal M_Au
-\frac12\left(\Delta_c\xi+\sum_AX_A\phi_A\right)u.
\tag{36}
$$

Its first coefficient is bounded by $C\mathcal T f$, and the final scalar coefficient by $C\mathcal T^3f^2$. These follow by differentiating $K_e^{-1}$ once, using $\|K_e^{-1}\|\le\rho^{-1}$, $r_{\max}/\rho\le\kappa$, and the matrix commutator bound; summing at most $N(N-1)$ gauge directions is absorbed by $\mathcal T^3$. Consequently (32) puts every term of (36) in $L^2$. The restricted weak equation and commutation of $\xi$ with $P$ prove (35). It is not an assertion that $Hu\in L^2$.

The same moment gives $w\in D(A_d)$. Because $w$ has compact slow support, the ordinary corrected-dilation form identity of [schur-dilation.md](schur-dilation.md) applies without a boundary term to $w$:

$$
M_Q[w]=2\operatorname{Im}\langle A_dw,(C-\varepsilon)w\rangle.
\tag{37}
$$

Here is a direct justification of (37). For sufficiently small $t$, $U_tw=e^{itA_d}w$ stays inside $\Omega$. On these compactly supported vectors the previously established transported form $q_t(x,y)=q(U_tx,U_ty)$ is $C^1$ and has derivative $M_Q$. Therefore

$$
\frac{q(w,U_tw)-q(U_{-t}w,w)}{t}
=\frac{(q_t-q)(U_{-t}w,w)}{t}\longrightarrow M_Q[w].
$$

Since $w\in D(C)$, the numerator also equals $\langle Cw,U_tw\rangle-\langle U_{-t}w,Cw\rangle$. Its $L^2$ derivative exists because $w\in D(A_d)$, and equals $2\operatorname{Im}\langle A_dw,Cw\rangle$. This proves (37); the energy term has real expectation and drops out. The argument uses the existing corrected total-dilation transport, not a localized dilation flow with an unproved form-domain mapping.

Since $\xi=1$ near $h$, $\langle A_dw,h\rangle=\langle A_du,h\rangle$. Subtracting (37) from (14) gives the exact collar identity

$$
\boxed{
\mathcal B_\Omega[a,a]
=M_Q[u]-M_Q[\xi u]
+2\operatorname{Im}\langle A_d(\xi u),[C,\xi]u\rangle.
}
\tag{38}
$$

Both contributions can now be bounded by collar decay. For the first, the relative form bound (13), polarization, and (11) give

$$
|M_Q[u]-M_Q[\xi u]|
\le M_C\,q_C[(1-\xi)u]^{1/2}
\bigl(q_C[u]^{1/2}+q_C[\xi u]^{1/2}\bigr)
\le C\mathcal T^6e^{-\alpha\ell}H_*^2.
\tag{39}
$$

For the pairing in (38), the differential expression (36) is supported where $\xi$ changes. On this set, the weighted estimate (32) gives exponentially small norms of $f$ times the physical kinetic derivatives and of $f^2u$. The corrected dilation satisfies the pointwise differential bound from $|c|\le R_c$, $|z|\le f$, and the dimension term $O(N^2)$; its bounded fiber correction has norm $O(N)$ and is local in $c$. Thus

$$
\big|\langle A_d(\xi u),[C,\xi]u\rangle\big|
\le C\mathcal T^{12}e^{-2\alpha\ell}H_*^2.
\tag{40}
$$

An explicit power count is as follows. The weighted kinetic, $f^2V$, and $(1+C_0)f^2$ energy of $e^Fu$ is at most $C\mathcal T^4H_*^2$ by (31)–(32). Undoing the exponential in its derivative contributes at most two additional powers of $\mathcal T$. Equation (36) costs at most $\mathcal T^3$ in norm; $A_d\xi$ costs at most $\mathcal T^2$. The pairing therefore costs at most $\mathcal T^{11}e^{-2\alpha\ell}H_*^2$, and (40) leaves one unused power. These deliberately coarse powers are independent of rank and of the fast excitation level.

Combining (39)–(40) gives the promised estimate

$$
\boxed{
|\mathcal B_\Omega[a,a]|
\le C\mathcal T^{12}e^{-\alpha\ell}\|r_\varepsilon a\|^2,
\qquad \alpha\asymp\sqrt\rho.
}
\tag{41}
$$

The single exponential in (41) comes from the simple polarization estimate (39). No claim about the unsigned boundary trace is needed.

## Collar size at the mass scale

For the localized amplitudes already covered by [eigenstate-schur.md](eigenstate-schur.md), assume $\kappa=O(N^k)$, $\rho=N^p$, $p>(5k+17)/2$. Their residual obeys $\|r_\varepsilon a\|^2\le C\kappa^4N^{14}\rho^{-1}$. Thus a sufficient quantitative collar condition is

$$
\boxed{N\mathcal T^{12}\kappa^4N^{14}\rho^{-1}e^{-\alpha\ell}\longrightarrow0.}
\tag{42}
$$

In particular, fixed $\ell>0$ and polynomial $B_1,B_2$ make (42) automatic. This proves boundary smallness at the same $p>(5k+17)/2$ sufficient for the exact Schur dilation defect.

More explicitly, if $B_1+B_2=O(N\kappa\rho)$, then (18) gives $\mathcal T=O(N^{k+p+1})$. It is enough that

$$
\alpha\ell-(16k+11p+27)\log N\longrightarrow+\infty.
\tag{43}
$$

Thus a slow collar of order $\rho^{-1/2}\log N$, with a sufficiently large fixed coefficient and the displayed derivative control, already suffices. These are conditions on a state localized inside a chart; they do not construct a globally norm-retaining partition into such charts.

## Remaining forced identity

For the actual reduced forcing $g[b]=\langle Z_\varepsilon b,f\rangle$, the identity remains

$$
2\varepsilon\|Z_\varepsilon a\|^2+\mathfrak d_\varepsilon[a,a]
=\mathcal B_\Omega[a,a]
+2\operatorname{Im}g[A_sa]-2\operatorname{Re}g[a].
\tag{44}
$$

Equations (38)–(43) control its boundary term in a genuine restricted-domain sense. The variational lift bound and $H^2$ amplitude regularity in [dilation-localization.md](dilation-localization.md) make $A_sa$ an admissible form test without requiring a third slow derivative. Smallness of $g[a]$ alone still does not control the dilation-weighted source $g[A_sa]$. A nonzero lower bound for the localized norm, together with the physical source estimate stated in that note, is needed to turn (44) into a mass-window exclusion.
