# Stopped weighted energy and the child spectral band

## Result and scope

The actual stopping geometry permits a free-center weight that commutes exactly with every stopped Hamiltonian. This gives a uniform first-moment bound for stopped spectral energy strictly above the total canonical energy, and a reduction of the remaining weighted stopped-energy problem to a bounded positive child-energy band. No child eigenstate premise is used.

Let $\eta=\mathfrak F\Psi$ be the original analyzed coefficient and $M=\|\Psi\|$. Retain the actual canonical equation

$$
T_\alpha\eta=q\eta\Gamma_\alpha+g_\alpha,
\qquad T_\alpha=S_\alpha+D_\alpha,
\qquad H_{\rm can}=H_s+H_f=T_\alpha^2,
\qquad H_s=S_\alpha^2.
\tag{1}
$$

Here $H_s$ is the sum of all stopped interacting child Hamiltonians on each original terminal product; the definition includes the direct sum over terminal labels. Put

$$
G=\|\Omega g\|_{\rm rms}<\infty,
\qquad \Omega=(R^2+|y|^2+|z|^2)^{1/2},
\qquad \zeta=(R^2+|z|^2)^{1/2},
\qquad w_L=\frac{L\zeta}{L+\zeta},
\qquad h_L=\frac{L\Omega}{L+\Omega}.
\tag{2}
$$

The accepted source is $g=s-B\eta$, with $G\le R^{-3/2}S_*+L_{N,0}M$ as in [Weighted escape](stopped-weighted-escape.md), equation (6). We take $R\ge1$ and $L\ge R$.

Define the free-center-weighted stopped energy and its spectral measure by

$$
\mathcal E_s^L[\eta]=\frac1{16}\sum_\alpha\|\sqrt{w_L}S_\alpha\eta\|^2
=\int_0^\infty\lambda\,d\nu_L(\lambda),
\qquad
\nu_L(I)=\|\sqrt{w_L}\,\mathbf1_I(H_s)\eta\|^2.
\tag{3}
$$

For a constant $c_D$ depending only on the fixed free-charge normalization, set

$$
\mathcal D=2qMG+R^{-1}(G+c_DM)^2.
\tag{4}
$$

The new bounds, uniform in $L$, are

$$
\boxed{
\begin{aligned}
\int_{(q^2,\infty)}(\lambda-q^2)\,d\nu_L(\lambda)&\le\mathcal D,\\
\mathcal E_s^L[\mathbf1_{[q^2+\varepsilon,\infty)}(H_s)\eta]
&\le\frac{q^2+\varepsilon}{\varepsilon}\mathcal D
\qquad(\varepsilon>0).
\end{aligned}
}
\tag{5}
$$

The actual stopped support gives, with $c_*=(16/15)^{1/2}$ and $A=\sqrt{5N}\,R_0$,

$$
\boxed{
\mathcal E_s^L[\eta]\le E_s^L[\eta]
\le c_*\mathcal E_s^L[\eta]+A E_s[\eta].
}
\tag{6}
$$

Here $R_0$ is the fixed moving-core floor in the unchanged forest. The last term is finite and independent of $L$. Consequently for every $0<a<q^2+\varepsilon$,

$$
\boxed{
E_s^L[\eta]
\le c_*a\|\sqrt{h_L}\eta\|^2
+c_*(q^2+\varepsilon)
\|\sqrt{w_L}\,\mathbf1_{(a,q^2+\varepsilon)}(H_s)\eta\|^2
+c_*\frac{q^2+\varepsilon}{\varepsilon}\mathcal D
+A E_s[\eta].
}
\tag{7}
$$

Thus the very-low-child-energy sector has an arbitrarily small coefficient in a weighted escape inequality, and the child spectrum above $q^2+\varepsilon$ has a uniform first moment. A fixed bounded positive spectral band remains. It can include continuous child spectrum, sums of energies of different stopped factors, and a terminal threshold at $q^2$; none is replaced by a positive child atom.

