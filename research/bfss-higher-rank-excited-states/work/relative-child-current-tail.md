# Relative child-current tail

Date: 2026-10-13. Status: a subcritical homogeneous tail for the actual SU(2) Hamiltonian-current remainder, a quantitative relative approximation by the compact ground-annihilating cutoff, and a relative Hölder orbit under the filtered product generator. Combined with the preceding generator comparison, these prove relative Dini regularity of the actual persistent child lift. The actual homogeneous model-energy insertion error remains a separate requirement; no zero-uniform SU(3) limiting absorption principle or high-energy point-spectrum conclusion is asserted. These deductions await independent review.

The entry and [batch 021](../output/batch-021.md) were read in full. The calculation advances equation (39) of [ground-preserving homogeneous cutoff](ground-preserving-homogeneous-cutoff.md), using the exact current identity in [low-energy child current](su3-low-energy-child-current.md). Ordinary compactness is not used to infer a homogeneous tail.

## Notation

Let

$$
h=q^2=H_2,\qquad \Pi=\Pi_0(h),\qquad p=1-\Pi,
\qquad A_2=I_2a_xI_2^*,\qquad a_2=pA_2p.
\tag{1}
$$

The projection $p$ retains every positive child spectral subspace. Write $L=I_2^*$, let $s$ denote the scalar child charge, and put

$$
F=sL-Lq,\qquad M=(1-L^*L)^{1/2}.
\tag{2}
$$

The adapted physical child radius $\beta\asymp\langle B\rangle$ agrees with the retained radius $r$ on the compact fast kernel:

$$
\beta I_2=I_2r,\qquad L\beta=rL.
\tag{3}
$$

In particular $\beta$ commutes with $L^*L$ and with $M$. This is an adapted multiplier identity for the known kernel, not a support assertion for a spectral projection.

The uncompressed Hamiltonian remainder and its ground compression are

$$
\mathfrak k[u,v]=\mathfrak c_h(A_2)[u,v]-2\langle qu,qv\rangle,
\qquad \mathfrak k^0=p\mathfrak k p.
\tag{4}
$$

Since $p$ commutes with $h$, $\mathfrak k^0=\mathfrak c_h(a_2)-2h$. The equality includes the zero block: $a_2\Pi=\Pi a_2=0$.

For the proper product set

$$
K=h+T_y,\qquad \Sigma=K^{1/2},\qquad
a=a_2+a_y,\qquad a_F=F_m(K)aF_m(K).
\tag{5}
$$

Use its existing self-adjoint filtered realization. Let $f_0$ be a real smooth compact energy filter, with support strictly inside the plateau $\{F_m=1\}$, and define

$$
C_0=f_0(K)\mathfrak k^0f_0(K).
\tag{6}
$$

The relative norm is $\|X\|_{\rm rel}=\|\Sigma^{-1}X\Sigma^{-1}\|$. Inverse powers are initially tested with a positive lower spectral cutoff and extended through the estimates below. The outer Fourier representation has spectator energy $\lambda=|\xi_y|^2/2$ and fiber energy root $s_\lambda=(h+\lambda)^{1/2}$.

## Omitted-mass tail

The actual child extraction estimates already give, for $v\in D(q)\cap p\mathcal H$,

$$
\|r^{-1}Lv\|+\|r^{-1}a_xLv\|\le C\|qv\|,
\qquad
\|\mathbf1_{r>R}rFv\|\le CR^{-1/2}\|qv\|.
\tag{7}
$$

The omitted mass has the corresponding tail

$$
\boxed{\quad
\|\mathbf1_{\beta>R}Mv\|\le CR^{-1/2}\|qv\|.
\quad}
\tag{8}
$$

Here is the additional localization detail behind (8). In the exact scalar tube write $\tau v=JLv+g$ with $J^*g=0$. The square decomposition is

$$
\|Mv\|^2=\|(1-\tau^2)^{1/2}v\|^2+\|g\|^2.
\tag{9}
$$

The retained charge-block absorption and the complementary gap, summed over the child annuli, give $\|r^{1/2}g\|\le C\|qv\|$. Cutoff errors have size $\beta^{-1}v$ and are controlled by child Hardy. Away from the scalar tube the quartic potential dominates the linear fermionic potential; the same charge IMS localization gives the stronger mass tail $O(R^{-2})\|qv\|$. The fixed inner collar is absent for large $R$. Since the adapted cutoff commutes with the fiber projection and with $M$, these two tail estimates can be inserted in (9), proving (8). Thus no tail of the square root $M$ is differentiated.

