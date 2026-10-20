# SU(4) inherited threshold reference

Date: 2026-10-20. Batch: 057. Status: an actual bounded positive recursive penalty, its compatible complete channel models, and strict product currents at a prescribed positive inherited threshold. The compact child-current correction is obtained without assuming generator-domain regularity of auxiliary child eigenvectors. The companion proves the physical penalty comparison on the refinement interfaces. A full physical SU(4) reference LAP is not asserted: its common filtered-generator realization and complete regularity transfer remain to be closed. These deductions await independent review.

The unit [entry](../ENTRY.md) was read in full. The forum is closed and there is no partner unit. The starting source is the actual five-half-power binary estimate in [SU(4) positive threshold resolvent](su4-positive-threshold-resolvent.md). The new [optical-first kernel argument](threshold-optical-first-kernel.md) is recorded separately with its unproved SU(4) reference hypotheses explicit.

## Actual child reference

Fix $\tau>0$, and choose all broad energy ceilings before constructing the reference. Let $M$ exceed $\tau$ and every model-energy support used below. Enlarge it slightly if a smooth energy plateau needs room. Write

$$
P_2^+=\mathbf1_{(0,M]}(H_2)P_{\rm pp}(H_2),
\qquad V_2=\gamma P_2^+,\qquad h_2=H_2+V_2,
\qquad \gamma>M.
\tag{1}
$$

The positive point band is finite rank and Schwartz by [positive SU(2) eigenfunction decay](su2-positive-eigenfunction-decay.md). Its whole multiplicity is retained.

The ground projection is deliberately absent from (1). A ground child has internal energy zero, so its free-center current is already $2K$ at positive total energy. No positive-speed defect requires shifting that branch. This choice also means every column used in $V_2$ has all polynomial moments; no unproved Schwartz ground-state assertion enters the construction.

Use the actual cut SU(3) proper extractions $L_{32,b}$, including their squared frame partition, and set

$$
V_{3,0}=\sum_bL_{32,b}^*V_2L_{32,b},
\qquad h_{3,0}=H_3+V_{3,0}.
\tag{2}
$$

This is the finite-band version of the [actual SU(3) penalty reference](positive-threshold-penalty-reference.md). Its proof extends to (2) by a finite sum: distinct positive point projections are orthogonal, their complete finite sum is Schwartz, and its proper model is exactly

$$
h_2+T_9.
\tag{3}
$$

Every positive point threshold of the old child below $M$ has moved above $M$. On the remaining model support below $M$, the ground and continuous child pieces both have principal current $2K$. The regular model is unchanged. Thus $h_{3,0}$ has the actual compact Mourre estimate and local Dini current on each compact subinterval of $(0,M)$.

The finite-probe construction in that same reference module gives a positive finite-rank $W_3$ and $t_3\ge0$ such that

$$
h_3=h_{3,0}+t_3W_3,\qquad
V_3=V_{3,0}+t_3W_3,\qquad
\tau\notin\sigma_{\rm p}(h_3).
\tag{4}
$$

Here $h_3=H_3+V_3\ge H_3$. The probes are smooth compact spectral images for $h_{3,0}$ and have every prescribed finite spatial moment. The underlying scalar spatial-commutator proof applies to (2), since its finite positive child band is Schwartz. Taking local elliptic regularity as well gives the finite smooth columns required in the comparison below.

This step does not require any spatial moment of a possible $h_{3,0}$ eigenvector. It only uses compact Mourre finiteness, separating compact smooth probes, and the finite set of bad positive perturbation parameters. The resulting actual child reference has a continuous physical weighted inverse near $\tau$ for every weight greater than $1/2$.

In particular there is a compact interval $J$ containing $\tau$ and a number $\delta>0$ such that

$$
E-\lambda\ge\delta
\quad\text{whenever } E\in J,\
\lambda\in\sigma_{\rm p}(h_3),\ \lambda\le E.
\tag{5}
$$

Shrink $J$ inside the atom-free neighborhood of $\tau$. Any accessible point energy below that neighborhood is separated from $J$ by its lower endpoint. Possible point accumulation at zero causes no difficulty for (5).

## Full compact-current average

The following elementary operator lemma supplies a useful correction without compressing an unbounded generator by auxiliary eigenprojections.

