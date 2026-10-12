# Relative Dini criterion at zero energy

Date: 2026-10-12. This note proves an abstract criterion for a weighted resolvent bound uniform through zero. It uses a commutator localized near zero, but measures its regularity in the homogeneous energy norm. A mixed generator estimate supplies the physical weight. Compactness of the weighted inverse half-power then identifies the zero limit in operator norm, with no restriction on the complex approach direction.

This is a conditional abstract result. The established ordinary localized Dini estimate for the actual SU(3) current does not by itself verify the relative Dini hypothesis below. In particular, the persistent child term still requires its actual homogeneous identification and generator comparison. No new SU(3) zero-uniform LAP is asserted in this note.

## Setting

Work first on a Hilbert space \(\mathcal H\) on which \(H\ge0\) is self-adjoint and injective. No positive spectral gap is assumed. In an application with a zero eigenspace, this is the reducing space \(P\mathcal H_{\rm phys}\), where \(P=1-\Pi_0(H)\). The self-adjoint generator \(A\) must preserve that reducing space.

Write

\[
B=i[H,A],\qquad U_t=e^{itA}.
\tag{1}
\]

Assume \(H\in C^1(A)\), that \(B\) extends to a bounded self-adjoint operator on \(\mathcal H\), and that globally

\[
|\langle u,Bv\rangle|
\le C_B\|H^{1/2}u\|\,\|H^{1/2}v\|,
\qquad u,v\in D(H^{1/2}).
\tag{2}
\]

Let \(\mathcal E\) be the completion of \(D(H^{1/2})\) in the norm \(\|H^{1/2}u\|\), and let \(\mathcal E^*\) be its dual under the physical pairing. For a form operator \(T:\mathcal E\to\mathcal E^*\), use

\[
\|T\|_{\rm rel}
=\|H^{-1/2}TH^{-1/2}\|_{\mathcal B(\mathcal H)}.
\tag{3}
\]

Inverse half-powers in (3) denote the bounded representative supplied by the form extension, not an unweighted bounded inverse of \(H^{1/2}\).

Fix \(\delta>0\) and a real \(\chi\in C_c^\infty(\mathbb R)\), with \(0\le\chi\le1\) and \(\chi=1\) on a neighborhood of \([0,2\delta]\). Abbreviate \(\chi(H)\) by \(\chi\), and put

\[
N=\chi B\chi.
\tag{4}
\]

The localized positivity and regularity assumptions are

\[
N\ge c H\chi^2\ge0,
\qquad c>0,
\tag{5}
\]

and

\[
\int_0^1
\|U_tNU_{-t}-N\|_{\rm rel}\,\frac{dt}{t}<\infty.
\tag{6}
\]

For example, (5) follows from \(E_{(0,\delta_0)}BE_{(0,\delta_0)}\ge cHE_{(0,\delta_0)}\) when the nonnegative spectral support of \(\chi\) lies in \([0,\delta_0)\). There is no positive constant lower bound for \(N\) on the physical Hilbert space at zero.

## Theorem

Under (1)--(6), let \(W:\mathcal G\to\mathcal H\) be a bounded source operator from a Hilbert space \(\mathcal G\), with range in \(D(A)\), such that

\[
T=H^{-1/2}W\in\mathcal B(\mathcal G,\mathcal H),
\qquad
V=H^{-1/2}AW\in\mathcal B(\mathcal G,\mathcal H).
\tag{7}
\]

Then

\[
\sup_{|\operatorname{Re}z|\le\delta,\;0<|\operatorname{Im}z|\le1}
\|W^*(H-z)^{-1}W\|<\infty.
\tag{8}
\]

If \(T\) is compact, then the same weighted resolvent has the norm limit

\[
\boxed{
\lim_{\substack{z\to0\\\operatorname{Im}z\ne0}}
W^*(H-z)^{-1}W=T^*T.
}
\tag{9}
\]

The limit is independent of the half-plane and the approach angle.

The mixed estimate in (7) is substantive. Separate bounds for \(A\rho^{-1}\) and \(H^{-1/2}\rho^{-1}\) do not give a bound for \(H^{-1/2}A\rho^{-1}\) by composition.

## Proof

### Homogeneous group

Condition (2) implies that \(U_t\) induces strongly continuous groups on \(\mathcal E\) and \(\mathcal E^*\), with norms at most \(e^{C|t|}\).

