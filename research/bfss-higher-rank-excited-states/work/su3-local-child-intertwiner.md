# SU(3) localized child intertwiner

Date: 2026-10-12. Status: the internally truncated actual-channel generator comparison closes with a polynomial bound. The quantitative internal tail and the spectral-insertion error estimate then give localized-current Dini regularity and the physical weighted limiting absorption principle on every compact interval inside a fixed sufficiently small positive-energy interval. No bound uniform down to zero or assertion at all positive energies is made. These deductions await independent review.

## Setup

Use the actual operators of [low-current domain](su3-low-current-domain.md) and [homogeneous positive current](su3-homogeneous-positive-current.md):

$$
C=P\mathcal A_{\rm raw}P,\qquad A=\overline{F(H)CF(H)},\qquad H=Q^2.
\tag{1}
$$

In one proper channel put $K=S^2=H_2+T_y$, $a=A_2^0+a_y$, and let $I=L^*$ be the **same cut physical extraction adjoint** used in $\mathcal A_{\rm raw}$. Its fast section is normalized after its compact fast cutoff. Angular and inner radial cutoffs remain in $I$. In particular, $I$ is not replaced by an uncut embedding after applying the nonlocal child generator.

Choose real smooth compact energy factors $g,f$, with $Fg=g$. Let $w_2\asymp\langle B\rangle$ be the adapted child radius, equal to the retained scalar radius along the child fast fibers. For a fixed smooth cutoff $\kappa$ equal to one near zero, set

$$
\kappa_L=\kappa(w_2/L),\qquad T_L=g(H)I\kappa_L f(K),\qquad L\ge1.
\tag{2}
$$

There are constants $C_f,M<\infty$, independent of $L$, such that

$$
T_LD(a)\subset D(A),\qquad
\boxed{\ \|AT_L-T_La\|\le C_f(1+L)^M.\ }
\tag{3}
$$

The commutator in (3) is a bounded extension from $D(a)$; both domain assertions are part of the statement.

## Raw spectral commutator

The homogeneous charge-form identity is, on the weighted charge core,

$$
\mathfrak c_Q(C)[u,v]
=\langle u,Qv\rangle+\langle Qu,\widehat KQv\rangle,
\qquad \widehat K=\widehat K^*\in\mathcal B.
\tag{4}
$$

Write $R_z=(Q-z)^{-1}$. Since $[Q,\rho]$ is bounded, $R_z$ preserves $D(\rho)$ and

$$
[\rho,R_z]=R_z[Q,\rho]R_z.
\tag{5}
$$

It also preserves $\mathcal W=\{u\in D(Q):\rho Qu\in\mathcal H\}$: commute $Q$ through $R_z$ and apply (5) to $Qu$. Thus (4) may first be tested on weighted core approximants to $R_zu$, before any bounded extension is taken. Symmetry of $C$ gives

$$
i[C,R_z]=R_z\bigl(Q+Q\widehat KQ\bigr)R_z.
\tag{6}
$$

Every factor $QR_z$ on the right is bounded. Its norm has only polynomial growth in $|z|$ and $|\operatorname{Im}z|^{-1}$. Apply the almost-analytic formula to the compact smooth function $q\mapsto g(q^2)$. The spatial functional calculus preserves $\mathcal W$, and (6) proves

$$
\boxed{\ [C,g(H)]\in\mathcal B.\ }
\tag{7}
$$

No spectral theorem or unitary group for $C$ is used. Ground removal changes $\mathcal A_{\rm raw}$ by a bounded finite-rank operator, because $\mathcal A_{\rm raw}\Pi_0(H)$ is bounded by the raw weighted charge estimate.

## Geometric comparison

On a model core with sufficient finite spatial moments, the exact expansion is

$$
\begin{aligned}
AT_L-T_La
={}&g(H)(CI-Ia)\kappa_Lf(K)\\
&+g(H)I[a,\kappa_L]f(K)
+g(H)I\kappa_L[a,f(K)]\\
&+F(H)[C,g(H)]I\kappa_Lf(K).
\end{aligned}
\tag{8}
$$

The last line is bounded by (7). The product $K$ belongs to $C^1(a)$, so $[a,f(K)]$ is bounded. The adapted choice of $w_2$ gives $[A_2,\kappa_L]=I_2[a_2,\kappa(r_2/L)]I_2^*$ with uniformly bounded scalar dilation commutator. The correction $A_2^0-A_2$ is bounded, so $[a,\kappa_L]$ is uniformly bounded as well.

