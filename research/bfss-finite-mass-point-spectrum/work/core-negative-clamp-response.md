# Removal of the radial clamp source

## Result

The smooth-clamp commutator retained in [the actual radial leakage formula](core-negative-radial-leakage.md) is $o(h)$ on the actual observed packet. The required estimate is an $O(h^{3/2})$ double commutator on the complete local native form space. A fixed spectral buffer needs no stronger $O(h^2)$ estimate.

Keep the notation and the actual compact balanced negative-endpoint observation of that calculation:

$$
\begin{gathered}
t=\chi u,\quad w=Ut,\quad q=f/\eta,\quad
\rho=x^3,\quad \omega=\eta\rho,\\
A_q=h\partial_r+q+\omega,\quad
p=\kappa(q),\quad A_p=h\partial_r+p+\omega,\\
P=\text{the orthogonal projection onto }\ker A_p,\quad
G_p=A_p^*(A_pA_p^*)^{-1},\\
\|z\|_{\mathcal H}^2=\|z\|^2+h^{-1}q_L[U^{-1}z],\quad
C_{p,\alpha}=[p-q,Q_\alpha].
\end{gathered}
\tag{1}
$$

Let $w_0$ be the accepted exact sixteen-mode fermion-vacuum representative, with $\|w_0-w\|_{\mathcal H}=o(1)$. The new conclusions are

$$
\boxed{
C_{p,\alpha}w=o(h),\qquad
C_{p,\alpha}w_0=o(h),\qquad
C_{p,\alpha}Pw=o(h),
}
\tag{2}
$$

and the actual native leakage consequently has the two equivalent descriptions

$$
\boxed{
\begin{aligned}
\frac{q_L[U^{-1}Pw]}h
&=\frac1h\|G_p x^{-1}e_\alpha[K_\alpha,q]w_0\|^2+o(1)\\
&=\frac1h\|G_pQ_\alpha A_qw\|^2+o(1)
\le C\mathfrak E_h+o(1),\\
\mathfrak E_h&=h^{-2}q_L[U^{-1}A_qw].
\end{aligned}
}
\tag{3}
$$

The first norm in (3) keeps the Clifford factor in its actual position relative to $G_p$. Its phase has no effect on that norm.

The remaining nonnegative excess also admits a positive angular response formula:

$$
\boxed{
\mathfrak E_h
=\left\|x^{-1}\frac{[K_\alpha,q]}h w_0\right\|^2+o(1).
}
\tag{4}
$$

Its complete $1+135$ component version is (27). These identities retain the original matrix transport term through equality with the actual excess. They do not show $\mathfrak E_h\to0$ or give a strict lower bound. Neither the orthogonal radial profile nor its weighted version is assumed to be an exact fermion vacuum.

These sixty-second-batch analytic derivations are pending independent review. The accepted inputs are the [full Yukawa derivative column](core-yukawa-mass-image.md), [balanced coefficient estimates](core-configuration-frequency.md), [full native projection estimate](core-negative-angular-native-scale.md), and [actual leakage and constraint-energy excess](core-negative-radial-leakage.md). No external source, search snippet, download, or numerical computation is used. Only this new note is written.

## The complete double commutator

First work in physical Cartesian coordinates on the fixed balanced annular enlargement. Put

$$
q=k\Phi,\quad k=\frac{x}{\nu}=\frac1{x\eta},\quad
\Phi=\delta\mathcal J(A_y),\quad
Q_\alpha=-ih\sum_{j=1}^{D_N}\kappa_j\partial_j+T_\alpha,
\qquad D_N=9d=9/h.
\tag{5}
$$

Here $\kappa_j=c(E_j e_\alpha^{\rm ext})$ is the complete Cartesian configuration Clifford frame. The balanced hypothesis is $\|A_y\|\le a=M/s$, so $\delta a\le Mh$. All input vectors have fixed annular support, and $\nu$ is bounded above and away from zero there.