Here is a regularization justification. Put \(H_n=H(1+H/n)^{-1}\). The ordinary resolvent commutator identity gives

\[
i[H_n,A]=(1+H/n)^{-1}B(1+H/n)^{-1},
\qquad
-C_BH_n\le i[H_n,A]\le C_BH_n.
\]

Gronwall for these bounded operators, followed by monotone convergence, gives

\[
\|H^{1/2}U_tu\|^2
\le e^{C_B|t|}\|H^{1/2}u\|^2.
\tag{10}
\]

Thus \(U_t\) preserves the form domain. Strong continuity in its energy norm follows from weak continuity, tested against a dense form-domain set, and the upper norm bound in (10) as \(t\to0\). Completion and duality give the asserted groups.

In particular,

\[
L_t=H^{-1/2}U_tH^{1/2}
\tag{11}
\]

is a bounded group on the Hilbert-space representatives of \(\mathcal E^*\), with a uniform bound for \(|t|\le1\). Conjugation of a relative form is represented by \(K\mapsto L_tKL_t^*\). This action need not be isometric; local boundedness is enough for the following smoothing argument.

### Relative smoothing

Put \(m(t)=\|U_tNU_{-t}-N\|_{\rm rel}\). The group property and local bounds in (11) give, for small parameters,

\[
m(-t)\le C m(t),
\qquad
m(a)\le m(t)+C m(a-t).
\]

As in an ordinary Dini modulus argument, integrate the second inequality over \(r\le t\le2r\), with \(|a|\le r\). It follows that the supremum modulus

\[
\omega(r)=\sup_{|t|\le r}m(t)
\]

is bounded by \(C r^{-1}\int_{-3r}^{3r}m(t)\,dt\). Condition (6), the first inequality, and Tonelli's theorem consequently imply

\[
\omega(r)\longrightarrow0,
\qquad
\int_0^{r_0}\omega(r)\,\frac{dr}{r}<\infty
\tag{12}
\]

for a sufficiently small fixed \(r_0>0\).

Choose \(\varphi\in C_c^\infty((-1,1))\), \(\varphi\ge0\), \(\int\varphi=1\), and set

\[
N_\varepsilon=\int\varphi(t)U_{\varepsilon t}NU_{-\varepsilon t}\,dt.
\tag{13}
\]

This smoothing is positive and self-adjoint as an ordinary bounded operator. Convolution of the group also gives \(N_\varepsilon\in C^\infty(A)\). Differentiating the convolution kernel, with its zero-mean derivative retained, proves

