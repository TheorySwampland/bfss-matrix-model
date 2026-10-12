# Corrected dilation on an unbounded separated cone

## Result

Eighth-batch continuation: [cone-virial.md](cone-virial.md) proves the eigenstate inequality left open in this note, using physical radial cutoffs and one-sided positivity. It completes the stated exterior-cone Dirichlet mass-window exclusion. The historical boundary discussion below records what was established in the seventh batch; global physical localization remains open.

The corrected total dilation extends to the actual Hamiltonian form on an unbounded separated cone, with constants independent of any outer radius. The proof uses the vacuum and its complement as separate blocks. A bounded-perturbation argument with $L$ is insufficient: there are vacuum states of finite Hamiltonian form energy for which $L$ produces infinite form energy, even on a cone with a positive minimum gap.

Together with [cone-form.md](cone-form.md) and [form-schur.md](form-schur.md), this gives an exact global Schur reduction on slow $H^1_0$. For an actual eigenstate of the exterior-cone Dirichlet operator, its slow energy and retained vacuum norm follow from the homogeneous Schur equation. No slow second derivative, outer-radius cutoff, or radius moment is imposed.

The remaining conic exclusion step is isolated precisely. Domain monotonicity proves the favorable sign of the generalized inner boundary functional on compact slow amplitudes, without normal traces. Extending that sign to a virial inequality for every exterior-cone eigenvector is not proved here. Consequently this note does not claim absence of all positive cone eigenvalues, or localization of a full BFSS eigenstate into such a cone.

## Cone and form domain

Fix a spatial direction $e$ and one labeled simple-spectrum chamber for $c_e$. Let $\Gamma$ be an open dilation-invariant slow cone on which

$$
\rho(c)=\min_{a<b}|e\cdot(c_a-c_b)|>0,
\qquad r_{\max}(c)\le\kappa\rho(c),\qquad
\tau(c)^2(1+4m\kappa)\le\frac18,
\tag{1}
$$

where $m=N(N-1)$ and $\tau$ is the maximal transverse-to-longitudinal pair ratio. Set

$$
\Omega_R=\{c\in\Gamma:\rho(c)>R\}.
\tag{2}
$$

All fast variables are retained. The slow boundary has the Dirichlet Friedrichs realization obtained by closing compact slow, neutral Schwartz-fast sections in the exact nonnegative form $q_R[u]=\|Du\|^2$. Corners are permitted for this form construction. Impose the sufficient lower-gap conditions from [cone-form.md](cone-form.md) and the near-collinear coercivity theorem, and assume

$$
\eta_R=\kappa N^4R^{-3/2}\le c_*.
\tag{3}
$$

Here $c_*>0$ is a sufficiently small universal constant; increasing $R$ makes every stated condition hold. In particular the complement form satisfies the variable-gap estimate

$$
q_R[v]\ge K_s[v]+\frac12\|\sqrt{\rho}\,v\|^2,
\qquad Pv=0,
\qquad K_s[v]=\frac12\|\nabla_cv\|^2.
\tag{4}
$$

The cone-form theorem proves globally that $P$ and $Q$ preserve $D(q_R)$ and

$$
\begin{aligned}
&q_R[Pu]+q_R[Qu]+K_s[u]+\|\sqrt\rho\,Qu\|^2\\
&\qquad\le C\left(q_R[u]+\kappa^2N^8\|\rho^{-1}u\|^2\right),
\qquad PD(q_R)=J_0H^1_0(\Omega_R).
\end{aligned}
\tag{5}
$$

The proof uses the exact vacuum charge column and its adjoint row to obtain both slow regularity and projection stability by a core bootstrap. In particular (5) does not assume finiteness of the separate bosonic and fermionic zero-point expectations at infinity. Restricting $q_R$ to $QD(q_R)$ now defines a genuine self-adjoint operator $C_R$, with

$$
C_R\ge\frac R2Q.
\tag{6}
$$

## Kinematic generator

