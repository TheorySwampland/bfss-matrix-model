# SU(2) Schur resolvent map

Date: 2026-10-12. Status: new complex-energy form estimates for the scalar SU(2) exterior channel. This note derives the weighted complementary inverse, the two-weight Schur remainder, and compact cutoff commutators from the already established local physical estimates. It does not by itself construct the full physical resolvent parametrix or prove its outgoing uniqueness statement. This is a forward derivation, not an independent review.

The physical local input is [SU(2) positive eigenfunction decay](su2-positive-eigenfunction-decay.md), equations (8)–(12). The charge-form convention is [supersymmetric Schur identity](supersymmetric-schur-identity.md). In particular, the complementary operator is the actual form compression; the compressed minimal charge need not be self-adjoint.

## Exterior realization

Fix the scalar conic tube and its exact physical embedding $J$, extended by zero beyond its compact fast cutoff. Choose a smooth invariant ambient radius $r_{\mathrm{ext}}\asymp\langle X\rangle$, with bounded gradient, which equals the slow radius $\langle y\rangle$ throughout a neighborhood of the support of $J$. Use the minimal physical charge on the full exterior $\Omega=\{r_{\mathrm{ext}}>R_0\}$ for a sufficiently large $R_0$. Thus its sole artificial physical boundary is compact. The exact projection $P=JJ^*$ preserves this minimal charge domain and commutes with functions of $r_{\mathrm{ext}}$. The complement includes the entire region outside the tube. Write

$$
D=\begin{pmatrix}A&U\\B&C\end{pmatrix},
\qquad S^*S=K=-\tfrac12\Delta_y,
\qquad r=\langle y\rangle.
\tag{1}
$$

The decomposition concerns the input and output of $D$; separate self-adjointness of its blocks is unnecessary. On the complementary input space set

$$
\ell_0[w]=\|Uw\|^2+\|Cw\|^2=\|Dw\|^2,
\qquad L_0\leftrightarrow\ell_0,
\qquad \mathcal E=D(L_0^{1/2}),
\qquad \|w\|_{\mathcal E}=\ell_0[w]^{1/2}.
\tag{2}
$$

All dual spaces below use the $L^2$ pivot. Inner products are antilinear in the first entry. On the complementary space, $r$ denotes $r_{\mathrm{ext}}$; on the retained space it denotes $\langle y\rangle$. These agree on the embedding support. Scalar slow cutoffs therefore have a global physical extension with

$$
\|[D,\phi](X)\|\le C|d\phi(X)|,
\qquad |dr|\le C.
\tag{3}
$$

The local estimates on $r\asymp R$ are

$$
\begin{aligned}
\|(A-S)f\|&\le C(R^{-3}\|\nabla f\|+R^{-5/2}\|f\|),\\
\|Bf\|&\le C(R^{-3/2}\|\nabla f\|+R^{-1}\|f\|),\\
\|Uw\|&\le C(R^{-3/2}\ell_0[w]^{1/2}+R^{-1}\|w\|),\\
\ell_0[w]&\ge cR\|w\|^2.
\end{aligned}
\tag{4}
$$

They apply to actual annular tube vectors and have constants independent of angular labels. To extend the complementary estimates to all of $\Omega$, choose an invariant conic cutoff $\tau$ equal to one near the entire support of $J$. Then $P\tau w=Pw=0$ for complementary $w$, and $Uw=U\tau w$. Charge localization bounds its additional derivative term by $Cr^{-1}\|w\|$. On the complementary conic region the quartic potential is at least $c_\delta\langle X\rangle^4$, while the Yukawa matrix is $O(\langle X\rangle)$. The conic IMS decomposition therefore extends the gap to the full physical complement. A dyadic partition in $r_{\mathrm{ext}}$ preserves that complement. Its $O(r^{-2})$ IMS error is absorbed by increasing $R_0$, giving

$$
\boxed{\ell_0[w]\ge c\|r^{1/2}w\|^2.}
\tag{5}
$$

This is a global exterior gap, not a substitution of a frozen fast oscillator for the physical compression.

The inverse used below is this full exterior minimal-domain inverse. Applying it to a full physical solution requires an inner cutoff and retention of the resulting source. No homogeneous artificial boundary condition is imposed on that solution. In particular, this realization introduces no artificial conic boundary source. The gap (5), comparability of $r_{\mathrm{ext}}$ with the ambient radius, and local Rellich compactness also imply that $L_0$ has compact resolvent.

## Global raw defect

Define the retained seminorm

$$
\eta_p(f)^2
=\|r^{p-3/2}\nabla f\|^2+\|r^{p-1}f\|^2,
\qquad \eta=\eta_0.
\tag{6}
$$

The retained estimates globalize to