The bound uses the complete exterior complement of the rank-two scalar channel. It would not apply to the complement of one proper channel at rank three.

## Truncation of the actual current

The exact diagonal identity from the child-current note is

$$
\begin{aligned}
\mathfrak k[u,u]
={}&-2\|Mqu\|^2
+2\operatorname{Re}\langle Lqu,Fu\rangle\\
&+2\operatorname{Im}\langle Fqu,a_xLu\rangle
+2\operatorname{Im}\langle Fu,a_xLqu\rangle.
\end{aligned}
\tag{10}
$$

In particular the scalar principal current has already been subtracted. There is no retained angular-cutoff source at rank two: the outer conic cutoff is constant on the compact extracting kernel, and the fixed inner radial source is compact.

Choose a smooth scalar cutoff $\chi_R$ equal to one below radius $R$ and zero above $2R$. Define the real quadratic form $\mathfrak k_R$ by inserting $\chi_R(\beta)^2$ into the first pairing of (10), and $\chi_R(r)^2$ into each scalar pairing. Polarization defines its symmetric bilinear form. For the first term use

$$
\langle Mqu,\chi_R(\beta)^2Mqv\rangle
=\langle qu,\chi_R(\beta)^2(1-L^*L)qv\rangle.
\tag{11}
$$

Every endpoint in $\mathfrak k_R$ has physical child radius at most $CR$. Before integration by parts there is at most one physical derivative on each slot. Transferring the first-slot derivative makes its distributional kernel $k_R$ an operator of order at most two with compact input and output support and polynomial local coefficient bounds. This is the known compact fast kernel and its derivatives, as in the ordinary current regularity proof. It is not an estimate for derivatives of an unknown complementary vector.

For $u,v\in D(h)\cap p\mathcal H$, (7)--(8) give

$$
\boxed{
\begin{aligned}
|(\mathfrak k-\mathfrak k_R)[u,v]|
\le{}&CR^{-1/2}
\bigl(\|hu\|\,\|qv\|+\|qu\|\,\|hv\|\bigr)\\
&+CR^{-1}\|hu\|\,\|hv\|.
\end{aligned}
}
\tag{12}
$$

For the omitted term apply (8) to $qu$ and $qv$, which remain ground-orthogonal. For every other pairing, the $F$ factor supplies the tail $R^{-1/2}$ in (7); its opposite factor is bounded by the corresponding $r^{-1}Lq$ or $r^{-1}a_xL$ estimate. No absolute-value estimate is taken before the principal subtraction in (10). Polarization gives the two different-input norms in (12).

Equation (12) is the required strictly subcritical tail for the actual current. An inverse-square leading remainder would instead have a scale-invariant relative exterior norm. The actual decomposition contains no such surviving term after the exact scalar-current subtraction; the slowest retained error in (12) is the complementary $rF$ contribution.

## Uniform spectral approximation

For $\lambda\ge0$ write

$$
f_\lambda=f_0(h+\lambda),\qquad
J_\lambda=f_\lambda p\mathfrak k p f_\lambda,\qquad
J_{R,\lambda}=f_\lambda p k_Rp f_\lambda.
\tag{13}
$$

All these forms annihilate the child ground space. Let $\Lambda$ contain the nonnegative support of $f_0$. For

$$
u=f_\lambda p s_\lambda^{-1}\xi
\tag{14}
$$

one has, uniformly in $\lambda$,

$$
\|qu\|\le C\|\xi\|,\qquad
\|hu\|\le C_\Lambda\|\xi\|.
\tag{15}
$$

Indeed $\sqrt h/\sqrt{h+\lambda}\le1$ and $h/\sqrt{h+\lambda}\le\sqrt\Lambda$ on the filter support. Applying (12) to two such vectors proves

$$
\boxed{\quad
\sup_{\lambda\ge0}
\|s_\lambda^{-1}(J_\lambda-J_{R,\lambda})s_\lambda^{-1}\|
\le C_\Lambda R^{-1/2}.
\quad}
\tag{16}
$$

The full product direct integral therefore satisfies

$$
\|C_0-C_{0,R}\|_{\rm rel}\le CR^{-1/2},
\qquad
C_{0,R}=f_0(K)p k_Rp f_0(K).
\tag{17}
$$

There is no removal of the positive point spectrum in (14)--(17). The homogeneous extraction and tail bounds are valid on the entire ground complement. No spectral gap above the ground state enters the supremum in (16).

## Polynomial local graph bound

The following stronger output moment will control both the final child cutoff and the orbit. For each of the filter pairs

