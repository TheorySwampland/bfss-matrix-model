# Local child propagation

## Result

The actual $SU(3)$ root coefficient has a first center moment after any fixed compact spatial observation of its $SU(2)$ child, with no child-energy filter. The observation radius is independent of the center radius. No restriction on center momentum is needed.

The subsequent [Coupled channel propagation](coupled-channel-propagation.md) treats the linearly growing neck using the actual near/free relation and proves a full SU(3) physical first moment on every compact positive parent-energy interval. Its additional geometric input is not supplied by the source norms alone; the beam limitation proved below is preserved.

The mechanism is a bounded child escape observable constructed from the reduced local smoothing theorem. Its commutator controls the observed continuous component. Testing the actual global product equation with a truncated center weight needs only one center power on the undifferentiated charge source. The critical physical connection and diagonal already supply that source power, including their far-region coupling between different cluster groupings.

Fix $E<\infty$ and one actual $SU(3)$ spectral-cut root frame $F$, with radius $R_0$ above the established exterior scales and $C_3(1+E)$. Identify all exterior canonical products with the fixed $SU(2)$ child and relative center, and use the full scalar synthesis $\mathsf V^*$ of [Quadratic two-core comparison](two-core-second-jet.md#full-scalar-product-frame). Put

$$
\eta=F\psi=(\eta_0,\eta_f),
\qquad u=\mathsf V^*\eta_f,
\qquad h=H_2,
\qquad \rho=|c|.
\tag{1}
$$

Let $\chi$ be any fixed bounded, compactly supported, gauge-invariant scalar multiplier in the child coordinate, and let $g\in C_c^\infty((0,\infty);\mathbb R)$. Write $P_c=1-P_{\rm pp}(h)$. Then

$$
\boxed{
H_3\psi=\varepsilon\psi,\quad 0<\varepsilon\le E
\quad\Longrightarrow\quad
\|\langle\rho\rangle^{1/2}
 \chi g(h)P_c\mathsf V^*F_f\psi\|
\le C_{E,R_0,\chi,g}\|\psi\|.
}
\tag{2}
$$

In particular $\chi$ may be a fixed cutoff of child radius $L$, with constants depending on $L$ but no growth of $L$ with $\rho$. The spectral filter precedes the spatial observation exactly as displayed. No spectral projection is assumed to preserve spatial support.

Adding the already proved moments of the finitely many child point levels in $\operatorname{supp}g$ gives

$$
\boxed{
\|\langle\rho\rangle^{1/2}
 \chi g(h)\mathsf V^*F_f\psi\|
\le C_{E,R_0,\chi,g}\|\psi\|.
}
\tag{3}
$$

Thus a fixed child observation with compact positive child-energy support is controlled without a resonance exception. Neither statement removes the child spatial observation or the positive-energy filter. This note belongs to the seventeenth exploration batch.

The physical Gram comparison and rapid off-diagonal decay of the fixed child energy filter also recover the original exterior coefficient:

$$
\boxed{
\|\langle\rho\rangle^{1/2}
 \chi [g(h)P_c]^{\oplus}F_f\psi\|
\le C_{E,R_0,\chi,g}\|\psi\|.
}
\tag{3a}
$$

The same statement holds with $g(h)$ in place of $g(h)P_c$. A quantified growing-observation version is proved below: if the child observation radius on a center annulus of radius $R_j$ is $L_j$, its controlled squared weight is $R_j/L_j$. This yields a nonzero center moment for sublinear growth $L_j=R_j^\alpha$, $\alpha<1$, but does not pay the linear neck $L_j\asymp R_j$.

The actual reduced zero-energy theorem in [Child zero resolvent](child-zero-resolvent.md), together with the high child-energy estimate below, removes the energy filter at each fixed child radius:

$$
\boxed{
\|\langle\rho\rangle^{1/2}\chi\mathsf V^*F_f\psi\|
 +\|\langle\rho\rangle^{1/2}\chi F_f\psi\|
\le C_{E,R_0,\chi}\|\psi\|.
}
\tag{3b}
$$

The corresponding positive observed reconstruction satisfies

$$
\boxed{
\|\langle r\rangle^{1/2}
 F_f^*|\chi|^2F_f\psi\|
\le C_{E,R_0,\chi}\|\psi\|.
}
\tag{3c}
$$

The proof includes the actual ground component, every finite-energy point level, the whole continuous child spectrum, and the unbounded high child-energy sector. The linear-radius estimate in (46)--(47) still concerns a compact energy window bounded away from zero; it is not extended to the zero-energy window.

## Canonical theorem

Let $\mathcal K$ be a child Hilbert space, $M=M^*$ an odd child charge, and $h=M^2\ge0$. Let $\Gamma_1,\ldots,\Gamma_d$ be the center Clifford matrices, with

$$
D=D_c+M,
\qquad D_c=-\frac i{\sqrt2}\Gamma\cdot\nabla_c,
\qquad \{M,\Gamma_j\}=0,
\qquad D^2=H:=h-\tfrac12\Delta_c.
\tag{4}
$$

Use the ordinary product realization. In particular $u\in D(D)$ implies

$$
\|Mu\|^2+\tfrac12\|\nabla_cu\|^2=\|Du\|^2.
\tag{5}
$$

Suppose $G=G^*$ is an even bounded function of the child Hamiltonian and its exact point projection, supported in a fixed compact energy interval $I\subset[0,\infty)$. Let $\chi$ be an even bounded observation and put $B=\chi G$. Assume the actual child smoothing estimate

$$
\int_{\mathbb R}\|Be^{-ith}v\|^2dt
\le S\|v\|^2,
\qquad v\in\mathcal K.
\tag{6}
$$

The observation and filter act as the identity on center and other ancillary factors. Assume they commute with the center Clifford action; in the BFSS product this follows from child parity and their action only on the child factor.

**Theorem.** If

$$
u\in D(D),
\qquad (D-q)u=f,
\qquad \langle\rho\rangle f\in L^2,
\qquad q\in\mathbb R,
\tag{7}
$$

then $\langle\rho\rangle^{1/2}Bu\in L^2$. More explicitly, with $b=\sup I$,

$$
\boxed{
\begin{aligned}
\|\langle\rho\rangle^{1/2}Bu\|^2
\le CS\bigl[&
 \|\langle\rho\rangle f\|
   \bigl(\|\nabla_cu\|+(1+|q|+\sqrt b)\|u\|\bigr)\\
&+\|\nabla_cu\|\,\|u\|
\bigr].
\end{aligned}}
\tag{8}
$$

Only the undifferentiated source in (7) is used. The theorem holds in every center dimension $d\ge1$ and for arbitrary Hilbert multiplicity. It does not require an internal spectral gap, a free representation of the child, or a small center kinetic energy.

## Bounded escape observable

Set $C=B^*B=G\chi^*\chi G$ and define

$$
A_T=\int_0^T e^{-ith}C e^{ith}\,dt.
\tag{9}
$$

The integral is a bounded operator on every finite time interval. By (6),

$$
0\le A_T\le S,
\qquad A_T\uparrow A
\quad\text{strongly},
\qquad \|A\|\le S.
\tag{10}
$$

If $E_I=\mathbf1_I(h)$, then $C=E_ICE_I$ and $A=E_IAE_I$. Hence

$$
\|hA\|+\|Ah\|\le2bS,
\qquad \|MA\|\le\sqrt b\,S.
\tag{11}
$$

No commutation of $A$ with $M$ is asserted or needed. The operator $A$ is even and commutes with every center Clifford matrix.

Differentiation at finite $T$ gives

$$
i[h,A_T]=C-e^{-iTh}C e^{iTh}.
\tag{12}
$$

For each $v$, the nonnegative scalar function

$$
t\longmapsto\langle v,e^{-ith}C e^{ith}v\rangle
=\|Be^{ith}v\|^2
\tag{13}
$$

is integrable on $[0,\infty)$ by (6). It is uniformly Lipschitz because $[h,C]$ is bounded: both sides of $C$ are compressed to $I$. An integrable, nonnegative, uniformly continuous function tends to zero. Positivity and

$$
\|e^{-ith}C e^{ith}v\|^2
\le\|C\|\langle v,e^{-ith}C e^{ith}v\rangle
\tag{14}
$$

therefore show that the last term of (12) tends strongly to zero. Equations (10)--(11) allow passage to the bounded commutator limit, giving

$$
\boxed{i[h,A]=B^*B.}
\tag{15}
$$

This construction keeps every commutator with the fixed child observation. Those commutators are encoded in the exact time integral; no localized child equation is substituted for (7).

## Center-weighted form identity

Take the bounded smooth weights

$$
w_T(c)=\frac{T\langle\rho\rangle}{T+\langle\rho\rangle},
\qquad T\ge1.
\tag{16}
$$

They increase to $\langle\rho\rangle$, satisfy $0\le w_T\le\langle\rho\rangle$, and have $|\nabla_cw_T|\le1$. Since $A$ has bounded child energy and commutes with center differentiation, $Au\in D(D)$. Multiplication by $w_T$ preserves that domain. Thus $w_TAu$ is a legitimate test in the form equation induced by (7):

$$
q_H(u,v)-q^2\langle u,v\rangle
=\langle f,(D+q)v\rangle,
\qquad v\in D(D).
\tag{17}
$$

Here the inner product is linear in its second entry. Equation (17) follows directly from $Du=qu+f$, without differentiating $f$ or assuming $u\in D(H)$.

The form commutator with $w_TA$ splits exactly as

$$
i[H,w_TA]=w_TB^*B+i[K_c,w_T]A,
\qquad K_c=-\Delta_c/2.
\tag{18}
$$

In particular the first term has expectation $\|w_T^{1/2}Bu\|^2$. Taking the imaginary part of (17) with $v=w_TAu$ and retaining the center-current term gives

$$
\|w_T^{1/2}Bu\|^2
\le2|\langle f,(D+q)w_TAu\rangle|
 +|\langle u,i[K_c,w_T]Au\rangle|.
\tag{19}
$$

The center commutator is evaluated in kinetic form, so only the first derivative of $w_T$ is required:

$$
|\langle u,i[K_c,w_T]Au\rangle|
\le C\|A\|\,\|\nabla_cu\|\,\|u\|.
\tag{20}
$$

The product rule and (11) give

$$
(D+q)w_TAu
=w_T(D+q)Au+[D,w_T]Au,
$$

$$
\|(D+q)Au\|
\le C S\bigl(\|\nabla_cu\|+(|q|+\sqrt b)\|u\|\bigr),
\qquad
\|[D,w_T]Au\|\le CS\|u\|.
\tag{21}
$$

Move the scalar weight in the first pairing to $f$. Since $w_T\le\langle\rho\rangle$, equations (19)--(21) prove (8) uniformly in $T$. Monotone convergence proves the first-moment assertion.

All uses of an unbounded radius have thus been made through bounded form-domain tests. The center current in (20) remains present; it is controlled by the already available unweighted center kinetic form. No first center moment of $u$ or of $Au$ enters the proof.

## Actual reduced child input

Apply the canonical theorem with the physical child $h=H_2$. Choose a compact positive interval $I_*$ whose interior contains $\operatorname{supp}g$, and let

$$
P_*=\sum_{\nu\in\sigma_{\rm p}(h)\cap I_*}P_\nu.
\tag{22}
$$

This is a finite-rank projection. The reduced theorem in [Rank-two continuum propagation](child-continuum-propagation.md#local-smoothing) gives (6) with

$$
G=g(h)P_c=g(h)(1-P_*).
\tag{23}
$$

Thus (6) holds through actual positive child point energies. Equation (23) also avoids any premise that the global continuous projection is bounded in a spatially weighted child space. The finite point projection is removed exactly within the chosen energy window.

For $\chi$ supported in child radius $L$ the existing smoothing constant is bounded by $C_gL$ when $L\ge1$ and the cutoff profile is fixed. This dependence is harmless for each fixed observation. It is not uniform when the child radius is allowed to grow with the center radius.

## Actual synthesized equation

Use the same physical root coefficient as in (1), in its actual charge multiplet. Its complete equation is

$$
(T_\alpha+\widetilde W_\alpha-K_{ff,\alpha})\eta_f
=\sqrt\varepsilon\,\eta_f\Gamma_\alpha+s_{f,\alpha}
 +K_{f0,\alpha}\eta_0,
\tag{24}
$$

where $T_\alpha=\operatorname{diag}(D_{s,\alpha})$. The exact diagonal $\widetilde W$ is retained and equals the physical common-band diagonal on the actual analyzed image. The source $s$ is the complete one from [Eigenstate fast source](eigenstate-fast-source.md), including every root, radial, fast, band, normal, and discarded-vector contribution. It has the proved five-halves slow-radius weight.

The full scalar synthesis obeys the exact domain identity

$$
\mathsf V^*(T_\alpha-C_{\mathsf V,\alpha})
=D_{s,\alpha}\mathsf V^*.
\tag{25}
$$

Consequently $u=\mathsf V^*\eta_f$ satisfies

$$
D_{s,\alpha}u
=\sqrt\varepsilon\,u\Gamma_\alpha+f_\alpha,
\tag{26}
$$

$$
\boxed{
f_\alpha=
\mathsf V^*s_{f,\alpha}
 +\mathsf V^*(K_{ff,\alpha}-C_{\mathsf V,\alpha}
                         -\widetilde W_{f,\alpha})\eta_f
 +\mathsf V^*K_{f0,\alpha}\eta_0.
}
\tag{27}
$$

This is a global canonical product equation. No child spatial cutoff has been commuted through it.

Every term in (27) has one center power:

$$
\boxed{
\|\langle\rho\rangle f_\alpha\|_{\rm rms}
 +\|u\|+\|\nabla_cu\|
\le C_{E,R_0}\|\Psi\|.
}
\tag{28}
$$

To verify the source assertion, retain the exact global critical bounds

$$
\|\langle\rho\rangle K_{ff,\alpha}\|
 +\|\langle\rho\rangle C_{\mathsf V,\alpha}\|
 +\|\langle\rho\rangle\widetilde W_{f,\alpha}\|
\le C_{R_0}.
\tag{29}
$$

The first two are the physical and scalar bounds in the second-jet note. The third follows from the bounded collared extension and the first-root estimate $\|W\|\le C/B$, with $\rho\le B$. Scalar synthesis commutes with center multiplication and is contractive. The five-halves source controls its one-power norm. Finally, $K_{f0}$ has compact center output, because its physical core factor is supported in $r\le2R_0$ and extraction cannot increase radius. These observations prove the first term of (28). The remaining terms follow from the established canonical analysis bound and the bounded scalar commutator in (25).

In particular (29) pays for **all** far-region overlap entries and different physical cluster groupings. The estimate does not use the near-tube comparison outside its proved region, nor discard a coupling on the ground that its output has a particular child support.

Diagonalize one right involution $\Gamma_\alpha$ in (26). On each component the canonical theorem applies with $q=\pm\sqrt\varepsilon$. Equations (8), (23), and (28) prove (2), uniformly for $0<\varepsilon\le E$ at the selected radius. The actual finite Clifford multiplet generated by one eigenvector has norm controlled by a fixed multiple of that eigenvector's norm, so this yields the displayed bound for the original $\psi$.

## Locality of the child energy filter

The fixed child filter has rapid off-diagonal decay without any weighted-domain assertion about $P_c$. Put $\varphi(s)=g(s^2)\in C_c^\infty(\mathbb R)$ and choose one physical child charge $M=Q_{2,\alpha}$. Its bounded principal Clifford symbol gives

$$
[M,\theta]=-i\sigma_M(d\theta),
\qquad \|\sigma_M(d\theta)\|\le v|d\theta|.
\tag{30}
$$

The polynomial zeroth-order potential commutes with scalar cutoffs. Apply (30) to a smooth radial cutoff moving at speed $v$, differentiate the exterior mass of $e^{itM}\zeta$, and use the symbol bound on the transition. Approximation of radial distance and of the initial vector proves the finite-propagation statement

$$
\mathbf1_{|x|\le L}e^{itM}\mathbf1_{|x|\ge R}=0
\qquad(v|t|<R-L).
\tag{31}
$$

All the radial cutoffs preserve the physical gauge condition. Thus the argument uses the actual self-adjoint physical charge, not a free replacement.

Fourier functional calculus and the rapid decay of $\widehat\varphi$ imply

$$
\|\chi_L\varphi(M)\mathbf1_{|x|\ge R}\|
\le\frac{\|\chi_L\|_\infty}{2\pi}
 \int_{|t|\ge(R-L)/v}|\widehat\varphi(t)|\,dt.
\tag{32}
$$

Since $G=\varphi(M)(1-P_*)$ and the finite point basis of $P_*$ is Schwartz, its subtracted term has the same rapid tail. In particular, for $\|\chi_L\|_\infty\le1$ supported in $|x|\le L$,

$$
\boxed{
\|\chi_LG\mathbf1_{|x|\ge R}\|
\le C_{m,g}R^{-m},
\qquad R\ge2L+1,
}
\tag{33}
$$

for each fixed $m$. The constant can be uniform in $L\ge1$ under the displayed separation. The adjoint estimate holds as well. Dyadic child shells then give

$$
\|\chi_LG\langle x\rangle^k\|
 +\|\langle x\rangle^kG\chi_L\|
\le C_{k,g}(1+L)^k
\qquad(k\ge0).
\tag{34}
$$

For complex $\chi_L$, use its adjoint in the second term. These estimates apply identically in the label direct integral.

## Recovery of the original coefficient

Distinguish the physical exterior Gram operator $\mathscr G_{ff}=F_fF_f^*$ from the child filter $G$. The same actual kernel calculation as in the second-jet connection theorem, without its critical $\rho^{-1}$ connection insertion, gives the near-tube Gram estimate

$$
\boxed{
\|\Theta_{\rm near}\rho^{3/2}
 (\mathscr G_{ff}-\mathsf V\mathsf V^*)\xi\|
\le C(q_s[\xi]+\|\xi\|^2)^{1/2}.
}
\tag{35}
$$

Here $\Theta_{\rm near}$ is supported in $|x|\le a\rho$, $\rho\ge R_*$, with the same small fixed $a$ and the required input enlargement as in equations (30d)--(30f) of [Quadratic two-core comparison](two-core-second-jet.md). To see the source power directly, its Gaussian amplitude error is bounded by $\delta_x/\rho^2+\rho^{-3/2}$ and its slow-translation error by $\rho^{-2}\nabla_{x,c}$. Multiplication by $\rho^{3/2}$ therefore requires exactly

$$
\|\langle B\rangle^{-1/2}\delta_x\xi\|,
\qquad \|\xi\|,
\qquad \|\langle B\rangle^{-1/2}\nabla_{x,c}\xi\|,
\tag{36}
$$

which the established canonical weighted form estimate controls. The normalized frozen Gaussian integrates to one; all nonlinear reslice, spin, gate, and label estimates are the same ones used in that physical kernel proof. No far-grouping comparison is asserted in (35).

Let $z=(1-\mathsf V\mathsf V^*)\eta_f$. The exact identity is

$$
z=(F\Delta)_f+\mathscr G_{f0}\eta_0
  +(\mathscr G_{ff}-\mathsf V\mathsf V^*)\eta_f,
\qquad \Delta=(1-F^*F)\Psi.
\tag{37}
$$

The complete eigenstate source theorem gives the physical three-halves moment of $\Delta$. Weighted extraction, compact center support of the core row, and (35) imply

$$
\|\Theta_{\rm near}\rho^{3/2}z\|
\le C_{E,R_0}\|\Psi\|,
\qquad \|z\|\le C\|\Psi\|.
\tag{38}
$$

Now split $z$ into near and far **output child** regions before applying $G^{\oplus}$. The near term has the center half-weight by (38) and boundedness of $G$. For the far term, (33) gives arbitrary powers of $\rho^{-1}$ beside the fixed observation $\chi_L$. Thus

$$
\|\langle\rho\rangle^{1/2}\chi_LG^{\oplus}z\|
\le C_{E,R_0,L,g}\|\Psi\|.
\tag{39}
$$

For the scalar-frame part write $I^\infty(c)=a(C(c))$, smoothly extended over a fixed center ball. The actual scalar Taylor estimate is

$$
\|a(x,c)-a(C(c))\|_{\mathscr L}
\le C\min\{|x|^2/\rho^2,1\}.
\tag{40}
$$

Equations (34) and (40) imply

$$
\|\chi_LG^{\oplus}(\mathsf V-I^\infty)\|
\le C_{L,g}\rho^{-2}
\quad(\rho\ge R_*).
\tag{41}
$$

This follows by factoring the bounded multiplier $(\mathsf V-I^\infty)/(\langle x\rangle^2\rho^{-2})$ after the bounded row $\chi_LG^{\oplus}\langle x\rangle^2$. No commutation of $G$ with $\mathsf V$ is used. Since $I^\infty$ depends only on $c$,

$$
\chi_LG^{\oplus}\eta_f
=I^\infty\chi_LGu
 +\chi_LG^{\oplus}(\mathsf V-I^\infty)u
 +\chi_LG^{\oplus}z.
\tag{42}
$$

The first term has the required moment by (2), the second by (41), and the third by (39). Bounded center balls cost only an unweighted norm. This proves (3a).

There is also a physical reconstruction consequence. For real $\chi$, the positive bounded operator

$$
\mathcal O_{\chi,g}
=F_f^*[G\chi^2G]^{\oplus}F_f
\tag{43}
$$

satisfies

$$
\|\langle r\rangle^{1/2}\mathcal O_{\chi,g}\psi\|
\le C_{E,R_0,\chi,g}\|\psi\|.
\tag{44}
$$

Indeed set $\zeta=\chi G^{\oplus}\eta_f$. Equation (3a) controls its center moment. Boundedness of $G\chi$ preserves that moment, while (34) with $k=1/2$ controls the internal half-weight of $G\chi\zeta$. Since $B\le\rho+|x|$, this gives its slow-radius half-weight. Gated weighted synthesis then gives (44). The operator (43) is an observed reconstruction, not a spectral projection of $H_3$.

## Quantified growing observation

Let $\theta_j(c)$ be a smooth quadratic dyadic center partition with bounded overlap, $R_j=2^j$, and $|\nabla\theta_j|\le C/R_j$. Include the usual fixed ball as $j=0$. Let $L_j\ge1$ be arbitrary, and take $\chi_{L_j}(x)=\chi_1(x/L_j)$ for a fixed cutoff profile supported in $|x|\le1$. The smoothing constant obeys $S_{L_j}\le C_gL_j$.

For the canonical equation (7), $u_j=\theta_ju$ has the exact source

$$
(D-q)u_j=f_j,
\qquad f_j=\theta_jf+[D,\theta_j]u.
\tag{45}
$$

The center cutoff term is retained. Apply (8) with $\chi_{L_j}$ and divide by $L_j$. On the annulus, $\langle\rho\rangle\asymp R_j$. Cauchy--Schwarz in $j$, the bounded overlap, and $\rho|\nabla\theta_j|\le C$ give

$$
\boxed{
\begin{aligned}
&\sum_j\frac{R_j}{L_j}
 \|\theta_j\chi_{L_j}Gu\|^2\\
&\quad\le C_{g,q}\left[
 \|\langle\rho\rangle f\|
   (\|u\|+\|\nabla_cu\|)
 +(\|u\|+\|\nabla_cu\|)^2
 \right].
\end{aligned}}
\tag{46}
$$

For example, $\sum_j\|\rho\theta_jf\|^2\le C\|\langle\rho\rangle f\|^2$, and the squared norms of the retained commutators are bounded after their $\rho$ factor by $C\|u\|^2$. The derivatives of $u_j$ have the same bounded-overlap estimate. These are precisely the terms occurring in the sum of (8); no annular source has been dropped.

Equation (28) makes the right side of (46) at most $C_{E,R_0,g}\|\Psi\|^2$ for the actual synthesized coefficient, with a constant independent of the chosen sequence $L_j$.

The same estimate holds for the original exterior coefficient whenever $1\le L_j\le aR_j/4$ outside the fixed inner ball:

$$
\boxed{
\sum_j\frac{R_j}{L_j}
 \|\theta_j\chi_{L_j}G^{\oplus}\eta_f\|^2
\le C_{E,R_0,g}\|\Psi\|^2.
}
\tag{47}
$$

To extend the recovery proof uniformly, the near part of $z$ is controlled by (38), and its far part by (33) with separation $aR_j-L_j\ge3aR_j/4$. For the scalar-frame error, (34)--(40) give $C L_j^2/R_j^2$. Multiplication by $(R_j/L_j)^{1/2}$ leaves $C(L_j/R_j)^{3/2}$, which is bounded. Sum with the center partition and use its bounded overlap. This proves (47) without a weighted bound for the spectral projection or a radius-dependent constant hidden in (41).

In particular $L_j\asymp R_j^\alpha$, $0\le\alpha<1$, gives the squared center weight $R_j^{1-\alpha}$ on that growing child observation. At the linear neck $L_j=\kappa R_j$, the controlled weight is only the constant $\kappa^{-1}$. Thus this argument does **not** supply the first center moment needed to absorb the fully broken/close-pair neck term. The loss comes from the linear child smoothing constant and the retained center current and annular charge commutator; the stronger near-tube intrinsic source alone has not removed it.

## High child energy

The actual global equation also controls the entire sufficiently high child-energy sector without a spatial observation. Set

$$
\Lambda=4E+1,
\qquad P_{\rm hi}=\mathbf1_{[\Lambda,\infty)}(h),
\qquad d_E=\sqrt\Lambda-\sqrt E>0.
\tag{48}
$$

Since $P_{\rm hi}$ commutes with the canonical product charge and $D^2=h-\Delta_c/2$, the spectrum of $D$ on this sector lies in $(-\infty,-\sqrt\Lambda]\cup[\sqrt\Lambda,\infty)$. Hence, for $|q|\le\sqrt E$,

$$
\|(D-q)v\|\ge d_E\|v\|,
\qquad v\in D(D)\cap\operatorname{Ran}P_{\rm hi}.
\tag{49}
$$

Use the bounded center weights $w_T$ from (16). The ordinary product domain and the bounded charge commutator make $w_TP_{\rm hi}u$ a valid vector in (49), and its exact equation is

$$
(D-q)w_TP_{\rm hi}u
=w_TP_{\rm hi}f+[D,w_T]P_{\rm hi}u.
\tag{50}
$$

The right side has norm at most $\|\langle\rho\rangle f\|+C\|u\|$, uniformly in $T$. Monotone convergence therefore gives

$$
\boxed{
\|\langle\rho\rangle P_{\rm hi}u\|
\le d_E^{-1}
  \bigl(\|\langle\rho\rangle f\|+C\|u\|\bigr)
\le C_{E,R_0}\|\Psi\|.
}
\tag{51}
$$

The last inequality uses the complete actual source (27)--(29), so it includes every critical connection, diagonal, and far-grouping coupling. This is one full center power for the whole high child-energy sector, including any point spectrum there. No derivative of the source or child spatial support is required. The statement concerns the synthesized coefficient $u=\mathsf V^*\eta_f$; no commutation of $P_{\rm hi}$ with $\mathsf V$ or physical reconstruction is asserted.

There is also a weighted canonical form bound. Equation (50), (49), and $D^2=h-\Delta_c/2$ bound $\|D(w_TP_{\rm hi}u)\|$ uniformly. Weak closure and the bounded derivative of $w_T$ yield

$$
\|\langle\rho\rangle MP_{\rm hi}u\|
 +\|\langle\rho\rangle\nabla_cP_{\rm hi}u\|
\le C_E\bigl(\|\langle\rho\rangle f\|+\|u\|\bigr).
\tag{52}
$$

## Removal of the energy filter

The new input is equation (34) of [Child zero resolvent](child-zero-resolvent.md): for every fixed compact child observation $\chi$ and bounded finite-energy cutoff $g_0$, including one nonzero at zero,

$$
\int_{\mathbb R}
 \|\chi g_0(h)P_c e^{-ith}v\|^2\,dt
\le S_{\chi,g_0}\|v\|^2,
\qquad S_{\chi,g_0}<\infty.
\tag{52a}
$$

Its actual reduced Hamiltonian resolvent proof removes the stipulated zero projection and the finite positive point projection, uses only the accepted ground moments, and controls the remaining point projection by its buffered spectral gap. Thus it supplies (52a) without any assumption that the full $P_c$ preserves a spatially weighted space.

Choose $g_0\in C_c^\infty(\mathbb R;\mathbb R)$ equal to one on $[0,\Lambda]$, with $\Lambda$ as in (48), and supported below a finite $b$. On the physical spectrum define $G_0=g_0(h)P_c$. Its energy support is now $I\subset[0,b]$. The proof of (8) uses only $\sup I$, never a positive lower endpoint. Equations (8), (28), and (52a) therefore give

$$
\|\langle\rho\rangle^{1/2}\chi G_0u\|
\le C_{E,R_0,\chi,g_0}\|\Psi\|.
\tag{52b}
$$

There are finitely many child point levels in the support of $g_0$, including the ground level. The actual point-channel theorem in [Quadratic two-core comparison](two-core-second-jet.md) controls $\langle\rho\rangle^{1/2}P_\nu u$ for each of them, including the parent resonance $\nu=\varepsilon$. Adding these finitely many terms to (52b) controls $\chi g_0(h)u$. No Schwartz assumption about the ground vector is used in this step.

The remaining multiplier $1-g_0(h)$ is supported in $[\Lambda,\infty)$. Equation (51) gives one full center power on it. Since $\chi$ is bounded and commutes with center multiplication,

$$
\boxed{
\|\langle\rho\rangle^{1/2}\chi u\|
\le C_{E,R_0,\chi}\|\Psi\|.
}
\tag{52c}
$$

This is an unfiltered local child observation of the actual synthesized coefficient. There is no limit of spectral cutoffs and no uniform sum over unbounded child point levels: one finite low-energy filter and the whole high sector suffice.

For the original coefficient use $\eta_f=\mathsf Vu+z$ from (37). The exact identity is simply

$$
\chi\eta_f
=I^\infty\chi u
 +\chi(\mathsf V-I^\infty)u+\chi z.
\tag{52d}
$$

The first term has its center moment by (52c). On the fixed support of $\chi$, the second has norm $O_\chi(\rho^{-2})$ by (40). Outside a fixed center ball that same child support lies inside the near tube, so (38) gives the stronger three-halves weight for the last term. The bounded center ball costs only an unweighted norm. Equation (52d) proves the second term of (3b) directly; no spectral filter has been moved through $\chi$, and no weighted mapping property of the ground projection is needed.

Finally $|\chi|^2\eta_f$ has finite internal half-weight because its child support is fixed, and its center half-weight follows from (3b). The inequality $B\le\rho+|x|$ and the actual gated synthesis estimate then prove (3c).

For clarity, the zero-energy theorem supplies $S_{\chi_L,g_0}\le C_\delta L^{3+2\delta}$ for each $0<\delta<1/2$. It does not supply the positive-window bound $C_gL$ near zero. Neither (46)--(47) nor (54)--(57) is being extended to such an energy filter with its original radius powers.

The same argument gives a useful global weighted observation. Fix $3/2<\sigma<2$ and put $w_\sigma(x)=\langle x\rangle^{-\sigma}$. The actual reduced resolvent bound $L^2_\sigma\to L^2_{-\sigma}$ in [Child zero resolvent](child-zero-resolvent.md) is exactly the boundedness of $w_\sigma R_c(\lambda\pm i0)w_\sigma$ on $L^2$, uniformly on each finite child-energy interval. Spectral Plancherel therefore supplies (52a) with $\chi=w_\sigma$. The bounded escape-observable proof needs only this smoothing estimate and boundedness of the observation, not its compact support. Adding the same finite point sum and high sector gives

$$
\boxed{
\|\langle\rho\rangle^{1/2}\langle x\rangle^{-\sigma}u\|
 +\|\langle\rho\rangle^{1/2}\langle x\rangle^{-\sigma}\eta_f\|
\le C_{E,R_0,\sigma}\|\Psi\|,
\qquad \tfrac32<\sigma<2.
}
\tag{52e}
$$

For the second term use (52d) with $\chi=w_\sigma$. The scalar-frame error satisfies $\|w_\sigma(\mathsf V-I^\infty)\|\le C\rho^{-\sigma}$ for $\rho\ge1$, by (40) and $\sigma<2$. The near part of $z$ has its three-halves moment from (38), while on the far part $|x|\ge a\rho$ the multiplier $\langle\rho\rangle^{1/2}w_\sigma$ is bounded. These estimates prove recovery without filtered locality or an internal moment of $\eta_f$.

There is a physical reconstruction consequence:

$$
\boxed{
\|\langle r\rangle^{1/2}
 F_f^*\langle x\rangle^{-2\sigma}F_f\psi\|
\le C_{E,R_0,\sigma}\|\psi\|,
\qquad \tfrac32<\sigma<2.
}
\tag{52f}
$$

Indeed $\zeta=w_\sigma\eta_f$ has its center half-weight by (52e), and $w_\sigma\zeta$ also has its internal half-weight because $\langle x\rangle^{1/2}w_\sigma\le1$. The slow-radius estimate and gated synthesis prove (52f). This decaying child observation does not remove the linear-neck loss: on $|x|\asymp\rho$, the squared weight in (52e) is of order $\rho^{1-2\sigma}$.

## Radius derivative of the escape observable

For a real fixed smooth compact cutoff $\chi_1$, let $\chi_L(x)=\chi_1(x/L)$, $L\ge1$, and use the same fixed reduced child filter $G$ as in (23). The observable

$$
A_L=\int_0^\infty e^{-ith}G\chi_L^2G e^{ith}\,dt
\tag{53}
$$

is the strong positive integral constructed in (9)--(15). Its dependence on $L$ is differentiable in operator norm to every finite order. More precisely,

$$
\boxed{
\|\partial_L^k A_L\|\le C_{g,k}L^{1-k},
\qquad
i[h,\partial_L^kA_L]
=G\,\partial_L^k(\chi_L^2)\,G,
\qquad k\ge0.
}
\tag{54}
$$

Here the integral for a derivative is interpreted as its bounded polarized quadratic form. To justify both the bound and differentiation, if $b_L$ is any scalar multiplier supported in $|x|\le C L$, the enlarged-radius smoothing estimate and Cauchy--Schwarz in time give

$$
\left|\int_0^\infty
 \langle G e^{ith}v,b_LG e^{ith}w\rangle\,dt\right|
\le C_gL\|b_L\|_\infty\|v\|\|w\|.
\tag{55}
$$

Each $\partial_L^k(\chi_L^2)$ is supported in such a region and has supremum norm $O(L^{-k})$. On $|\ell-L|\le L/2$, Taylor remainders have the same support and their corresponding uniform derivative bounds. Applying (55) to the difference-quotient remainder proves operator-norm differentiation under (53), not just pointwise differentiation of a formal time integral. The commutator identity in (54) follows by differentiating (15) on the common bounded energy compression.

In fact $\partial_L^k A_L=E_I\partial_L^k A_LE_I$. With $b=\sup I$, the actual child charge $M$ obeys

$$
\begin{aligned}
\|h\partial_L^k A_L\|+\|\partial_L^k A_Lh\|
 &\le2b C_{g,k}L^{1-k},\\
\|M\partial_L^k A_L\|+\|\partial_L^k A_LM\|
 &\le2\sqrt b C_{g,k}L^{1-k},\\
\|[M,\partial_L^k A_L]\|
 &\le2\sqrt b C_{g,k}L^{1-k}.
\end{aligned}
\tag{56}
$$

The expressions with $M$ on the right have bounded extensions from $D(M)$. These facts prove the required domain preservation and bounded commutator; they do not assert that $A_L$ commutes with $M$. The operators are even and commute with the center Clifford action.

For example, choosing $L(c)=(L_0^2+\delta^2|c|^2)^{1/2}$ with $L_0\ge1$ gives the concrete multiplication-operator bounds

$$
\|\nabla_c A_{L(c)}\|\le C_g\delta,
\qquad
\|\nabla_c^2 A_{L(c)}\|
\le C_g\frac{\delta^2}{L(c)}.
\tag{57}
$$

These retain the center derivatives produced by a growing child observation. They are parameter regularity statements for the actual reduced escape observable; alone they do not absorb the linear-neck current or its critical coupling terms.

## Limit of a source-only neck estimate

The global one-power source and the stronger source inside a fixed cone cannot by themselves close the linear neck. This already fails for a free canonical product, whose positive child-energy window has the required local smoothing. The example below concerns those abstract hypotheses; it is not a BFSS eigenstate and does not model the exact coupling to the outer physical channel.

Let $c\in\mathbb R^d$, $y=(t,z)\in\mathbb R\times\mathbb R^{n-1}$, and let $D$ be the free Dirac charge in $(c,y)$, normalized by $D^2=-\Delta_{c,y}/2$. Fix $\varepsilon,a,\kappa>0$ and $1/2<\alpha<1$. The controlled source cone is $\mathcal C_a=\{|y|\le a|c|\}$ and the target neck is $\mathcal C_\kappa$. For $\xi=(p,\eta)\in\mathbb R^{d+n-1}$ near zero, put

$$
k(\xi)=\sqrt{2\varepsilon-|\xi|^2},
\qquad A_R(\xi)=R^{\alpha(d+n-1)/2}A(R^\alpha\xi),
\tag{58}
$$

where $A$ is smooth, compactly supported, and normalized. Choose a smooth normalized positive-energy spinor $w(\xi)$ on this small on-shell patch. Then

$$
\Phi_R(c,z,t)=\mathcal F^{-1}_{\xi\to(c,z)}
 \bigl[A_R(\xi)e^{-iRp_1}e^{ik(\xi)t}w(\xi)\bigr]
\tag{59}
$$

satisfies $(D-\sqrt\varepsilon)\Phi_R=0$ and has $L^2_{c,z}$ norm one for every $t$. Let $\chi$ equal one on $[-3a,3a]$ and vanish outside $[-4a,4a]$, and set

$$
u_R=R^{-1/2}\chi(t/R)\Phi_R,
\qquad
f_R=(D-\sqrt\varepsilon)u_R
=R^{-3/2}\chi'(t/R)\sigma_D(dt)\Phi_R.
\tag{60}
$$

An irrelevant constant of modulus one in the principal symbol is included in $\sigma_D$. The packet has constant nonzero norm, and its center Fourier support is exactly $|p|\le CR^{-\alpha}$. No cutoff has been made in the center variable.

For $|t|\le4aR$, its transverse profile is uniformly Schwartz on scale $R^\alpha$, centered at $(c,z)=(Re_1,0)$. Indeed the rescaled nonconstant phase is $R\tau[k(R^{-\alpha}\zeta)-\sqrt{2\varepsilon}]$, and all of its derivatives stay bounded because $1-2\alpha<0$. Thus, for every fixed $N$,

$$
\int\left\langle\frac{(c-Re_1,z)}{R^\alpha}\right\rangle^{2N}
 |\Phi_R(c,z,t)|^2\,dc\,dz\le C_N.
\tag{61}
$$

It follows that $\|\rho f_R\|\le C$. On the source support, $|t|\ge3aR$; lying inside $\mathcal C_a$ then forces $\rho\ge3R$, far from the packet. Consequently, for every prescribed $m$,

$$
\|\rho^{5/2}\mathbf1_{\mathcal C_a}f_R\|
\le C_mR^{-m}.
\tag{62}
$$

The same conclusion holds for any fixed polynomial center weight. In contrast, the region $R/2\le\rho\le2R$, $|t|\le\min(a,\kappa/8)R$, $|z|\le\kappa R/8$ is contained in the target neck for large $R$ and captures a fixed positive fraction of $u_R$. Its squared center half-weight is at least $c_{a,\kappa}R$.

Take $R_j=8^jR_*$, $b_j=R_j^{-1/2}$, and define

$$
u=\sum_{j\ge1}b_ju_{R_j},
\qquad f=\sum_{j\ge1}b_jf_{R_j}.
\tag{63}
$$

The sums converge absolutely in the charge graph norm. Equations (61)--(62) give finite source norms as displayed below. The center annuli $R_j/2\le\rho\le2R_j$ are disjoint. On the $j$th annulus the sum of the norms of all other packets, with their coefficients, is at most $C_Nb_jR_j^{-N(1-\alpha)}$. Increasing $R_*$ makes it less than half the $j$th packet's neck norm. Thus no cancellation can remove the divergence $\sum_jR_jb_j^2=\infty$, and

$$
\boxed{
\begin{gathered}
u\in D(D)\cap L^2,
\qquad (D-\sqrt\varepsilon)u=f,
\qquad \rho f\in L^2,\\
\rho^{5/2}\mathbf1_{\mathcal C_a}f\in L^2,
\qquad
\rho^{1/2}\mathbf1_{\mathcal C_\kappa}u\notin L^2.
\end{gathered}}
\tag{64}
$$

The exact center momentum can be made uniformly as small as desired by increasing $R_*$. A smooth child spectral filter supported in a fixed positive-energy interval and equal to one near $\varepsilon$ may also be applied. The longitudinal Fourier profile is concentrated within $O(R^{-1})$ of $k(\xi)$; its tails and every fixed center-weighted derivative decay faster than any prescribed power of $R$. Filtering therefore changes (60)--(62) and the neck lower bound only by such errors, while imposing exact support in that positive child-energy interval. This keeps the example within a regime with linear-radius reduced smoothing.

Accordingly a proof at the linear neck needs additional information from the actual physical coupling, the outer channel, or a support condition on the full coefficient. Keeping the negative remainder of a finite-time escape observable and its center current is essential: the hypotheses in (64) cannot justify absorbing them by the near-cone source alone.

## Point component and scope

Only finitely many child point levels lie in $\operatorname{supp}g$. [Quadratic two-core comparison](two-core-second-jet.md) proves their first center moments, including the resonant level $\nu=\varepsilon$. Its full-synthesis reconstruction also gives the same moment for $P_\nu u$. Since $\chi$ is bounded and commutes with the center weight, adding these finitely many point contributions to (2) proves (3).

The result is a propagation theorem for the actual synthesized and original $SU(3)$ coefficients with a fixed child observation. It is not merely a conditional statement about a hypothetical weighted source: equation (28) supplies that source from the complete physical frame equation and its global critical bounds. The zero-energy extension and high-sector argument remove the child-energy filter in (3b)--(3c).

The order $\chi g(h)P_c$ is essential to the stated observable. A child spectral projection need not preserve the support of $\chi$, and no replacement by $g(h)P_c\chi$ has been made. Likewise, fixed child-radius constants may not be inserted into an ancestor-dependent growing cutoff without a new estimate.

Removal of the child spatial observation, a first moment at linear child-radius growth, and a global moment for the entire unsynthesized coefficient remain open here. The whole sufficiently high child-energy sector of the synthesized coefficient has the stronger bound (51), and (46)--(47) quantify the partial result for sublinear growth in a fixed compact positive child-energy window. No positive eigenstate is constructed or excluded, and no large-rank conclusion follows.