The accepted force estimate gives $|\nabla\nu|\le Cs\,m(y)\le C_M$, hence $|k|+|\nabla k|\le C_M$. With $F_j=\mathcal J(A_j)$, the full columns satisfy

$$
\begin{aligned}
q_j:=\partial_jq&=k_j\Phi+k\delta F_j,
&\|(q_j)_j\|&\le C_M,\\
[q,q_j]&=k^2\delta^2[\mathcal J(A_y),F_j],
&\|([q,q_j])_j\|&\le C_Mh.
\end{aligned}
\tag{6}
$$

For the second bound, quadratic conjugation has one-particle frequency at most $C\|A_y\|$, so the complete commutator column is bounded by $Ca\sqrt{Nd}$. Use $\delta\sqrt{Nd}=1$ and $\delta a\le Mh$. The scalar derivative term in $q_j$ commutes with $q$. Thus (6) retains every color and configuration derivative index without a factor from the dimension of the fermion module.

Set $B_j=[\kappa_j,q]$. The one-particle Clifford identity gives

$$
B_j=ik\delta\,c(A_yE_je_\alpha^{\rm ext}),\qquad
[q,B_j]=k^2\delta^2c(A_y^2E_je_\alpha^{\rm ext}),
\tag{7}
$$

and therefore $\|B_j\|\le C_Mh$ and $\|[q,B_j]\|\le C_Mh^2$ for every $j$. On the compact common core,

$$
[Q_\alpha,q]
=-ih\sum_j\kappa_jq_j-ih\sum_jB_j\partial_j+[T_\alpha,q].
$$

The two product rules
$[q,\kappa_jq_j]=-B_jq_j+\kappa_j[q,q_j]$ and
$[q,B_j\partial_j]=[q,B_j]\partial_j-B_jq_j$ yield the exact formula

$$
\boxed{
\begin{aligned}
[q,[Q_\alpha,q]]
={}&2ih\sum_jB_jq_j
-ih\sum_j\kappa_j[q,q_j]\\
&-ih\sum_j[q,B_j]\partial_j
+[q,[T_\alpha,q]].
\end{aligned}
}
\tag{8}
$$

The factor two in the first term comes from both product rules. Complete row bounds, with no sharp kinetic estimate, already suffice:

$$
\|(B_j)_{\rm row}\|\le C_Mh\sqrt{D_N},\quad
\|(\kappa_j)_{\rm row}\|=\sqrt{D_N},\quad
\|([q,B_j])_{\rm row}\|\le C_Mh^2\sqrt{D_N}.
\tag{9}
$$

Combine (9) with the full columns (6). The first two terms in (8) have norm at most $C_Mh^2\sqrt{D_N}\|z\|$. The differential term has norm at most $C_Mh^2\sqrt{D_N}\|h\nabla z\|$. Finally,

$$
[q,[T_\alpha,q]]=k^2\delta^2c(A_y^2B_ye_\alpha^{\rm ext}),
\qquad
\|[q,[T_\alpha,q]]\|\le C_Mh^2,
$$

because $|B_ye_\alpha^{\rm ext}|=\nu$ is bounded. Since $\sqrt{D_N}=3h^{-1/2}$, this proves

$$
\boxed{
\|[q,[Q_\alpha,q]]z\|
\le C_Mh^{3/2}(\|z\|+\|h\nabla z\|)
\le C_Mh^{3/2}\|z\|_{\mathcal H}.
}
\tag{10}
$$

The last inequality uses physical positivity and the bounded negative potential on the patch. The combined operators preserve the complete physical Gauss condition. Compact physical form approximation extends (10) to the full local native form domain; individual column components have not been projected away. Unitary conjugation gives the same estimate in the log-radial representation. No self-adjoint Dirichlet charge or charge invariance of a spectral operator domain is needed.

## Smooth nested commutators

