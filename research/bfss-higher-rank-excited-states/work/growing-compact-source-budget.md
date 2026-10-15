# Growing compact source budget

Date: 2026-10-16. Batch: 047. Status: explicit source and source-derivative factors in the actual compact-response height constant, including the complementary inverse, normal-form congruence, and smooth energy elimination. The source factors have polynomial complete-window budgets under the stated polynomial source normalization and gap assumptions. Their numerical constants remain unevaluated. The unit [entry](../ENTRY.md) was read in full. The accepted batch-046 differentiability result is used without a new review.

## Parameter and result

Keep the actual complete child window $P_\Lambda$ in the ordinary sum $\mu_2>2$, the complete retained parent ordinary window $\mathscr M$, and the exact exterior projection from [global exterior Feshbach reduction](global-exterior-feshbach.md). Write

$$
L=1+\Lambda,\qquad
J_{\mathscr M}=\max_{\lambda\in\mathscr M}\sqrt{1+C_2(\lambda)},\qquad
\Omega=1+\max_{\text{retained channels}}\ell.
\tag{1}
$$

The [growing child word bound](growing-child-window-word-bound.md) gives

$$
\Omega\le C(J_{\mathscr M}+L^{3/2}).
\tag{2}
$$

Let $\mathcal U$ be the complex energy neighborhood, $E_*\ge1$ an upper bound on $\operatorname{Re}z$ and $|z|$ there, and $R_0$ the inner exterior radius. Let $R_s\ge R_0$ bound the adapted radius on the compact physical source support. These radii must remain separate when the collar moves. Assume the actual complementary operator has the buffered gap

$$
D-E_*\ge\delta>0.
\tag{3}
$$

The input is a column $s(z):\mathbb C^m\to\mathcal D_H^*$, supported in that collar, where $\mathcal D_H$ is the physical charge form domain with norm $(q_H+\|\cdot\|^2)^{1/2}$. Fixed compact $L^2$ sources are included. The column may depend holomorphically on $z$, as happens for the physical collar forcing $(H-z)e$.

The formulas below produce explicit upper bounds $\sigma_a,\dot\sigma_a$ for the final retained source $S(z),S'(z)$ and $\epsilon_1$ for the holomorphic scalar term $\mathcal E'(z)$. With $s_0\in(1,5/4)$ and $q=4-s_0$, the batch-046 height constant can therefore be taken as

$$
\boxed{\begin{aligned}
U&=M_G\sigma_{s_0},&
J&=\sigma_q+C_{V,4}U,\\
C_{\rm ht}&=\epsilon_1+2\dot\sigma_{s_0}U
+C_{R'}J^2+C_{V'}U^2.
\end{aligned}}
\tag{4}
$$

Here $M_G,C_{V,4},C_{R'},C_{V'}$ are exactly the effective-inverse, four-weight interaction, free derivative, and interaction derivative norms in [the compact-response derivative](positive-threshold-compact-response-c1.md), equation (19). Equation (4) retains every source factor in that result. It is a bound depending on $(E_*,\Lambda,\mathscr M,R_0,R_s,\delta,s)$ and the chosen smooth filter; arbitrary source scaling prevents an energy-only constant.

## Direct physical source

Let $\mathcal I$ be the isometric retained embedding, and let $Q_c=1-\mathcal I\mathcal I^*$. The initial block sources are

$$
s_P=\mathcal I^*s,\qquad s_Q=Q_cs.
$$

For form-dual sources these expressions mean restriction to the retained and complementary test domains. Equip the latter with

$$
\|v\|_{\mathcal D_c}^2=q_H[v]-E_*\|v\|^2.
\tag{5}
$$

By (3), $\|v\|\le\delta^{-1/2}\|v\|_{\mathcal D_c}$. Use $\mathcal D_{c,a}$ for the same norm after multiplication by $r^a$, and put $\mathcal Y_{c,a}=(\mathcal D_{c,-a})^*$ for weighted sources, with the physical $L^2$ pivot. Define the actual column norms

$$
p_a=\sup_{\mathcal U}\|s_P(z)\|_{Y_a},\qquad
Q_a=\sup_{\mathcal U}\|s_Q(z)\|_{\mathcal Y_{c,a}},
\tag{6}
$$

and $\dot p_a,\dot Q_a$ with $s'$ instead of $s$. Only $a=0,s_0,q$ is needed for the source formulas below.

For a compact $L^2$ column with $\sigma=\sup_z\|s(z)\|$, orthogonality and preservation of the adapted radial coordinate give