\[
\begin{aligned}
\varepsilon N_\varepsilon'
&=-\int(\varphi(t)+t\varphi'(t))
\bigl(U_{\varepsilon t}NU_{-\varepsilon t}-N\bigr)\,dt,\\
\varepsilon[A,N_\varepsilon]
&=i\int\varphi'(t)
\bigl(U_{\varepsilon t}NU_{-\varepsilon t}-N\bigr)\,dt.
\end{aligned}
\tag{14}
\]

These identities hold both for the ordinary bounded operators and in the homogeneous form space. Hence

\[
\|N_\varepsilon-N\|_{\rm rel}
+\varepsilon\|N_\varepsilon'\|_{\rm rel}
+\varepsilon\|[A,N_\varepsilon]\|_{\rm rel}
\le C\omega(\varepsilon).
\tag{15}
\]

Define the positive bounded energy representative

\[
K_\varepsilon=H^{-1/2}N_\varepsilon H^{-1/2}.
\tag{16}
\]

It is uniformly bounded, and (5), (15) imply

\[
K_\varepsilon\ge c\chi^2-C\omega(\varepsilon).
\tag{17}
\]

### Exterior estimate and inverse

Work in the upper strip \(|\operatorname{Re}z|\le\delta\), \(0\le\operatorname{Im}z\le1\). The multiplier

\[
D(z)=\frac{H(1-\chi)}{H-z}
\tag{18}
\]

is uniformly bounded on this entire closed strip, because \(1-\chi\) vanishes on a fixed neighborhood of \([0,2\delta]\).

For nonzero \(z\) define the closed energy-space operator

\[
\mathcal L_\varepsilon(z)
=1-zH^{-1}-i\varepsilon K_\varepsilon,
\qquad D(\mathcal L_\varepsilon(z))=D(H^{-1}).
\tag{19}
\]

If \(f=\mathcal L_\varepsilon(z)v\), then (18) gives

\[
\|(1-\chi)v\|
\le C(\|f\|+\varepsilon\|v\|).
\tag{20}
\]

The imaginary part of (19) and positivity of \(K_\varepsilon\) give

\[
\varepsilon\langle v,K_\varepsilon v\rangle
\le|\langle v,f\rangle|.
\]

Together with (17), (20), and \(v=\chi v+(1-\chi)v\), this permits absorption of \(C(\omega(\varepsilon)+\varepsilon^2)\|v\|^2\) for all sufficiently small \(\varepsilon\). Therefore

\[
\|v\|^2
\le C\left(\varepsilon^{-1}|\langle v,f\rangle|+\|f\|^2\right).
\tag{21}
\]

The same estimate holds for the adjoint. Both operators are closed, and (21) bounds their norms below by a positive multiple of \(\varepsilon\). Closed range and the vanishing adjoint kernel prove that \(\mathcal L_\varepsilon(z)\) is invertible, with

\[
\mathcal S_\varepsilon(z)=\mathcal L_\varepsilon(z)^{-1},
\qquad
\|\mathcal S_\varepsilon(z)\|\le C\varepsilon^{-1}.
\tag{22}
\]

At \(z=0\), set directly

\[
\mathcal S_\varepsilon(0)=(1-i\varepsilon K_\varepsilon)^{-1}.
\tag{23}
\]

It is bounded with norm at most one, by positivity of \(K_\varepsilon\). Thus (22) is uniform up to and including zero. No unweighted inverse of \(H-i\varepsilon N_\varepsilon\) at zero is asserted.

For \(\operatorname{Im}z>0\), the ordinary bounded dissipative perturbation also has an inverse

\[
G_\varepsilon(z)=(H-z-i\varepsilon N_\varepsilon)^{-1}.
\tag{24}
\]

The usual imaginary-part estimate for this operator and its adjoint gives \(\|G_\varepsilon(z)\|\le(\operatorname{Im}z)^{-1}\). Factoring in the homogeneous form space identifies

\[
\mathcal S_\varepsilon(z)
=H^{1/2}G_\varepsilon(z)H^{1/2}
\tag{25}
\]

as a bounded extension. One can check the factorization first on sources in \(D(H^{-1/2})\). If \(u=G_\varepsilon f\), then \(N_\varepsilon u\in D(H^{-1/2})\) by its relative form bound; the equation and \(z\ne0\) show that \(u\in D(H^{-1/2})\). Therefore \(H^{1/2}u\in D(H^{-1})\), where (19) is the ordinary operator equation. Density proves (25).

### Fixed physical weight

For \(\operatorname{Im}z>0\), put

\[
F_\varepsilon(z)=W^*G_\varepsilon(z)W
=T^*\mathcal S_\varepsilon(z)T,
\qquad f_\varepsilon(z)=\|F_\varepsilon(z)\|.
\tag{26}
\]

Apply (21) to \(v=H^{1/2}G_\varepsilon Wh\), whose energy-space source is \(Th\). Its inner product with that source equals the physical pairing \(\langle G_\varepsilon Wh,Wh\rangle\), up to conjugation, and is bounded by \(f_\varepsilon\|h\|^2\). The adjoint estimate gives the same conclusion. Consequently,

\[
Y_\varepsilon
:=\|H^{1/2}G_\varepsilon W\|
+\|H^{1/2}G_\varepsilon^*W\|
\le C(\varepsilon^{-1/2}f_\varepsilon^{1/2}+1).
\tag{27}
\]

The exterior equation (20), applied to these two solutions, also gives

\[
\|H^{1/2}(1-\chi)G_\varepsilon W\|
+\|H^{1/2}(1-\chi)G_\varepsilon^*W\|
\le C(1+\varepsilon Y_\varepsilon).
\tag{28}
\]

Constants here and below may depend on the fixed norms in (7), but not on \(z\) or small \(\varepsilon\).

### Resolvent derivative

The ordinary bounded commutators justify the exact identity

\[
G_\varepsilon'
=-[A,G_\varepsilon]
+iG_\varepsilon
\bigl(N_\varepsilon-B+\varepsilon N_\varepsilon'
+\varepsilon[A,N_\varepsilon]\bigr)G_\varepsilon.
\tag{29}
\]

Indeed \([A,G_\varepsilon]=-iG_\varepsilon BG_\varepsilon+i\varepsilon G_\varepsilon[A,N_\varepsilon]G_\varepsilon\), while differentiating (24) gives \(G_\varepsilon'=iG_\varepsilon(N_\varepsilon+\varepsilon N_\varepsilon')G_\varepsilon\). The \(C^1(A)\) inverse rule applies after factoring (24) through a nonreal resolvent of \(H\), exactly as in the [local current criterion](local-mourre-dini-criterion.md).