$$
(\varphi,\psi)\in
\{(f_0,f_0),(f_0',f_0),(f_0,f_0')\},
\qquad
J_{R,\lambda}^{\varphi,\psi}
=\varphi(h+\lambda)p k_Rp\psi(h+\lambda),
\tag{18}
$$

there are constants $M,C$ such that

$$
\boxed{\quad
\sup_{\lambda\ge0}
\|\beta^2J_{R,\lambda}^{\varphi,\psi}s_\lambda^{-1}\|
\le C(1+R)^M.
\quad}
\tag{19}
$$

The adjoint pairs have the same bound. To verify (19), apply Hardy to $u=\psi(h+\lambda)p s_\lambda^{-1}\xi$. Its local $L^2$ norm on $\beta\le CR$ is at most $CR\|\xi\|$, while $hu$ is bounded by (15), with $\psi$ replacing $f_0$. Physical local elliptic estimates for $h$ consequently give polynomial local $H^2$ bounds uniformly in $\lambda$. The compact order-two kernel $k_R$ therefore produces an ordinary $L^2$ vector $b_R$ with support in $\beta\le CR$ and norm at most $CR^{M_0}\|\xi\|$.

On the output side, smooth charge functional calculus gives uniformly bounded $\beta^2\varphi(h+\lambda)\beta^{-2}$. The ground subtraction costs only $\|\beta^2\Pi\|<\infty$. Thus

$$
\|\beta^2\varphi(h+\lambda)p b_R\|
\le C\|\beta^2 b_R\|\le CR^{M_0+2}\|\xi\|,
\tag{20}
$$

which proves (19). The parameter-dependent functions of the charge, $\varphi(q^2+\lambda)$, range over a bounded set of Schwartz functions on the only nonzero parameter interval $0\le\lambda\le\Lambda$. This is why the spatial functional-calculus constants are uniform.

The same argument with a charge on the left gives the local generator-domain bounds needed below: $\beta qJ_{R,\lambda}s_\lambda^{-1}$ is bounded polynomially in $R$. Hence the ordinary weighted estimate for $A_2$ places the relevant ranges in $D(a_2)$. In (19), compact support is used before the left spectral filter; no filtered vector is declared compactly supported.

## Approximation by the compact child cutoff

Use $D_L$ from the preceding cutoff note:

$$
D_L=\theta_L-\theta_L\Pi(\Pi\theta_L\Pi)^{-1}\Pi\theta_L,
\qquad D_L=pD_Lp.
\tag{21}
$$

For $L$ sufficiently large it is a positive contraction with compact child input and output, and

$$
\|\Sigma^{\pm1}D_L\Sigma^{\mp1}\|\le C,\qquad
\|\Sigma^{\pm1}(D_L-p\theta_Lp)\Sigma^{\mp1}\|
\le CL^{-4}.
\tag{22}
$$

Here the allowed ground-moment exponent $s=2$ was chosen. The estimates remain uniform down to zero outer kinetic energy.

The compact approximant has a two-sided relative spatial tail. Since $J_{R,\lambda}=pJ_{R,\lambda}$, child Hardy duality and (19) imply

$$
\begin{aligned}
&\|s_\lambda^{-1}(p-p\theta_Lp)
J_{R,\lambda}s_\lambda^{-1}\|\\
&\qquad\le C\|\beta(1-\theta_L)
J_{R,\lambda}s_\lambda^{-1}\|
\le CL^{-1}R^M.
\end{aligned}
\tag{23}
$$

The extra ground-complement compression remains inside the Hardy dual factor; $\theta_L$ is not commuted through $p$. Taking adjoints gives the other endpoint. Equations (16), (22), and (23), and the uniform relative bound for $J_{R,\lambda}$, give

$$
\sup_\lambda
\|s_\lambda^{-1}(p-D_L)J_\lambda s_\lambda^{-1}\|
\le C\bigl(R^{-1/2}+L^{-1}R^M+L^{-4}\bigr).
\tag{24}
$$

Choose $R=L^{1/(M+1/2)}$, increasing $M$ if necessary. With $\varepsilon=1/(2M+1)>0$ this proves both one-sided estimates

$$
\boxed{
\|\Sigma^{-1}(p-D_L)C_0\Sigma^{-1}\|
+\|\Sigma^{-1}C_0(p-D_L)\Sigma^{-1}\|
\le CL^{-\varepsilon}.
}
\tag{25}
$$

Here $p$ is tensored with the outer identity. Since $C_0=pC_0p$ and $D_L$ is uniformly homogeneous-bounded, (25) gives the requested full approximation

