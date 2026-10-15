# The actual radial leakage and its angular source

## Result

The remaining native radial leakage from [the preceding projection theorem](core-negative-angular-native-scale.md) has a simpler actual source. A Jacobi identity makes the occupation commutator cancel the angular derivative of the scalar radial-profile parameter exactly. On the exact fermion-vacuum representative, the surviving source is the angular commutator $[K_\alpha,q]$. The smooth-clamp commutator remains separately present.

There is also an actual energy identity for the small radial residual. Its energy divided by $h^2$ equals the excess energy of the multiplication constraint over the energy of the dilation image. This excess has the explicit angular expression (28), including a matrix transport term. It bounds the unclamped part of the radial leakage, but its vanishing is not established.

Keep the compact balanced negative-endpoint observation $t=\chi u$, its enclosing observations, and the native physical realization from the preceding three batches. Write

$$
\begin{gathered}
h=d^{-1},\quad D_N=9d,\quad r=\log x,\quad
U t=x^{D_N/2}t=:w,\\
\nu=x^2\eta,\quad q=f/\eta,\quad \rho=x^3,\quad
\omega=\eta\rho=x\nu,\quad F=q+\omega,\\
\mathscr D=h(y\cdot\nabla+D_N/2),\qquad
A_q=U\mathscr D U^{-1}+F=h\partial_r+F.
\end{gathered}
\tag{1}
$$

The smooth negative clamp is $p=\kappa(q)$, $A_p=h\partial_r+p+\omega$, and $P$ is the full conditional radial-kernel projection for $A_p$. Set

$$
G_p=A_p^*(A_pA_p^*)^{-1},\qquad
C_{p,\alpha}=[p-q,Q_\alpha],\qquad
\|z\|_{\mathcal H}^2=\|z\|^2+h^{-1}q_L[U^{-1}z].
\tag{2}
$$

Charges below are conjugated by $U$ when acting on log-radial vectors. The accepted partner gap gives $\|G_p\|\le C h^{-1/2}$. Let $w_0$ be the exact sixteen-mode vacuum representative from the preceding batch, so that $\|w_0-w\|_{\mathcal H}=o(1)$ and $Q_\alpha w_0=o(\sqrt h)$. Then the new actual source formula is

$$
\boxed{
\frac{q_L[U^{-1}Pw]}h
=\frac1h\left\|G_p\left(
-ix^{-1}e_\alpha[K_\alpha,q]w_0
+C_{p,\alpha}w_0\right)\right\|^2+o(1).
}
\tag{3}
$$

The complete fermionic occupation and the moving vacuum projection are retained in the derivation. Neither term inside (3) has been proved $o(h)$ in $L^2$, or small in the weaker radial norm sufficient for (3). Thus the result does not prove native form convergence of the conditional profile or exclude the negative branch.

These sixty-first-batch analytic results are pending independent review. They use the accepted [physical angular form](core-negative-radial-angular-form.md), [native projection estimate](core-negative-angular-native-scale.md), [radial annihilator](core-negative-angular-compatibility.md), and [balanced constraint-image estimate](core-configuration-frequency.md). No external source, search snippet, download, or numerical computation is used. Only this new note is written in this batch.

## A coefficient identity from Jacobi

Use the full physical coefficient conventions $2B_y=-sA_yE_y$ and $B_y^{\mathsf T}B_y=\nu_y^2 I$. In a compact real Lie algebra with invariant positive inner product, let $\mathsf Y_i=\operatorname{ad}_{y_i}$. The square of $A_y$ is the square of $\sum_i\mathsf Y_i\otimes\gamma^i$; its overall sign convention is immaterial for this square. Expanding its action on $E_y$ gives

$$
A_y^2E_y
=\sum_{k,i,j}[y_k,[y_i,y_j]]\,
\gamma^k\gamma^i\gamma^j
=2\sum_{i,j}[y_i,[y_i,y_j]]\,\gamma^j.
\tag{4}
$$

The gamma-grade-three term vanishes by the Jacobi identity. The gamma-grade-one terms give the last expression. On the other hand,