This is a forty-fourth-batch forward derivation, pending independent review. It uses the completed weighted escape and stopped-current assembly at their stated scopes without auditing them. The [actual stopping support](adaptive-forest-frame.md), equations (38)–(43), is the only additional geometric input. The original spectral existence question remains unresolved.

## Actual radius replacement

The unchanged forest gives, on the support of its actual analyzed coefficient,

$$
|y|^2\le5NR_0^2+\frac{|z|^2}{15}.
\tag{8}
$$

Each $S_\alpha$ is a local first-order differential operator plus a multiplication operator. Hence the distributional support of $S_\alpha\eta$ is contained in the support of $\eta$. Both are Hilbert vectors by the established canonical graph bound. The same support inequality therefore applies to the weighted energy density.

Equation (8) implies

$$
\zeta\le\Omega\le c_*\zeta+A.
\tag{9}
$$

For $f_L(t)=Lt/(L+t)$ one has $0\le f_L'\le1$ and $f_L(ct)\le c f_L(t)$ when $c\ge1$. Consequently

$$
w_L\le h_L\le c_*w_L+A
\tag{10}
$$

on the actual support. Multiplication by $|S_\alpha\eta|^2$, integration and averaging prove (6). No spectral projection is claimed to preserve the stopping cone. The cone is used only before the spectral decomposition, on $S_\alpha\eta$ itself.

The same argument gives $\|\sqrt{w_L}\eta\|^2\le\|\sqrt{h_L}\eta\|^2\le c_*\|\sqrt{w_L}\eta\|^2+A M^2$. Thus the corresponding mass moments are also equivalent up to a uniform finite error.

## Projected charge identity

Let $P=\mathbf1_I(H_s)$ for any Borel set $I\subset[0,\infty)$. The canonical tensor product and graded product relations imply strong commutation of $P$ with $T_\alpha$, $S_\alpha$, $D_\alpha$, $w_L$, and the right action $\Gamma_\alpha$. The scalar multiplier $w_L$ depends only on the free centers, so its commutation with $H_s$ is exact even for a discontinuous spectral projection.

Write $r_L=\sqrt{w_L}$ and $u_L=r_LP\eta$. At fixed $L$, $r_L$ is bounded and has bounded first derivative. It preserves the canonical charge domain, and

$$
T_\alpha u_L=q u_L\Gamma_\alpha+k_{\alpha,L},
\qquad
k_{\alpha,L}=r_LPg_\alpha+[D_\alpha,r_L]P\eta.
\tag{11}
$$

Since $L,\zeta\ge R$, one has $w_L\ge R/2$, $|dw_L|\le1$ and $|dr_L|\le C R^{-1/2}$. Also $w_L\le\zeta\le\Omega$ globally, without the actual-support restriction. Strong commutation therefore gives

$$
\begin{aligned}
\|w_LPg\|_{\rm rms}&\le G,\\
\|r_LPg\|_{\rm rms}&\le R^{-1/2}G,\\
\|k_L\|_{\rm rms}&\le R^{-1/2}(G+c_DM).
\end{aligned}
\tag{12}
$$

For the second line, $w_L\le\Omega^2/R$, so the estimate follows after commuting $P$ through $r_L$. There is no assertion that $P$ commutes with the full radius $\Omega$.

The derivative contribution to the cross term with $q$ vanishes exactly:

$$
\operatorname{Re}\langle u_L\Gamma_\alpha,[D_\alpha,r_L]P\eta\rangle=0.
\tag{13}
$$

Indeed $[D_\alpha,r_L]=-ic_{\alpha,f}(dr_L)$ is skew-adjoint, while multiplication by $r_L$ and the self-adjoint right action $\Gamma_\alpha$ commute with it. Their product is skew-adjoint. The expectation in (13) is therefore purely imaginary.

Taking the squared norm of (11), using $\Gamma_\alpha^2=I$, and averaging yields the exact identity