Let $h\ge0$ be self-adjoint, let $A$ be self-adjoint, and suppose $h\in C^1(A)$ with bounded first current $B=i[h,A]$. On a fixed compact spectral plateau assume

$$
B=2h+K+E,\qquad K=K^*\in\mathcal K,\qquad
E=E^*,\quad\|E\|\le\epsilon.
\tag{6}
$$

This is a sandwiched identity: take a broader smooth spectral factor equal to one on the plateau and include it in $K,E$. It does not assign boundedness to unfiltered $2h$.

For any compact operator $K$,

$$
\boxed{
\frac1T\int_0^T e^{ith}Ke^{-ith}\,dt
\longrightarrow
\mathfrak D_h(K):=
\sum_{\lambda\in\sigma_{\rm p}(h)}P_\lambda KP_\lambda
\quad\text{in operator norm}.
}
\tag{7}
$$

One proof first approximates $K$ in norm by finite-rank operators. On Hilbert--Schmidt operators the conjugation group is unitary, so its Cesàro averages converge in Hilbert--Schmidt norm to the invariant subspace. Its invariant kernels are precisely the same-energy point blocks; the product of two continuous spectral measures gives zero mass to the diagonal. Passing from the finite-rank approximation proves (7). The limit is compact, and the series in (7) has its operator-norm meaning through this limit.

The $C^1$ virial identity gives $P_\lambda BP_\lambda=0$ for actual eigenvectors; membership in $D(A)$ is not needed for that identity. It follows by bounded resolvent regularization of the generator in the commutator form. Therefore, on the plateau,

$$
\mathfrak D_h(K)
=-2hP_{\rm pp}(h)-\mathfrak D_h(E),
\qquad
\|\mathfrak D_h(E)\|\le\epsilon.
\tag{8}
$$

For a bounded $E$, the notation in (8) means just its orthogonal point-block compression, not an asserted norm limit of its time averages. Its norm bound is immediate on the orthogonal direct sum of point eigenspaces.

Define the bounded self-adjoint triangular correction

$$
d_T=\int_0^T\left(1-\frac tT\right)e^{ith}Ke^{-ith}\,dt.
\tag{9}
$$

The exact bounded commutator is

$$
i[h,d_T]=\frac1T\int_0^T e^{ith}Ke^{-ith}\,dt-K.
\tag{10}
$$

Choose $T$ so that the norm error in (7) is at most $\epsilon$. Equations (6)--(10) then give

$$
\boxed{
i[h,A+d_T]\ge2h(1-P_{\rm pp}(h))-3\epsilon
}
\tag{11}
$$

on the original plateau. The assertion does not require $A P_\lambda$ to be defined, and it does not assert $(A+d_T)P_\lambda=0$. It is a bounded-operator lower estimate retaining all point--continuous cross terms in its controlled error.

When $K$ has compact approximants with a power tail and polynomial local graph and first-position bounds, so do (9) and (10) for this fixed finite $T$. The spectral factors and finite-time propagation preserve the required finite moments. Radius optimization then gives the same positive Hölder, hence Dini, approximation used for the earlier bounded child corrections. No estimate uniform as $T\to\infty$ is needed.

For the actual $h_3$ in (4), its channel compression gives (6) on every fixed admitted band, with any prescribed $\epsilon>0$. The reason is concrete: on (3) all positive point components below the old ceiling have been shifted out, while continuous and zero-energy child components have current $2K$; the SU(2) averaged-current error can be chosen arbitrarily small. Physical energy insertion contributes the compact $K$. Adding $t_3W_3$ changes the current and the principal energy term by compact operators. Consequently (11) supplies a complete child current $a_3$ satisfying

$$
i[h_3,a_3]\ge2h_3(1-P_{\rm pp}(h_3))-\epsilon_3,
\tag{12}
$$

with $\epsilon_3>0$ chosen after the fixed reference (4) and its clearance (5).

The perturbation defining $h_3$ is fixed before these averaging times are chosen. Refining the current accuracy therefore does not change the child point spectrum or invalidate (5).

## Physical recursive penalty

Take the original finite padded SU(4) extraction cover, with one actual squared partition and all gauge, Jacobi, Clifford, and graded exchange identifications retained. Denote its cut extractions by $L_a$. On its complete product spaces assign

