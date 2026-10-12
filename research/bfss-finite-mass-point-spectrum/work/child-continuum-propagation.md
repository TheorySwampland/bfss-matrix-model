# Rank-two continuum propagation

Seventeenth-batch continuation: [Child resolvent regularity](child-resolvent-regularity.md) proves one operator-norm energy derivative on positive intervals. [Child zero resolvent](child-zero-resolvent.md) supplies the actual reduced Hamiltonian limit through zero using the stipulated ground state and its finite moments, with a separate critical inverse bound exactly at zero. [Local continuous-child propagation](continuous-child-channel.md) applies these results to unfiltered fixed-child observations of actual $SU(3)$ coefficients. The linear-radius smoothing cost of the positive-energy theorem below is not claimed uniformly near zero.

## Result

The actual nine-axis $SU(2)$ comparison gives a reduced limiting absorption principle on every compact positive-energy interval, including intervals through actual point energies. Its unreduced version holds away from the point energies. The argument treats non-$L^2$ radiation solutions and keeps the compact physical core. It uses neither a Gram inverse nor an inference from finiteness of point multiplicity.

Let $H=H_2$ be the canonical physical Hamiltonian and $r$ its physical radius. Let $\mathcal P_+=\sigma_{\mathrm p}(H)\cap(0,\infty)$. For a dyadic physical annulus $A_j=\{2^{j-1}<r<2^j\}$, with the usual ball for $j=0$, define

$$
\|f\|_{\mathcal B}=\sum_{j\ge0}2^{j/2}\|f\|_{A_j},
\qquad
\|u\|_{\mathcal B^*}=\sup_{j\ge0}2^{-j/2}\|u\|_{A_j}.
\tag{1}
$$

The same notation on a center space uses $b=|c|$ instead of $r$. All spaces retain their physical gauge or Weyl condition and finite fermion fiber.

**Theorem.** Let $I\Subset(0,\infty)$ and choose a compact interval $I_*$ with $I\subset\operatorname{int}I_*\subset(0,\infty)$. Let

$$
P_*=\sum_{\nu\in\mathcal P_+\cap I_*}\mathbf1_{\{\nu\}}(H),
\qquad
P_c=1-P_{\mathrm{pp}}(H).
\tag{1a}
$$

The first projection is finite rank, by the rank-two point-multiplicity theorem. Then

$$
\boxed{
\sup_{\lambda\in I,\ 0<|\epsilon|\le1}
\left[
\|(H-\lambda-i\epsilon)^{-1}(1-P_*)\|_{\mathcal B\to\mathcal B^*}
+\|(H-\lambda-i\epsilon)^{-1}P_c\|_{\mathcal B\to\mathcal B^*}
\right]
<\infty.
}
\tag{2}
$$

After harmless shrinking of the neighborhood of $I$, the positive imaginary range in (2) can equivalently be bounded by any fixed constant. For every $s>1/2$, both reduced boundary values exist and are continuous in operator norm from $L^2_s$ to $L^2_{-s}$, where $L^2_s=\{u:\langle r\rangle^su\in L^2\}$. No operator-norm boundary continuity in $\mathcal B\to\mathcal B^*$ is asserted. If $I$ avoids $\mathcal P_+$, the unreduced resolvent has the same bounds.

In particular, if $0\le\chi_R\le1$ is supported in $r\le LR$, with $L$ fixed and $R\ge1$, and $g\in C_c^\infty(I)$, then

$$
\boxed{
\begin{aligned}
\|\chi_R(H-\lambda-i\epsilon)^{-1}P_c\chi_R\|
&\le C_{I,L}R,\\
\int_{\mathbb R}\|\chi_Re^{-itH}g(H)P_cu\|^2\,dt
&\le C_{I,L,g}R\|u\|^2.
\end{aligned}
}
\tag{3}
$$

The first bound also holds with $1-P_*$ in place of $P_c$. Thus the continuous spectral measure is absolutely continuous on $(0,\infty)$. The theorem allows positive eigenvalues, and the reduced constants stay uniform as the spectral parameter crosses them inside a fixed $I$. Constants may depend on the fixed energy interval, its buffer, and the finitely many removed eigenspaces. There is no uniform estimate as $I$ approaches zero, and no large-rank estimate.

The local smoothing estimate in (3) gives the linear-radius form-dual uncertainty needed for a rank-two interacting child, with its finite point component explicitly retained. A single-time operator-norm local-return estimate is not inferred from a time average. The direct uncertainty argument is given below.

The BFSS inputs are the actual frame and kernel comparison in [Rank-two channel propagation](forest-channel-propagation.md), its accepted all-form inputs in [Common frame connection](common-frame-connection.md), and the commuting cancellation in [Ordered line remainder row](block-line-row.md). The new steps are radial localization of those all-form maps, radiation uniqueness, and compact-core removal. This note belongs to the sixteenth exploration batch.

## Comparison map

Fix the frame radius $R_0$ once and retain all its gates and collars. Fix one physical self-adjoint charge $Q=Q_\alpha$, so $Q^2=H$. Let $F_f$ be the nine exterior components of the actual analysis, $I$ its exact free Parseval column, and $D=D_\alpha$ the free center charge on the reducing Weyl space. Define