$$
\boxed{\quad
\|\Sigma^{-1}(C_0-D_LC_0D_L)\Sigma^{-1}\|
\le CL^{-\varepsilon}.
\quad}
\tag{26}
$$

The rate is obtained from actual subcritical pairings and polynomial local bounds. Compactness without a quantitative approximation would not prove (26).

## Mixed child generator

The unfiltered child generator has the mixed bound

$$
\boxed{\quad
\|\beta^{-1}a_2h^{-1/2}p\|
+\|h^{-1/2}a_2\beta^{-1}\|\le C.
\quad}
\tag{27}
$$

To prove the first part, (3) and (7) give

$$
\|\beta^{-1}A_2pu\|
\le C\|r^{-1}a_xLpu\|\le C\|qu\|.
\tag{28}
$$

For the ground subtraction in $a_2=pA_2p$, each coefficient satisfies

$$
|\langle A_2\phi,pu\rangle|
\le\|\beta A_2\phi\|\,\|\beta^{-1}pu\|
\le C_\phi\|qu\|,\qquad \phi\in\ker h.
\tag{29}
$$

The required moment of $A_2\phi$ is established in the weighted-ground-correction section of [homogeneous extraction](su3-homogeneous-extraction.md). Finite dimensionality finishes the first bound; adjunction gives the second. This establishes a mixed operator bound, not a homogeneous group for unfiltered $a_2$.

In each spectator fiber, (19) and (27) give

$$
\sup_\lambda
\|s_\lambda^{-1}a_2J_{R,\lambda}s_\lambda^{-1}\|
\le CR^M.
\tag{30}
$$

Indeed $s_\lambda^{-1}a_2\beta^{-1}$ is uniformly bounded by (27), since $a_2$ takes values in $p$. The adjoint handles $J_{R,\lambda}a_2$.

## Filtered product orbit

The outer dilation contributes exactly

$$
[a_y,J_R]=2i\lambda\partial_\lambda J_{R,\lambda}
\tag{31}
$$

in the outer Fourier representation. The derivative has the two cross-filter terms

$$
\lambda\partial_\lambda J_{R,\lambda}
=\lambda\bigl(
f_0'(h+\lambda)p k_Rp f_0(h+\lambda)
+f_0(h+\lambda)p k_Rp f_0'(h+\lambda)
\bigr).
\tag{32}
$$

The nonzero parameter range has $\lambda\le\Lambda$. Equations (19) and child Hardy duality therefore prove a polynomial relative bound for (32). This argument uses the two extra filter pairs in (18); it does not divide by $f_0$ or infer their bounds from the equal-filter case.

Combining (30)--(32) yields

$$
\|\Sigma^{-1}[a,C_{0,R}]\Sigma^{-1}\|\le CR^M.
\tag{33}
$$

Both endpoints of $C_{0,R}$ lie in the plateau of $F_m$. Thus on the common core, with no filter commutator left over,

$$
[a_F,C_{0,R}]
=F_m(K)[a,C_{0,R}]F_m(K).
\tag{34}
$$

The already constructed $a_F$ has a locally bounded strongly continuous group on the homogeneous energy space and its dual. Explicitly, its first current is

$$
i[K,a_F]=F_m(K)(2K+\mathfrak k^0)F_m(K),
\tag{35}
$$

which is globally relatively bounded by the homogeneous child-current estimate and the fixed two-sided upper filter. The usual bounded spectral regularization and Gronwall argument then give the homogeneous group bound, exactly as in [relative zero criterion](relative-mourre-zero-criterion.md). This step uses the filtered group; ordinary $K\in C^{1+0}(a)$ would not alone provide homogeneous invariance of the unfiltered group.

Integrate (34) in the homogeneous form space. Together with (17), for $|t|\le1$ it gives

$$
\begin{aligned}
&\|\Sigma^{-1}
(e^{ita_F}C_0e^{-ita_F}-C_0)\Sigma^{-1}\|\\
&\qquad\le C\bigl(R^{-1/2}+|t|R^M\bigr)
\le C|t|^\gamma,\qquad
\gamma=\frac1{2M+1}>0.
\end{aligned}
\tag{36}
$$

The norm bounds, range statements after (20), and the common-core identities justify the commutator integration by approximation. Thus the complete product child current is relatively Hölder, and in particular relatively Dini, uniformly at zero spectator and total energy. An unfiltered relative orbit assertion is unnecessary and is not made.

## Actual persistent lift