Since the source weight is fixed, there is no weight-derivative term. The commutator term in (29) is bounded using the mixed estimate in (7):

\[
\|W^*[A,G_\varepsilon]W\|
\le\|H^{-1/2}AW\|Y_\varepsilon.
\tag{30}
\]

For the unlocalized part of the first current, retain the factorization

\[
N-B=-(1-\chi)B\chi-B(1-\chi).
\tag{31}
\]

Now use the relative boundedness (2), rather than an ordinary norm estimate for \(B\). Each summand in (31) has an exterior factor controlled by (28); its other factor is controlled by (27). Thus

\[
\|W^*G_\varepsilon(N-B)G_\varepsilon W\|
\le CY_\varepsilon(1+\varepsilon Y_\varepsilon)
\le C(\varepsilon^{-1/2}f_\varepsilon^{1/2}+f_\varepsilon+1).
\tag{32}
\]

Finally, (15) bounds the relative norm of

\[
N_\varepsilon-N+\varepsilon N_\varepsilon'
+\varepsilon[A,N_\varepsilon]
\]

by \(C\omega(\varepsilon)\). Pairing it between the energy-controlled solutions in (27) gives at most \(C\omega(\varepsilon)\varepsilon^{-1}(1+f_\varepsilon)\). Combining this with (29)--(32) proves

\[
\boxed{
\|F_\varepsilon'(z)\|
\le k(\varepsilon)(1+\|F_\varepsilon(z)\|),
\qquad
k(\varepsilon)=C\left(
\varepsilon^{-1/2}+1+\frac{\omega(\varepsilon)}{\varepsilon}
\right)\in L^1(0,\varepsilon_0).
}
\tag{33}
\]

This estimate is uniform as the real part of the energy passes through zero.

### Uniform limit of the regularization

At a fixed sufficiently small \(\varepsilon_0>0\), (22), (26) give \(\|F_{\varepsilon_0}(z)\|\le C\varepsilon_0^{-1}\|T\|^2\). Backward Gronwall applied to (33) therefore proves a uniform bound for \(F_\varepsilon(z)\), for every \(0<\varepsilon\le\varepsilon_0\) and every \(z\) in the open upper strip. Substitution back into (33) gives

\[
\sup_z\|F_\varepsilon(z)-F_0(z)\|
\le C\int_0^\varepsilon k(r)\,dr
=:r(\varepsilon)\longrightarrow0.
\tag{34}
\]

For any fixed \(\operatorname{Im}z>0\), \(N_\varepsilon\) is uniformly bounded as an ordinary operator and the ordinary resolvent identity gives \(G_\varepsilon(z)\to(H-z)^{-1}\) in norm. Hence

\[
F_0(z)=W^*(H-z)^{-1}W.
\tag{35}
\]

Equations (33)--(35) prove (8) in the upper strip. The lower bound follows by adjoints.

### Identification at zero

Fix \(\varepsilon>0\). The energy inverse in (22) converges strongly to (23) as \(z\to0\) through the upper strip, without an approach-angle restriction. To see this, take \(u\in D(H^{-1})\) and \(v=(1-i\varepsilon K_\varepsilon)u\). Then

\[
\mathcal S_\varepsilon(z)v-u
=z\mathcal S_\varepsilon(z)H^{-1}u\longrightarrow0.
\tag{36}
\]

Such vectors \(v\) form a dense set, because \(1-i\varepsilon K_\varepsilon\) is boundedly invertible. The uniform bound (22) extends (36) to strong convergence on all of \(\mathcal H\).

When \(T\) is compact, this strong convergence and the uniform bound imply

\[
\|T^*\mathcal S_\varepsilon(z)T
-T^*(1-i\varepsilon K_\varepsilon)^{-1}T\|
\longrightarrow0.
\tag{37}
\]

Also \(\|K_\varepsilon\|\le C\), and positivity gives

\[
\|(1-i\varepsilon K_\varepsilon)^{-1}-1\|
\le C\varepsilon.
\tag{38}
\]