$$
\nu_y^2=\frac{s^2}{2}\sum_{i,j}\|[y_i,y_j]\|^2,
\qquad
(\nabla\nu_y^2)_j=-2s^2\sum_i[y_i,[y_i,y_j]].
$$

Consequently

$$
\boxed{A_y^2E_y=-s^{-2}E_{\nabla\nu_y^2}.}
\tag{5}
$$

At $x=1$, put

$$
\mathsf U=E_n,\quad \mathsf V=B_n/\eta,\quad
\Lambda=-\frac{sA_n}{2\eta},\quad
R=(I+\Lambda^2)\mathsf U.
$$

Here $\Lambda\mathsf U=\mathsf V$ and $\mathsf U^{\mathsf T}\mathsf U=\mathsf V^{\mathsf T}\mathsf V=I$. The quartic homogeneity of $\nu_y^2$ implies
$\nabla\nu_y^2|_{y=n}=4\eta^2n+\nabla_S\eta^2$. Substitution into (5) yields the exact formula

$$
\boxed{R=-\frac12 E_{\nabla_S\log\eta}.}
\tag{6}
$$

Thus the failure of the active Clifford frame to be closed under the one-particle Yukawa rotation is precisely a scalar angular-gradient term. It is not an independent source that can be discarded.

## The occupation cancellation

For one actual charge label, write

$$
e_\alpha=c(\mathsf U e_\alpha^{\rm ext}),\quad
j_\alpha=T_\alpha/\nu=c(\mathsf V e_\alpha^{\rm ext}),\quad
a_\alpha=e_\alpha-ij_\alpha,\quad
n_\alpha=a_\alpha^*a_\alpha/4,
\quad r_\alpha=c(R e_\alpha^{\rm ext}).
$$

In this paragraph $j_\alpha$ is a Clifford multiplier, not a rotation generator. The quadratic-lift convention gives $[q,c(Z)]=2ihc(\Lambda Z)$, hence

$$
\begin{aligned}
[q,e_\alpha]&=2ihj_\alpha=2h(e_\alpha-a_\alpha),\\
[q,j_\alpha]&=2ih(-e_\alpha+r_\alpha),\\
[q,n_\alpha]&=h e_\alpha r_\alpha
=-\frac h2e_\alpha c(E_{\nabla_S\log\eta}e_\alpha^{\rm ext})
=\frac12[K_\alpha,\log\eta].
\end{aligned}
\tag{7}
$$

The last equality is the scalar product rule for the actual angular Dirac operator. In particular $[q,n_\alpha]$ is generally nonzero even on a vacuum vector. Its coefficient is fixed by (6).

Define $H_\alpha=K_\alpha+q+2\omega n_\alpha$. Since $\omega=\eta\rho$, equation (7) gives
$2\omega[n_\alpha,q]=-[K_\alpha,\omega]$. Expanding the entire commutator therefore gives

$$
\begin{aligned}
[H_\alpha,A_q]
&=[K_\alpha,q]+[K_\alpha,\omega]
-6h\omega n_\alpha+2\omega[n_\alpha,q]\\
&=\boxed{[K_\alpha,q]-6h\omega n_\alpha.}
\end{aligned}
\tag{8}
$$

This is the promised cancellation of the angular $\eta$ derivative. It is a full differential coefficient identity before any vacuum or profile approximation.

The exact polar charge is $Q_\alpha=ix^{-1}e_\alpha(H_\alpha-A_q)$. Also,

$$
[A_q,x^{-1}e_\alpha]
=h x^{-1}(e_\alpha-2a_\alpha),\qquad
(e_\alpha-2a_\alpha)e_\alpha=4n_\alpha-3.
$$

Together with (8), this proves

$$
\boxed{
[A_q,Q_\alpha]
=h(4n_\alpha-3)Q_\alpha
-ix^{-1}e_\alpha[K_\alpha,q]
+6ihx^{-1}e_\alpha\omega n_\alpha.
}
\tag{9}
$$

For the exact vacuum representative, $n_\alpha w_0=0$ and $Q_\alpha w_0=o(\sqrt h)$. Hence