On the Hilbert space over the full cone $\Gamma$, before the inner truncation, let

$$
A_{\rm tot}=A_c+A_z,\qquad
B=\frac32 QA_zJ_0,\qquad
L=J_0B^*+BJ_0^*,\qquad A_d=A_{\rm tot}-L.
\tag{7}
$$

The identities from [schur-dilation.md](schur-dilation.md) hold at every simple-spectrum point:

$$
\|L\|=3\sqrt m,\qquad B^*B=9mI,
\qquad [A_d,P]=0,\qquad A_dJ_0=J_0A_s.
\tag{8}
$$

Since $L$ is bounded on $L^2$, $A_d$ is self-adjoint on $D(A_{\rm tot})$. The projection commutator is bounded, so (8) gives strong commutation. Consequently

$$
U_t=e^{itA_d},\qquad
U_tP=PU_t,\qquad U_tJ_0=J_0e^{itA_s},\qquad
U_t\mathcal H_{\Omega_R}=\mathcal H_{\Omega_{e^{-t}R}}.
\tag{9}
$$

The last equality is a support statement: $L$ acts fiberwise in $c$, while the slow part of the generator is $A_c$. It does not yet assert any form-domain mapping.

## Why boundedness of the correction is insufficient

Choose a nonempty angular subcone compactly contained in $\Gamma$. On it $\rho(c)\asymp |c|$. Let $n_s=9(N-1)$ and choose a smooth angular amplitude and an inner radial cutoff such that, at large $r=|c|$,

$$
a(c)=r^{-(n_s+\sigma)/2}\vartheta(c/r)\zeta,
\qquad 0<\sigma\le1.
\tag{10}
$$

Then $a\in H^1_0(\Omega_R)\cap L^2$, but

$$
\int\rho(c)|a(c)|^2\,dc=\infty.
\tag{11}
$$

Indeed the two radial integrals are respectively proportional to $\int^\infty r^{-1-\sigma}dr$ and $\int^\infty r^{-\sigma}dr$, while the gradient has two further inverse powers. By (5), $J_0a\in D(q_R)$. However $LJ_0a=Ba$ is $Q$-valued, and (4), (8), and (11) imply

$$
\boxed{J_0a\in D(q_R),\qquad LJ_0a\notin D(q_R).}
\tag{12}
$$

Thus $L$ does not even preserve the full form domain on the exterior cone. This is an infinity effect, independent of collisions.

Ordinary total dilation also fails separately. Its action on the vacuum changes its Gaussian precision by the factor $e^{3t}$. The squared overlap with the vacuum at the transformed center is

$$
\left|\langle\chi,\chi_{e^{3t}M}\rangle\right|^2
=\operatorname{sech}(3t/2)^{8m}.
\tag{13}
$$

For $t\ne0$ a fixed positive fraction of the norm therefore enters $Q$, independently of the radial scale. Applying (4) to the tail (10) shows that $e^{itA_{\rm tot}}J_0a$ is not in the transported Hamiltonian form domain. The corrected group $U_t$, in contrast, keeps this vector in the vacuum and transports only its $H^1$ amplitude. A valid proof must preserve that cancellation.

## Uniform complement commutator

On the complement, the growing zero-point coefficient is paid for by the variable gap. Pointwise put

$$
C_0(c)=4m\kappa\rho(c)+576N(N^2-1)\rho(c)^{-2}.
$$

The elementary fermion bound gives $K_{\rm phys}+V\le2q+2\int C_0(c)|u|^2$. For $v\in QD(q_R)$, (4) implies

$$
(K_{\rm phys}+V)[v]\le C\kappa N^2q_R[v].
\tag{14}
$$

This is a global estimate with no bound on $r_{\max}(c)$ by a fixed absolute number.

The correction on $Q$ has $Lv=J_0B^*v$. The finite vacuum-column bounds, $\|\nabla B(c)\|\le CN^2/\rho(c)$, and (4) yield, under (3),