$$
T=I^*F_f,\qquad J=T^*,\qquad
E=DT-TQ,\qquad W=1-JT.
\tag{4}
$$

These definitions retain the physical core in $W$ and in the compact part of $E$. In particular, $J$ is not assumed to be an isometry and $JT$ is not assumed to be a projection.

The all-form conclusions of the frame note, before imposing any eigenstate equation, imply

$$
\boxed{
\begin{aligned}
\|Tu\|_{H^1}&\le C\bigl(\|Qu\|+\|u\|\bigr),\\
\|\langle b\rangle^{3/2}Eu\|
&\le C\bigl(\|Qu\|+\|u\|\bigr),\\
\|\langle r\rangle^{1/2}Wu\|
&\le C\bigl(\|Qu\|+\|u\|\bigr),
\qquad u\in D(Q).
\end{aligned}
}
\tag{5}
$$

Here and below $C$ may depend on the fixed frame radius. The first line is the form-domain analysis estimate. To see the second directly, write the complete frame identity for an arbitrary $u$ as

$$
(D^0-K)Fu=FQu+e[u].
$$

Its exterior row gives

$$
Eu=I^*\bigl[e_f[u]+(K_{ff}-C_I)F_fu+K_{f0}F_0u\bigr].
\tag{6}
$$

Each term has the three-halves weight by the all-form source estimate, the actual kernel lemma, and compact radial support of the core-to-exterior row. The diagonal $W_\alpha$ of that earlier notation is exactly zero at rank two; it is unrelated to the reconstruction operator $W$ in (4).

For the last line of (5), put $z=(1-II^*)F_fu$. The all-form compatible-range estimate gives $\|\langle b\rangle^{1/2}z\|\le C\|u\|_{D(Q)}$. The exact reconstruction is

$$
Wu=(1-F^*F)u+F_0^*F_0u+F_f^*z.
\tag{7}
$$

The discarded-vector moment, compact support of $F_0u$, and weighted gated synthesis prove the claim. This establishes (5) on the full physical form domain, not only on eigenvectors.

## Radial locality

The gates make the preceding estimates local enough to use on non-$L^2$ vectors. In every actual extraction or synthesis,

$$
r^2=b^2+|t|^2,\qquad |t|\le2.
\tag{8}
$$

Consequently $T$ and $E$ only connect a center radius $b$ with physical radii satisfying (8). Differentiation in $DT-TQ$ does not enlarge this support. A path through $JT$ only connects physical radii $r,r'$ with $|r^2-r'^2|\le4$. The identity part of $W$ is local as well. The constant Weyl reflection preserves these radii.

Let $A_R$ be a dyadic annulus of radius $R\gg R_0$, and let $\widetilde A_R$ be a fixed enlargement. Choose a smooth radial cutoff equal to one on every path contributing to $A_R$, supported in $\widetilde A_R$, and with derivative at most $C/R$. Applying (5) to that cutoff times $u$ gives

$$
\boxed{
\begin{aligned}
\|Eu\|_{A_R}&\le CR^{-3/2}\mathfrak g_R(u),\\
\|Wu\|_{A_R}&\le CR^{-1/2}\mathfrak g_R(u),\\
\|Tu\|_{H^1(A_R)}&\le C\mathfrak g_R(u),\\
\mathfrak g_R(u)&=
\|Qu\|_{\widetilde A_R}+\|u\|_{\widetilde A_R}.
\end{aligned}
}
\tag{9}
$$

The charge product rule bounds the cutoff cost by $CR^{-1}\|u\|_{\widetilde A_R}$. The finite enlargements have bounded overlap. There is no assumption that an arbitrary spectral projection preserves cone support in this argument.

For a locally physical vector $u$ with $u,Qu\in L^2_\gamma$, summing the squares in (9) defines the same maps distributionally and proves

$$
\boxed{
Eu\in L^2_{\gamma+3/2},\quad
Wu\in L^2_{\gamma+1/2},\quad
Tu\in H^1_\gamma,
}
\tag{10}
$$

with norms bounded by $C_\gamma(\|Qu\|_\gamma+\|u\|_\gamma)$. The maps $T,J$ themselves preserve every fixed radial weighted $L^2$ space and the two spaces in (1): combine radial locality with their unweighted boundedness on each enlarged annulus.

Local form membership used here has a direct physical justification. If $u,Qu$ are locally $L^2$, the ambient first-order charge is elliptic and its coefficients are bounded on a fixed physical ball. A compact physical cutoff of $u$ is in $H^1$ and in the canonical physical charge domain. Equivalently, the local form identity uses nonnegative quartic potential and a bounded Yukawa multiplier on that ball. Approximation in the compact charge graph norm justifies all cutoff applications of (5). No global kinetic moment is presumed.

## Free radiation input

For the free massless center charge in dimension nine, on a compact real interval $K\Subset\mathbb R\setminus\{0\}$,

$$
\sup_{q\in K,\ 0<|\epsilon|\le1}
\|(D-q-i\epsilon)^{-1}\|_{\mathcal B\to\mathcal B^*}
\le C_K.
\tag{11}
$$