$$
[A_q,Q_\alpha]w_0
=-ix^{-1}e_\alpha[K_\alpha,q]w_0+o(h^{3/2}).
\tag{10}
$$

The simpler homogeneity expression from the preceding batch is consistent with (10): its $3hT_\alpha$ term and the radial part $3ih\nu e_\alpha$ of the scalar gradient cancel on $w_0$, because $T_\alpha w_0=-i\nu e_\alpha w_0$. Equations (7)–(9) then account for the remaining angular gradient and occupation commutator, rather than omitting them.

## Transfer of the actual source

Let $D_{p,\alpha}=[A_p,Q_\alpha]$. The full native estimates already proved in the preceding batch imply, on a fixed compact balanced enlargement,

$$
\|D_{p,\alpha}z\|
\le Ch\left(n_z+\omega_h(z)+\sqrt h\,H_z\right),\quad
\omega_h(z)^2=n_z^2+n_zH_z+\sqrt h H_z^2,
\tag{11}
$$

where $n_z=\|z\|$ and $H_z=\|z\|_{\mathcal H}$. Indeed, use the homogeneity expression for $D_{p,\alpha}$, the refined bound for $[p,Q_\alpha]$, and the bounded multiplication coefficients. The same assertion holds with $p$ replaced by $q$.

For $r_w=(1-P)w$, the accepted theorem gives $n_{r_w}=o(1)$ and $H_{r_w}=O(1)$. Therefore

$$
D_{p,\alpha}r_w=o(h),\qquad
D_{p,\alpha}(w-w_0)=o(h).
\tag{12}
$$

The second statement uses native convergence of the exact vacuum representative, not ordinary angular graph convergence. Enclosing radial cutoffs and the accepted exponential Gamma collar estimate make (11)–(12) valid for the auxiliary uncut projection as well. Thus

$$
\begin{aligned}
D_{p,\alpha}Pw
&=D_{p,\alpha}w_0+o(h)\\
&=-ix^{-1}e_\alpha[K_\alpha,q]w_0
+[p-q,Q_\alpha]w_0+o(h).
\end{aligned}
\tag{13}
$$

Applying $G_p$, whose norm is $O(h^{-1/2})$, and using the accepted compressed-charge equation proves (3). Small mass outside the carrying Yukawa interval does not by itself improve the clamp commutator in (13). A proposed estimate of order $h^2$ for $[q,[Q_\alpha,q]]$ was not closed in this batch, so no suppression of that commutator is inferred from it.

## The actual dilation image

This and the next two sections use an observation of the standard product form: a fixed radial cutoff times a balanced degree-zero angular cutoff. In particular $|\nabla\chi|=O(s)$ and the radial derivative of $\nabla\chi$ is also $O(s)$. No angular Hessian estimate is required. All formulas in this section are in physical coordinates, before conjugation by $U$.

Put

$$
d_\chi=\chi\mathscr Du,\qquad
c_\chi=\chi Fu,\qquad a_\chi=d_\chi+c_\chi.
\tag{14}
$$

The accepted balanced image estimates and radial annihilator give

$$
\|d_\chi\|+\|c_\chi\|=O(\sqrt h),\quad
q_L[d_\chi]+q_L[c_\chi]=O(h^2),\quad
\|a_\chi\|=o(\sqrt h).
\tag{15}
$$

The exact homogeneity identities are

$$
[Q_\alpha,\mathscr D]=hQ_\alpha-3hT_\alpha,
\qquad
[L,\mathscr D]=2hL-6hx\mathscr C,
\quad \mathscr C=\eta F.
\tag{16}
$$

For an enclosing compact cutoff $\theta$, the local same-charge identity
$Q_\alpha(\theta Q_\alpha u)=\theta Lu+[Q_\alpha,\theta]Q_\alpha u$ gives

$$
q_L[\theta Q_\alpha u]
\le C(\varepsilon^2+h^2s^2\varepsilon),\qquad
\|\theta Q_\alpha u\|\le C\sqrt\varepsilon.
\tag{17}
$$