$$
\boxed{
q_{\rm can}[u_L]-q^2\|u_L\|^2
=\frac{2q}{16}\sum_\alpha
\operatorname{Re}\langle P\eta\Gamma_\alpha,w_LPg_\alpha\rangle
+\|k_L\|_{\rm rms}^2
=:\mathcal R_{P,L}.
}
\tag{14}
$$

Equations (12) and $\|P\eta\|\le M$ imply $|\mathcal R_{P,L}|\le\mathcal D$, independently of the Borel set $I$ and of $L$. This argument requires only a one-radius-weight canonical source. It does not differentiate $g$ or $B$.

Because $r_L$ commutes with $S_\alpha$, the left side also equals

$$
\int_I(\lambda-q^2)\,d\nu_L(\lambda)+q_f[u_L].
\tag{15}
$$

The free form is nonnegative. Taking $I=(q^2,\infty)$ proves the first line of (5). For $I=[q^2+\varepsilon,\infty)$, the same identity first gives

$$
\nu_L(I)\le\mathcal D/\varepsilon,
\qquad
\int_I\lambda\,d\nu_L
\le\mathcal D+q^2\nu_L(I)
\le\frac{q^2+\varepsilon}{\varepsilon}\mathcal D.
\tag{16}
$$

This proves the second line. The entire proof uses charge-form vectors; $H_{\rm can}\eta$ need not be a Hilbert vector. Sharp child spectral projections preserve the charge form because they commute with the canonical sum of squares.

## Remaining band

The spectral partition $[0,a]\cup(a,q^2+\varepsilon)\cup[q^2+\varepsilon,\infty)$ is orthogonal also after multiplication by $\sqrt{w_L}$. Its low part satisfies

$$
\int_{[0,a]}\lambda\,d\nu_L\le a\nu_L([0,a])
\le a\|\sqrt{w_L}\eta\|^2.
\tag{17}
$$

The middle part is at most $(q^2+\varepsilon)\nu_L((a,q^2+\varepsilon))$, while the last is bounded by (16). Combining these estimates with (6) proves (7).

The same exact orthogonality yields a useful equivalence for the high stopped-energy sector at any fixed $a>0$:

$$
\begin{aligned}
\sup_L\mathcal E_s^L[\mathbf1_{(a,\infty)}(H_s)\eta]<\infty
\quad\Longleftrightarrow\quad
\|\zeta^{1/2}\mathbf1_{(a,q^2+\varepsilon)}(H_s)\eta\|<\infty.
\tag{18}
\end{aligned}
$$

The implication from right to left uses (16); the reverse uses $\lambda>a$ on the middle band. Monotone convergence replaces $w_L$ by $\zeta$. The constants may depend on $a$ and $\varepsilon$, which are fixed before $L\to\infty$.

Equation (18) does not cover the entire arbitrarily-low-energy sector at once. Its role is different: equation (17) makes that sector perturbative whenever a complete weighted escape estimate has a strictly positive coefficient on the mass moment. The remaining estimate is then a positive child-energy band moment, not a bound obtained from unweighted stopped energy.

## Spectral balance

There is a stronger measure statement behind (14). For a Borel set $I$, define

$$
\mu_{f,L}(I)=q_f[\sqrt{w_L}\,\mathbf1_I(H_s)\eta].
\tag{19}
$$

Because $H_s$ strongly commutes with the free form, this is a finite positive measure for fixed $L$. Likewise, the source cross term in (14) defines a finite real signed measure, and the $k$ term defines a positive measure. Their sum $\sigma_L$ satisfies

$$
\boxed{
\mu_{f,L}+(\lambda-q^2)\nu_L=\sigma_L,
\qquad \|\sigma_L\|_{\rm TV}\le\mathcal D.
}
\tag{20}
$$

To prove the total-variation bound rather than only a bound for each set, take any finite Borel partition $\{I_j\}$ and write $P_j=\mathbf1_{I_j}(H_s)$. Orthogonality and Cauchy–Schwarz give