$$
\|Bf\|+\|r^{-3/2}Af\|\le C\eta(f).
\tag{7}
$$

The stronger useful global complementary estimate is

$$
\boxed{\|r^{3/2}Uw\|\le C\|w\|_{\mathcal E}.}
\tag{8}
$$

Here the nonlocality of $P$ in the fast fiber causes no problem: $P$ commutes with each slow partition multiplier. For a partition $\sum_R\beta_R^2=1$, multiply the squared third estimate of (4), applied to $\beta_Rw$, by $R^3$ and sum. The resulting right side is

$$
C\sum_R\ell_0[\beta_Rw]+C\sum_RR\|\beta_Rw\|^2
\le C\ell_0[w]
\tag{9}
$$

by IMS and (5). Replacing $U\beta_Rw$ with $\beta_RUw$ costs $[U,\beta_R]w=J^*[D,\beta_R]w$. Its weighted square sum is bounded by $C\sum_RR\|\mathbf1_{\operatorname{supp}d\beta_R}w\|^2$, which is again absorbed by (5). This proves (8). No weighted resolvent estimate has been used at this stage.

Let $M$ denote the exact Hamiltonian off-diagonal map into the complementary form dual:

$$
\langle w,Mf\rangle
=\langle Dw,DJf\rangle
=\langle Uw,Af\rangle+\langle Cw,Bf\rangle.
\tag{10}
$$

Equations (7)–(8) give

$$
\boxed{\|Mf\|_{\mathcal E^*}
=\|L_0^{-1/2}Mf\|\le C\eta(f).}
\tag{11}
$$

This avoids interpreting $U^*Af+C^*Bf$ as an operator-domain product.

## Complex Schur form

Fix $E_*<\infty$ and increase $R_0$ so that $b:=E_*/(cR_0)<1$. For $|z|\le E_*$,

$$
R_Q(z)=(L_0-z)^{-1}:\mathcal E^*\longrightarrow\mathcal E,
\qquad
\|R_Q(z)\|_{\mathcal E^*\to\mathcal E}\le(1-b)^{-1}.
\tag{12}
$$

Its form-space definition is equivalent to

$$
R_Q(z)=L_0^{-1/2}(I-zL_0^{-1})^{-1}L_0^{-1/2}.
\tag{13}
$$

The exact complex-energy Schur form is

$$
F(z)=A^*A+B^*B-z-M^*R_Q(z)M=K-z+V(z),
\tag{14}
$$

where

$$
V(z)=(A^*A-K)+B^*B-M^*R_Q(z)M.
\tag{15}
$$

Products in (14)–(15) are form products. They are holomorphic in $z$ throughout this disk. In particular, no limiting absorption argument is needed for the complementary inverse itself.

Polarizing the first estimate of (4), using $A=S+(A-S)$ and its actual first-order coefficient, gives

$$
\big|\langle Ah,Af\rangle-\langle Sh,Sf\rangle\big|
\le C\eta(h)\eta(f).
\tag{16}
$$

The mixed local coefficient is $r^{-5/2}$, which factors as $r^{-3/2}$ on the differentiated input and $r^{-1}$ on the undifferentiated input. The principal error is $r^{-3}$. Dyadic localization only adds smaller terms because $[A-S,\beta_R]=O(R^{-4})$.

Equations (7), (11), and (12) therefore prove

$$
\boxed{|V(z)[h,f]|\le C_{E_*}\eta(h)\eta(f).}
\tag{17}
$$

This is a two-sided operator estimate, rather than only a real-energy lower bound from cancellation.

For $\|f\|_{H^1_a}:=\|r^af\|+\|r^a\nabla f\|$ and $H^{-1}_a=(H^1_{-a})^*$, (17) implies, whenever $1/2<s<1$,

$$
\boxed{
\|V(z)\|_{H^1_{-s}\to H^{-1}_s}
\le C_{s,E_*}R_0^{2s-2}.
}
\tag{18}
$$

The input here is the exterior zero-trace slow domain. Formula (18) follows from $\eta(f)\le CR_0^{s-1}\|f\|_{H^1_{-s}}$.

## Weighted complementary inverse

Let $m=r^p$ for a fixed real $p$. Multiplication-stable cores and bounded logarithmic truncations justify the following calculation before passing to the closed form domain. Set

$$
T=D|_{\ker P},\qquad A_p=m^{-1}[D,m],
\qquad
\|A_pu\|\le a_p\|u\|_{\mathcal E},
\qquad a_p=C|p|R_0^{-3/2}.
\tag{19}
$$

The last estimate follows from $|d\log m|\le C|p|/r$ and (5). The form of $m(L_0-z)m^{-1}$ is