$$
\begin{array}{c|c|c}
a&V_a&K_a^{\rm r}\\ \hline
31&V_3&h_3+T_9\\
22&V_2\widehat\otimes1+1\widehat\otimes V_2
&h_2\widehat\otimes1+1\widehat\otimes h_2+T_9\\
211&V_2&h_2+T_{18}\\
1111&0&T_{27}.
\end{array}
\tag{13}
$$

Define on the actual physical SU(4) Hilbert space

$$
\boxed{
V_4=\sum_aL_a^*V_aL_a,\qquad
H_{4,\gamma}=H_4+V_4.
}
\tag{14}
$$

This is an actual bounded positive self-adjoint operator. In particular,

$$
D(H_{4,\gamma})=D(H_4),\qquad
D(H_{4,\gamma}^{1/2})=D(Q_4),\qquad
H_{4,\gamma}\ge H_4\ge0.
\tag{15}
$$

There is no reference to a formal inverse in this definition. The physical input and output cutoffs in $L_a^*V_aL_a$ remain present. The finite sum contains the original squared frame weights, so an overlapping chart is not assigned an extra independent penalty coefficient.

The new [inherited penalty comparison](su4-inherited-penalty-comparison.md) proves compatibility of (13) on the actual noncoercive refinements. For example, on $31\prec211$ the active proper part of $V_3$ is $T V_2T^*$ in the coarse child; after physical lifting it is

$$
J_{\rm n}V_2J_{\rm n}^*,\qquad J_{\rm n}=J_{31}T.
\tag{16}
$$

The direct fine expression is $J_{\rm f}V_2J_{\rm f}^*$. At the common fine base the actual uncut Gaussian line factors. The coordinate, density, normal-frame, and phase errors give the form estimate

$$
\boxed{
|\langle u,(J_{\rm n}V_2J_{\rm n}^*
-J_{\rm f}V_2J_{\rm f}^*)v\rangle|
\le CR^{-3/2}\|u\|_{D(Q_4)}\|v\|_{D(Q_4)}
}
\tag{17}
$$

on a padded annulus. The proof uses the actual graph-to-Hilbert extraction comparison, not the stronger eigenstate-only full-graph comparison. The corresponding $22\prec211$ factorization has the same rate. A disappearing point-child term on a further refinement has rapid decay because the positive point band is Schwartz. The $W_3$ term also has rapid child-radius tails.

Differentiating the coefficient formulas in the common balanced flow, rather than differentiating (17) as an inequality, gives a safe first-current remainder with a positive power tail, at least $R^{-1/2}$ after the fixed energy graph factors. Its finite-radius truncations have polynomial local bounds. This proves compactness and supplies the approximants for a Dini estimate once the filtered generator with the required local graph bounds is realized. It does not make the surviving complete model current compact.

Thus the candidate (14) has a coherent inherited-channel prescription. In particular its $31$ model changes the whole child Hamiltonian to the actual $h_3$ in (4); it does not merely remove the finite original projection $\mathbf1_{\{\tau\}}(H_3)$. Its $22$ edge and its refined $211$ model carry the same positive leaf penalty. This is the missing distinction from a penalty built only out of the finite binary point openings.

## Strict complete product current

On the admitted $h_2$ band, the already constructed SU(2) corrected current $a_2$ annihilates every included point eigenspace. Since $[V_2,a_2]=0$, its Hamiltonian current is unchanged by (1). Positive shifted point levels lie above the entire band. The unshifted ground energy is zero. Thus

$$
i[h_2,a_2]\ge2h_2-\epsilon_2
\tag{18}
$$

on that band, with every continuous child energy retained.

For $31$ take $a_{31}=a_3+a_y$ and use (12). On a continuous child fiber the lower speed is $2h_3+2T_y=2K_{31}^{\rm r}$. On a point fiber it is $2T_y$, up to the uniform bounded error. Equation (5) gives

$$
i[K_{31}^{\rm r},a_{31}]
\ge \min\{2\inf J,2\delta\}-\epsilon_3
\tag{19}
$$

on the full model spectral support in $J$. This argument uses a lower bound as a bounded operator; exact commutation of $a_3$ with the point projection is not required.

For $22$ use $a_2^{(1)}+a_2^{(2)}+a_y$, and for $211$ use $a_2+a_{18}$. Equation (18) gives the respective bounds