$$
\|DLv\|\le CN\|Dv\|.
\tag{15}
$$

There is no conflict with (12): (15) has a $Q$ input. It does not assert that $L$ maps the full form domain to itself.

Ordinary total homogeneity gives $i[H,A_{\rm tot}]=2K_{\rm phys}-4V-F_{\rm ferm}$. Combining (14)–(15) proves the actual global complement estimate

$$
\boxed{|M_Q[v]|\le C\kappa N^2q_R[v],\qquad
M_Q=Qi[H,A_d]Q.}
\tag{16}
$$

The analogous charge estimate on $Q$ is

$$
\|\dot Dv\|\le CN\sqrt\kappa\|Dv\|,
\qquad \dot D=i[D,A_d].
\tag{17}
$$

On the core, $i[D,A_{\rm tot}]=D_{\rm kin}-2D_{\rm pot}$, so (14) controls the two charge pieces. The correction $i[D,L]v$ is bounded by (15) and $\|L\|\|Dv\|$. Closure proves (17) as a map from the complement form domain to $L^2$.

## Full-form cancellation

The missing step from (16) to full form transport is the vacuum block and the cross block. Put

$$
K_0=DJ_0-J_0D_s=V+\mathcal C J_0,
\tag{18}
$$

where $\mathcal C$ denotes the mixed derivative in the charge, not the Hamiltonian block $C_R$. The exact coefficient bounds give

$$
\begin{aligned}
\|DJ_0a\|&\le C\mathcal A(a),\\
\mathcal A(a)&=\|\nabla_ca\|+\kappa N^4\|\rho^{-1}a\|.
\end{aligned}
\tag{19}
$$

For $\delta Y=i(YA_s-A_dY)$, adapted homogeneity and the fixed-degree bound on $F_d=\tfrac32A_z-L$ give

$$
\delta K_0=V+\frac52\mathcal C J_0-iF_dK_0,
\qquad \|\delta K_0a\|\le CN\mathcal A(a).
\tag{20}
$$

Because $\delta J_0=0$, differentiating (18) yields

$$
\dot D J_0a=J_0D_sa+\delta K_0a,
\qquad \|\dot DJ_0a\|\le CN\mathcal A(a).
\tag{21}
$$

Equations (17), (19), and (21) give, on compact slow cores,

$$
\begin{aligned}
|M[J_0a]|&\le CN\mathcal A(a)^2,\\
|M[v,J_0a]|&\le CN\sqrt\kappa\,q_R[v]^{1/2}\mathcal A(a).
\end{aligned}
\tag{22}
$$

For the second line use the exact differentiated cross form

$$
M[v,J_0a]
=\langle\dot Dv,DJ_0a\rangle+\langle Dv,\dot DJ_0a\rangle.
$$

Thus no second derivative of $a$ or formal application of $H$ to its column is required.

Let

$$
\lambda_R=1+C\kappa^2N^8R^{-2},\qquad
\mathfrak q_R[u]=q_R[u]+\lambda_R\|u\|^2.
\tag{23}
$$

For $u=J_0a+v$, equation (5) bounds $q_R[v]+\mathcal A(a)^2$ by $C\mathfrak q_R[u]$. Combining all three blocks therefore proves

$$
\boxed{|M[u]|
\le C\kappa N^2\mathfrak q_R[u].}
\tag{24}
$$

The expression $M$ is the continuous form obtained by cancellation on the core. Its separate formal terms $i[H,A_{\rm tot}]$ and $i[H,L]$ need not be finite on the full form domain, as (12)–(13) show. Equation (24), rather than a separate global estimate on those terms, defines their corrected sum there.

## Actual global form transport

Compact slow, Schwartz-fast cores are preserved by $U_t$ between the moving regions. Ordinary dilation preserves this class; on every compact slow set and finite time interval, the finite Gaussian column $L(c)$ and its slow derivatives act continuously on Schwartz sections. The Duhamel equation therefore preserves the same local class. The slow support moves exactly as in (9), and $Q$ is preserved.

