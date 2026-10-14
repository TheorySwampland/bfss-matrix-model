# Effective charge across a fixed gap

## Result

The actual fixed-gap packet admits a sharper bare-line estimate and a mass-order charge after an exact correction through its full fast complement. The first estimate improves the capture and canonical slow energy of [Actual capture across a fixed gap](core-gap-capture.md). The second uses the full physical Hamiltonian on that complement. Its effective charge is therefore nonlocal and is not identified here with a canonical child supercharge.

Use the same normalization and fixed channel bounds as in the preceding note:

$$
d=N^2-1,\qquad h=d^{-1},\qquad s=\sqrt{d/N},\qquad
\lambda=hs,\qquad
k\le K,\quad \ell=N-k,\quad m=2k\ell,
\quad |b|\le B,\quad \|K_e^{-1}\|\le g^{-1}.
\tag{1}
$$

All constants may depend on fixed $K,g,B$ and on the fixed force-width constant. Let $u$ be an actual physical slice vector supported in $|t|\le C_*s^{-3/2}$, and write $\mathcal M=\|u\|^2$ and $\mathcal Q=q[u]$. The form $q$ is the complete physical form, after the exact flat-density slice transformation. For a selected spinor $v$, write $P=JJ^*$ for its accepted even neutral fast line and set

$$
\eta=J^*u,\qquad w=P^\perp u,\qquad
D_{\rm line}=J^*\mathscr Q_vJ=D_s^{\rm phys}+W_v.
\tag{2}
$$

The new bare estimates are

$$
\boxed{
\begin{aligned}
\|w\|^2&\le C\left(\frac{\mathcal Q}{\lambda}+\frac{\mathcal M}{s}\right),\\
\|D_{\rm line}\eta\|^2&\le C\left(\mathcal Q+\frac h s\mathcal M\right),\\
q_{\rm slow}^{\rm phys}[\eta]&\le C\left(\mathcal Q+\frac h s\mathcal M\right),\\
\|W_v\eta\|^2&\le C(h^2N\mathcal Q+h^2\mathcal M).
\end{aligned}}
\tag{3}
$$

Here $W_v$ retains its full Berry, curvature and cubic-spin contributions in the accepted center-homotopy phase. A new linear internal-curvature estimate controls their combined diagonal on the actual coefficient. All estimates sum over the actual continuous channel frame. At a fixed frequency threshold $a>0$, the actual frame has $\mathcal Q\le C_a(\varepsilon+h^2)\|\psi\|^2+Ce^{-c_aN}\|\psi\|^2$. For $\varepsilon=O(h^{5/3})$, equation (3) gives squared capture loss $O_a(s^{-1})=O_a(N^{-1/2})$, both line-charge and canonical physical slow energy $O_a(h/s)=O_a(N^{-5/2})$, and squared diagonal correction $O_a(h^2)$. The diagonal correction is thus below mass order; the remaining feedback estimate is not.

There is also an exact corrected charge at mass order. Replace $J$ by an exponentially close, normalized fast section $J_R$ supported in a slightly enlarged force-width tube. There is a complement correction $T_z\eta_R$, where $\eta_R=J_R^*u$ and $z>0$, such that

$$
\begin{aligned}
I_z\eta_R&=J_R\eta_R-T_z\eta_R,\\
\mathfrak q_z[\eta_R]&=\|\mathscr Q_vI_z\eta_R\|^2+z\|T_z\eta_R\|^2,\\
\mathfrak q_z[\eta_R]
&\le\mathcal Q+z\|(1-J_RJ_R^*)u\|^2,\\
\|u-I_z\eta_R\|^2
&\le\frac{\mathcal Q+z\|(1-J_RJ_R^*)u\|^2}{c\lambda+z}.
\end{aligned}
\tag{4}
$$

The form $\mathfrak q_z$ is closed on its inherited slow coefficient domain. It is the squared norm of an explicitly projected augmented selected charge. Taking $z\asymp\varepsilon+h^2$ gives actual effective energy $O_a(\varepsilon+h^2)$ and squared corrected-lift error $O_a((\varepsilon+h^2)/\lambda)$. At mass order these are $O_a(h^{5/3})$ and $O_a(h^{11/12})$. This construction retains every complementary fast state and every term of the original Gauss-constrained charge. It supplies no internal spectral atom and no canonical mass-order child-energy bound.

These are forty-ninth-batch derivations. Previously accepted identities and estimates are used at their stated scope; the new steps are the complement-only absorption, the actual projected row estimate, the dimension-independent linear curvature control of the diagonal, and the full-complement Schur correction.

## Input estimate