For a given tolerance, choose \(\varepsilon\) first so that (34) and (38) are small, then take \(z\to0\) in (37). Equations (26), (34), and (35) give the claimed norm limit \(T^*T\). Taking adjoints proves the same limit from the lower half-plane. This proves (9). \(\square\)

## Physical weight consequence

Return to the full physical space and its ground complement \(P\). Let \(\rho\ge1\) be the physical radius weight. Suppose the relative current assumptions above hold on \(P\mathcal H_{\rm phys}\), and suppose

\[
P\rho^{-1}\mathcal H_{\rm phys}\subset D(A),
\qquad
H^{-1/2}P\rho^{-1}\in\mathcal B,
\qquad
H^{-1/2}A P\rho^{-1}\in\mathcal B.
\tag{39}
\]

The theorem applied to \(W_1=P\rho^{-1}\) gives a uniform critical-weight bound. Bounded extra factors \(\rho^{-(s-1)}\) then give, for every \(s\ge1\),

\[
\sup_{|\operatorname{Re}z|\le\delta,\;0<|\operatorname{Im}z|\le1}
\|\rho^{-s}P(H-z)^{-1}P\rho^{-s}\|<\infty.
\tag{40}
\]

If \(H^{-1/2}P\rho^{-s}\) is compact for \(s>1\), the operators in (40) converge in norm through zero to

\[
(H^{-1/2}P\rho^{-s})^*(H^{-1/2}P\rho^{-s}).
\tag{41}
\]

The ground-shift Hardy inequality and the compact zero Green construction in [all-rank zero Green](all-rank-zero-green.md) supply the first inverse-half-power bound in (39) and the compactness needed for (41). They do not supply the last, mixed bound in (39).

A useful sufficient way to establish that mixed bound is the homogeneous generator estimate

\[
\|\rho^{-1}Au\|\le C\|H^{1/2}u\|.
\tag{42}
\]

Indeed (42) bounds \(\rho^{-1}AH^{-1/2}\) on its initial dense domain, and its adjoint is the mixed operator in (39), with the ground restriction included. In a channel construction, (42) can be obtained from a bound for \(r_a^{-1}a_aL_a u\) in the charge norm, provided the extraction adjoint on the output side retains its physical cone and the parent ground and energy factors satisfy the required weighted bounds. This is stronger than the separate inhomogeneous estimate \(A\rho^{-1}\in\mathcal B\).

## Application boundary

The unweighted and relative Dini conditions differ:

\[
\int_0^1\|U_tNU_{-t}-N\|\,\frac{dt}{t}<\infty
\]

does not furnish (6) merely by multiplying by \(H^{-1/2}\). Those inverse half-powers are unbounded at zero. The exact low-energy identity \(B=2H+H KQ+QKH\), with \(Q^2=H\) and bounded \(K\), supplies positivity and relative boundedness after a fixed upper filter, but does not itself give relative orbit regularity.

For spatially decaying current terms, a possible verification of (6) is a polynomial relative approximation: find \(N_R\) with \(\|N-N_R\|_{\rm rel}\le CR^{-\alpha}\) and \(\|[A,N_R]\|_{\rm rel}\le CR^M\). The homogeneous group bounds then give a relative Hölder modulus. Local elliptic estimates for spectrally filtered \(H^{-1/2}\), Hardy control, and the mixed bound in (39) are the relevant ingredients.

The persistent child current is not a globally decaying term. Its model and actual identifications must be controlled in the homogeneous spaces, not only in ordinary \(L^2\). In particular an ordinary internal spatial cutoff can turn a child ground vector into a child excitation and is not automatically bounded on the product homogeneous energy space. A ground-preserving cutoff and the corresponding generator comparison require their own proof. This application issue remains separate from the completed abstract argument above.

For comparison, Serge Richard's [Some improvements in the method of the weakly conjugate operator](https://www.math.nagoya-u.ac.jp/~richard/papers/Improvements.pdf), *Letters in Mathematical Physics* **76** (2006), 27–36, Theorem 1, proves a uniform positive-axis estimate from positivity of \(S=-c_1H+i[H,A]\), together with commutator regularity in \(C^1(A;\mathcal S,\mathcal S^*)\). Its source space is \((D(A,\mathcal S^*),\mathcal S^*)_{1/2,1}\). The present note proves directly the localized relative Dini variant with the stronger explicit source condition (7); it is not a direct application of that theorem to the already established ordinary localized Dini estimate.