Let $b,c$ be fixed smooth functions on a neighborhood of the bounded spectrum of $q$ on the patch. Extend them to compactly supported smooth functions without changing them on that interval. Then

$$
\boxed{
\|[b(q),[Q_\alpha,c(q)]]z\|
\le C_{b,c}h^{3/2}\|z\|_{\mathcal H}.
}
\tag{11}
$$

Here is the functional-calculus step, including its large Fourier parameter bound. Put $V_t=e^{itq}$. The accepted full native commutator estimate implies

$$
\|V_tz\|_{\mathcal H}
\le e^{C\sqrt h|t|}\|z\|_{\mathcal H}.
\tag{12}
$$

Two applications of Duhamel's formula express $[V_s,[Q_\alpha,V_t]]$ as a double integral of the operator in (10), with unitary factors on either side. For $|s|+|t|\le h^{-1/4}$, (10)–(12) bound it by
$Ch^{3/2}|st|\|z\|_{\mathcal H}$.

For the complementary range, the ordinary derivative column in (6) gives the independent estimate

$$
\|Q_\alpha V_tz\|
\le C\left(\|z\|+\sqrt h\|z\|_{\mathcal H}
+h|t|\|z\|\right).
\tag{13}
$$

Indeed $\|h\nabla V_tz\|\le\|h\nabla z\|+Ch|t|\|z\|$, and the compact potential is bounded. Expanding the nested commutator into its four terms now gives a polynomial bound in $|s|+|t|$ times $\|z\|_{\mathcal H}$. The Fourier transforms of the fixed smooth extensions are Schwartz, so this complementary integral is $O(h^A)\|z\|_{\mathcal H}$ for any prescribed fixed $A$. Integrating the small-parameter double Duhamel bound proves (11). This step uses only the already proved estimate on the complete form space.

## The fixed buffer removes the clamp response

Let $I$ be the carrying negative interval with the radial buffer used in constructing $p$. Write $r(q)=p-q$. Choose a fixed smooth function $\theta$, zero on $I$ and one wherever $r$ is nonzero on the spectrum under consideration. Thus $r\theta=r$. The accepted actual tail estimate is

$$
\|\mathbf1_{\mathbb R\setminus I}(q)w\|=o(\sqrt h),\qquad
Q_\alpha w=o(\sqrt h),\qquad \|w\|_{\mathcal H}=O(1).
\tag{14}
$$

The ordinary tail and the coarse native commutator bound for each fixed smooth function give

$$
\|\theta(q)w\|_{\mathcal H}+\|r(q)w\|_{\mathcal H}=o(1).
\tag{15}
$$

For example, $Q_\alpha\theta(q)w=\theta(q)Q_\alpha w+[Q_\alpha,\theta(q)]w$, with the last term $O(h)$. The $L^2$ norm of $\theta(q)w$ is controlled by (14). The same argument applies to $r$.

The elementary identity $r\theta=r$ now gives the useful three-term decomposition

$$
[Q_\alpha,r(q)]w
=[Q_\alpha,r(q)]\theta(q)w
+[Q_\alpha,\theta(q)]r(q)w
+[r(q),[Q_\alpha,\theta(q)]]w.
\tag{16}
$$

The first two terms are $o(h)$ by the full $O(h)$ native commutator estimate and (15). The last is $O(h^{3/2})$ by (11). This proves the first assertion in (2). Quantitatively, with $E_{\rm bad}=\mathbf1_{\mathbb R\setminus I}(q)$, the same proof gives

$$
\frac{\|C_{p,\alpha}w\|}{h}
\le C\left(
\|E_{\rm bad}w\|+h^{-1/2}\|Q_\alpha w\|
+\sqrt h\|w\|_{\mathcal H}\right).
\tag{17}
$$

No derivative of the sharp projection $E_{\rm bad}$ has been taken. It is used only to bound the ordinary norm of fixed smooth cutoffs.