$$
\ell_{p,z}(u,v)
=\ell_0(mu,m^{-1}v)-z\langle u,v\rangle
=\langle Tu+A_pu,Tv-A_pv\rangle-z\langle u,v\rangle.
\tag{20}
$$

Its diagonal real part has no linear commutator loss:

$$
\operatorname{Re}\ell_{p,z}(u,u)
=\ell_0[u]-\|A_pu\|^2-\operatorname{Re}z\|u\|^2
\ge(1-a_p^2-b)\|u\|_{\mathcal E}^2.
\tag{21}
$$

Consequently complex Lax–Milgram proves

$$
\boxed{
\|r^pR_Q(z)r^{-p}\|_{\mathcal E^*\to\mathcal E}
\le(1-a_p^2-b)^{-1},
\qquad a_p^2+b<1.
}
\tag{22}
$$

Its natural $L^2$ consequence is

$$
\boxed{
\|r^{1/2}r^pR_Q(z)r^{-p}r^{1/2}\|_{L^2\to L^2}
\le[c(1-a_p^2-b)]^{-1}.
}
\tag{23}
$$

The exterior radius can be fixed once for the energy bound. For arbitrarily large but finite $p$, flatten $m$ below a larger radius $R_1(p)$ and make it equal to $r^p$ beyond $2R_1(p)$. Then $|d\log m|\le C_p/r$ is supported where $r\ge R_1(p)$, so its commutator norm is small. This $m$ is equivalent to $r^p$ with finite constants. Thus every fixed polynomial-weight estimate remains valid at the original exterior realization; its constant may depend on $p$.

For completeness, the bounded form perturbation in (20) is

$$
K_p=A_p^*T-T^*A_p-A_p^*A_p,
\qquad \|K_p\|_{\mathcal E\to\mathcal E^*}\le2a_p+a_p^2.
\tag{24}
$$

Writing $R_Q^p=mR_Qm^{-1}$, the exact identity is

$$
R_Q^p-R_Q=-R_Q^pK_pR_Q.
\tag{25}
$$

Only bounded form adjoints occur. Separate closedness or self-adjointness of $C$ has not been assumed.

## Two-weight improvement

The off-diagonal map has a weighted refinement:

$$
\boxed{\|r^pMf\|_{\mathcal E^*}\le C_p\eta_p(f).}
\tag{26}
$$

To prove it, use the exact charge-form commutator

$$
\begin{aligned}
\langle w,M(mf)\rangle-\langle mw,Mf\rangle
={}&\langle Dw,[D,m]Jf\rangle\\
&-\langle[D,m]w,DJf\rangle.
\end{aligned}
\tag{27}
$$

The first term is bounded by $C_p\|w\|_{\mathcal E}\|r^{p-1}f\|$. For the second, use (5) on $w$ and the retained charge graph bound on $Jf$, obtaining

$$
C_p\|w\|_{\mathcal E}
\left(\|r^{p-3/2}\nabla f\|+\|r^{p-3/2}f\|\right).
\tag{28}
$$

The unweighted estimate (11), applied to $mf$, supplies the remaining terms. Since $r\ge1$, all of these are bounded by $C_p\|w\|_{\mathcal E}\eta_p(f)$.

Given $f\in H^1_a$, set $p=a+1$. Equations (22) and (26) yield

$$
\|r^{a+1}R_Q(z)Mf\|_{\mathcal E}
\le C_{a,E_*}\|f\|_{H^1_a}.
\tag{29}
$$

Duality, applying (26) with exponent $-a-1$ to $h\in H^1_{-a-2}$, then gives

$$
|\langle Mh,R_Q(z)Mf\rangle|
\le C_{a,E_*}\|h\|_{H^1_{-a-2}}\|f\|_{H^1_a}.
\tag{30}
$$

The local terms in (15) obey at least the same weight improvement directly from (4). Therefore

$$
\boxed{
V(z):H^1_a\longrightarrow H^{-1}_{a+2},
\qquad
\|V(z)f\|_{H^{-1}_{a+2}}
\le C_{a,E_*}\|f\|_{H^1_a}.
}
\tag{31}
$$

Every fixed finite $a$ is allowed, with the flattened-weight construction above when necessary. This is the nonlocal short-range statement that a purely annular Schur lower bound does not supply.

The reconstructed homogeneous complement $g=-R_Q(z)Mf$ additionally satisfies

$$
\|r^{a+1}g\|_{\mathcal E}+\|r^{a+3/2}g\|
\le C_{a,E_*}\|f\|_{H^1_a}.
\tag{32}
$$