On that core differentiate the transported Hamiltonian form. Equation (24), with the corresponding shifted norm (23), and Gronwall give

$$
\mathfrak q_{e^{-t}R}[U_tu]
\le e^{C\kappa N^2|t|}\mathfrak q_R[u]
\tag{25}
$$

on any fixed sufficiently small time interval for which the lower-gap hypotheses remain valid. Differentiating the shift $\lambda_{e^{-t}R}$ costs only a universal multiple of the shift itself. Apply the same argument to $-t$ for the reverse comparison. Density and the actual global projection stability (5) now prove

$$
\boxed{U_tD(q_R)=D(q_{e^{-t}R}),}
\tag{26}
$$

with a $C^1$ common pulled-back form and derivative $M$. This proves the form-domain assertion that could not follow from boundedness of $L$.

The same argument on $Q$, using (16) without an added shift, proves the global closed-block transport. For $0\le\varepsilon<R/2$, put $\Delta=R/2$ and $\gamma=\Delta-\varepsilon$. Its exact resolvent satisfies

$$
\dot R_\varepsilon=-R_\varepsilon M_QR_\varepsilon,
\qquad
\|\dot R_\varepsilon\|\le C\kappa N^2\frac\Delta{\gamma^2}.
\tag{27}
$$

Thus the inverse used in [form-schur.md](form-schur.md) is now justified on this entire unbounded cone, including its moving form derivative.

## Consequence for actual cone eigenstates

Let $H_{\Omega_R}\psi=\varepsilon\psi$ with $\|\psi\|=1$ and $0<\varepsilon<\Delta/2$. By (5), $a=J_0^*\psi\in H^1_0(\Omega_R)$. Variational elimination gives the exact homogeneous equation

$$
s_\varepsilon[b,a]=0\quad(b\in H^1_0),\qquad
\psi=Z_\varepsilon a=J_0a-Wa-R_\varepsilon r_\varepsilon a.
\tag{28}
$$

The last residual is interpreted in the complement form dual, as in [form-schur.md](form-schur.md); it need not be $L^2$. All column coefficients decay with $\rho(c)$, so their uniform bounds use $R$ and $\kappa$, without an outer radius.

Use the notation $s=\|D_sa\|$, $n=\|a\|$, and $w,A_0,B_0,\Lambda_1,\Lambda_0$ of that note. Its exact Schur comparison, together with (28), gives by Young's inequality

$$
\boxed{s^2\le C\bigl(\varepsilon+B_0^2+\Lambda_0^2\bigr)n^2,}
\tag{29}
$$

provided $C(w^2+A_0+A_0^2+\Lambda_1^2)<1/2$. To see the absorption explicitly, the graph error is bounded by

$$
C\bigl[(w^2+A_0+A_0^2)s^2+B_0sn
+(B_0^2+\varepsilon w^2)n^2\bigr],
$$

and the inverse-residual term by $C(\Lambda_1^2s^2+\Lambda_0^2n^2)$. Absorb the first group and the mixed term into $s^2$. This derives the actual slow energy from the homogeneous equation; the coarser defect $\kappa^2N^8/R^2$ in (5) is not treated as an actual eigenstate energy error.

Likewise (28) and the dual inverse bound give

$$
\|Q\psi\|
\le wn+\frac{\sqrt\Delta}{\gamma}(\Lambda_1s+\Lambda_0n).
\tag{30}
$$

For $\kappa=O(N^k)$, $R=N^p$, $k\ge1$, and $\varepsilon\in[b_-/(2N),b_+/(2N)]$, the sufficient condition

$$
\boxed{p>\max\left\{k+\frac{13}{3},\frac{6k+19}{5}\right\}}
\tag{31}
$$

gives $B_0^2+\Lambda_0^2=o(N^{-1})$, the required absorption, and