Let $G=Pg(H)$ be the fixed parent ground and energy factor, let $I$ be the same cut proper-channel embedding, and put

$$
V=GIC_0I^*G.
\tag{37}
$$

The preceding cutoff note proves, for a model filter $f=1$ on $\operatorname{supp}f_0$ and with its support inside the same model plateau,

$$
T_L=GID_Lf(K),\qquad
\|Q^{-1}PT_L\Sigma\|\le C,\qquad
\|Q^{-1}P(AT_L-T_La_F)\Sigma\|
\le C(1+L)^{M_1}.
\tag{38}
$$

The homogeneous extraction bound and (26) imply

$$
\|Q^{-1}P(V-T_LC_0T_L^*)PQ^{-1}\|
\le CL^{-\varepsilon}.
\tag{39}
$$

Homogeneous Duhamel applied to the second estimate in (38) compares the actual and model identifications with error $O(|t|L^{M_1})$. Both homogeneous groups are locally bounded. Using (36), therefore,

$$
\begin{aligned}
&\|Q^{-1}P(e^{itA}Ve^{-itA}-V)PQ^{-1}\|\\
&\qquad\le C\bigl(|t|^\gamma+L^{-\varepsilon}
+|t|L^{M_1}\bigr)
\le C|t|^{\gamma_1}
\end{aligned}
\tag{40}
$$

for some $\gamma_1>0$. Thus the actual persistent lift has the required relative Dini regularity.

Equation (40) concerns the doubly model-energy-localized lift (37). To identify the actual full parent current with a sum of such lifts and already controlled errors still requires the homogeneous model-energy insertion calculation. In particular, (16) and (25) must not be applied to an unfiltered high-model-energy insertion slot: their uniform bounds use fixed upper model-energy support. That remaining interface, rather than child relative compactness or its model orbit, is outside the result proved here.

## Charge-current consequence

The insertion calculation also encounters the child charge remainder before the charge-square identity. Define

$$
\mathfrak r[x,y]=\mathfrak c_q(A_2)[x,y]-\langle x,qy\rangle,
\qquad
\mathfrak r^0=p\mathfrak r p=\mathfrak c_q(a_2)-q.
\tag{41}
$$

The extraction identity and $sLy=Lqy+Fy$ give exactly

$$
\begin{aligned}
\mathfrak r[x,y]
={}&-\langle Mx,Mqy\rangle+\langle Lx,Fy\rangle\\
&+i\bigl(-\langle Fx,a_xLy\rangle
+\langle a_xLx,Fy\rangle\bigr).
\end{aligned}
\tag{42}
$$

Insert the same compact radius cutoffs into these original pairings and take the Hermitian part of the resulting form, calling it $\mathfrak r_R$. Hermitian symmetrization retains compact input and output and the order-two polynomial local kernel bound. For $x,y\in D(q)\cap p\mathcal H$, the omitted term uses the exterior bound on $Mx$ from (8) and only the contraction bound on $Mqy$. Every other term uses (7). Therefore

$$
\boxed{\quad
|(\mathfrak r-\mathfrak r_R)[x,y]|
\le CR^{-1/2}\|qx\|\,\|qy\|.
\quad}
\tag{43}
$$

Unlike (12), this form estimate needs no upper energy cutoff. Its ground-complement hypotheses must still be retained.

For any fixed smooth compact model-energy filter $f_1$, put

$$
\mathcal R_0=f_1(K)\mathfrak r^0f_1(K),
\qquad
\mathcal R_{0,R}=f_1(K)p r_Rp f_1(K).
\tag{44}
$$

Equations (14)--(20) apply with the charge kernel $r_R$ in place of $k_R$. Consequently, uniformly over the complete spectator spectrum,

$$
\boxed{
\begin{aligned}
\|\mathcal R_0-\mathcal R_{0,R}\|_{\rm rel}
&\le CR^{-1/2},\\
\|\Sigma^{-1}(p-D_L)\mathcal R_0\Sigma^{-1}\|
+\|\Sigma^{-1}\mathcal R_0(p-D_L)\Sigma^{-1}\|
&\le CL^{-\varepsilon_1}
\end{aligned}
}
\tag{45}
$$

for some $\varepsilon_1>0$. This is the needed one-sided relative tail for a doubly model-energy-localized charge remainder. It does not itself place a spectrally filtered angular source in the region $\beta\asymp r$: passing from a physical neck source to that localized model form still requires the corresponding filter commutator or off-support estimate. Nor does the local polynomial argument supply an unfiltered high-model-energy graph bound.
