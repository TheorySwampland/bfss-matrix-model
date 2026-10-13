# Ground-preserving homogeneous cutoff

Date: 2026-10-13. Status: a compact child localization that annihilates the child ground space, uniform bounds in both homogeneous cutoff norms, and a polynomial homogeneous comparison of the actual and product generators. The comparison uses the already established mixed parent generator bound and the unfiltered adapted child generator. The relative approximation and orbit modulus of the persistent child current, and the homogeneous model-energy insertion estimate, remain separate tasks. No zero-uniform SU(3) limiting absorption principle is asserted. These deductions await independent review.

The entry was read in full. The starting gap is [homogeneous zero current](su3-homogeneous-zero-current.md), equations (9)--(10). The ordinary comparison and the precise adapted radius are in [localized child intertwiner](su3-local-child-intertwiner.md). The product zero resolvent in [zero product and gluing](su3-zero-product-gluing.md) is not used to identify a physical inverse.

Continuation in batch 022: the [relative child-current tail](relative-child-current-tail.md) proves (39) below with a power rate and supplies the filtered model and actual relative orbit moduli. The [homogeneous model-energy insertion](homogeneous-model-energy-insertion.md) proves the separated graph estimate for (41) and the resulting current regularity. The final section below retains the original gap and counterexample to explain why these additional proofs were necessary.

## Product setting

Write

$$
h=q^2=H_2,\qquad \Pi=\Pi_0(h),\qquad p=1-\Pi,
\qquad K=h+T_y,\qquad \Sigma=K^{1/2}.
\tag{1}
$$

Here $p$ means the complete ground complement, including any positive child point spectrum. The outer kinetic energy is $T_y=-\Delta_y/2$ on $\mathbb R^9$. The norm of a signed product charge equals the norm of $\Sigma$, so the cutoff and comparison bounds below also give the versions written with the product charge in the earlier note.

Use the adapted child radius $\beta=w_2\asymp\langle B\rangle$ from the ordinary intertwiner and a real scalar cutoff

$$
0\le\theta_L=\theta(\beta/L)\le1,\qquad
\theta_L=1\text{ for }\beta\le L,\qquad
\theta_L=0\text{ for }\beta\ge2L.
\tag{2}
$$

Changing fixed constants in these support conditions does not affect the argument. The inputs already available for the physical child are

$$
\|\beta^{-1}pu\|\le C_H\|qu\|,
\qquad
\|[q,\theta_L]u\|
\le CL^{-1}\|\mathbf1_{\beta\asymp L}u\|,
\qquad
\|\beta^s\Pi\|<\infty\quad(1<s<5/2).
\tag{3}
$$

The first is ground-shift Hardy; the second is the actual first-order charge product rule; the third includes finite-dimensionality of the ground space. Thus (3) includes the needed multiplier-domain statement, rather than relying on an abstract Hardy inequality alone. Hardy and duality also give

$$
\|h^{-1/2}p\beta^{-1}\|\le C_H.
\tag{4}
$$

All inverse powers below have this bounded-extension interpretation on the ground complement.

## Preserving the ground block

The initially proposed cutoff

$$
C_L=\Pi+p\theta_Lp
\tag{5}
$$

is a contraction in ordinary norm. Its exact charge identity is

$$
qC_Lu=\theta_Lqu+[q,\theta_L]pu.
\tag{6}
$$

Equations (3) and (6), and commutation with outer derivatives, prove uniformly in $L$

$$
\boxed{
\|\Sigma C_L\Sigma^{-1}\|
+\|\Sigma^{-1}C_L\Sigma\|\le C.
}
\tag{7}
$$

The second operator is the adjoint of the first. Moreover $C_L\to1$ strongly in the completed homogeneous energy space. On the initial form domain this follows from (6), the strong convergence of $\theta_L$, and the vanishing tail of $\beta^{-1}pu$; the uniform bound extends the convergence to the completion.

One cannot split (5) into an ordinary spatial cutoff plus a harmless finite-rank tail in this norm. Put $\delta_L=1-\theta_L$ and $E_L=C_L-\theta_L$. Then

$$
E_L=\delta_L\Pi+\Pi\delta_L-\Pi\delta_L\Pi.
\tag{8}
$$

After outer Fourier transformation, with kinetic energy $\lambda>0$, its ground-complement-to-ground block in the dual energy representation is exactly

$$
\Pi(h+\lambda)^{-1/2}E_L(h+\lambda)^{1/2}p
=\lambda^{-1/2}\Pi\delta_Lp(h+\lambda)^{1/2}.
\tag{9}
$$