$$
\sum_j\left|\frac{2q}{16}\sum_\alpha
\operatorname{Re}\langle P_j\eta\Gamma_\alpha,w_LP_jg_\alpha\rangle\right|
\le2q\left(\sum_j\|P_j\eta\|^2\right)^{1/2}
\left(\frac1{16}\sum_{j,\alpha}\|P_jw_Lg_\alpha\|^2\right)^{1/2}
\le2qMG.
\tag{21}
$$

The multiplier $[D_\alpha,r_L]$ commutes with $H_s$: it is a free Clifford coefficient times a function of the free centers, whereas $H_s$ is even and acts only in the stopped factors. Thus $k_{P_j,L}=P_jk_L$ and

$$
\sum_j\|k_{P_j,L}\|_{\rm rms}^2
\le\|k_L\|_{\rm rms}^2
\le R^{-1}(G+c_DM)^2.
\tag{22}
$$

Taking the supremum over finite partitions proves (20).

Above $q^2$, both terms on the left of (20) are nonnegative. Below $q^2$, the statement is a precise balance between free energy and the missing stopped spectral energy:

$$
\left\|\mu_{f,L}|_{[0,q^2]}
-(q^2-\lambda)\nu_L|_{[0,q^2]}\right\|_{\rm TV}
\le\mathcal D.
\tag{23}
$$

The endpoint $\lambda=q^2$ has no positive mass coefficient in (23). Neither (20) nor (23) identifies that endpoint with an eigenvalue of a particular child. All spectral variables refer to the actual sum of stopped Hamiltonians on each unchanged terminal product.

## Conditional absorption

Suppose the independent full-current assembly supplies constants $\gamma>0$, $K>0$ and $C<\infty$, independent of $L$, with

$$
\gamma q^2 X_L\le K E_s^L[\eta]+C,
\qquad X_L=\|\sqrt{h_L}\eta\|^2.
\tag{24}
$$

This includes the form of equation (46) in the weighted escape note. Equation (24) is an explicit premise here, not a result supplied by the present stopped-energy argument.

Choose

$$
a=\min\left\{\frac{q^2}{2},\frac{\gamma q^2}{2Kc_*}\right\},
\qquad b=q^2+\varepsilon,
\qquad P_{a,b}=\mathbf1_{(a,b)}(H_s).
\tag{25}
$$

Then (7) and (24) give

$$
\boxed{
\frac{\gamma q^2}{2}X_L
\le Kc_*b\|\sqrt{w_L}P_{a,b}\eta\|^2
+Kc_*\frac b\varepsilon\mathcal D
+KA E_s[\eta]+C.
}
\tag{26}
$$

In particular the single actual band estimate

$$
\boxed{\|\zeta^{1/2}P_{a,b}\eta\|<\infty}
\tag{27}
$$

would close the first-moment argument once (24) is available. It is sufficient to control this band; a separate uniform bound on the complete $E_s^L$ need not be assumed in advance. The low stopped spectrum is absorbed by its small spectral energy, and the spectrum above $b$ is handled by the proved excess estimate.

Conversely, if $X_L\to\infty$, (26) requires a definite positive fraction of its divergence in that actual band:

$$
\liminf_{L\to\infty}
\frac{\|\sqrt{w_L}P_{a,b}\eta\|^2}{X_L}
\ge\frac{\gamma q^2}{2Kc_*b}.
\tag{28}
$$

This is a necessary spectral concentration statement for the original coefficient, conditional only on the stated full-current inequality. It is stronger than a lower bound on unweighted stopped energy, but it remains a spectral-band statement and has no atomic conclusion.

## Surviving canonical shell

The unresolved interval in (27) is not removed merely by keeping all sixteen charge equations. One can see the exact algebra on a joint positive spectral fiber of $H_s,H_f$ with values $\lambda_s,\lambda_f>0$. The normalized operators

$$
U_\alpha=S_\alpha/\sqrt{\lambda_s},
\qquad V_\alpha=D_\alpha/\sqrt{\lambda_f}
\tag{29}
$$

satisfy $\{U_\alpha,U_\beta\}=\{V_\alpha,V_\beta\}=2\delta_{\alpha\beta}$ and $\{U_\alpha,V_\beta\}=0$. Set