For an outgoing slow coefficient initially in $H^1_{-s}$ with $1/2<s<1$, its complementary reconstruction is already in $L^2$. Also, (31) puts the effective source in $H^{-1}_{2-s}$, with $2-s>1$. A separate vanishing-radiation argument can therefore use free shell division with a positive remaining spatial weight. The vanishing-radiation argument itself is not supplied here.

## Compact cutoff commutator

Let $\chi(r)$ be real, smooth, and constant outside a compact radius annulus. Since $r_{\mathrm{ext}}\asymp\langle X\rangle$, its derivative support is bounded in the full physical coordinates. The physical Schrödinger form, whose matrix potential is bounded below on bounded sets, implies local $H^1$ control by $\|\cdot\|_{\mathcal E}$. Hence local complementary $\mathcal E\to L^2$ restriction is compact by Rellich. The same compactness holds for retained $H^1_a\to L^2$ restriction; weights are harmless on that annulus.

The exact complementary commutator is

$$
\ell_0(u,\chi v)-\ell_0(\chi u,v)
=\langle Du,[D,\chi]v\rangle
-\langle[D,\chi]u,Dv\rangle.
\tag{33}
$$

Each term contains one compact localized $L^2$ map and one bounded charge map. Thus

$$
[L_0,\chi]:\mathcal E\longrightarrow\mathcal E^*
\quad\hbox{is compact}.
\tag{34}
$$

Likewise (27), with $m=\chi$, shows

$$
[M,\chi]:H^1_a\longrightarrow\mathcal E^*
\quad\hbox{is compact}.
\tag{35}
$$

In its first term $[D,\chi]Jf$ is compact by retained local Rellich. In its second term $[D,\chi]w$ is compact by complementary local Rellich. This proof accommodates the differential order of $M$ without assuming that $M$ itself is compact.

The resolvent identity gives

$$
[\chi,R_Q(z)]=R_Q(z)[L_0,\chi]R_Q(z),
\tag{36}
$$

which is compact from $\mathcal E^*$ to $\mathcal E$. For $\Sigma(z)=M^*R_Q(z)M$, expand

$$
[\chi,\Sigma(z)]
=[\chi,M^*]R_Q(z)M
+M^*[\chi,R_Q(z)]M
+M^*R_Q(z)[\chi,M].
\tag{37}
$$

Equations (11), (18), and (34)–(36) prove

$$
\boxed{
[\chi,\Sigma(z)]:H^1_{-s}\longrightarrow H^{-1}_s
\text{ is compact},\qquad \tfrac12<s<1.
}
\tag{38}
$$

The compactness is locally uniform in $z$ on the complementary resolvent disk. The local differential part of $V(z)$ has the same compact commutator property, since its commutator has order at most one and compact coefficient support.

In particular, disjoint slow cutoffs have compact cross-Schur terms. If $\chi_0\chi_1=0$, then $\chi_0\Sigma(z)\chi_1=\chi_0[\Sigma(z),\chi_1]$. This is the useful statement when gluing an exterior inverse to an interior parametrix.

## Whole-space extension and scope

Let $\chi_{R_0}$ vanish near the artificial inner boundary and equal one beyond a larger radius, with $|d\chi_{R_0}|\le C/R_0$. For a whole-space slow function define the extended form

$$
W(z)[h,f]=V(z)[\chi_{R_0}h,\chi_{R_0}f].
\tag{39}
$$

It is defined on the whole free slow space, including the appropriate Weyl-equivariant subspace, and obeys

$$
\|W(z)\|_{H^1_{-s}(\mathbb R^9)\to H^{-1}_s(\mathbb R^9)}
\le C_{s,E_*}R_0^{2s-2}.
\tag{40}
$$

Consequently, given the whole-space free resolvent bound $R_0^{\mathrm{free}}(z):H^{-1}_s\to H^1_{-s}$ uniform on a fixed compact positive energy interval, the product $R_0^{\mathrm{free}}(z)W(z)$ has norm less than one for sufficiently large $R_0$. This constructs the effective exterior inverse by a convergent Neumann series. Its free resolvent constant is independent of the artificial radius, because the free operator in this step is the whole-space operator.

One should not replace this step with the unsupported assertion that $W(z)$ is compact from $H^1_{-s}$ to $H^{-1}_s$. A decaying principal second-order coefficient remains noncompact between these form spaces on any region where it is nonzero, as localized high-frequency sequences show. The valid mechanism is small exterior norm, an interior elliptic parametrix, and compact commutators (38) across their transition.

The results proved here remove the complementary nonlocal inverse obstruction. A full SU(2) limiting absorption proof must still assemble the exact physical interior/exterior parametrix, retain its cutoff sources, and identify any outgoing homogeneous kernel with the physical eigenspace. Those are additional steps; neither real-energy Schur cancellation nor the weighted estimates alone substitutes for them.