$$
2\inf J-2\epsilon_2,\qquad
2\inf J-\epsilon_2.
\tag{20}
$$

The regular model gives $2\inf J$. The equal-block subspace is invariant because both child penalties and currents are assigned symmetrically.

Choose the two errors after fixing $J,\delta$. Every complete model in (13) then has, for one $c_J>0$,

$$
\boxed{
f(K_a^{\rm r})i[K_a^{\rm r},a_a]f(K_a^{\rm r})
\ge c_J f(K_a^{\rm r})^2,\qquad
\operatorname{supp}f\subset J.
}
\tag{21}
$$

This includes the continuous $31$ inherited threshold and the continuous $22$ edge. No approximation of either continuum by discrete energies is used. The positivity is obtained by changing the actual child reference, not by calling the original child nonthreshold because the total energy is nonthreshold.

## Physical assembly boundary

Equations (14)--(17) and (21) construct the positive physical candidate and close its model compatibility and product-speed problem. They do not, by themselves, establish a full physical reference inverse.

The remaining assembly has a specific operator-domain issue. The $31$ model perturbation $V_3$ need not commute with $H_3$. Therefore the commuting shifted-model identity

$$
(1-g_0(K_a))\,\eta(K_a+V_a)=0
\tag{22}
$$

used in the simpler SU(3) reference proof cannot be copied for the $31$ row. Positivity $K_a+V_a\ge K_a$ alone does not imply (22), since its spectral projections need not commute.

One viable route is to realize a common geometric current with broad factors of $H_{4,\gamma}$ itself, and compatible factors of the reference children in (13), then add the bounded corrections leading to (21). The companion already supplies shifted energy insertion in the form-resolvent sense. The remaining proof must connect it to the actual self-adjoint current realization and its unbounded current forms, and transfer local Dini regularity for every persistent nested term. The interface estimates control the new penalty mismatch; they do not replace that complete realization by a claim of bounded unfiltered commutators.

Only after that step gives compact Mourre and local Dini for the actual $H_{4,\gamma}$ may the familiar positive finite-probe perturbation remove a possible auxiliary atom at $\tau$ and produce an atom-free $H_{4,\rm r}$. The finite-probe argument itself requires no new parent eigenvector moment. It is the preceding physical assembly, with the noncommuting reference spectral factors, that is not completed here.

## Kernel consequence once that reference exists

The separate [optical-first kernel theorem](threshold-optical-first-kernel.md) removes another unnecessary demand from the old binary return strategy. It proves, with the exact Gram collar and finite reference coordinates retained, that the actual five-half-power source suffices for kernel identification if an atom-free regular physical reference and its source-specific radiation-free division are available.

One concrete choice of exponents is

$$
s=\frac98,\qquad t=\frac34,\qquad
f\in L^2_{-3/8},\qquad
F_{\rm reg}\in\mathcal Y_{17/8},\qquad
T_yf\in L^2_{7/4}.
\tag{23}
$$

The opening need not be in $L^2$ before the optical identity is taken. Its weighted kinetic equation first gives an unweighted square-integrable gradient and a real kinetic pairing. The actual reflected Gram identity then gives zero radiation of $F_{\rm reg}$. Radiation-free source division puts the regular response in $D(Q_4)$, and the reflected return improves the opening into $L^2_q$ for $0<q<1/8$. Reconstruction yields the genuine physical eigenkernel.

This is a conditional implication for SU(4), not a declaration that (14) already supplies its hypotheses. It also does not yet assemble the larger return needed for the inherited $211$ and $22$ edge columns of this recursive penalty.

The complete product threshold bound with weights $t>1$ is weaker than the required regular reference input. The companion proves explicitly that zero optical pairing at a free threshold can coexist with a non-$L^2$ response for sources with fewer than two weights. Thus neither the product inverse nor smoothness of its scalar density supplies the source-division step.

The actual advance is the coherent recursive penalty and strict complete product estimate (21), together with the compact-current averaging method (7)--(11). The new conditional optical argument identifies a sufficient next mechanism without demanding a stronger normal jet. The full physical inherited-threshold reference, its coupled return, and the true reduced SU(4) threshold resolvent remain separate unfinished steps.