$$
\|D_sa\|=O(N^{-1/2}),\qquad
\|a\|^2=1-o(1),\qquad
\mathfrak d_\varepsilon[a]=o(N^{-1}).
\tag{32}
$$

The last assertion uses the now justified global transported derivative in the form-Schur theorem. In particular, for an actual normalized cone eigenstate,

$$
\boxed{M[\psi]
=2\varepsilon+\mathfrak d_\varepsilon[a]
=2\varepsilon+o(N^{-1}).}
\tag{33}
$$

This is an actual positive corrected-virial expectation in the stated mass window, not an assumed amplitude estimate. For $\kappa=O(N)$, $p>16/3$ suffices. It becomes an exclusion only after a justified eigenstate virial inequality supplies the opposite sign.

## Inner boundary sign by form monotonicity

There is a trace-free proof of the favorable boundary sign on compact amplitudes. For $R'<R$, one has $\Omega_R\subset\Omega_{R'}$. At energies below both complement gaps, the exact Schur form is the minimum over the closed component:

$$
s_{R,\varepsilon}[a]
=\min_{v\in QD(q_R)}
\left(q_R[J_0a+v]-\varepsilon\|J_0a+v\|^2\right).
\tag{34}
$$

Zero extension preserves the form and the fiber projection, so for every amplitude supported in $\Omega_R$,

$$
s_{R',\varepsilon}[a]\le s_{R,\varepsilon}[a].
\tag{35}
$$

Take $a\in C_c^\infty(\Omega_R)$, $a_t=e^{itA_s}a$, and $t>0$ sufficiently small that $a_t$ still lies in $\Omega_R$. The moving domain has lower cutoff $e^{-t}R<R$, and (35) gives

$$
s_{e^{-t}R,\varepsilon}[a_t]\le s_{R,\varepsilon}[a_t].
$$

Differentiating at zero, justified by (26)–(27), proves

$$
\boxed{
\mathcal B_R[a]
:=\dot s_{R,\varepsilon}[a]
-i\bigl(s_{R,\varepsilon}[a,A_sa]-s_{R,\varepsilon}[A_sa,a]\bigr)
\le0.
}
\tag{36}
$$

This argument uses only the restricted closed-block minimum and nested Dirichlet form domains. It requires neither a weighted normal trace nor a smooth inner boundary. If classical traces exist, it agrees with the negative inner Rellich flux: $c\cdot n<0$ on the inner radial boundary and $c\cdot n=0$ on homogeneous angular faces. There is no outer boundary.

## Remaining eigenstate virial step

Equation (36) is proved on the compact slow core. It is not, by itself, a virial inequality for the eigenvector in (28). The outward dilation is only a one-sided isometry of the exterior Dirichlet space, and $A_sa$ need not be a permissible Dirichlet form test. Moreover $s_\varepsilon$ is not nonnegative, so an eigenvector cannot be treated as a minimizing normalized amplitude when differentiating its dilation orbit.

The precise remaining statement needed for conic absence is

$$
H_{\Omega_R}\psi=\varepsilon\psi
\quad\Longrightarrow\quad M[\psi]\le0,
\tag{37}
$$

with $M$ the actual continuous corrected form (24), and without an unproved generator-domain or normal-trace hypothesis. A valid one-sided virial regularization, or a boundary regularity and outer-tail argument, would establish (37). Combined with (33), it would exclude the indicated mass window for this exterior-cone Dirichlet operator. This note does not assume that extension merely because the compact-core boundary sign is favorable.

Even such a conic absence theorem would still need a physical chart-exhaustion argument to apply to arbitrary global BFSS eigenvectors. Collision directions are excluded by (1). The separate [collision-column calculation](collision-column.md) shows why a naive singular-coefficient argument is insufficient there: in the SU(2) fixed-$e$ collision collar, the vacuum and dilation columns have a sharp $\delta^{-4}$ kinetic weight, but smooth ambient inputs produce coefficients $O(\delta^2)$ and survive this weight. No collision form-domain failure or global collision estimate is asserted here.