The other two assertions in (2) also follow on the actual form domain. For $w_0-w=o_{\mathcal H}(1)$, the coarse $O(h)$ commutator estimate suffices. For $Pw-w$, use its accepted bounded native norm and small $L^2$ norm with the refined estimate

$$
\|C_{p,\alpha}z\|
\le Ch\left(\|z\|^2+\|z\|\|z\|_{\mathcal H}
+\sqrt h\|z\|_{\mathcal H}^2\right)^{1/2}.
\tag{18}
$$

This is the difference of the previously established refined estimates for $p$ and $q$. The same exponential collar convention as in the accepted projection theorem returns every auxiliary uncut profile to the native physical domain.

## Independence of the profile convention

If two fixed smooth negative clamps agree with $q$ on a neighborhood of $I$, their conditional projections $P_1,P_2$ agree pointwise on that Yukawa spectral range. Choose $\theta$ as above, equal to one wherever the two clamps differ. Functional calculus in the entire Yukawa fiber gives

$$
(P_1-P_2)w=(P_1-P_2)\theta(q)w.
$$

The full native boundedness of both projections and (15) imply

$$
\boxed{\|(P_1-P_2)w\|_{\mathcal H}=o(1).}
\tag{19}
$$

Thus the actual native profile and its leading energy are independent of the fixed clamp extension, up to the indicated small error. This statement does not identify that profile with the original observation in native norm.

There is also native agreement with the weighted projection $\mathcal P_w$ of the preceding calculation. For a fixed clamp its formula is
$\mathcal P_w=T m^{-1}T^*x^{-2}$, where $m=T^*x^{-2}T$. Conditional Gamma moments give

$$
\|\mathcal P_w-P\|_{L^2\to L^2}=O(\sqrt h).
\tag{20}
$$

To see this directly, in each parameter fiber the two projections have the same unit vector $g$ as their range. The squared norm of the difference of their dual vectors is
$\operatorname{Var}_g(x^{-2})/\langle x^{-2}\rangle_g^2=O(h)$, uniformly on the negative compact parameter interval. This uses only fixed positive and negative Gamma moments.

Put $r_w=(1-P)w$. Since $\mathcal P_wP=P$, the profile difference is $\mathcal P_wr_w$. Its ordinary norm tends to zero. The accepted refined charge commutator applied to $r_w$ gives $[Q_\alpha,\mathcal P_w]r_w=o(\sqrt h)$. In addition, $PQ_\alpha r_w=o(\sqrt h)$ and $Q_\alpha r_w=O(\sqrt h)$ by the accepted compressed-charge theorem. Equation (20) therefore gives

$$
Q_\alpha\mathcal P_wr_w
=PQ_\alpha r_w+(\mathcal P_w-P)Q_\alpha r_w
+[Q_\alpha,\mathcal P_w]r_w=o(\sqrt h).
$$

Consequently

$$
\boxed{\|\mathcal P_ww-Pw\|_{\mathcal H}=o(1).}
\tag{21}
$$

The Gamma collar estimate makes (20)–(21) valid for the actual compact realizations. Equations (19)–(21) remove these choices of projection convention without claiming that the remaining radial leakage vanishes.

## The positive angular response of the excess

The accepted actual source calculation gives

$$
\begin{aligned}
[A_q,Q_\alpha]w&=-Q_\alpha A_qw+o(h),\\
[A_q,Q_\alpha]w_0
&=-ix^{-1}e_\alpha[K_\alpha,q]w_0+o(h^{3/2}).
\end{aligned}
\tag{22}
$$

The full native bound $[A_q,Q_\alpha]:\mathcal H\to L^2$ of order $h$ permits comparison of these two sources, since $w_0-w=o_{\mathcal H}(1)$. It follows that

$$
\boxed{
Q_\alpha A_qw
=ix^{-1}e_\alpha[K_\alpha,q]w_0+o(h).
}
\tag{23}
$$