$$
\boxed{
p_a\le R_s^a\sigma,\qquad
Q_a\le\delta^{-1/2}R_s^a\sigma
\quad(a\ge0).
}
\tag{7}
$$

The same bounds apply to the derivative with $\sigma'=\sup_z\|s'(z)\|$. No retained-channel rank appears. In particular the physical projection does not convert a normalized compact source into a column of norm equal to the square root of the number of child states.

For a compact form-dual column, put $\sigma_H=\sup_z\|s(z)\|_{\mathcal D_H^*}$ and let

$$
K_I=\|\mathcal I\|_{X_0\to\mathcal D_H},\qquad
K_\delta=\sqrt{1+(E_*+1)/\delta}.
$$

The charge Leibniz rule applied to a smooth cutoff equal to one on the source support gives the usable replacements

$$
\boxed{
p_a\le C_aR_s^aK_I\sigma_H,\qquad
Q_a\le C_aR_s^aK_\delta\sigma_H.
}
\tag{8}
$$

The constants include the fixed collar cutoff derivative and the factor $1+|a|/R_0$. Equation (8), rather than the $L^2$ contraction, is the appropriate input for conormal form sources. Apply it separately to $s'$ when needed.

## Embedding and mixed form

The Gram matrix of the cut child embedding is $G(r)=P_\Lambda\theta(B/r)^2P_\Lambda$. The growing child bound gives, for each fixed $N$,

$$
\|I-G(r)\|\le C_N(L/r)^{2N}.
\tag{9}
$$

Choose $R_0\ge C_N'L$ so that $g:=\inf_{r\ge R_0}\lambda_{\min}G(r)\ge1/2$. This is the quantitative condition behind the previously fixed-window Gram normalization. It is not automatic at a fixed radius as the window grows.

The existing retained charge bounds, applied before the finite-window compression, control the fast embedding by the complete child-plus-center graph. For the cut normalized columns they give

$$
\boxed{
K_I\le C g^{-3/2}
\left(1+\Lambda+\frac{\Omega^2}{R_0^2}\right)^{1/2}.
}
\tag{10}
$$

To track this estimate, $P_\Lambda G^{-1/2}$ costs $g^{-1/2}$ in norm and at most $\sqrt\Lambda g^{-1/2}$ in the child charge graph. A radial derivative of $G^{-1/2}$ costs at most $Cg^{-3/2}/r$, because $\|G'(r)\|\le C/r$. The internal and center derivatives of $\theta(B/r)$ cost $C/r$ on its support. The finite relative angular graph costs $\Omega/r$ in the radial half-density representation. The covariant fast-section charge bounds and the uniform child coercivity on $\mu_2>2$ have constants independent of the window and multiplicity. These facts yield (10). A norm retaining the complete center gradient can leave the angular graph inside the input norm; (10) states its conversion to the radial $H^1$ norm used in (4).

Let $b$ be the actual mixed Hamiltonian form, $b_f(v)=q_H(v,\mathcal I f)$. Its adjoint maps $\mathcal D_{c,a}$ into $Y_a$. With $\gamma_a=C|a|/R_0$, its weighted norm has the explicit bound

$$
\boxed{
\beta_a:=\|b^*\|_{\mathcal D_{c,a}\to Y_a}
\le C\left(K_\delta+\frac{\gamma_a}{\sqrt\delta}\right)
\left(K_I+\gamma_a\right).
}
\tag{11}
$$

Indeed, move the two inverse radial weights through the physical charge in $q_H(r^{-a}v,\mathcal I r^af)$. The principal term is bounded by the two charge norms, while each commutator is multiplication by a coefficient of size $C|a|/R_0$. The complementary $L^2$ norm costs $\delta^{-1/2}$, and the retained $L^2$ norm is preserved by $\mathcal I$. This proof treats $b$ as a form map, without assuming an unrestricted $L^2$ bound for the mixed Hamiltonian block.

## Complementary source and derivative

Write $R_Q(z)=(D-z)^{-1}$. For the finite weights in use, enlarge $R_0$ if necessary so that $C|a|/R_0\le c\sqrt\delta$. The weighted coercive-form identity then gives

$$
\|R_Q(z)\|_{\mathcal Y_{c,a}\to\mathcal D_{c,a}}\le2,
\qquad
\|R_Q'(z)\|_{\mathcal Y_{c,a}\to\mathcal D_{c,a}}
\le\frac4\delta.
\tag{12}
$$

The second estimate follows from $R_Q'=R_Q\iota R_Q$, where the $L^2$ pivot $\iota:\mathcal D_c\to\mathcal D_c^*$ has norm at most $\delta^{-1}$. At zero weight the corresponding constants can be taken as $1$ and $\delta^{-1}$. These are estimates for the full complementary inverse, including all omitted fast and child states.