It remains to bound $(\mathcal A_{\rm raw}I-Ia)\kappa_Lf(K)$. Choose $c$ sufficiently large compared with the fixed proper-cone width, and split with $\chi_L(r)=\chi(r/(cL))$, where $\chi_L=1$ for $r\le cL$ and vanishes for $r\ge2cL$.

On the support of $(1-\chi_L)\kappa_L$, the internal radius is at most $CL$ and the outer radius is at least $cL$. The proper slow cutoff is therefore identically one. The normalized compact outer fast section lies inside the plateau of the physical tube cutoff. Other channel extractions vanish on this incoming section. Consequently

$$
(\mathcal A_{\rm raw}I-Ia)(1-\chi_L)\kappa_Lf(K)=0.
\tag{9}
$$

Here the proper summand is $IaI^*$ and $I^*Iu=u$ for this incoming $u$. The output is exactly $Iau$ on both sides of (9), even if $A_2^0u$ has internal output outside the incoming cone. This is why the same cut $I$ is essential. If a finite spatial-frame partition is used, its degree-zero frame factors commute with outer radial dilation and with the internal generator, and their squared sum gives the same identity.

For $u=\chi_L\kappa_Lf(K)v$, the physical vector $Iu$ has support in $\rho\le CL$. The compact-slice coefficient bounds and the model energy bound give

$$
\|QIu\|+\|au\|\le C(1+L)^{M_0}\|v\|.
\tag{10}
$$

Only a polynomial estimate is needed. One way to check the ordinary internal derivatives in (10) is to use $T_B\le H_2+C\langle B\rangle$ on the localized input, followed by the charge IMS identity for $\chi_L\kappa_L$. All known slice coefficients and their required finite derivatives have polynomial bounds on this compact region. The raw estimate then gives

$$
\|\mathcal A_{\rm raw}Iu\|
\le C\bigl(\|\rho QIu\|+\|Iu\|\bigr)
\le C(1+L)^{M_0+1}\|v\|.
\tag{11}
$$

In moving the outer cutoff through $a$, retain the term $[a,\chi_L]=[a_y,\chi_L]$; its norm is bounded independently of $L$, since $r\partial_r\chi_L$ is bounded. Equations (9)--(11), the bounded parent ground correction, and (8) prove the claimed polynomial estimate on the core.

Smooth compact spectral functions preserve finite spatial moments by the charge spatial functional calculus. Thus $T_L$ maps this model core into $D(\rho)\subset D(A)$. Approximation in the $a$-graph norm and closedness of $A$ extend (8) to $D(a)$ and prove (3).

## Quantitative internal tail

For a fixed compact total-energy factor $f_0$, define the bounded product remainder

$$
C_0=f_0(K)\bigl(i[H_2,A_2^0]-2H_2\bigr)f_0(K).
\tag{12}
$$

The product regularity proved in [low-current Dini](su3-low-current-dini.md) makes $C_0$ Dini under $a$. In addition, for some $\epsilon>0$,

$$
\boxed{\
\|(1-\kappa_L)C_0\|+\|C_0(1-\kappa_L)\|
\le CL^{-\epsilon}.
\ }
\tag{13}
$$

Here is the quantitative input behind (13). In the notation of [SU(2) adapted Mourre](su2-adapted-mourre.md), equations (30) and (33)--(34) give $\|wT_R\|+\|wT_R^*\|\le CR^{M_1}$ before those estimates are converted to generator graph norms. Together with $\|T-T_R\|\le CR^{-1/2}$, they give two-sided spatial tails $O(L^{-\epsilon})$, with $\epsilon=1/(2M_1+1)$ after optimization.

The leading resolvent identification mismatch also has a rate. Write $R=(H_2+1)^{-1}$, $R_0=(K_0+1)^{-1}$, and $\Delta=I_2^*R-R_0I_2^*$. The charge-resolvent identity, the first-order extraction tail, and $[\kappa_L,(S_0\pm i)^{-1}]=O(L^{-1})$ imply an $O(L^{-1})$ output tail for $\Delta$. The complementary resolvent estimate gives an $O(L^{-1/2})$ tail for $(1-I_2I_2^*)R$. Therefore $I_2R_0I_2^*-R$ and $I_2R_0^2I_2^*-R^2$ have two-sided $O(L^{-1/2})$ tails. Self-adjointness supplies the input tail in each case.