The norm of the right side grows at least as $c_L\lambda^{-1/2}$ when $q\delta_L\Pi\ne0$. Indeed the adjoint, applied to a ground vector $\phi$, has squared norm

$$
\lambda^{-1}\|qp\delta_L\phi\|^2+\|p\delta_L\phi\|^2.
\tag{10}
$$

The ordinary tail bound $\|\delta_L\Pi\|=O(L^{-s})$ does not control this divergence for any fixed $L$. This is precisely a block of the operator needed for a homogeneous generator comparison. The cancellation inside the complete $C_L$ must be retained.

There is a direct incompatibility with retaining the ground state under an exactly compact child localization. Suppose a bounded child operator $J_L$, acting trivially on the outer variable, has compact child output support and satisfies $\|\Sigma J_Lu\|\le C_L\|\Sigma u\|$. For a child ground vector $\phi$ and normalized outer packets $v_\epsilon$ with $\langle v_\epsilon,T_yv_\epsilon\rangle\to0$, this bound implies

$$
\|h^{1/2}J_L\phi\|^2
+\|J_L\phi\|^2\langle v_\epsilon,T_yv_\epsilon\rangle
\le C_L^2\|\phi\|^2\langle v_\epsilon,T_yv_\epsilon\rangle.
$$

Hence $J_L\phi\in\ker h$. A ground vector with compact Cartesian support must vanish: the child Hamiltonian is an elliptic matrix operator with polynomial coefficients, so the same [analytic continuation argument](bfss-boundary-radiation-rank.md#local-independence) applies at rank two. Therefore $J_L\Pi=0$. The constant may depend on $L$; even a fixed-radius homogeneous bound cannot coexist with exact compact child output and retention of a nonzero ground vector. This explains why the next construction annihilates ground rather than preserving it.

## Compact localization on the ground complement

The persistent child current annihilates $\Pi$ on both sides. Its localization therefore need not retain a child ground vector. This permits a different construction with actual compact child support.

Regard

$$
M_L=\Pi\theta_L\Pi
\tag{11}
$$

as an operator on $\Pi\mathcal H$. It converges in norm to the identity there. Fix $L_0$ so that $M_L\ge\tfrac12$ for $L\ge L_0$, and define

$$
\boxed{
D_L=\theta_L-\theta_L\Pi M_L^{-1}\Pi\theta_L.
}
\tag{12}
$$

If the ground space is zero, take simply $D_L=\theta_L$. The inverse in (12) acts only on the finite-dimensional ground space. This is a scalar spatial cutoff with a finite-rank subtraction; its kernel has both child endpoints in $\{\beta\le2L\}$. Exactly,

$$
D_L\Pi=\Pi D_L=0,\qquad
0\le D_L\le\theta_L\le1.
\tag{13}
$$

For positivity, write $V_L=\theta_L^{1/2}\Pi$, so $V_L^*V_L=M_L$. Then $V_LM_L^{-1}V_L^*$ is an orthogonal projection, and

$$
D_L=\theta_L^{1/2}
\bigl(1-V_LM_L^{-1}V_L^*\bigr)\theta_L^{1/2}.
\tag{14}
$$

Define $B_L=p\theta_L\Pi=-p\delta_L\Pi$. The block matrix of $\theta_L$ relative to $\Pi\oplus p$ immediately gives

$$
\boxed{
D_L=p\theta_Lp-B_LM_L^{-1}B_L^*.
}
\tag{15}
$$

Thus the compact operator $D_L$ is close to the ground-compressed cutoff, rather than to $\theta_L$ on the full product space. This difference has both endpoints in $p$, so the singular block (9) is absent.

Fix any $1<s<5/2$. The ground moments, product rule, and Hardy duality give

$$
\begin{aligned}
\|B_L\|&\le C_sL^{-s},\\
\|h^{1/2}B_L\|=\|qB_L\|
&=\|[q,\theta_L]\Pi\|\le C_sL^{-s-1},\\
\|h^{-1/2}B_L\|
&\le C_H\|\beta B_L\|\le C_sL^{1-s}.
\end{aligned}
\tag{16}
$$

For the last line, expand $B_L=-\delta_L\Pi+\Pi\delta_L\Pi$. The first term has weighted norm at most $CL^{1-s}$, and the second is bounded by $\|\beta\Pi\|\|\delta_L\Pi\|$. No commutation of $\beta$ and $p$ is used.

For completeness, (16) gives bounds uniform also at vanishing outer kinetic energy. If

$$
a_L=\|h^{1/2}B_L\|,\qquad b_L=\|B_L\|,
\qquad c_L=\|h^{-1/2}B_L\|,
$$

then for every $\lambda>0$

$$
\begin{aligned}
\|(h+\lambda)^{1/2}B_L\|&\le a_L+\sqrt\lambda\,b_L,\\
\|B_L^*(h+\lambda)^{-1/2}\|
&\le\min\{c_L,\lambda^{-1/2}b_L\}.
\end{aligned}
\tag{17}
$$

Their product is at most $a_Lc_L+b_L^2=O(L^{-2s})$. Direct integration over the outer momentum, followed by adjunction, proves

$$
\boxed{
\begin{aligned}
\|\Sigma(D_L-p\theta_Lp)\Sigma^{-1}\|&\le C_sL^{-2s},\\
\|\Sigma^{-1}(D_L-p\theta_Lp)\Sigma\|&\le C_sL^{-2s}.
\end{aligned}
}
\tag{18}
$$

Consequently $D_L$ has uniformly bounded extensions in both homogeneous cutoff norms and converges strongly to $p$ in the homogeneous energy space. The alternative full cutoff $\Pi+D_L$ preserves ground and is $O(L^{-2s})$ close to $C_L$ in both norms. In the persistent-current identification use $D_L$ itself, which has the needed compact child support.

There is an additional useful estimate not shared by $C_L$:

$$
\boxed{
\|\Sigma^{-1}D_L\|\le\|h^{-1/2}D_L\|
\le C_H\|\beta D_L\|\le CL.
}
\tag{19}
$$

Here the first expression is the product direct-integral bound. Ground annihilation is essential in applying (4).

## Child generator commutator

Use exactly the unfiltered child generator of the ordinary intertwiner,

$$
A_2=I_2a_xI_2^*,\qquad a_2=pA_2p,
\qquad a=a_2+a_y.
\tag{20}
$$

The compact fast embedding and the adapted radius satisfy

$$
I_2^*\theta_L=\theta(r_2/L)I_2^*,
\qquad
[A_2,\theta_L]=I_2[a_x,\theta(r_2/L)]I_2^*.
\tag{21}
$$

These are the support and commutator facts used in the earlier ordinary proof. In particular $[A_2,\theta_L]$ is bounded and has compact child input and output at radius $CL$. The same is true of $A_2\theta_L\Pi$: its scalar extracted input has bounded radius, scalar dilation preserves that support, and the compact fast cutoff in $I_2$ gives bounded physical child radius. The ground vectors are smooth locally and belong to $D(A_2)$; the established weighted generator estimate gives a polynomial bound in $L$ for $A_2\theta_L\Pi$.

Expanding (12) therefore shows that

$$
Z_L=[A_2,D_L]
=[A_2,\theta_L]
-(A_2\theta_L\Pi)M_L^{-1}\Pi\theta_L
+\theta_L\Pi M_L^{-1}(A_2\theta_L\Pi)^*
\tag{22}
$$

is bounded, has compact child input and output at radius $CL$, and satisfies

$$
\|Z_L\|+\|\beta Z_L\|\le C(1+L)^m.
\tag{23}
$$

The inverse $M_L^{-1}$ is a fixed finite-dimensional matrix for each $L$; no commutator of $A_2$ with that matrix is being omitted in (22), which expands the finite-rank factors as written.

Since $D_L=pD_Lp$ and $[a_y,D_L]=0$,

$$
[a,D_L]=pZ_Lp.
\tag{24}
$$

Let $f$ be any fixed smooth compact total-energy filter. Equations (4), (23), and $\|f(K)\Sigma\|<\infty$ give, uniformly in the outer energy,

$$
\boxed{
\|\Sigma^{-1}[a,D_L]f(K)\Sigma\|
\le C_f(1+L)^m.
}
\tag{25}
$$

There is no bound on the physical total radius in (23): the outer variable is unrestricted. The inverse-half-power gain in this calculation is the child bound (4), applied after the exact child ground compression in (24). A filtered or otherwise nonlocal replacement for $A_2$ would not automatically satisfy (21)--(23).

## Parent spectral commutator

Return to the actual parent, writing

$$
H=Q^2,\qquad P=1-\Pi_0(H),\qquad
\mathcal C=P\mathcal A_{\rm raw}P,\qquad
A=\overline{F(H)\mathcal C F(H)}.
\tag{26}
$$

The raw spectral-commutator calculation in the ordinary intertwiner starts with

$$
i[\mathcal C,(Q-z)^{-1}]
=(Q-z)^{-1}(Q+Q\widehat KQ)(Q-z)^{-1}
\tag{27}
$$

on $P\mathcal H$, with $\widehat K$ bounded. Multiplication by the initially regularized $Q^{-1}P$ yields the stronger exact bounded extension

$$
Q^{-1}P\,i[\mathcal C,(Q-z)^{-1}]
=(Q-z)^{-1}P(Q-z)^{-1}
+(Q-z)^{-1}P\widehat KQ(Q-z)^{-1}.
\tag{28}
$$

Its norm has only polynomial resolvent growth. The same almost-analytic integration, for the compact smooth function $q\mapsto g(q^2)$, proves

$$
\boxed{
Q^{-1}P[\mathcal C,g(H)]\in\mathcal B.
}
\tag{29}
$$

Thus this particular spectral commutator does admit one inverse parent charge. No commutator with $Q^{-1}$ or spectral gap at zero is assumed.

If $Fg=g$ and $G=Pg(H)$, (29) and the established mixed bound $Q^{-1}PA\rho^{-1}\in\mathcal B$ also give

$$
\boxed{
Q^{-1}PG\mathcal C\rho^{-1}\in\mathcal B.
}
\tag{30}
$$

Indeed $G\mathcal C=GA-G[\mathcal C,F]$. This only uses the mixed bound for the already self-adjoint filtered parent generator, not an unfiltered homogeneous group for $\mathcal C$.

## Homogeneous generator comparison

Let $I$ be the same cut physical extraction adjoint as in the actual current. The homogeneous extraction theorem gives

$$
\|\Sigma I^*PQ^{-1}\|<\infty,
\qquad
\|Q^{-1}PI\Sigma\|<\infty.
\tag{31}
$$

Choose a model filter $F_m$ equal to one on the support of $f$, and use the existing self-adjoint product realization

$$
a_F=F_m(K)aF_m(K),
\qquad
T_L=GID_Lf(K),\qquad Fg=g.
\tag{32}
$$

Equations (18) and (31) immediately give the homogeneous identification bound

$$
\boxed{
\|Q^{-1}PT_L\Sigma\|\le C.
}
\tag{33}
$$

The generator difference has the exact core expansion

$$
\begin{aligned}
AT_L-T_La_F
={}&G(\mathcal CI-Ia)D_Lf(K)\\
&+GI[a,D_L]f(K)\\
&+GID_L[a,f(K)]F_m(K)\\
&+F(H)[\mathcal C,G]ID_Lf(K).
\end{aligned}
\tag{34}
$$

The identity $af-fa_F=[a,f]F_m$ uses $fF_m=f$. Retaining $F_m$ in this term matters after multiplication by $\Sigma$; boundedness of $[a,f]$ alone would not allow one to insert an unbounded right charge.

The last line of (34), multiplied by $Q^{-1}P$ and $\Sigma$, is bounded by (29) and $\|f(K)\Sigma\|<\infty$. The second line is polynomially bounded by (25) and (31). The third uses (19), (31), the already proved bounded product commutator $[a,f(K)]$, and $\|F_m(K)\Sigma\|<\infty$.

For the first line choose an outer cutoff $\chi_L(r)$ supported in $r\le2cL$, equal to one for $r\le cL$, with $c$ sufficiently large compared with the cone width. Since the input of $D_L$ has child output in $\beta\le2L$, the exact deep-cone identity from the ordinary intertwiner now applies without a nonlocal ground tail:

$$
(\mathcal A_{\rm raw}I-Ia)(1-\chi_L)D_Lf(K)=0.
\tag{35}
$$

The output on both sides retains the same cut $I$, even when $a_2$ has noncompact output. This is the same cancellation as in the ordinary proof, with a compactly supported $D_Lf(K)v$ in place of $\theta_Lf(K)v$.

Put $u=\chi_LD_Lf(K)\Sigma v$. Its model input has bounded total radius. The child charge product rule, the finite-rank formula (12), the ordinary child generator estimate, and the bounded model energy support imply

$$
\|u\|+\|au\|\le C(1+L)^n\|v\|.
\tag{36}
$$

For the outer part, $y\partial_y$ is bounded by $CL$ times the derivative on this support, and $\partial_yf(K)\Sigma$ is bounded. The commutator $[a_y,\chi_L]$ is bounded. For the internal part use the actual estimate $\|A_2w\|\le C(\|\beta qw\|+\|w\|)$ on $w=D_Lf(K)\Sigma v$, whose child support is compact; its ground compression is bounded as well. These facts justify (36) without an ordinary kinetic comparison for an unlocalized child.

Both $Iu$ and $Iau$ have physical output radius at most $CL$: for the latter this follows from the unchanged outer support and the retained left cone cutoff of $I$. Equations (30), (36), and parent Hardy duality therefore bound

$$
\|Q^{-1}PG(\mathcal CI-Ia)u\|
\le C(1+L)^{n+1}\|v\|.
\tag{37}
$$

Finally, replacing $\mathcal A_{\rm raw}$ by $\mathcal C$ in (35) adds a harmless parent ground term. After the left $G$, it is $-G\mathcal A_{\rm raw}\Pi_0(H)$. The already proved moment $\rho\mathcal A_{\rm raw}\Pi_0(H)\in\mathcal B$ and parent Hardy duality give a bounded $Q^{-1}P$ extension. Its remaining input $ID_Lf(K)\Sigma$ is bounded in ordinary norm.

Combining these estimates proves

$$
\boxed{
\|Q^{-1}P(AT_L-T_La_F)\Sigma\|
\le C(1+L)^M.
}
\tag{38}
$$

The statement includes a bounded extension from the smooth model core. The ordinary polynomial comparison follows from the same expansion with no inverse charge and the ordinary domain argument of the localized intertwiner. Compact child support, finite moment preservation by the smooth spectral factors, and closedness give $T_LD(a_F)\subset D(A)$. Thus (38) does not rely on a merely formal commutator. Model homogeneous group invariance, if needed for Duhamel, is a further form statement: a relative bound for $i[K,a_F]$ follows from the existing homogeneous child charge-current identity and the fixed two-sided filter. This group statement alone is not a relative orbit modulus for the child current.

## Remaining approximation and insertion

Equations (33) and (38) supply the identification and generator comparison requested in the earlier homogeneous-current note, using $D_L$. They do not yet furnish the other premises of the [relative zero criterion](relative-mourre-zero-criterion.md).

In particular, for the fixed doubly model-energy-localized child current $C_0=pC_0p$, one still needs a quantitative estimate such as

$$
\|\Sigma^{-1}(C_0-D_LC_0D_L)\Sigma^{-1}\|
\le CL^{-\varepsilon}
\tag{39}
$$

and a Dini orbit modulus for $C_0$ in that relative norm under the model generator. The compact cutoff repair does not derive (39) from the ordinary norm tail. Formula (18) allows a relative approximation proved for $p\theta_Lp$ to be transferred to $D_L$ with an extra $O(L^{-2s})$ error, provided $C_0$ is already bounded as a relative form.

A simple exact model shows why ordinary tails plus Hardy are insufficient. Take $h=-\Delta_x$ in dimension $d_x\ge3$, $K=-\Delta_x-\Delta_y$, and the form $E=|x|^{-2}$. Hardy makes $E$ a bounded relative form. Put $E_L=\theta(x/L)E\theta(x/L)$. Although $\|E-E_L\|=O(L^{-2})$ in ordinary norm, simultaneous unitary dilation $U_L$ in $(x,y)$ gives

$$
\Sigma^{-1}(E-E_L)\Sigma^{-1}
=U_L\bigl[\Sigma^{-1}(E-E_1)\Sigma^{-1}\bigr]U_L^*.
\tag{40}
$$

The bracket is bounded and nonzero, so its norm does not tend to zero. A fixed upper filter $f(K)=1$ near zero does not remove this obstruction: after conjugation it becomes $f(L^{-2}K)$ on both sides and tends strongly to the identity, leaving a nonzero limiting norm. Appending a decoupled child ground summand and extending $E$ by zero makes the example annihilate ground on both sides. This is a logical counterexample to the proposed implication, not a BFSS counterexample; the actual child remainder has additional structure that may prove (39).

The other missing input remains the relative actual model-energy insertion. In the notation of the earlier note, it must control spectral-off-diagonal pieces of

$$
(1-f_0(K))I^*g(H)PQ^{-1}
\tag{41}
$$

in a suitable model charge graph norm, with a decaying exterior bound for the resulting current error. The existing estimate for $r(SI^*-I^*Q)$ has an inhomogeneous mass term. Equations (12), (18), and (38) do not replace that term by a charge norm: (41) is formed before the compact child localization, and its angular transport remains critical. A fixed spectral-separation argument exploiting that transport, or a direct relative estimate for the resulting insertion-error form, is still required.

The compact localization therefore repairs the ground-tail support problem and closes its polynomial homogeneous generator comparison. It leaves the relative child-current approximation, relative model orbit regularity, and actual energy-insertion calculation explicit. The central higher-rank high-energy point-spectrum assertion is unaffected.