The exact retained source before normal form is

$$
t(z)=s_P(z)-b^*R_Q(z)s_Q(z),
$$

and, because $b$ and the physical projection are fixed in $z$,

$$
t'(z)=s_P'(z)-b^*R_Q'(z)s_Q(z)-b^*R_Q(z)s_Q'(z).
\tag{13}
$$

Consequently

$$
\|t(z)\|_{Y_a}\le p_a+2\beta_aQ_a,
\qquad
\|t'(z)\|_{Y_a}
\le\dot p_a+2\beta_a\dot Q_a+4\delta^{-1}\beta_aQ_a.
\tag{14}
$$

Compact physical support supplies all the initial weights in (7) or (8). It does not make $t$ compactly supported: the complementary inverse supplies its actual decaying tail. Formula (14) retains the norm of that tail and its energy derivative.

## Normal-form source

Use the energy-independent isomorphism from [radial normal form](positive-threshold-radial-normal-form.md),

$$
B_{\rm nf}=T U_{\rm ch}^{-1}U_{\rm out}^{-1},\qquad
C(z)=B_{\rm nf}^*t(z).
\tag{15}
$$

Put $N_a=\|B_{\rm nf}^*\|_{Y_a\to Y_a}$. The scalar factor and radial flow have bounds depending only on the weight and fixed cutoff profile. The child factor is exactly unitary; its generator is $\vartheta(r)d(r)^{-3}J(e)$. The first-derivative child estimate gives

$$
\|J(e)\|+\|\nabla_eJ(e)\|\le C L^{3/2}.
$$

Its radial derivative and physical angular derivative therefore cost $CL^{3/2}r^{-4}$. Duhamel's formula, or differentiation of the angular form norm, uses unitarity and yields a linear derivative bound rather than an exponential of $\|J\|$. Thus for the fixed weights needed here,

$$
\boxed{
N_a\le C_a\left(1+L^{3/2}R_0^{-4}\right).
}
\tag{16}
$$

The corresponding weighted $L^2$ bound is independent of $J$: radial weights commute with $U_{\rm ch}$, $\|T\|\le1$, and the outer flow changes $r$ by $O(r^{-2})$. Its weight factor is at most $\exp(C|a|R_0^{-3})$. The derivative cost in (16) is needed for general $H^{-1}$ sources. In particular $R_0\ge C L$ already makes this normal-form factor uniformly bounded.

Define

$$
\boxed{\begin{aligned}
c_a&=N_a(p_a+2\beta_aQ_a),\\
\dot c_a&=N_a(\dot p_a+2\beta_a\dot Q_a
+4\delta^{-1}\beta_aQ_a).
\end{aligned}}
\tag{17}
$$

Then $\|C(z)\|_{Y_a}\le c_a$ and $\|C'(z)\|_{Y_a}\le\dot c_a$. There is no $B_{\rm nf}'$ term. Nevertheless $C'$ is generally nonzero even for a fixed compact physical source, because of $R_Q'$.

## Smooth energy source

Keep exactly the factors of [smooth energy elimination](positive-threshold-smooth-energy-elimination.md):

$$
P=\varphi(K_0),\quad
D_{L,z}=(I+W_zE_z)^{-1},\quad
H_z=E_zD_{L,z},\quad
S(z)=P D_{L,z}C(z).
\tag{18}
$$

The filter is fixed throughout $\mathcal U$, so it has no $z$ derivative. Define

$$
\begin{aligned}
f_a&=\|P\|_{Y_a\to Y_a},&
d_a&=\sup_z\|D_{L,z}\|_{Y_a\to Y_a},&
\dot d_a&=\sup_z\|D_{L,z}'\|_{Y_a\to Y_a}.
\end{aligned}
$$

The needed source bounds are now completely explicit compositions:

$$
\boxed{
\sigma_a=f_a d_a c_a,\qquad
\dot\sigma_a=f_a(d_a\dot c_a+\dot d_a c_a).
}
\tag{19}
$$

The derivative factor can be bounded using the exact identity

$$
D_{L,z}'=-D_{L,z}(W_z'E_z+W_zE_z')D_{L,z},
\tag{20}
$$

with the actual weighted maps and their weight-gain embeddings. Thus $\dot d_a\le d_a^2\sup_z\|W_z'E_z+W_zE_z'\|_{Y_a\to Y_a}$. No derivative of a sharp spectral projection or of a changing list of channels is taken.