It follows that $D_{\rm res}=i[R,A_2]+2(R-R^2)$ has two-sided power tails. For spectator energy $0\le\lambda\le\Lambda$, set $g_\lambda(h)=(h+1)f_0(h+\lambda)$. Then

$$
f_0(H_2+\lambda)\bigl(i[H_2,A_2]-2H_2\bigr)f_0(H_2+\lambda)
=-g_\lambda(H_2)D_{\rm res}g_\lambda(H_2).
\tag{14}
$$

Charge functional calculus gives $[\kappa_L,g_\lambda(H_2)]=O(L^{-1})$, uniformly in this compact $\lambda$ interval. Ground removal is exact compression of (14) by $1-\Pi_{02}$; its additional tails are $O(L^{-s})$ for any $s<5/2$. The direct-integral supremum over $\lambda$ proves (13).

Choose $f=1$ on the support of $f_0$. For the actual lift $V=g(H)IC_0I^*g(H)$, equations (3) and (13) give

$$
\|V-T_LC_0T_L^*\|\le CL^{-\epsilon},\qquad
\|e^{itA}Ve^{-itA}-V\|
\le C\omega_{C_0,a}(t)+C\bigl(L^{-\epsilon}+|t|L^M\bigr).
\tag{15}
$$

The group comparison follows from the bounded intertwiner (3) by Duhamel. Optimizing $L$ proves a Dini modulus for this actual persistent-child lift. This conclusion uses the internal power tail; internal compactness alone would not give the stated modulus.

## Spectral-insertion error