This uses the compact physical charge form and does not assert that a Dirichlet charge preserves the spectral operator domain. The accepted compact dilation bound
$\|\mathscr Dz\|\le C(q_L[z]^{1/2}+\sqrt h\|z\|)$ consequently gives
$h^{-1}\chi\mathscr DQ_\alpha u=o(1)$, since $\varepsilon=O(h^{5/3})$ and $\sqrt h\,s=o(1)$. Expanding (16), including the scalar cutoff derivative, yields

$$
\frac{Q_\alpha d_\chi}{h}
=-3\chi T_\alpha u+o_{L^2}(1),\qquad
\boxed{\frac{q_L[d_\chi]}{h^2}
=9\|\chi\nu u\|^2+o(1).}
\tag{18}
$$

The cutoff term divided by $h$ has norm $O(s\sqrt h)=o(1)$. The same virial identity gives the actual weak spectral relation. With $W=6x\eta=6\nu/x$,

$$
\left(\frac Lh-W\right)\frac{\mathscr Du}{\sqrt h}
=-W\frac{(\mathscr D+F)u}{\sqrt h}
+\frac{\mathscr DLu}{h\sqrt h}
+\frac{2Lu}{\sqrt h}.
\tag{19}
$$

Every term on the right tends to zero locally in $L^2$. For the middle term use the same compact dilation estimate on the low spectral vector $Lu$. Localizing (19) costs $O(\sqrt h\,s)=o(1)$ in the dual native form norm. This follows from the charge product rule and the bounded native norm of $d_\chi/\sqrt h$, using an enclosing cutoff first. Thus