$$
K_0=-\frac12\sum_\beta U_\beta V_\beta.
\tag{30}
$$

Each $U_\beta V_\beta$ is skew-adjoint. Direct Clifford multiplication gives

$$
[K_0,U_\alpha]=V_\alpha,
\qquad [K_0,V_\alpha]=-U_\alpha,
\qquad
e^{\theta K_0}U_\alpha e^{-\theta K_0}
=\cos\theta\,U_\alpha+\sin\theta\,V_\alpha.
\tag{31}
$$

On the canonical shell $\lambda_s+\lambda_f=q^2$, choosing $\cos\theta=\sqrt{\lambda_s}/q$ and $\sin\theta=\sqrt{\lambda_f}/q$ makes the last expression equal to $T_\alpha/q$ simultaneously for every $\alpha$. This is an identity in the actual stopped/free canonical superalgebra. It does not construct a physical eigenstate, assert that a specified spectral fiber is present, or preserve the actual analysis range under this fiberwise rotation.

Thus the residual band requires a dynamical estimate on the actual coefficient, including its original correction and stopping transitions. Potential estimates that only bound the canonical total energy, or purely algebraic compatibility of the sixteen charges, do not supply (27). The band may contain continuous stopped spectrum and the terminal threshold $H_s=q^2$; a proof treating only child eigenprojections would leave the former unresolved. No uniform full stopped-energy moment or positive point-spectrum conclusion is asserted here.

## Combination with the completed actual assembly

The simultaneous [weighted assembly](stopped-weighted-assembly.md), equation (36), is now available with the original spectator cost retained. Write its conclusion and the actual forced energy identity as

$$
E_f^L\le K_NE_{s,\Omega}^L+\mathcal S^L+CM^2,
\qquad
q^2X_L=E_f^L+E_{s,\Omega}^L+O(M^2),
\qquad X_L=\|\sqrt{h_L(\Omega)}\eta\|^2.
\tag{32}
$$

All constants here are independent of $L$; $q>0$ is fixed in the original massive band. Put $K=K_N+1$. Using the comparison of the original coefficient with the free-center weight, and absorbing only the bounded unweighted stopped energy into the constant, gives

$$
q^2X_L\le Kc_*E_{s,z}^L+\mathcal S^L+CM^2.
\tag{33}
$$

Choose $a=q^2/(2Kc_*)$ after harmlessly enlarging $K\ge1$, and put $b=q^2+\epsilon$ for any fixed $\epsilon>0$. The low spectral part costs at most $aX_L$, since $w_L\le h_L(\Omega)$ on the original coefficient. The excess-energy estimate bounds the part above $b$ by $b\mathcal D/\epsilon$. Therefore the actual unconditional combination is

$$
\boxed{
\frac{q^2}{2}X_L
\le Kc_*b\|\sqrt{w_L}\mathbf1_{(a,b)}(H_s)\eta\|^2
+\mathcal S^L+C_{N,R,q,\epsilon}M^2.
}
\tag{34}
$$

The source budget is homogeneous in the input norm, so the finite excess-energy error has been included in the final constant. This derivation does not assume spectator absorption. A uniform bound on the displayed actual spectral-band moment and on $\mathcal S^L$ is sufficient for the first total-radius moment. Alternatively, a separately established spectator absorption margin reduces the requirement to the band alone as described above. Neither bound is supplied here. The original outside-energy cost and the actual positive stopped spectral band are the two remaining terms in (34).

## Forty-fifth-batch continuation

The [explicit spectator absorption](stopped-spectator-absorption.md) removes the separate spectator budget for an admissible profile with $K_3\le26$. The remaining sufficient condition is one positive stopped-band first moment. The [two-source propagation theorem](stopped-band-propagation.md) identifies weighted zeroth-order and divergence conditions uniform through all child thresholds, and closes an actual same-product scalar remainder under a point-child moment premise. The full transported correction and continuous stopped band remain open.