The [actual energy comparison](su3-low-current-dini.md#actual-energy-comparison) gives, for $f_0=1$ near $\operatorname{supp}g$,

$$
\begin{aligned}
\|(1-f_0(K))Lg(H)\|_{D(S);\,r>R}&\le CR^{-1},\\
\|Sf_0(K)Lg(H)-f_0(K)LQg(H)\|_{D(S);\,r>R}&\le CR^{-1}.
\end{aligned}
\tag{16}
$$

The child charge remainder acts only in the internal variables and is bounded on $D(S)\times D(S)$. Replacing the actual extracted charge pair by the pair in (16) therefore changes its bounded Hamiltonian-current representative by an operator $E$ with an outer-truncation error $O(R^{-1})$. An outer cutoff commutes with this internal form; its commutator with $S$ is bounded by $C/R$.

The spectral functions in (16) do not preserve the proper cone. The following argument supplies the extra internal truncation and the range estimate needed for Dini regularity.

For $D=Q$ or $D=S$, let $W$ be the corresponding total physical or model radius. Its scalar powers commute with the matrix potential, and the principal coefficients of the charge are uniformly bounded. Thus

$$
\|[D,W^k]v\|\le C_k\|W^{k-1}v\|,\qquad
\|W^ke^{itD}v\|
\le C_k\sum_{j=0}^k|t|^{k-j}\|W^jv\|.
\tag{17}
$$

Bounded weight truncations and induction in Duhamel prove (17). The same argument gives finite propagation speed: apply the first-order energy identity to a moving scalar cutoff; the Hermitian multiplication potential drops out. Consequently, if two supports are separated by distance $d$, then for every Schwartz $\varphi$ and every fixed $j,N$,

$$
\|\mathbf1_E S^j\varphi(S)\mathbf1_G\|
\le C_{j,N}(1+d)^{-N}.
\tag{18}
$$

Indeed the Fourier integrand vanishes for $|t|<d/v$ and its remaining Schwartz tail is integrable. This also applies in the physical invariant subspace.

Every coefficient map in the insertion error is a finite sum of

$$
\varphi(S)L\psi(Q),
\tag{19}
$$

where $\varphi$ is Schwartz or the identity, and $\psi$ is smooth compact. For example, rewrite $\varphi(S)(SL-LQ)\psi(Q)$ as $(S\varphi(S))L\psi(Q)-\varphi(S)L(Q\psi(Q))$. This removes the apparent derivative of an unknown extraction defect.

Before the model spectral factor, the output of $L$ is supported in $\beta\le Cr$. After restricting the output in (19) to $r\le2R$, the region $\beta\ge C'R$, for sufficiently large fixed $C'$, is separated from this entire incoming cone by $cR$. Equation (18), also with one $S$, gives an arbitrarily high inverse-power bound there. The identity term has no such output. Therefore both slots of the truncated insertion-error form may additionally be restricted to total model radius $W\le C''R$, with an error smaller than $R^{-1}$ in its bounded representative.

On these compact slots the child form is a known kernel of total differential order at most two, including its bounded ground correction. Its finite coefficient derivatives have polynomial bounds in $R$. Local ellipticity gives polynomial local $H^2$ bounds for (19): for a nontrivial spectral factor use boundedness of $S^j\varphi(S)$; for the identity factor use the physical local $H^2$ estimate for $\psi(Q)$ and the differentiated known extraction kernel. After transferring the first-slot derivatives, the compact kernel applied to the second coefficient map is therefore an $L^2$ vector of compact model support and polynomial norm.

Its remaining adjoint endpoint is $\psi(Q)I\varphi(S)$. Equation (17) and Schwartz Fourier integration give polynomial first model moment after $\varphi(S)$. On the support of the cut embedding, $\rho I$ is bounded by the total model radius, since its compact fast support satisfies $|Y|\le Cr$. Applying (17) once more to $\psi(Q)$ gives polynomial physical first moment. The same argument applies to the adjoint. Thus the actual approximants satisfy

$$
\|E-E_R\|\le CR^{-1},\qquad
\|\rho E_R\|+\|\rho E_R^*\|\le CR^{M_2}.
\tag{20}
$$

The bound $A\rho^{-1}\in\mathcal B$ and optimization in $R$ prove that $E$ has a Hölder, hence Dini, orbit under $A$. This argument uses moment bounds after spectral filtering; it never asserts that a spectral factor preserves a cone or compact support.

## Localized current and propagation

Choose $g=\eta$ with support inside the plateau of $F$. The assembled charge-current identity, its signed neck cancellation, and (16) give the bounded-operator decomposition

$$
\eta(H)B\eta(H)
=2\eta(H)H\eta(H)
+\sum_{\text{proper }a}\eta(H)I_aC_{0,a}I_a^*\eta(H)
+E_{\rm dec},\qquad B=i[H,A].
\tag{21}
$$

To verify the child term, use the exact charge-square identity after insertion: if $\mathfrak r_2=\mathfrak c_S(a)-\langle\cdot,S\cdot\rangle$, then

$$
\mathfrak r_2[Sf,h]+\mathfrak r_2[f,Sh]
=\mathfrak c_K(a)[f,h]-2\langle Sf,Sh\rangle.
\tag{22}
$$

The free outer charge anticommutes with the odd internal remainder, so the right side is precisely the internally acting remainder in (12). All other terms in (21) are the globally decaying bulk, omitted-mass, and signed neck terms already treated in [low-current Dini](su3-low-current-dini.md#decaying-remainder), together with (20). Parent ground factors disappear between the positive-energy factors $\eta(H)$.

The principal term in (21) has a norm-Lipschitz orbit by ordinary $C^1$ functional calculus. Equation (15) treats each persistent proper-child term, and (20) treats the additional insertion errors. Therefore

$$
\int_0^1
\|e^{itA}\eta(H)B\eta(H)e^{-itA}-\eta(H)B\eta(H)\|
\,\frac{dt}{t}<\infty.
\tag{23}
$$

The [local Mourre criterion](local-mourre-dini-criterion.md) now applies: the full $B$ is bounded, $H\in C^1(A)$, and the homogeneous positive-current estimate is strict on every compact interval $I\Subset(0,\delta_0)$ for one fixed sufficiently small $\delta_0>0$. It gives the $\langle A\rangle^{-q}$ weighted limiting absorption principle for $q>1/2$ and norm-continuous boundary values.

Finally, the domain note proves $\langle A\rangle^q\rho^{-q}\in\mathcal B$ for $0\le q\le1$. For any $s>1/2$, choose $1/2<q\le\min\{s,1\}$ and factor the additional spatial weight through this bounded operator. Hence

$$
\boxed{\quad
\sup_{\lambda\in I,\ 0<|\mu|\le1}
\|\rho^{-s}(H-\lambda-i\mu)^{-1}\rho^{-s}\|
<\infty,\qquad I\Subset(0,\delta_0),\ s>\tfrac12.
\quad}
\tag{24}
$$

The two boundary values exist and vary continuously in operator norm on $I$. In particular, the spectrum in $(0,\delta_0)$ is purely absolutely continuous, without an angular restriction. The constants depend on $I$; neither a zero-energy limiting absorption principle nor propagation at arbitrary positive energy follows from this argument.