$$
\boxed{
\left(\frac Lh-W\right)\frac{d_\chi}{\sqrt h}
=o_{\mathcal H'}(1).
}
\tag{20}
$$

This also establishes native energy tightness: testing (20) with the part of $d_\chi/\sqrt h$ above a fixed native spectral threshold $R$ bounds its energy there by $C R^{-1/2}+o(1)$. Only boundedness of $W$ and of the total native energy is needed for that estimate.

## The constraint-energy excess

The vector $a_\chi/\sqrt h$ is bounded in the native form norm and tends to zero in $L^2$. Pair (20) with this vector. The multiplication term tends to zero, and the residual pairs with a bounded form vector. Consequently the full complex energy pairing satisfies

$$
\frac{\langle Q_\alpha d_\chi,Q_\alpha a_\chi\rangle}{h^2}
=o(1).
\tag{21}
$$

Since $c_\chi=a_\chi-d_\chi$, equations (18) and (21) give

$$
\frac{q_L[a_\chi]}{h^2}
=\frac{q_L[c_\chi]}{h^2}-9\|\nu t\|^2+o(1).
\tag{22}
$$

Now $(\mathscr D+F)t-a_\chi=h(y\cdot\nabla\chi)u$. The coefficient in this correction has size $O(h)$ and gradient $O(hs)$, since the angular cutoff has degree zero. Its charge norm is $o(h)$. Thus in log-radial coordinates (22) is precisely

$$
\boxed{
\mathfrak E_h:=\frac{q_L[U^{-1}A_qw]}{h^2}
=\frac{q_L[Ft]}{h^2}-9\|\nu t\|^2+o(1).
}
\tag{23}
$$

Here $0\le\mathfrak E_h\le C$. The equality does not assert $\mathfrak E_h=o(1)$; it identifies the possible native defect of the norm-small radial residual.

For an explicit expression, use the Hermitian multiplier $B=\chi F$. It commutes with the full Hamiltonian potential, and the exact matrix multiplier formula is

$$
\begin{aligned}
q_L[Bu]
={}&\operatorname{Re}\langle Bu,BLu\rangle
+h^2\sum_j\|(\partial_jB)u\|^2\\
&+h^2\operatorname{Re}\sum_j
\langle\partial_ju,[B,\partial_jB]u\rangle.
\end{aligned}
\tag{24}
$$

The spectral term is $o(h^2)$: $\|Bu\|=O(\sqrt h)$, $B$ is bounded on its compact support, and $\|Lu\|\le\varepsilon$. Terms in the derivative square containing $\nabla\chi$ are also $o(h^2)$, by $\|Fu\|=O(\sqrt h)$ on the enclosing observation and $\sqrt h\,s=o(1)$. Moreover $[B,\partial B]=\chi^2[F,\partial F]$ exactly.

Set $B_j^{\rm ang}=\nabla_{S,j}q+\rho\nabla_{S,j}\eta$. Then

$$
\partial_xF=3\nu,\qquad [F,\partial_xF]=0,\qquad
[F,\nabla_{S,j}F]=[q,\nabla_{S,j}q].
\tag{25}
$$

The radial derivative term in (24) is exactly $9h^2\|\nu t\|^2$ and cancels the explicit term in (23). In physical measure the resulting formula is

$$
\mathfrak E_h
=\int\chi^2x^{-2}\left[
\sum_j\|B_j^{\rm ang}u\|^2
+\operatorname{Re}\sum_j
\langle\nabla_{S,j}u,[q,\nabla_{S,j}q]u\rangle
\right]dy+o(1).
\tag{26}
$$

When the derivative falls on $\chi$ while passing to $t$, its contribution to the commutator term is purely imaginary, because $[q,\nabla q]$ is anti-Hermitian. Therefore the equivalent log-radial expression is

$$
\mathfrak T_h(w)
:=\int x^{-2}\left[
\sum_j\|B_j^{\rm ang}w\|^2
+\operatorname{Re}\sum_j
\langle\nabla_{S,j}w,[q,\nabla_{S,j}q]w\rangle
\right]dr\,d\omega_S,
\tag{27}
$$

$$
\boxed{\mathfrak E_h=\mathfrak T_h(w)+o(1),\qquad
\liminf\mathfrak T_h(w)\ge0.}
\tag{28}
$$

The matrix transport term has the displayed plus sign with the derivative in the first inner-product slot. Equivalently it is minus the real part with the derivative in the second slot. Its order is generally one in (27), so the first positive square alone is not the actual excess energy.

## Connection to the radial resolvent

The actual same-index anticommutator with $b_\alpha=a_\alpha/2$, together with the accepted uniform native form bound for this multiplier, gives

$$
\|A_qz\|\le C\sqrt h\,\|z\|_{\mathcal H}
\tag{29}
$$

on the fixed compact balanced enlargement. Indeed $\{Q_\alpha,b_\alpha\}=-ix^{-1}A_q+O(h)$, and each of $Q_\alpha b_\alpha z$ and $b_\alpha Q_\alpha z$ has norm at most $C\sqrt h\|z\|_{\mathcal H}$.

Equation (17) implies $\|\chi Q_\alpha u\|_{\mathcal H}=O(\sqrt\varepsilon)$. Thus (29) controls $A_q(\chi Q_\alpha u)$ by $O(\sqrt{h\varepsilon})=o(h)$. For the other cutoff term put $m=[Q_\alpha,\chi]=-ihc_\alpha(\nabla\chi)$. The exact identity

$$
A_q(mu)=mA_qu+[A_q,m]u
\tag{30}
$$

has first term $hs\,o(\sqrt h)=o(h)$ on the enclosing negative-endpoint observation. The second term contains only a radial derivative of $m$ and $[q,m]$. Both are $O(h^2s)=o(h)$, by the product cutoff convention and the bounded one-particle estimate $\|[q,c(v)]\|\le Ch|v|$. In particular no angular Hessian is being estimated. We obtain the actual strong local relation

$$
\boxed{
A_qQ_\alpha w=o(h),\qquad
[A_q,Q_\alpha]w=-Q_\alpha A_qw+o(h).
}
\tag{31}
$$

Combining (12), (31), and $D_{p,\alpha}=D_{q,\alpha}+C_{p,\alpha}$ gives a second exact leading description of the same leakage:

$$
\boxed{
\frac{q_L[U^{-1}Pw]}h
=\frac1h\|G_p(-Q_\alpha A_qw+C_{p,\alpha}w)\|^2+o(1).
}
\tag{32}
$$

The source is resolvent weighted. In particular the partner gap yields the useful sufficient bound

$$
\frac{q_L[U^{-1}Pw]}h
\le C\left(\mathfrak E_h+
h^{-2}\|C_{p,\alpha}w\|^2\right)+o(1).
\tag{33}
$$

Equating the left side directly to $\mathfrak E_h$ would require additional information about the radial resolvent and is not justified. Equations (3) and (32) describe the same actual defect through, respectively, the exact vacuum angular commutator and the norm-small radial residual.

## A positive decomposition using all charges

Retain the symmetric angular operators $\mathcal K_{\alpha\beta}$ from the preceding batch and put

$$
\begin{gathered}
\overline K=\frac1{16}\sum_\alpha\mathcal K_{\alpha\alpha},\quad
\mathcal T_{\alpha\beta}=\mathcal K_{\alpha\beta}
-\delta_{\alpha\beta}\overline K,\\
n_{\alpha\beta}
=\frac{a_\alpha^*a_\beta+a_\beta^*a_\alpha}{8},\quad
\overline n=\frac1{16}\sum_\alpha n_{\alpha\alpha},\quad
\widetilde n_{\alpha\beta}=n_{\alpha\beta}
-\delta_{\alpha\beta}\overline n.
\end{gathered}
\tag{34}
$$

For every compact physical $z$, write $v=Uz$. The complete exact charge identity is

$$
\boxed{
\begin{aligned}
q_L[z]={}&
\|x^{-1}(A_q-\overline K-q-2\omega\overline n)v\|^2\\
&+\frac1{144}\sum_{\alpha,\beta}
\|x^{-1}(\mathcal T_{\alpha\beta}
+2\omega\widetilde n_{\alpha\beta})v\|^2.
\end{aligned}
}
\tag{35}
$$

To prove this, take a real unit spinor $k\in\mathbb R^{16}$. The physical Gauss condition gives $\|Q_kz\|^2=q_L[z]$. In its polar expression, $K(k)$ and $n(k)$ are the quadratic forms in $k$ associated to (34). Average the charge norm over the unit sphere. The trace-free row has zero quadratic average, and its fourth moment contributes $2/(16\cdot18)=1/144$. This proves (35) with every occupation term present.

If a vector satisfies both $A_qv=0$ and $P_0v=v$ exactly, (35) becomes

$$
q_L[z]
=\|x^{-1}(\overline K+q)v\|^2
+\frac1{144}\sum_{\alpha,\beta}
\|x^{-1}\mathcal T_{\alpha\beta}v\|^2.
\tag{36}
$$

The second term is the angular deficit of the preceding batch. Equivalently it is $1/2304$ times the squared norm of its $135$ gamma-grade-one and gamma-grade-four row. Acting on $P_0v=v$ still differentiates the moving projection; equation (36) supplies no permission to remove that contribution. The constructed radial profile is not asserted to satisfy the second hypothesis exactly. For it, equation (35), with its occupation sources, is the applicable identity.

## Remaining issue

The new cancellation isolates the actual vacuum source $[K_\alpha,q]$ and the separate clamp commutator. The actual radial residual has the nonnegative energy defect (23)–(28), and its charge determines the resolvent-weighted leakage through (32). These are stronger identifications of the existing positive term, with a sufficient quantitative bound (33).

What remains unproved is smallness of that defect, suppression of the clamp commutator at the required scale, or a strict native lower bound for (35) on all admissible physical profile amplitudes. In particular the order-one matrix transport term in (27) and the moving-vacuum cost in (35) remain. No contradiction, full angular gap, or additional state in the original mass window is claimed. Both reused helpers completed their derivations and stopped; no child agent or background computation was started.

## Sixty-second-batch continuation

The sixty-second-batch [clamp response theorem](core-negative-clamp-response.md) makes the retained clamp source o(h), proves native agreement of the allowed projection conventions, and expresses the actual excess as one scalar plus 135 positive angular-commutator components. The excess itself remains unresolved.