Its outgoing and incoming boundary values are continuous between $L^2_t$ and $L^2_{-s}$ for $s,t>1/2$. Restricting to the constant-Weyl reducing subspace preserves these estimates. The endpoint spaces and free Dirac estimate are recorded in Sections 3 and 5 of Erdoğan--Goldberg--Green, [Limiting absorption principle and Strichartz estimates for Dirac operators in two and higher dimensions](https://arxiv.org/html/1706.05257), especially the paragraph following (5.2). Only the free assertion is used here; their short-range matrix-potential theorem is not applied to BFSS.

We will also use the following free zero-trace division fact:

$$
\boxed{
v=(D-q-i0)^{-1}h,\quad h\in L^2_\sigma,\quad
P_{\operatorname{sgn}q}(\omega)\widehat h(k\omega)=0
\ \Longrightarrow\ v\in L^2_{\sigma-1},
\quad k=\sqrt2|q|,
\quad \sigma>\tfrac12.
}
\tag{12}
$$

Here $P_\pm(\omega)=(1\pm\Gamma\cdot\omega)/2$ and the shell trace is the Sobolev trace. The same assertion holds for the incoming value. Constants may depend on $q$ in a compact set away from zero.

For completeness, (12) does not require interpolation of a trace-constrained source space. Near the free energy shell, flatten the normal variable to $t$. If $g\in H^\sigma$ and $g|_{t=0}=0$, Fourier transform in $(t,y)$ gives $\int\widehat g(\tau,\eta)\,d\tau=0$. The Fourier transform of $g/t$ is a primitive of $\widehat g$: use the integral from $\tau$ to infinity for $\tau>0$, and the negative integral from minus infinity to $\tau$ for $\tau<0$. Weighted Hardy gives, uniformly in $a\ge1$,

$$
\int_0^\infty(a^2+\tau^2)^{\sigma-1}
\left|\int_\tau^\infty G(s)\,ds\right|^2d\tau
\le C_\sigma
\int_0^\infty(a^2+s^2)^\sigma|G(s)|^2ds.
\tag{13}
$$

One proof integrates by parts with $A(\tau)=\int_0^\tau(a^2+s^2)^{\sigma-1}ds$ and uses
$A(\tau)^2/(a^2+\tau^2)^{\sigma-1}\le C_\sigma(a^2+\tau^2)^\sigma$, which holds when $\sigma>1/2$. Integrate also in $\eta$ with $a=\langle\eta\rangle$. This proves $\|g/t\|_{H^{\sigma-1}}\le C_\sigma\|g\|_{H^\sigma}$. Smooth shell coordinates and projectors preserve these local norms. Off the shell the inverse symbol is smooth and has order minus one. The delta-shell part of the outgoing inverse vanishes with the trace, proving (12).

## A priori estimate with the core

First let $u=(Q-z)^{-1}f$ for $f\in\mathcal B\subset L^2$, $\operatorname{Re}z\in K\Subset\mathbb R\setminus\{0\}$, $0<|\operatorname{Im}z|\le1$. It belongs to the actual charge domain. With $v=Tu$,

$$
(D-z)v=Tf+Eu,\qquad
u=Jv+Wu.
\tag{14}
$$

Since $v\in H^1\cap L^2$, the first equation is the actual free resolvent equation.

On a dyadic exterior annulus, $Qu=zu+f$ and (9) give

$$
\begin{aligned}
\|Eu\|_{A_R}&\le CR^{-1}\|u\|_{\mathcal B^*}
+CR^{-3/2}\|f\|_{\widetilde A_R},\\
R^{-1/2}\|Wu\|_{A_R}
&\le CR^{-1/2}\|u\|_{\mathcal B^*}
+CR^{-1}\|f\|_{\widetilde A_R}.
\end{aligned}
\tag{15}
$$

For $R_1\gg R_0$, dyadic summation yields

$$
\|\mathbf1_{b>R_1}Eu\|_{\mathcal B}
\le CR_1^{-1/2}\|u\|_{\mathcal B^*}
+C\|f\|_{\mathcal B}.
\tag{16}
$$

The exterior reconstruction defect has the same small factor in $\mathcal B^*$. Inside $R_1$, radial locality and a compact cutoff product rule bound the graph terms by $C_{R_1}(\|\chi_{R_1}'u\|+\|f\|_{\mathcal B})$, where $\chi_{R_1}'$ is one fixed slightly larger physical cutoff. In this display the prime labels the enlarged cutoff, rather than a derivative.

Use (11) in (14), then enlarge $R_1$ until the exterior factors can be absorbed. The result is

$$
\boxed{
\|u\|_{\mathcal B^*}
\le C_K\bigl(\|f\|_{\mathcal B}+\|\chi_*u\|\bigr),
}
\tag{17}
$$

for one fixed compact physical cutoff $\chi_*$. This step retains the core. It does not call the first-order error composed with a resolvent a compact operator.

## Physical current comparison

We next remove a possible outgoing kernel. Suppose

$$
(Q-q)u=0,\qquad
u\in L^2_{-s},\qquad \tfrac12<s<\tfrac34,
\qquad
Tu=(D-q-i0)^{-1}Eu.
\tag{18}
$$

All equations are physical distributions with local charge regularity. The incoming case is identical. Put $v=Tu$, $w=Wu$, so $u=Jv+w$. By (10),

$$
w\in L^2_{1/2-s},\qquad
h:=Eu\in L^2_{3/2-s},\qquad
v\in H^1_{-s}.
\tag{19}
$$

Choose a real radial cutoff $\vartheta_R=\vartheta(r/R)$, equal to one on the inner ball and zero outside a larger ball. The physical charge Green identity gives

$$
\langle u,i[Q,\vartheta_R]u\rangle=0.
\tag{20}
$$

This is a compactly supported weak identity. It requires neither an $L^2$ radiation solution nor an unbounded multiplier domain. The Clifford product rule gives $\|[Q,\vartheta_R]\|\le C/R$ on its transition annulus. Replacing $u$ by $Jv$ changes (20) by at most

$$
\frac C R\|u\|_{\widetilde A_R}\|w\|_{\widetilde A_R}
+\frac C R\|w\|_{\widetilde A_R}^2
=O(R^{2s-3/2})+O(R^{2s-2})=o(1).
\tag{21}
$$

The full current of the Gaussian synthesis has the same free leading symbol. More precisely, with $\vartheta_R^c=\vartheta(b/R)$,

$$
\left\|\mathbf1_{A_R}
\bigl(J^*i[Q,\vartheta_R]J-i[D,\vartheta_R^c]\bigr)v\right\|
\le C\left(R^{-5/2}\|v\|_{\widetilde A_R}
+R^{-3}\|\nabla v\|_{\widetilde A_R}\right).
\tag{22}
$$

Here is the additional kernel calculation behind (22). Insert the multiplier
$R^{-1}\vartheta'(r/R)\sigma_Q(dr)$ in the actual overlap kernel of the rank-two frame. At $t=0$, $\sigma_Q(dr)$ is the free radial Clifford symbol on the slow vacuum module. The Gaussian half-density identity makes the leading kernel the same $II^*$ as before; multiplication by $I^*$ and $I$ leaves exactly $i[D,\vartheta_R^c]$. The remaining normal Clifford symbol is $O(|t|/b)$, while the slow radial-symbol and cutoff changes are $O(|t|^2/b^2)$. Gaussian averaging $|t|\sim b^{-1/2}$ therefore bounds the amplitude error by $R^{-1}b^{-3/2}$. The actual slice translation is $O(|t|^2/b)$, whose Gaussian average is $O(b^{-2})$; the fundamental theorem of calculus gives the derivative term $R^{-1}b^{-2}\nabla v$. The finite angular collars, fixed gates, and constant Weyl matrices are exactly those of the established kernel lemma. This proves (22), including its uniform annular support.

Pair (22) with $v$. The third line of (9), applied locally to (18), bounds its right side by $O(R^{2s-5/2})$. Equations (20)--(22) consequently imply

$$
\lim_{R\to\infty}\langle v,i[D,\vartheta_R^c]v\rangle=0.
\tag{23}
$$

There is no need for a pointwise far-field expansion. Since $3/2-s>s$, $\langle h,v\rangle$ is absolutely defined. The free cutoff Green identity for $(D-q)v=h$ and (23) imply

$$
\operatorname{Im}\langle h,v\rangle=0.
\tag{24}
$$

For the outgoing free resolvent, its spectral formula reads, in unitary Fourier normalization,

$$
\operatorname{Im}\langle h,(D-q-i0)^{-1}h\rangle
=\pi\sqrt2\,k^8
\int_{S^8}\|P_{\operatorname{sgn}q}(\omega)
\widehat h(k\omega)\|^2\,d\omega,
\qquad k=\sqrt2|q|.
\tag{25}
$$

The trace is defined because $h\in L^2_{3/2-s}$ with exponent greater than $1/2$. The incoming formula has the opposite sign and the same nonnegative integral. Thus (24) forces the shell trace to vanish.

## Radiation uniqueness

Apply (12) first with $\sigma=3/2-s$. It gives

$$
v\in L^2_{1/2-s}.
$$

Using (19), $u=Jv+w$ has that same improved weight. The equation $Qu=qu$ lets (10) be applied again, now with $\gamma=1/2-s$. Hence

$$
Eu\in L^2_{2-s},\qquad Wu\in L^2_{1-s}.
$$

The source is the same $h$, with the same zero shell trace. A second application of (12), now with $\sigma=2-s\in(5/4,3/2)$, gives $v\in L^2_{1-s}$. Reconstruction proves

$$
\boxed{u\in L^2_{1-s}\subset L^2.}
\tag{26}
$$

Since $Qu=qu\in L^2$, the canonical maximal-domain characterization places $u$ in $D(Q)$. Thus every outgoing or incoming homogeneous solution of (18) is an actual physical $L^2$ charge eigenvector. The conclusion does not assume absence of embedded eigenvalues; it identifies precisely the permitted obstruction.

The half-weight reconstruction gain is enough because its cross-current error has exponent $2s-3/2<0$. Proving full square integrability of the discarded part before making the current comparison would have been an unnecessary extra premise.

## Point regularity

The same maps give a stronger regularity statement for the actual rank-two point spectrum:

$$
\boxed{
H\psi=\varepsilon\psi,\quad \varepsilon>0
\quad\Longrightarrow\quad
\langle r\rangle^p\psi\in L^2
\quad\hbox{for every finite }p\ge0.
}
\tag{26a}
$$

Here is the precise bootstrap. First take a charge eigenvector $Qu=qu$, $q\ne0$. If $u\in L^2_p$, the same is true of $Qu$, so (10) gives

$$
Eu\in L^2_{p+3/2},\qquad
Wu\in L^2_{p+1/2},\qquad
Tu\in H^1_p.
\tag{26b}
$$

The actual free equation $(D-q)Tu=Eu$ has an $L^2$ solution. In its Fourier representation the source therefore has zero trace on the relevant free energy shell: a nonzero trace divided by the normal shell variable would not be locally $L^2$. There is no $L^2$ homogeneous free solution supported on that shell. Thus this solution agrees with both free boundary values on its source. Apply (12) with $\sigma=p+3/2$ to obtain $Tu\in L^2_{p+1/2}$. Reconstruction now yields

$$
u\in L^2_p\quad\Longrightarrow\quad u\in L^2_{p+1/2}.
\tag{26c}
$$

Starting from $p=0$ and iterating proves every polynomial weight. The proof of (13) is valid for every $\sigma>1/2$; its constant depends on $\sigma$, so no interpolation across a changing trace condition is needed at higher weights. Cutoff approximation in the weighted local graph norm from (9) justifies each use of (10); there is no initial positive moment assumption.

For a Hamiltonian eigenvector, decompose it into the two actual charge eigenvectors $\psi_\pm=(\psi\pm\varepsilon^{-1/2}Q\psi)/2$ and apply the preceding result to each. Constants may depend on the weight and on the fixed nonzero energy. No exponential decay, uniform near-zero estimate at every weight, or absence of positive eigenvalues follows from this corollary.

**Schwartz corollary.** The unflattened ambient representative of every actual positive-energy $SU(2)$ eigenvector is a Schwartz function:

$$
\boxed{\psi\in\mathcal S(\mathbb R^{27};\mathcal F_2).}
\tag{26d}
$$

Here the finite-dimensional fermion module is retained and the function remains gauge invariant. First, its physical eigenvalue equation is also the ambient distributional equation

$$
\left[-\tfrac12\Delta_X+V(X)+\mathcal Y(X)-\varepsilon\right]\psi=0,
\tag{26e}
$$

with scalar quartic $V$ and matrix-valued linear Yukawa polynomial $\mathcal Y$. Indeed, for an arbitrary ambient compact smooth test $\phi$, its compact-group gauge average $\mathsf A\phi=\int U_g\phi\,dg$ is a compact smooth physical test. Gauge equivariance of the differential expression and invariance of $\psi$ imply

$$
\langle\psi,(H_{\rm amb}-\varepsilon)\phi\rangle
=\langle\psi,(H_{\rm amb}-\varepsilon)\mathsf A\phi\rangle=0.
\tag{26f}
$$

Thus no restriction to gauge-invariant tests remains in the ambient PDE.

Interior elliptic regularity for its scalar Laplacian first gives smoothness. On a ball of fixed radius around $x$, every coefficient derivative of $V+\mathcal Y-\varepsilon$ is bounded by a fixed polynomial in $\langle x\rangle$. Iterating the ordinary interior estimate on nested balls between radii one and two therefore gives, for each integer $k\ge0$, finite constants $C_k,M_k$ such that

$$
\|\psi\|_{H^k(B(x,1))}
\le C_k\langle x\rangle^{M_k}
\|\psi\|_{L^2(B(x,2))}.
\tag{26g}
$$

One can obtain (26g) directly by using
$\|\psi\|_{H^{k+2}(B_1)}\le C_k(\|(V+\mathcal Y-\varepsilon)\psi\|_{H^k(B_{3/2})}+\|\psi\|_{L^2(B_{3/2})})$ and induction with slightly larger intermediate balls. The matrix fiber is finite, and coefficient derivatives have polynomial growth, so only the exponent $M_k$ and constant change at each step.

Sum (26g) over a uniform ball cover with bounded overlap. The all-polynomial $L^2$ moments in (26a) imply

$$
\|\langle X\rangle^p\partial^\alpha\psi\|_2<\infty
\quad\hbox{for every }p\ge0\hbox{ and every multi-index }\alpha.
\tag{26h}
$$

Local Sobolev embedding at any derivative order greater than $27/2$ then bounds every Schwartz seminorm $\sup_X\langle X\rangle^p|\partial^\alpha\psi(X)|$. This proves (26d). Constants depend on the fixed rank, energy, weight, and derivative order; the conclusion concerns the ambient representative rather than a potentially singular gauge-slice trivialization.

## Compact-core removal

Let $K\Subset\mathbb R\setminus(\{0\}\cup\sigma_{\mathrm p}(Q))$. If the charge analogue of (2) failed, choose resolvent solutions

$$
(Q-z_n)u_n=f_n,\qquad
\|u_n\|_{\mathcal B^*}=1,\qquad
\|f_n\|_{\mathcal B}\longrightarrow0.
\tag{27}
$$

After taking a subsequence, $z_n\to q\in K$ from one half-plane. The imaginary parts must tend to zero: otherwise the ordinary $L^2$ resolvent estimate and $\mathcal B\subset L^2\subset\mathcal B^*$ already give a uniform bound.

Estimate (17) forces nonvanishing mass in one fixed physical ball. On every fixed ball, the charge product rule bounds the compactly cut off graph norm of $u_n$. The quartic term is nonnegative and the Yukawa multiplier is bounded there, so these cutoffs have bounded ambient $H^1$ norm. Rellich compactness, including the finite fermion module and closed gauge-invariant subspace, gives a subsequence converging strongly in local physical $L^2$ to a nonzero $u$.

The limit satisfies $Qu=qu$ and belongs to $\mathcal B^*$ by the annular lower semicontinuity of norms. Moreover the local convergence is in the compact charge graph norm: for a fixed cutoff $\chi$,

$$
Q\chi(u_n-u)
=\chi(z_nu_n-qu+f_n)+[Q,\chi](u_n-u)\longrightarrow0.
\tag{28}
$$

Therefore the localized rows in (9) give $Eu_n\to Eu$ strongly on every center ball. Equation (15) gives a uniform tail in $L^2_t$ for every $t<1$, since $\|Eu_n\|_{A_R}\le CR^{-1}+CR^{-2}\|f_n\|_{\mathcal B}$. It follows that

$$
Eu_n\longrightarrow Eu\quad\hbox{in }L^2_t,
\qquad \tfrac12<t<1.
\tag{29}
$$

The free resolvent identity in (14), the free weighted boundary continuity, and $\|(D-z_n)^{-1}Tf_n\|_{\mathcal B^*}\to0$ identify the limit as

$$
Tu=(D-q\mp i0)^{-1}Eu.
\tag{30}
$$

In particular $u\in L^2_{-s}$ for every $s>1/2$ and satisfies the radiation condition in (18). Radiation uniqueness turns this nonzero limit into a charge eigenvector at $q$, contrary to $q\in K$. This proves the uniform endpoint charge resolvent estimate.

This proof uses compactness of actual locally controlled solution sequences. An unrestricted first-order error times an order-minus-one resolvent can have local order zero, so that operator was not declared compact without justification.

For completeness, the ordinary weighted boundary continuity follows from the same compactness argument. A bounded family of weighted sources in $L^2_s$, $s>1/2$, gives uniformly bounded $\mathcal B^*$ solutions. On a fixed ball they have a bounded $H^1$ norm; outside the ball their $L^2_{-s}$ tail is uniformly small by summing $R^{1-2s}$. Thus the doubly weighted resolvents are collectively compact on $L^2$. Every convergent spectral sequence has a unique radiation limit, by (26). This gives strong convergence for each fixed source. Apply the same argument to the adjoints in the opposite half-plane; collective compactness and strong convergence of the adjoints give operator-norm convergence. This assertion concerns the weighted Hilbert spaces, not the endpoint pair in (1).

Finally,

$$
(H-z)^{-1}
=\frac1{2\sqrt z}
\left[(Q-\sqrt z)^{-1}-(Q+\sqrt z)^{-1}\right].
\tag{31}
$$

The square root branches in the two charge resolvents approach opposite half-planes. Charge point energies in the two compact intervals are exactly the square roots, with allowed signs, of Hamiltonian point energies there. Equation (31) proves the unreduced statement on intervals avoiding the point spectrum. The following finite-dimensional removal gives the full reduced statement (2).

## Reduced resolvent

Fix $I,I_*,P_*$ as in (1a). Choose an orthonormal basis $\phi_1,\ldots,\phi_M$ of $\operatorname{ran}P_*$. Every $\phi_a$ is Schwartz by (26d). The pairing of $\phi_a$ with any $u\in\mathcal B^*$ is absolutely defined, since

$$
|\langle\phi_a,u\rangle|
\le\sum_j\|\phi_a\|_{A_j}\|u\|_{A_j}
\le\|\phi_a\|_{\mathcal B}\|u\|_{\mathcal B^*}.
\tag{31a}
$$

Consequently the usual finite-rank formula extends to

$$
\boxed{
\|P_*u\|_{\mathcal B}
\le\left(\sum_{a=1}^M\|\phi_a\|_{\mathcal B}^2\right)
\|u\|_{\mathcal B^*}.
}
\tag{31b}
$$

In particular $1-P_*$ preserves $\mathcal B$, and $P_*$ is bounded between any two fixed polynomially weighted $L^2$ spaces. These assertions concern this finite energy-local projection, not an unrestricted infinite point projection.

For the charge proof take compact intervals around $+\sqrt I$ and $-\sqrt I$, contained in $\{q:q^2\in\operatorname{int}I_*\}$. The projection $P_*$ commutes with $Q$ because it is a spectral projection of $H=Q^2$ and preserves every full $H$ eigenspace. Consider

$$
u=(Q-z)^{-1}(1-P_*)f.
\tag{31c}
$$

Then $P_*u=0$ and $(Q-z)u=(1-P_*)f$, with a source in $\mathcal B$ by (31b). The estimates through (17) apply to this actual source. Suppose the corresponding uniform reduced charge bound failed. Normalize as in (27), with $\|f_n\|_{\mathcal B}\to0$ and $\|u_n\|_{\mathcal B^*}=1$. The source $(1-P_*)f_n$ tends to zero in $\mathcal B$. Therefore the same compact-core argument produces a nonzero local limit $u$, satisfying the homogeneous charge equation and the outgoing or incoming condition. Radiation uniqueness again places it in $\ker(Q-q)$.

Orthogonality to $P_*$ survives this limiting procedure. On a fixed ball, $u_n\to u$ strongly in $L^2$. On its exterior, (31a) applied to the tail of $\phi_a$ bounds the pairing uniformly by its tail $\mathcal B$ norm, which tends to zero. Hence

$$
\langle\phi_a,u\rangle
=\lim_{n\to\infty}\langle\phi_a,u_n\rangle=0,
\qquad a=1,\ldots,M.
\tag{31d}
$$

But $q^2\in I_*$ implies $\ker(Q-q)\subset\operatorname{ran}P_*$. Thus $u$ is both in that eigenspace and orthogonal to it, a contradiction. This proves the reduced charge bound even when $q$ itself is a point energy. Applying (31) with $1-P_*$ proves the first term of (2).

The weighted boundary-continuity argument also persists. Sources remain in each required weighted space under $1-P_*$; subsequential limits retain $P_*u=0$ by (31d). The difference of two radiation limits is therefore a homogeneous eigenvector orthogonal to its full eigenspace, so the limit is unique. The same local compactness and strong-adjoint argument gives operator-norm boundary continuity in the weighted Hilbert spaces.

There is no need to assume that the global continuous projection preserves $\mathcal B$. Put $P_{\mathrm{out}}=P_{\mathrm{pp}}(H)-P_*$. For $\operatorname{Re}z\in I$, spectral calculus gives

$$
\begin{aligned}
(H-z)^{-1}P_c
&=(H-z)^{-1}(1-P_*)-(H-z)^{-1}P_{\mathrm{out}},\\
\|(H-z)^{-1}P_{\mathrm{out}}\|_{L^2\to L^2}
&\le\operatorname{dist}(I,[0,\infty)\setminus I_*)^{-1}.
\end{aligned}
\tag{31e}
$$

The distance is strictly positive. The second operator is analytic across a neighborhood of $I$, even if $P_{\mathrm{out}}$ has infinite rank or includes the zero eigenspace. The embeddings $\mathcal B\subset L^2\subset\mathcal B^*$ prove the second term of (2), and the corresponding weighted embeddings preserve its boundary continuity. This distinguishes the energy-local finite-rank argument from an unproved global weighted bound for $P_c$.

## Local smoothing

For a multiplier supported in $r\le LR$, dyadic Cauchy--Schwarz gives

$$
\|\chi_R f\|_{\mathcal B}\le C_LR^{1/2}\|f\|,
\qquad
\|\chi_R u\|\le C_LR^{1/2}\|u\|_{\mathcal B^*}.
\tag{32}
$$

Combining (32) with the reduced estimate (2) proves the first line of (3), with either $P_c$ or $1-P_*$. The imaginary boundary value bounds the compressed continuous spectral density by $C_{I,L}R$. Plancherel in the spectral variable, or equivalently the usual smooth-operator $TT^*$ argument, gives the second line of (3) after inserting $g$. Explicitly the operator-valued density bound for $\chi_R g(H)P_c\,dE_H(\lambda)\,P_cg(H)\chi_R$ yields the time integral bound, with an absolute Fourier-normalization factor. Since $g$ is supported in $I\subset I_*$,

$$
g(H)P_c=g(H)(1-P_*).
\tag{32a}
$$

Thus this is also the smoothing statement with the finite energy-local projection. This step needs neither a scattering completeness theorem nor a bound on an unbounded dilation.

Reduced weighted limiting absorption makes the continuous spectral measure absolutely continuous on every compact $I\Subset(0,\infty)$, including through the removed point energies. A singular continuous measure cannot be supported on the remaining singleton zero. This proves the continuous-spectrum assertion stated above.

## Child form-dual uncertainty

Let $h=H_2$ act on an actual child variable $y$. Let

$$
\mathcal H_c=L^2(\mathbb R^9_c)\otimes\mathcal H_2,
\qquad \mathcal H=K_c+h,
\qquad K_c=-\Delta_c/2.
\tag{33}
$$

Fix any $\varepsilon>0$, including a child point energy, and choose $0<\eta<1/8$. Take positive compact intervals $I\subset\operatorname{int}I_*$ around $\varepsilon$ and a real cutoff $0\le g\le1$ supported in $I$, equal to one on $[(1-2\eta)\varepsilon,(1+2\eta)\varepsilon]$. Let $P_*$ be the finite projection (1a) for the child $h$, acting as the identity in the center factor. Suppose

$$
\mathbf1_{[0,\eta\varepsilon]}(K_c)u=u,
\qquad \chi_R(y)u=u,
\qquad
\mathfrak r(u)=
\|(\mathcal H+\varepsilon)^{-1/2}(\mathcal H-\varepsilon)u\|<\infty.
\tag{34}
$$

The last norm is the canonical energy-scaled form-dual norm. The cutoff equals one on the stipulated child support and is supported in a slightly larger ball of radius $LR$. Spectral calculus gives

$$
\begin{aligned}
\|(1-g(h))u\|&\le C_{\eta,\varepsilon}\mathfrak r(u),\\
\|(e^{-it\mathcal H}-e^{-it\varepsilon})u\|
&\le\bigl(t\sqrt{2\varepsilon}+\sqrt{2t}\bigr)\mathfrak r(u).
\end{aligned}
\tag{35}
$$

The first estimate uses the actual spectral separation outside $g$ together with the low-center-energy restriction. The second is the pointwise spectral inequality already used in [Root cone and internal propagation](root-threshold-propagation.md#form-dual-uncertainty).

Since the center unitary commutes with every child operator, the reduced smoothing estimate (3) tensors with the center without changing its constant:

$$
\int_0^\infty
\|\chi_Re^{-it\mathcal H}g(h)(1-P_*)u\|^2dt
\le C_{\varepsilon,\eta,L,I_*}R\|u\|^2.
\tag{36}
$$

On the other hand, (34)--(35) and unitarity on the point component give the lower bound

$$
\|\chi_Re^{-it\mathcal H}g(h)(1-P_*)u\|
\ge\|u\|-\|P_*u\|-
\bigl(C_{\eta,\varepsilon}+t\sqrt{2\varepsilon}+\sqrt{2t}\bigr)
\mathfrak r(u).
\tag{37}
$$

The estimate is applied to the original spatially localized $u$; the projected vector $(1-P_*)u$ need not have that support. Denote the smoothing constant in (36) by $S$. Apply the time $L^2$ triangle inequality to (37) on $[0,TR]$ and use (36). It gives

$$
\left(1-\sqrt{S/T}\right)\|u\|
\le\|P_*u\|+
\left(C_{\eta,\varepsilon}
+\sqrt{2\varepsilon/3}\,TR+\sqrt{TR}\right)\mathfrak r(u).
\tag{37a}
$$

Choose $T\ge4S$, fixed independently of $R$. Since $R\ge1$, the bracket is at most $C_{\varepsilon,\eta,L,I_*}R$. Therefore

$$
\boxed{
\begin{aligned}
\|u\|&\le2\|P_*u\|+C_{\varepsilon,\eta,L,I_*}R\mathfrak r(u),\\
P_*u=0\quad&\Longrightarrow\quad
\mathfrak r(u)\ge c_{\varepsilon,\eta,L,I_*}R^{-1}\|u\|.
\end{aligned}
}
\tag{38}
$$

Equivalently the first line gives a lower bound $cR^{-1}(\|u\|-2\|P_*u\|)_+$ for the residual. If an actual canonical product charge satisfies $\mathcal D^2=\mathcal H$ and the coefficient belongs to the paired equation with sources $s_0,s_1$, its form-dual residual is at most $(\|s_0\|^2+\|s_1\|^2)^{1/2}$. Thus (38) is directly useful without differentiating either source, including at an actual child point energy when the stipulated point component is absent.

The Schwartz point projection gives a stronger version with its localization tail made explicit. Set $v=(1-P_*)u$ and

$$
\delta_R(u)=\|(1-\chi_R)P_*u\|.
\tag{38a}
$$

The original support condition gives the exact relation $(1-\chi_R)v=-(1-\chi_R)P_*u$. Since $P_*$ commutes with $\mathcal H$ and $K_c$, $v$ remains in the low-center sector and $\mathfrak r(v)\le\mathfrak r(u)$. Apply (35)--(37a) to $v$, replacing the initial localization identity by $\|\chi_Rv\|\ge\|v\|-\delta_R(u)$, and use the smoothing bound with right side $SR\|v\|^2$. This yields

$$
\boxed{
\mathfrak r(u)\ge\frac cR
\bigl(\|(1-P_*)u\|-2\delta_R(u)\bigr)_+.
}
\tag{38b}
$$

For the usual radial cutoff equal to one on $|y|\le L_0R$ and supported in $|y|\le LR$, with $0<L_0<L$ fixed, its Schwartz basis gives, for every fixed $m\ge0$,

$$
\delta_R(u)\le C_mR^{-m}\|P_*u\|.
\tag{38c}
$$

Consequently (38b) also implies

$$
\mathfrak r(u)\ge\frac cR
\left(\sqrt{\|u\|^2-\|P_*u\|^2}
-2C_mR^{-m}\|P_*u\|\right)_+
\ge\frac cR
\left(\|u\|-(1+2C_mR^{-m})\|P_*u\|\right)_+.
\tag{38d}
$$

All projections in these formulas are the exact finite energy-local child projection, tensored with the center identity. The constants include the fixed removed eigenspaces and their Schwartz seminorms.

The assumptions in (34), and the optional orthogonality condition in (38), concern the vector being estimated before any new spatial localization. An internal spectral projection need not preserve spatial support; multiplication by a child cutoff can also destroy $P_*u=0$. Neither preservation is asserted. The energy filter and finite projection are inserted inside the time evolution, while the original supported vector is compared with them using its actual residual and its explicit point component or localization tail.

## Remaining scope

The theorem supplies actual continuum propagation for the first interacting child rank throughout every compact positive-energy interval, with the point spectrum removed exactly. It proves the linear-radius uncertainty conclusion directly from smoothing, without claiming a common single return time at which a local-to-local operator norm is less than one.

It still does not prove the global first-moment statement for a higher-rank coefficient. Center-annulus localization introduces the critical $R^{-1}$ source described in the root-threshold note; a coherent global propagation or comparison argument must handle that source. Different higher-rank forests also retain the cross-forest identification issue.

At a positive child point energy the full resolvent still has its actual pole. The reduced theorem removes that finite point projection, and the uncertainty bound retains its norm when it is present. Zero and the large-rank limit remain outside the quantitative scope. No positive BFSS eigenstate has been constructed or excluded by this note, and the finite-mass accumulation question remains open.