Both main terms have norm $O(h)$. Since $e_\alpha$ is unitary and commutes with the scalar radial weight, taking squared norms in (23) proves (4). This argument transfers a controlled physical commutator; it never differentiates the norm-small comparison $w-w_0$ as an ordinary angular error.

Substituting (2) into the two accepted leakage identities proves (3). The radial resolvent remains between the angular response and its norm. In particular (3) is a sufficient upper bound by the excess, not an equality of the leakage and the unweighted excess.

The same argument works uniformly for every real unit external spinor $k\in\mathbb R^{16}$. In the notation of the accepted symmetric angular matrix,

$$
K(k)=\sum_{\alpha,\beta}k_\alpha k_\beta
\mathcal K_{\alpha\beta},\qquad
\mathfrak E_h=
\left\|x^{-1}\frac{[K(k),q]}h w_0\right\|^2+o(1).
\tag{24}
$$

Uniformity follows from the fixed finite external dimension and the actual vacuum equations for all sixteen modes. Let
$\overline K=\frac1{16}\sum_\alpha\mathcal K_{\alpha\alpha}$ and
$\mathcal T_{\alpha\beta}=\mathcal K_{\alpha\beta}-\delta_{\alpha\beta}\overline K$. Averaging (24) over the unit sphere in $\mathbb R^{16}$ gives

$$
\boxed{
\mathfrak E_h
=\left\|x^{-1}\frac{[\overline K,q]}h w_0\right\|^2
+\frac1{144}\sum_{\alpha,\beta}
\left\|x^{-1}\frac{[\mathcal T_{\alpha\beta},q]}h w_0\right\|^2+o(1).
}
\tag{25}
$$

The trace and trace-free cross term has zero average. The fourth-moment coefficient is $2/(16\cdot18)=1/144$.

For the real symmetric trace-free Clifford basis $S\in\{\gamma^i,\gamma^{ijkl}\}$, with squared Hilbert--Schmidt norm sixteen, use the actual angular operators $G_S=\sum_{\alpha,\beta}S_{\alpha\beta}\mathcal K_{\alpha\beta}$. Orthogonality gives

$$
\sum_{\alpha,\beta}
\|[\mathcal T_{\alpha\beta},q]v\|^2
=\frac1{16}\sum_S\|[G_S,q]v\|^2.
\tag{26}
$$

Thus the complete positive response is

$$
\boxed{
\mathfrak E_h
=\left\|x^{-1}\frac{[\overline K,q]}h w_0\right\|^2
+\frac1{2304}\sum_{S\in\{\gamma^i,\gamma^{ijkl}\}}
\left\|x^{-1}\frac{[G_S,q]}h w_0\right\|^2+o(1).
}
\tag{27}
$$

This is a positive representation of the actual excess previously written as an angular derivative square plus matrix transport. It is not the earlier deficit with $G_Sw_0$ in place of $[G_S,q]w_0/h$. Smallness of $G_Sw_0$ at its accepted scale does not control $G_S(qw_0)$ or the commutator in (27).

## Remaining issue

The fixed clamp source is now removed at the required native scale, and the allowed choices of radial projection agree in native norm. The remaining physical quantity is the actual nonnegative excess $\mathfrak E_h$, with the positive response decomposition (27) and the resolvent-weighted leakage formula (3).

No vanishing theorem or strict lower bound for that response is proved here. The moving vacuum projection, occupation commutators, and complete Gauss constraint remain in the accepted source identities used to obtain it. In particular exact radial-profile and exact fermion-vacuum equations have not been imposed simultaneously on the constructed profile. The original finite-mass positive point-spectrum question remains unresolved.

## Coupling continuation

The [excess coupling](core-negative-excess-coupling.md) identifies the radial excess on the equivalent norm-degenerating branches with a positive spatially weighted raw transverse mass. The complete scalar and 135-component angular responses are images of that same unresolved high-energy defect.