Let $h_0=\sup_z\|H_z\|_{Y_0\to X_0}$ and $\dot h_0=\sup_z\|H_z'\|_{Y_0\to X_0}$. These obey $h_0\le e_0d_0$ and $\dot h_0\le\dot e_0d_0+e_0\dot d_0$, with $e_0,\dot e_0$ the corresponding norms of $E_z,E_z'$. The exact holomorphic part of the full physical response is

$$
\mathcal E(z)=s_Q(\bar z)^*R_Q(z)s_Q(z)
+C(\bar z)^*H_zC(z).
\tag{21}
$$

Its derivative has the bound

$$
\boxed{
\epsilon_1=2Q_0\dot Q_0+\delta^{-1}Q_0^2
+2h_0c_0\dot c_0+\dot h_0c_0^2.
}
\tag{22}
$$

For a fixed $L^2$ source, its direct complementary term is at most $\delta^{-2}\|s_Q\|^2$, consistently with (7). Equations (17), (19), and (22), inserted into (4), are a usable source-resolved height bound for the actual physical response. The companion effective-interaction estimates supply the remaining filter, inverse, and interaction factors; none is silently set to one here.

## What compactness buys

A fixed smooth compact child seed has stronger source-specific properties than a general normalized vector in a growing window. For a polynomial differential word $T$,

$$
\|(TP_\Lambda)^*F\|=\|P_\Lambda T^*F\|\le\|T^*F\|.
\tag{23}
$$

Thus integration by parts bounds its bra coefficients without any growing-window factor. More generally, if $\|TP_\Lambda\|\le C_T(1+\Lambda)^{M_T}$, dyadic spectral summation gives, for an integer $n>M_T$,

$$
\sup_\Lambda\|TP_\Lambda F\|
\le C_{T,n}\|(A+1)^nF\|.
\tag{24}
$$

For the same graph-regular seed its discarded spectral tail is bounded by $C_{T,n}(1+\Lambda)^{M_T-n}\|(A+1)^nF\|$. These estimates concern a fixed seed, or a family with uniformly controlled displayed graph norms. Projection generally destroys child compact support, and the complementary reconstruction does not automatically preserve a uniform child graph budget for a family of changing physical sources. The whole-window estimates and Gram condition (9) remain the safe input in (10)--(17).

Orthogonality also controls all magnetic and spectral multiplicities by a norm, not a sum of individual eigenvector estimates. For a column $s:\mathbb C^m\to\mathcal H$, projection contracts both operator and Hilbert--Schmidt norms. Converting the former to the latter may cost $\sqrt m$, the chosen source-coordinate dimension; it does not require the square root of the retained channel dimension. Angular derivatives cost $\Omega/r$, as in (10), rather than the degeneracy of a spherical harmonic.

For physical collar data an explicit common case is $s(z)=(H-z)e$, with a fixed compact $H^1$ extension $e$. Then

$$
\|s(z)\|_{\mathcal D_H^*}
\le\|Qe\|+E_*\|e\|,\qquad
s'(z)=-e,
\tag{25}
$$

where $Q$ is one normalized physical charge. Since its coefficients are at most quadratic in the ambient coordinate, support in a fixed-shape collar of radius at most $R_s$ gives

$$
\|Qe\|\le C\bigl(\|\nabla e\|+(1+R_s^2)\|e\|\bigr).
\tag{26}
$$

This makes the source and derivative budgets polynomial once the actual extension column is polynomially normalized. Compact support by itself does not bound its gradient, frequency, or amplitude. If the collar moves with $R_0$, the extension and its norms are a family and must be controlled as such.

## Growing-window conclusion

The source contribution introduces no uncontrolled dependence on individual child Schwartz seminorms, retained level spacings, or channel multiplicity. The new whole-window word bound and (9)--(16) replace those by explicit powers of $L$, $J_{\mathscr M}$, $R_0^{-1}$, and $\delta^{-1}$. If the source column and its derivative, support radius, parent angular scale, inverse gap, and the remaining effective-operator factors have polynomial budgets in the energy ceiling, then (4) is polynomial as well. This is a conditional composition statement with every factor displayed, rather than a numerical exponent for the entire exterior construction.

The support radius cannot be removed from this conclusion. Even a normalized source translated or dilated into a moving collar can have a growing free threshold response derivative. Accordingly a polynomial height constant permits selection of a sufficiently small polynomial spectral height, but does not imply that the particular height $E^{-1/2}$ produces a vanishing error. No estimate here controls a later inverse of the core matching matrix or removes a genuine eigenvalue pole.