The exact physical selected charge is

$$
\mathscr Q_v=E+D_s+R_{\rm der}+R_{\rm curv}+h\mathcal C_v,
\qquad \|\mathscr Q_vu\|^2=q[u],
\tag{5}
$$

with the exact missing momentum and density cancellation of [the preceding note](core-gap-capture.md#complete-charge-and-scale). The fast gap, relative mixed square, and unrestricted spin estimate give

$$
\begin{gathered}
E^2\ge c\lambda P^\perp,\qquad
|\langle x,\{E,D_s\}x\rangle|
\le\kappa_N(\|Ex\|^2+\lambda\|x\|^2),
\qquad \kappa_N\le Cs^{-1/2},\\
\|[D_s,P]\|\le Ch\sqrt{Nm}\le C\sqrt h,
\qquad \|h\mathcal C_v\|\le C\sqrt h.
\end{gathered}
\tag{6}
$$

The mixed square holds for arbitrary form vectors; the spin bound holds on the full Clifford module. The original tube support gives $\|R_{\rm curv}u\|^2\le Ch\mathcal M$.

Let $H_0=E^2/\lambda$ and $A_M=\phi(H_0/M)$ be the smooth fast cutoff from the preceding note. Its estimates hold uniformly for every $M\ge1$:

$$
\begin{aligned}
\|(1-A_M)u\|^2
&\le\frac C M\left(\frac{\mathcal Q}{\lambda}+\mathcal M\right),\\
\|[D_s,A_M]\|^2&\le CMh,\\
A_MR_{\rm der}u&=A_MR_{\rm der}A_{M'}u,
\qquad M'=C_1(M+1),\\
\|R_{\rm der}A_{M'}u\|^2
&\le CM\frac h s
\left[N\mathcal Q+(1+M/N)\mathcal M\right].
\end{aligned}
\tag{7}
$$

The last line is the Gaussian localization estimate, with its enlarged window absorbed into the constant. Its proof retains the integrability of the slow derivatives. In particular (7) neither substitutes a scalar width for occupation control nor applies a fast covariance to unrelated derivative vectors.

## Complement absorption

Apply the smooth cutoff to the complete fast complement itself:

$$
w=P^\perp u,\qquad w_M=A_Mw.
\tag{8}
$$

Since $A_M$ commutes with $E$ and $P$, the exact equation is

$$
\begin{aligned}
(E+D_s)w_M
={}&A_MP^\perp\mathscr Q_vu+[D_s,A_M]w
+A_M[D_s,P^\perp]u\\
&-A_MP^\perp R_{\rm der}u
-A_MP^\perp(R_{\rm curv}+h\mathcal C_v)u.
\end{aligned}
\tag{9}
$$

Put $L=\|w\|^2$. Equations (6)–(7) bound its right side by

$$
\|(E+D_s)w_M\|^2
\le C\left[
\mathcal Q+MhL+h\mathcal M
+M\frac h s\{N\mathcal Q+(1+M/N)\mathcal M\}
\right].
\tag{10}
$$

The outgoing finite-band shielding still applies after $P^\perp$, because that projection commutes with $A_M$. The curvature term in (10) acts on the original supported vector $u$. No tube support is attributed to $w_M$.

The important change from the earlier estimate is that $w_M$ lies exactly in $P^\perp$. The fast gap absorbs the norm term in the mixed square:

$$
|\langle w_M,\{E,D_s\}w_M\rangle|
\le C\kappa_N\|Ew_M\|^2.
\tag{11}
$$

For large $N$, equations (10)–(11) therefore imply

$$
\lambda\|w_M\|^2+\|D_sw_M\|^2
\le C\left[
\mathcal Q+MhL+h\mathcal M
+M\frac h s\{N\mathcal Q+(1+M/N)\mathcal M\}
\right].
\tag{12}
$$

There is no additive $\kappa_N\lambda\mathcal M$ in this estimate. Moreover the spectral-cutoff commutator costs $MhL$, rather than $Mh\mathcal M$.

The tail of $w$ obeys the first estimate in (7), since $P^\perp$ is a contraction. Divide (12) by $\lambda$ and combine it with that tail. Using $s^2\asymp N$ gives, for $1\le M\le s$,

$$
L\le C\left[
\frac{\mathcal Q}{\lambda}
+\frac M sL
+\left(\frac1s+\frac M{s^2}+\frac1M\right)\mathcal M
\right].
\tag{13}
$$

The coefficient of $\mathcal Q$ from the derivative remainder is harmless: $MhN/s\le C/N$ when $M\le s$. Take $M=c_0s$, with a fixed sufficiently small $c_0>0$ chosen after the constant in (13). For sufficiently large $N$ this is at least one. Absorbing $C(M/s)L$ proves

$$
\boxed{\ \|P^\perp u\|^2
\le C\left(\frac{\mathcal Q}{\lambda}+s^{-1}\mathcal M\right).\ }
\tag{14}
$$

The argument uses the whole complement before filtering. Its discarded part is bounded by the actual preliminary fast energy, and its filter scale grows with $N$.

## Actual line equation

The global neutral section of [Ordered line remainder row](block-line-row.md) gives

$$
W_v=h\,c_v(A)+J^*(R_{\rm curv}+h\mathcal C_v)J,
\qquad J^*R_{\rm der}J=0.
\tag{15}
$$

The second identity includes the derivative of the section. Each derivative-remainder coefficient is odd in fast fermion parity, whereas the section and all its slow derivatives are even. Thus both possible diagonal terms vanish.

Contraction of the actual charge equation gives the distributional identity

$$
D_{\rm line}\eta
=J^*\mathscr Q_vu
-J^*D_sw-J^*(R_{\rm curv}+h\mathcal C_v)w
-J^*R_{\rm der}u.
\tag{16}
$$

The derivative remainder can be written on the original $u$, because its diagonal on $J\eta$ is zero. The other two feedback rows have the uniform bound

$$
\|J^*D_sw\|^2
+\|J^*(R_{\rm curv}+h\mathcal C_v)w\|^2
\le Ch\|w\|^2.
\tag{17}
$$

For the first row, use $P D_sP^\perp=-P[D_s,P]P^\perp$ and (6). For the curvature row, its adjoint column is bounded by the actual fast Gaussian fourth moment:

$$
\|R_{\rm curv}J\|\le Cs\,m\frac h s=Cmh\le C\sqrt h.
\tag{18}
$$

The cubic-spin row follows from (6), or from its sharper accepted Gaussian-row bound. This proof of (17) does not require $w$ to have small spatial support or small occupation.

Choose a sufficiently large fixed fast window $M_0$. The same finite-band shielding as in (7), now with outgoing projection $P$, gives

$$
J^*R_{\rm der}u=J^*R_{\rm der}A_{M_0}u.
\tag{19}
$$

This includes derivatives of the moving cutoff. Gaussian localization at this fixed window yields

$$
\|J^*R_{\rm der}u\|^2
\le C\frac h s(N\mathcal Q+\mathcal M)
\le C\left(\mathcal Q+\frac h s\mathcal M\right).
\tag{20}
$$

Combining (14), (16), (17), and (20), and using $h/\lambda=1/s$, proves the line-charge estimate in (3).

At fixed gap the accepted global Berry bound is $|A|\le Cm$. Equations (6) and (18) therefore give

$$
\|W_v\|\le Ch(m+\sqrt{Nm})\le C\sqrt h.
\tag{21}
$$

The coefficient $\eta$ satisfies the original residual Gauss law because $J$ is even, neutral and equivariant. Hence its selected canonical slow charge squares to the physical canonical slow Hamiltonian. Subtracting (21) from (16) first gives the preliminary bound $q_{\rm slow}^{\rm phys}[\eta]\le C(\mathcal Q+h\mathcal M)$. The $L^2$ right side of (16), together with the bounded multiplier (21), places $\eta$ in the canonical slow charge domain. The next estimate improves that preliminary bound. No ordinary gradient has been identified with the canonical charge.

## Linear curvature control

Orient the complex off-block color space as $V=\operatorname{Hom}(\mathbb C^\ell,\mathbb C^k)$ and put $D_i=iK_i$, so $D_iZ=b_{i,k}Z-Zb_{i,\ell}$ are Hermitian, $D_e\ge gI$, and $\|D_i\|\le2B$. Define

$$
\begin{aligned}
\epsilon_{\rm off}^2
&=\sum_{i<j}\|[D_i,D_j]\|_{\rm HS(V)}^2
=\ell\delta_k^2+k\delta_\ell^2,\\
\delta_r^2&=\sum_{i<j}\|[b_{i,r},b_{j,r}]\|_{\rm HS}^2,
\qquad r\in\{k,\ell\}.
\end{aligned}
\tag{21a}
$$

The identity in the first line follows by taking the Hilbert–Schmidt norm of left minus right multiplication; the cross trace vanishes because an internal commutator is traceless. Complex off-block Hilbert–Schmidt norms are used here; the corresponding real norm has an additional factor $\sqrt2$.

The new pointwise bound is

$$
\boxed{\quad
\|W_v(b)\|\le C_{g,B}h\sqrt N\,\epsilon_{\rm off}(b).
\quad}
\tag{21b}
$$

Its constant is independent of both color dimensions. The proof uses a calculus for the nine bounded matrices $D_i$, not an approximation by simultaneously diagonalizable matrices.

For a smooth compactly supported scalar or fixed-size matrix symbol $f$, define

$$
\operatorname{Op}_D(f)
=\int\widehat f(\xi)
e^{i\xi_1D_1}\cdots e^{i\xi_9D_9}\,d\xi,
\qquad
\|f\|_{F,r}=\int(1+|\xi|)^r\|\widehat f(\xi)\|\,d\xi.
\tag{21c}
$$

The fixed auxiliary matrix size is absorbed in constants. Duhamel's formula gives

$$
\|[e^{ixD_i},e^{iyD_j}]\|_{\rm HS}
\le |xy|\|[D_i,D_j]\|_{\rm HS}.
\tag{21d}
$$

Reordering the fixed number of unitary factors in a product or adjoint therefore proves

$$
\begin{aligned}
\|\operatorname{Op}_D(f)\operatorname{Op}_D(g)
-\operatorname{Op}_D(fg)\|_{\rm HS}
&\le C\|f\|_{F,2}\|g\|_{F,2}\epsilon_{\rm off},\\
\|\operatorname{Op}_D(f)^*-
\operatorname{Op}_D(f^*)\|_{\rm HS}
&\le C\|f\|_{F,2}\epsilon_{\rm off}.
\end{aligned}
\tag{21e}
$$

Choose a product cutoff $\psi=\prod_i\psi_i$ equal to one near the individual spectra, supported in a fixed box where $d_e>g/2$. Write $\mathcal O_D(f)=\operatorname{Op}_D(\psi f)$. It is unital, represents $d_i$ exactly by $D_i$, and obeys (21e) with fixed smooth seminorms of the local symbols. To handle the only extra product-cutoff term, note that $\operatorname{Op}_D(\psi^2-\psi)=0$ exactly, since each one-variable cutoff evaluates to the identity. Applying (21e) once to $(\psi^2-\psi)$ and an extension of $fg$ bounds $\operatorname{Op}_D((\psi^2-\psi)fg)$ by $C\epsilon_{\rm off}$. In particular an identically zero scalar symbol leaves only an $O_{\rm HS}(\epsilon_{\rm off})$ error.

This calculus extends to the inverses and square roots used by the actual Gaussian. If a positive matrix $T$ and its commuting matrix symbol $t$ have fixed upper and lower spectral bounds and $T=\mathcal O_D(t)+O_{\rm HS}(\epsilon_{\rm off})$, the resolvent parametrix gives

$$
(T+\tau)^{-1}-\mathcal O_D((t+\tau)^{-1})
=O_{\rm HS}\left(\frac{\epsilon_{\rm off}}{(1+\tau)^2}\right).
\tag{21f}
$$

Indeed the constant $\tau$ is represented exactly, the remaining product defect is $O_{\rm HS}(\epsilon_{\rm off}/(1+\tau))$, and multiplication by the actual resolvent gives (21f). Integrating against $\tau^{-1/2}$ proves the inverse-square-root statement. For a square root, first use $T(T+\tau)^{-1}=I-\tau(T+\tau)^{-1}$, so the error integral is again absolutely convergent. Differentiation inserts one direction between two resolvents; for example

$$
d(T^{1/2})[H]
=\frac1\pi\int_0^\infty
\tau^{1/2}(T+\tau)^{-1}dT[H](T+\tau)^{-1}\,d\tau.
\tag{21g}
$$

The analogous inverse-square-root formula has weight $-\tau^{-1/2}$. Products of two first derivatives have the corresponding convergent double integrals. After moving a single test-direction insertion to the front of a trace, (21e)–(21g) apply to the remaining background coefficients, with integrable bounds. This step uses cyclicity of the trace and never commutes the test direction through a background matrix.

For completeness, the actual finite matrix expressions are explicit. After extracting $\sqrt{hs}$ from $E$, its coefficient matrix $L$ has kinetic entries $I,-K_e^{-1}K_r$ and potential entries linear in $K_i$, with fixed spinor factors. Its dimension apart from color is sixteen, and $\|L\|+\|L^{-1}\|\le C_{g,B}$. Put

$$
\begin{gathered}
G=L^tL,\qquad H=G^{1/2}J_0G^{1/2},\qquad
\Sigma=\tfrac12G^{-1/2}(-H^2)^{1/2}G^{-1/2},\\
R=(2\Sigma_{qq})^{-1},\qquad
I=-\Sigma_{pq}\Sigma_{qq}^{-1},\\
F_0=LJ_0L^t,\qquad
\Omega=\pm F_0(-F_0^2)^{-1/2}.
\end{gathered}
\tag{21h}
$$

Here $J_0$ is the fixed canonical skew matrix, $R+iI$ is the boson Gaussian precision, and the sign of the real fermion covariance $\Omega=-i\langle[\theta_f,\theta_f]\rangle$ is fixed by its vacuum convention. All positive matrices in (21h), and their commuting scalar-color symbols on the cutoff box, have fixed spectral bounds. Thus every displayed matrix belongs to the calculus (21e)–(21g). Realification changes trace and Hilbert–Schmidt estimates only by fixed factors.

For the static compression, take $T(q)=i\operatorname{ad}(q)|_V$ for a slow color $q$. The exact curvature and cubic-spin contractions are finite sums of $\operatorname{Re}\operatorname{Tr}_V T(q)Z_\sigma(D)$, after the fixed spin partial trace. Their background matrices $Z_\sigma$ are linear combinations of position-covariance blocks and blocks of $K_e^{-1}\Omega$. Hence $Z_\sigma=\mathcal O_D(z_\sigma)+O_{\rm HS}(\epsilon_{\rm off})$. The accepted single-root commuting cancellation says $\operatorname{Re}z_\sigma=0$ for every scalar tuple in this box. Taking the Hermitian part and using (21e) yields $\|\operatorname{Herm}Z_\sigma\|_{\rm HS}\le C\epsilon_{\rm off}$. The exact rectangular dual bound

$$
\|T(q)\|_{\rm HS(V)}^2
=\ell\|q_k^0\|^2+k\|q_\ell^0\|^2+N\|q_c\|^2
\le N\|q\|^2
\tag{21i}
$$

then bounds the full real slow Clifford coefficient by $C\sqrt N\epsilon_{\rm off}$. Duality is applied to the complete tuple of slow color components, with only a fixed number of spin labels; no sum over slow colors is paid afterward. Restoring the fast coordinate scale multiplies the quadratic compression by $s(h/s)=h$, while the cubic term already has its factor $h$.

The Berry term has the same estimate in the accepted global phase. The finite curvature formulas are

$$
\begin{aligned}
F_{\rm bos}(x,y)
&=\tfrac14\operatorname{Tr}_{\mathbb R}
\left(R^{-1}R_xR^{-1}I_y-R^{-1}R_yR^{-1}I_x\right),\\
F_{\rm fer}(x,y)
&=\tfrac1{16}\operatorname{Tr}_{\mathbb R}
\Omega[\Omega_x,\Omega_y].
\end{aligned}
\tag{21j}
$$

The first follows by differentiating the normalized Gaussian, whose connection is $-\tfrac14\operatorname{Tr}R^{-1}dI$. For the second use the horizontal orthogonal generator $-\tfrac12\Omega_x\Omega$ and its Clifford spin lift. Only first matrix derivatives occur, so the preceding resolvent calculus applies.

Let $\mathsf Cb$ keep the block centers in direction $e$, as in the accepted phase construction, and use $\gamma_\tau b=\mathsf Cb+\tau(b-\mathsf Cb)$. If $c$ is the difference of the two means of $b_e$, its color data and two directions are

$$
D_i^\tau=\tau D_i+(1-\tau)c\delta_{ie}I,\qquad
V_i=D_i-c\delta_{ie}I,\qquad
H_i^\tau=\tau T(x_i)+(1-\tau)c(x)\delta_{ie}I.
\tag{21k}
$$

The gap stays at least $g$, and the homotopy formula is $A_b(x)=\int_0^1F_{\gamma_\tau b}(V,H^\tau)\,d\tau$. Expand the first derivatives in (21j), move the unique $H_i^\tau$ insertion to the front of the trace, and take the finite auxiliary partial trace. The remaining coefficient $Z_i(D,c,\tau)$ contains only backgrounds and the bounded operator $V_i$. Using the calculus of the original $D_i$, rather than dividing by $\tau$ to express $V_i$ through $D_i^\tau$, gives uniformly

$$
F_{\gamma_\tau b}(V,H^\tau)
=\sum_i\operatorname{Re}\operatorname{Tr}_V H_i^\tau Z_i,
\qquad Z_i=\mathcal O_D(z_i)+O_{\rm HS}(\epsilon_{\rm off}).
\tag{21l}
$$

The flat single-pair Berry section has zero total curvature for every scalar color tuple. Allowing its second scalar direction to vary independently gives $\operatorname{Re}z_i=0$ for every $i$. Thus $\|\operatorname{Herm}Z_i\|_{\rm HS}\le C\epsilon_{\rm off}$. The ordinary direction is bounded by (21i). For the center direction, $c(x)$ has slow covector norm $\sqrt{1/k+1/\ell}$, so

$$
\sqrt{k\ell}|c(x)|\le\sqrt N|x_e|,\qquad
|c(x)\operatorname{Tr}_V\operatorname{Herm}Z_e|
\le\sqrt N|x_e|\|\operatorname{Herm}Z_e\|_{\rm HS}.
\tag{21m}
$$

Integration proves $|A|\le C\sqrt N\epsilon_{\rm off}$. Together with the static estimate and the CAR norm of slow Clifford multiplication, this proves (21b). No common fast line for the other fifteen charges is used.

Apply this pointwise bound to the actual physical slow coefficient. The separate block potential bounds are $s^2\int\delta_j^2|\eta|^2\le Cq_j[\eta]+C\lambda j^{3/2}\|\eta\|^2$, and $q_k+q_\ell\le q_{\rm slow}^{\rm phys}$. Since $k\le K$ and $\lambda N^{3/2}\le C$, equation (21a) gives

$$
\int\epsilon_{\rm off}^2|\eta|^2
\le C\left(q_{\rm slow}^{\rm phys}[\eta]+s^{-2}\|\eta\|^2\right),
\qquad
\boxed{\ \|W_v\eta\|^2
\le Ch^2Nq_{\rm slow}^{\rm phys}[\eta]+Ch^2\|\eta\|^2.\ }
\tag{21n}
$$

Finally $D_s^{\rm phys}\eta=D_{\rm line}\eta-W_v\eta$. Absorb the first term of (21n), because $h^2N\to0$, into its squared canonical slow norm. The line-charge estimate already proved gives the third line of (3); substituting it back into (21n) gives the fourth. This improves the actual canonical energy without inferring a small ordinary gradient or an internal spectral atom.

## Tube complement gap

For the exact correction, choose a bounded open slow domain $\mathcal O$ containing the actual slow support, with a slightly weaker fixed component gap and a slightly larger fixed radius bound. Enlarge the fast tube to

$$
\Omega_N=\{(b,t):b\in\mathcal O,\ |t|<R_N\},
\qquad R_N=C_Rs^{-3/2}.
\tag{22}
$$

Choose the fixed $C_R$ large enough to contain the actual tube and its uniformly bounded fast Gaussian variance. Let $\vartheta_N(t)$ be a radial smooth cutoff, equal to one on $|t|\le R_N/2$ and supported in $|t|<R_N$. Normalize the cut Gaussian section fiberwise:

$$
\chi_R(b,t)=\frac{\vartheta_N(t)\chi(b,t)}{\|\vartheta_N\chi(b,\cdot)\|_f},
\qquad J_R\eta=\chi_R\eta,
\qquad P_R=J_RJ_R^*,\quad Q_R=1-P_R.
\tag{23}
$$

The fixed-gap covariance bound has $O(N)$ fast variables, individual position variance at most $Ch/s$, and total mean square at most $Cm h/s=O(s^{-3})$. A Gaussian exponential-moment estimate, with $C_R$ fixed sufficiently large, consequently gives uniformly on $\mathcal O$

$$
\|J_R-J\|+\|P_R-P\|\le Ce^{-cN}.
\tag{24}
$$

Changing $c$ absorbs all polynomial factors in differentiating the cutoff or the section. The radial cutoff preserves even parity and residual gauge equivariance.

Let $\mathcal F$ be the Dirichlet physical form domain of the full sliced Hamiltonian on $\Omega_N$, and let $\mathcal F_Q=\mathcal F\cap\operatorname{Ran}Q_R$. The full form is $q[x]=\|\mathscr Q_vx\|^2$. For each fixed $N$, its norm on this bounded true-gap domain is equivalent to the physical first Sobolev norm: the physical square has the positive slice kinetic metric and a bounded matrix potential. Thus the smooth compactly supported section (23) makes $P_R$ preserve $\mathcal F$. Constants in this domain statement may depend on $N$; no such constants enter the uniform gap below.

Apply (14) to an arbitrary $x\in\mathcal F_Q$. It is an actual physical tube vector in the sense required by that estimate, without any low-energy premise. Since $P_Rx=0$, equation (24) gives $\|Px\|\le Ce^{-cN}\|x\|$. Hence

$$
\|x\|^2\le C\left(\lambda^{-1}q[x]+s^{-1}\|x\|^2\right)+Ce^{-cN}\|x\|^2.
\tag{25}
$$

Absorption proves the full complementary form gap

$$
\boxed{\ q[x]\ge c\lambda\|x\|^2
\quad(x\in\mathcal F_Q).\ }
\tag{26}
$$

This is a gap for the compression of the full physical Hamiltonian, including $R_{\rm der}$, $R_{\rm curv}$, $h\mathcal C_v$, and the exact Gauss constraint. It is stronger than using the inverse of $E$ alone in a formal perturbation series. The smallness needed in (25) follows from the actual tube theorem for arbitrary physical form vectors.

## Corrected charge

The inherited slow coefficient domain is

$$
\mathcal D=\{\eta:J_R\eta\in\mathcal F\}.
\tag{27}
$$

For $z\ge0$ and $\eta\in\mathcal D$, the complement gap and Riesz representation define a unique $T_z\eta\in\mathcal F_Q$ by

$$
q(T_z\eta,x)+z\langle T_z\eta,x\rangle
=q(J_R\eta,x),\qquad x\in\mathcal F_Q.
\tag{28}
$$

Here $q(\cdot,\cdot)$ is the full polarized form. All inverse operators implicit in (28) act on the entire complementary physical form space. Define

$$
I_z\eta=J_R\eta-T_z\eta,
\qquad
\mathfrak q_z[\eta]=q[I_z\eta]+z\|T_z\eta\|^2.
\tag{29}
$$

Equivalently,

$$
\mathfrak q_z[\eta]
=\inf_{x\in\mathcal F_Q}\{q[J_R\eta+x]+z\|x\|^2\}
=q[J_R\eta]-q[T_z\eta]-z\|T_z\eta\|^2.
\tag{30}
$$

The minimizing complement is $-T_z\eta$. Formula (30) is the form Schur complement of the complete Hamiltonian, with $z$ added only to its complementary block. It is nonnegative because the variational expression is nonnegative.

There is an exact charge realization. In the augmented target Hilbert space define

$$
B_zx=(\mathscr Q_vx,\sqrt z\,x),\qquad x\in\mathcal F_Q,
\qquad K\eta=(\mathscr Q_vJ_R\eta,0).
\tag{31}
$$

The range of $B_z$ is closed by (26) and closedness of the full Dirichlet form. Let $\Pi_z$ be its orthogonal range projection. Then

$$
\boxed{
\mathscr D_z\eta=(1-\Pi_z)K\eta
=(\mathscr Q_vI_z\eta,-\sqrt z\,T_z\eta),
\qquad \|\mathscr D_z\eta\|^2=\mathfrak q_z[\eta].
}
\tag{32}
$$

Thus the correction is an orthogonal projection of the actual augmented selected-charge column. The charge target is the augmented full physical Hilbert space. No self-adjoint canonical slow charge is asserted for $\mathscr D_z$.

For an actual vector $u\in\mathcal F$, put $\eta_R=J_R^*u$, $w_R=Q_Ru$, and $e_z=w_R+T_z\eta_R$. The variational orthogonality gives the exact identity

$$
\boxed{
q[u]+z\|w_R\|^2
=\mathfrak q_z[\eta_R]+q[e_z]+z\|e_z\|^2,
\qquad u-I_z\eta_R=e_z.
}
\tag{33}
$$

Equations (26) and (33) prove (4). In addition (14) and (24) give

$$
\begin{aligned}
\|w_R\|^2
&\le C\left(\frac{\mathcal Q}{\lambda}+s^{-1}\mathcal M\right),\\
\|T_z\eta_R\|^2
&\le C\left(\frac{\mathcal Q}{\lambda}+s^{-1}\mathcal M\right).
\end{aligned}
\tag{34}
$$

For the second line first use $T_0\eta_R=e_0-w_R$ and (33) at $z=0$. For arbitrary $z\ge0$, the spectral calculus of the complementary operator gives $T_z=H_Q(H_Q+z)^{-1}T_0$, a norm contraction of $T_0$. The correction is therefore small in actual norm, even though it need not be a small operator on all slow coefficients.

## Closed form and mass scale

For $z>0$, $\mathfrak q_z$ is closed on $\mathcal D$. Indeed, suppose $\eta_n$ is Cauchy in $\|\eta\|^2+\mathfrak q_z[\eta]$. Equation (29) makes $T_z\eta_n$ Cauchy in norm, and $I_z\eta_n$ Cauchy in the full form norm. Let its form limit be $u$. Then $P_Ru=J_R\eta$, where $\eta$ is the slow norm limit. Since $P_R$ preserves $\mathcal F$, $\eta\in\mathcal D$. Write $T=J_R\eta-u\in\mathcal F_Q$. The augmented orthogonality $q(I_z\eta_n,x)=z\langle T_z\eta_n,x\rangle$ passes to the limit for every $x\in\mathcal F_Q$. It becomes $q(T,x)+z\langle T,x\rangle=q(J_R\eta,x)$, so uniqueness in (28) identifies $T=T_z\eta$ and $u=I_z\eta$. This proves closedness. Smooth compactly supported physical slow coefficients belong to $\mathcal D$ and are dense in the slow Hilbert space.

The same proof does not establish closedness at $z=0$, because the zero-energy expression need not control $T_0\eta$ in a general coefficient Cauchy sequence. At $z=0$ only the inherited form identity and exact variational construction are used here. The positive regularization supplies a closed effective Hamiltonian without sacrificing the mass scale.

To quantify that statement, let $H_Q$ be the self-adjoint complementary operator associated with $q|_{\mathcal F_Q}$. The complement gap gives

$$
T_z\eta-T_0\eta=-z(H_Q+z)^{-1}T_0\eta,
\qquad
\|T_z\eta-T_0\eta\|\le\frac z{c\lambda+z}\|T_0\eta\|.
\tag{35}
$$

The two variational problems also give

$$
0\le\mathfrak q_z[\eta]-\mathfrak q_0[\eta]
\le z\|T_0\eta\|^2.
\tag{36}
$$

On an actual packet, (34) therefore bounds the regularization change by $Cz(\mathcal Q/\lambda+s^{-1}\mathcal M)$. Take $z\asymp\varepsilon+h^2$, uniformly across the frame. Because $\varepsilon=O(h^{5/3})$ and $\lambda\asymp h^{3/4}$, one has $z/\lambda\to0$. For total norm bounded by $\|\psi\|^2$, equations (33)–(36) yield

$$
\boxed{
\begin{aligned}
\sum_c\int\mathfrak q_{z,c}[\eta_{R,c}]\,dt
&\le C_a(\varepsilon+h^2)\|\psi\|^2,\\
\sum_c\int\|u_c-I_{z,c}\eta_{R,c}\|^2\,dt
&\le C_a\frac{\varepsilon+h^2}{\lambda}\|\psi\|^2,\\
\sum_c\int\|T_{z,c}\eta_{R,c}\|^2\,dt
&\le C_a s^{-1}\|\psi\|^2.
\end{aligned}}
\tag{37}
$$

Exponentially small terms are absorbed into the displayed bounds. Every construction is covariant under the residual gauge group. The enlarged domain, cutoff section and complementary operator can be fixed once for each signed axis and rank using the common bounds $K,g,B$, independently of the continuous threshold label. The same map then acts on all frame outputs of that type. No count of channels or thresholds enters their constants.

## Remaining comparison

The bare physical coefficient now has both canonical slow energy and exact line-charge energy $O(h/s)$. The combined Berry, curvature and cubic-spin diagonal has squared norm $O(h^2)$ on this actual coefficient, below the mass scale. The surviving quantified source is the actual derivative row (20); the normal-connection and static-row feedback have the same $h/s$ size after (14). A further cancellation or a stronger estimate of their combined action is required to transfer the mass energy directly to $D_s^{\rm phys}$.

The Schur correction does preserve mass-order energy and approximates the actual tube vector more closely than the bare Gaussian lift. However its defining inverse is $(H_Q+z)^{-1}$ for the entire physical complement in the chosen enlarged Dirichlet channel, and its effective form includes the corresponding nonlocal response. The present argument neither replaces this inverse by $E^{-2}$ nor bounds the difference between $\mathfrak q_z$ and the canonical two-child form at mass order. That comparison remains the precise missing step if this result is to feed a canonical child spectral argument.

All conclusions are uniform only for each fixed positive frequency threshold. They retain the norm already present in the actual high-frequency observation, up to the stated vanishing loss. They do not show that this observed norm is positive and do not resolve the original positive point-spectrum question.

The fiftieth-batch [core-gap mass comparison](core-gap-mass-comparison.md) proves the first-order complementary compression's singular gap and closed range, and gives an exact slow-target Schur charge with its range-defect column and positive target metric. It also supplies the zero-regularization identity on the inherited domain, without asserting that the unregularized form is closed. In a buffered realization of the same force-width tube, the range-defect source of an actual interior Gaussian coefficient is exponentially small. The complete frozen Schur symbol is a scalar multiplier at least one times the canonical slow charge, but transferring that comparison through the actual quantization and complementary response remains open.
