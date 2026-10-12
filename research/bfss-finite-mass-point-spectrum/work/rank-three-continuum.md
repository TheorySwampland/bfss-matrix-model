# Rank-three continuum

The twentieth-batch [point-decay theorem](rank-three-point-decay.md) supplies every physical norm weight below $5/2$ for actual positive SU(3) eigenvectors, including internal thresholds. The separate [conjugate construction](rank-three-conjugate.md) gives ordinary energy-filtered compatibility graphs, actual product-filter comparison, and a self-adjoint physical candidate. Its principal commutator regularity and strict estimate remain open, so neither continuation asserts a physical SU(3) LAP.

## Status

The actual physical $SU(3)$ reduced limiting-absorption principle through a positive $SU(2)$ point threshold is not proved in this note. In particular, the first eigenstate moment and finite point multiplicity from [Coupled channel propagation](coupled-channel-propagation.md) are not used as a substitute for a resolvent estimate. This nineteenth-batch derivation establishes the following inputs and identifies the remaining coupled radiation problem.

* A child point channel has a uniformly bounded threshold resolvent at symmetric weight one. Its boundary values are norm continuous through the threshold at every larger weight. A spatial observation of radius $L$ has threshold cost exactly proportional to $L^2$, so a uniform linear cost is impossible for this channel.
* The actual continuous $SU(2)$ child product has a positive-total-energy endpoint estimate with linear local cost. This follows from the already proved physical child endpoint LAP and free center propagation; it does not require a uniform child zero-energy endpoint estimate.
* The physical compact-complement calculation extends to non-square-integrable forced $SU(3)$ charge solutions. It gives the intrinsic source weight $5/2-s$, discard weight $3/2-s$, and the actual canonical root equation with its complete forcing. The external source keeps its own weight.
* Projection onto an actual positive child eigenspace removes the weak far-tube forcing by the child's Schwartz tail. At its threshold this actual projected equation gains one half-power of radius, with zero limiting flux, before any claim that the full physical solution is square integrable.
* The actual rank-two reconstruction has an additional half-weight charge graph on energy-filtered vectors. This is an input for a degree-two Graf construction on general spectral vectors. Self-adjointness and the required commutator regularity of the eventual rank-three conjugate operator must still be proved.

Constants below are at fixed ranks two and three and on fixed bounded spectral sets. No estimate is asserted uniformly in rank or as the parent energy tends to zero. The model-channel calculation was contributed by the `core_rank` subagent; the threshold-row and flux argument was developed with `three_center_normal`. These are new derivations using the accepted earlier frame estimates, without an independent review of those estimates.

## Point channel

Let $K=-\Delta_c/2$ on $\mathbb R^9$, and write $L^2_a(c)=\{u:\langle c\rangle^a u\in L^2\}$. At a child point energy $\nu$, the Hamiltonian channel is $\nu+K$, with the finite-dimensional actual child eigenspace as an ancillary factor. For bounded $e=z-\nu$, the free boundary resolvent obeys

$$
\boxed{
\sup_{e}\|(K-e)^{-1}\|_{L^2_1\to L^2_{-1}}<\infty.
}
\tag{1}
$$

The supremum includes nonreal parameters and both real boundary values. It is local in the upper bound on $|e|$ and includes $e=0$, interpreted as the weighted Newton inverse. For $1<\sigma<2$,

$$
\boxed{
\|(K-e)^{-1}-K^{-1}\|_{L^2_\sigma\to L^2_{-\sigma}}
\le C_\sigma |e|^{\sigma-1}.
}
\tag{2}
$$

Consequently every $\sigma>1$ gives operator-norm continuity through zero, by weighted embeddings if $\sigma\ge2$. At the endpoint in (1), norm continuity is false.

Here is a free Fourier proof retaining the shrinking shell. Put $k=|e|^{1/2}$. On $|p|\lesssim k$, rescale $p=k\xi$. The unit-shell Cauchy-transform form is bounded on $H^\sigma_\xi\times H^\sigma_\xi$ for $\sigma>1/2$, uniformly for the rescaled spectral parameter on the compact unit semicircles. The Fourier Hardy inequality and the fixed-cutoff map $\dot H^\sigma\to H^\sigma$ are valid for $0<\sigma<9/2$, as used in [Child zero resolvent](child-zero-resolvent.md#free-threshold-estimate). Scaling two inputs and an order-minus-two multiplier gives $k^{2\sigma-2}$. This is bounded at $\sigma=1$, and it is the right side of (2) at $1<\sigma<2$. The subtracted Newton multiplier has the same low-frequency estimate. On $|p|\ge Ck$,

$$
\left|\frac1{|p|^2/2-e}-\frac2{|p|^2}\right|
\le C|e||p|^{-4}
\le C|e|^{\sigma-1}|p|^{-2\sigma}.
\tag{3}
$$

The same Fourier Hardy inequality bounds the associated bilinear form. Without subtraction, $C|p|^{-2}$ proves the high-frequency part of (1).

The weight in (1) is sharp among symmetric polynomial weights. Choose smooth nonzero test functions on an annulus of radius $L$ and dilate both inputs. Their weighted Newton form, divided by the two $L^2_\sigma$ norms, is proportional to $L^{2-2\sigma}$. Thus no uniform zero-energy estimate exists when $\sigma<1$. The same dilation with $e=-L^{-2}$ makes the difference in (2) bounded below at $\sigma=1$, proving the failure of endpoint norm continuity.

If $\chi_L(c)=\chi(c/L)$ for a nonzero fixed compact cutoff, exact homogeneity gives

$$
\boxed{
\|\chi_LK^{-1}\chi_L\|
=L^2\|\chi K^{-1}\chi\|.
}
\tag{4}
$$

The constant is finite by (1) and strictly positive for a nonzero real nonnegative cutoff. More generally the upper bound is $CL^2$ for cutoffs supported in $|c|\le CL$. At positive $e$, combine this with the usual positive-energy free endpoint estimate and scaling to obtain

$$
\|\chi_L(K-e\mp i0)^{-1}\chi_L\|
\le C\min\{L^2,L/\sqrt e\}.
\tag{5}
$$

The second expression becomes useful when $L\sqrt e\gtrsim1$. Equations (4)--(5) concern the channel resolvent. They must not be replaced by a linear bound uniform through $e=0$.

The corresponding charge is genuinely graded. On the child eigenspace let $M_\nu=Q_2|_{\operatorname{ran}P_\nu}$ and $\Gamma_2$ be child parity. Then

$$
D_\nu=M_\nu+\Gamma_2D_c,
\qquad M_\nu^2=\nu,
\qquad\{M_\nu,\Gamma_2\}=0,
\qquad D_\nu^2=\nu+K.
\tag{6}
$$

Both signs of the child charge occur. Substituting the scalar $+\sqrt\nu$ for $M_\nu$ would destroy (6). For $m=\sqrt\nu>0$ and $P_+=(1+M_\nu/m)/2$, the threshold inverse at $q=m$ is

$$
(D_\nu-m)^{-1}_{\mathrm{thr}}
=2mP_+K^{-1}+\Gamma_2D_cK^{-1}.
\tag{7}
$$

The resonant spinor component therefore has the order-minus-two singularity, despite using a first-order charge equation. At $q=-m$ the corresponding component is $P_-=(1-M_\nu/m)/2$.

## Continuous child product

Let $h=H_2$ be the actual physical child Hamiltonian, and use its full continuous projection $P_c^{(2)}$ on the ambient child Hilbert space. Define

$$
R_{\mathrm{prod},c}(z)
=(h\otimes1+1\otimes K-z)^{-1}(P_c^{(2)}\otimes1).
\tag{8}
$$

This notation avoids treating $hP_c^{(2)}$ as a new Hamiltonian on the full child space, which would manufacture spurious zero modes on the removed point subspace.

For the total radius $\Omega=(1+r_x^2+|c|^2)^{1/2}$, define the dyadic spaces

$$
\|f\|_{\mathcal B_\Omega}
=\sum_{j\ge0}2^{j/2}\|f\|_{\{2^j\le\Omega<2^{j+1}\}},
\qquad
\|u\|_{\mathcal B_\Omega^*}
=\sup_{j\ge0}2^{-j/2}\|u\|_{\{2^j\le\Omega<2^{j+1}\}}.
\tag{9}
$$

Fix $I=[a,b]\Subset(0,\infty)$. Then

$$
\boxed{
\sup_{\lambda\in I,\,0<|\eta|\le1}
\|R_{\mathrm{prod},c}(\lambda+i\eta)\|_{\mathcal B_\Omega\to\mathcal B_\Omega^*}
<\infty.
}
\tag{10}
$$

Its boundary values are norm continuous as maps $L^2_\sigma(\Omega)\to L^2_{-\sigma}(\Omega)$ for every $\sigma>1/2$. In particular,

$$
\boxed{
\sup_{\lambda\in I}
\|\chi_LR_{\mathrm{prod},c}(\lambda\pm i0)\chi_L\|
\le C_I L
}
\tag{11}
$$

for $0\le\chi_L\le1$ supported in $\Omega\le CL$.

To prove this, choose a smooth center kinetic cutoff $\vartheta(K)$ equal to one on $K\le a/4$ and zero on $K\ge a/2$. On the low-center part, Fourier transform in $c$. The child parameter has real part in $[a/2,b]$, so the actual physical endpoint reduced LAP of [Child continuum propagation](child-continuum-propagation.md#result) applies uniformly, with an ancillary $L^2_c$ factor. On the high-center part, use the spectral resolution of $h$. The center multiplier is

$$
(K-(z-\mu))^{-1}(1-\vartheta(K)),\qquad\mu\ge0.
\tag{12}
$$

If $\operatorname{Re}(z-\mu)\le a/8$, it has a fixed $L^2$ spectral gap on this cutoff. Otherwise use the positive-energy free center endpoint estimate. The smooth cutoff $\vartheta(K)$ is a Schwartz convolution operator and preserves the center endpoint spaces. These bounds are uniform in $\mu$. Direct integration and Minkowski's inequality give the child-coordinate and center-coordinate endpoint estimates, respectively.

The total-radius endpoint norm maps into either coordinate endpoint norm with the other coordinate as an ancillary Hilbert factor. On one total-radius shell of size $R$, sum coordinate shells $Y\le CR$ and apply Cauchy--Schwarz with $\sum_{Y\le CR}Y\le C'R$. This proves the input embedding; its dual gives the output embedding. It yields (10). Weighted boundary continuity follows from the same fixed kinetic split and the corresponding child and free weighted norm continuity; a spectral projection is not assumed to preserve physical weights. Finally, each multiplication by $\chi_L$ costs at most $C\sqrt L$ between $L^2$ and the appropriate endpoint space, proving (11).

Thus a continuous child energy equal to the parent energy does not itself cause the point-channel $L^2$ cost. The finite child point channel in (4) is the reason that a single linear local bound for the full binary product cannot be used through an internal point threshold.

## Actual weighted forced source

The next statement concerns the physical rank-three operator, before any radiation or Fredholm conclusion. Fix a bounded complex charge neighborhood and $0\le s<5/4$. Let

$$
(Q_3-z)u=g,
\qquad
U_s=\|\Omega^{-s}u\|,
\qquad G_s=\|\Omega^{1-s}g\|,
\qquad M_s=U_s+G_s<\infty,
\tag{13}
$$

where the equation holds on the local maximal charge domain. Nonreal physical resolvent vectors are included. The same conclusion applies to a distributional weighted solution by the cutoff and closedness argument below. Here $\Omega=\langle r\rangle$ is the physical rank-three radius. The frame radius is fixed large enough that all compact fast-complement gaps dominate the bounded spectral neighborhood.

Use the actual complete root frame $F$, its adjoint $S$, the retained bounded diagonal, and the exact geometric connection. Write $\widehat D$ for this corrected coefficient charge and

$$
E=\widehat D F-FQ_3,
\qquad d[u]\text{ for the complete discarded frame vector}.
\tag{14}
$$

With the usual coefficient radius $B$ on an exterior component and the physical radius on the core,

$$
\boxed{
\|B^{5/2-s}Eu\|
+\|\Omega^{3/2-s}d[u]\|
+\|\Omega^{3/2-s}(u-SFu)\|
\le C_sM_s.
}
\tag{15}
$$

The exact equation is

$$
(\widehat D-z)Fu=Fg+Eu.
\tag{16}
$$

Only the intrinsic term $Eu$ has received the weight in (15). The source $Fg$ retains the weighted norm supplied by $g$; in particular, (13) gives its weight $1-s$, not $5/2-s$.

Here is the required weighted extension of the compact-complement proof. The exact weak equation is

$$
q_H(\phi,u)-z^2\langle\phi,u\rangle
=\langle Q_3\phi,g\rangle+z\langle\phi,g\rangle.
\tag{17}
$$

No $Q_3g$ is taken. The product rule for $\Omega^{-s}u$, followed by the physical Yukawa lower bound, gives

$$
\|\Omega^{-s}u\|_{D(Q_3)}\le C_sM_s,
\qquad
\int\Omega^{-2s-1}(|\nabla u|^2+V|u|^2)\le C_sM_s^2.
\tag{18}
$$

The first norm means the graph norm of the weighted vector. On the fast tail, insert $\Omega^{-s}\Omega_T^{1/2}a_j\vartheta(t_j)$ into the scalar form identity. The potential there dominates $c\Omega^2$, the bounded spectral parameter, and the linear Yukawa loss. The forcing in (17) is estimated by the first-order product rule, at cost $G_s$. This proves the full removed-tail norm with weight $3/2-s$ and the tail charge graph with weight $1/2-s$. Root, radial, band, and fast-gate source terms have the same weighted divergence budgets as the unweighted forced proof. Fast-gate derivatives are paid on the controlled tail, not by differentiating $g$.

On a compact normalized fast line, put $u_j=J_h\eta_j+v_j$, with $Q_hv_j=v_j$. Test the restricted form using bounded truncations of $m^2v_j$, where $m(B)=B^{1-s}$. The gap controls $B^{1/2}mv_j$. The retained mixed column now obeys

$$
\|B^{1-s}\mathfrak B_h\eta\|
\le C_s\left[
\|B^{-s-1/2}\delta_b\eta\|
+\|B^{-s}\eta\|
+\|B^{-s-1/2}\nabla_b\eta\|
\right]
\le C_sM_s.
\tag{19}
$$

The curvature term is present at rank three. Its square is the actual weighted curvature budget $\int B^{-2s-1}\delta_b^2|\eta|^2$, controlled by (18) and the accepted all-form extraction estimate. Thus the rank-two proof is not being reused by pretending the common fast column vanishes. The complementary row has the same curvature term as in [Eigenstate fast source, equation (24)](eigenstate-fast-source.md#weighted-normal-column), and its weighted pairing is bounded by $CR^{-1/2}q_H[mv]^{1/2}$. The direct source term costs $\|B^{1-s}g\|q_H[mv]^{1/2}$. Scalar IMS errors cost $C\|B^{-s}v\|^2$.

Absorption, Fatou, and closedness therefore give

$$
\boxed{
\sum_j\left[
q_{H,j}[B_j^{1-s}v_j]
+\|B_j^{3/2-s}v_j\|^2
+\|B_j^{1-s}\nabla_bv_j\|^2
+\|B_j^{1-s}\delta_{b,j}v_j\|^2
\right]\le C_sM_s^2.
}
\tag{20}
$$

The transition has the same full fast gap and is handled without a retained line. The transfer from the compact line to the actual Gaussian uses its existing arbitrary-order tail bounds. The normal row then has weight $5/2-s$: its static term uses $B^{3/2-s}v$, its derivative term uses $B^{1-s}\nabla_bv$, and its common-fast term uses $B^{1-s}\delta_bv$. The geometric discarded-vector term has one more inverse radius and uses the full discard already proved. This establishes (15), including the core. It is the weighted version of [Forced child fast source](forced-child-fast-source.md), with its weak forcing estimated in (17), rather than an extrapolation from an eigenstate statement.

For a weighted local solution in (13), take a physical radial cutoff $u_R=\chi(r/R)u$. Its extra charge forcing satisfies

$$
\|\Omega^{1-s}[Q_3,\chi(r/R)]u\|
\le C\|\Omega^{-s}u\|_{\{R\lesssim r\lesssim2R\}}
\longrightarrow0.
\tag{21}
$$

Apply the bounded-cutoff estimates and pass through the closed weighted forms. This also justifies all weighted domain statements made above.

## Actual canonical root

For one close-pair grouping use the complete scalar column $\mathsf V$ and its exact connection $C_{\mathsf V}$. Define $u_i=\mathsf V^*\eta_f$ before imposing a genuine near/far cutoff. The same algebra as in [Scalar frame graph](scalar-frame-graph.md#exact-defect-equation) gives

$$
(D_i-z)u_i=f_i,
\qquad D_i=Q_2+\Pi_2D_c,
\qquad D_i^2=H_2-\tfrac12\Delta_c.
\tag{22}
$$

The complete right side separates as

$$
\begin{aligned}
f_i&=\mathsf V^*F_fg+f_{i,\mathrm{int}},\\
f_{i,\mathrm{int}}
&=\mathsf V^*E_fu
+\mathsf V^*(K_{ff}-C_{\mathsf V}-\widetilde W_f)\eta_f
+\mathsf V^*K_{f0}\eta_0.
\end{aligned}
\tag{23}
$$

All maps are the actual physical ones. In particular the core row and the exact common diagonal are retained. The global correction is of order $\Omega^{-1}$. On a fixed smaller same-cluster tube, the actual unprojected kernel estimates (30f)--(30g) in [Quadratic two-core comparison](two-core-second-jet.md#unprojected-near-tube-row) improve it. Inserting radial weights in those estimates gives

$$
\boxed{
\|\Omega^{-s}u_i\|_{\mathrm{weighted\ product\ graph}}
+\|\Omega^{1-s}f_{i,\mathrm{int}}\|
+\|\mathbf1_{r_x\le a\rho}\rho^{5/2-s}f_{i,\mathrm{int}}\|
\le C_sM_s.
}
\tag{24}
$$

The first term abbreviates the norm and canonical product graph of $\Omega^{-s}u_i$. To obtain the weighted near row, the curvature and coordinate-translation terms in that existing kernel proof become $B^{-s-1/2}\delta_x\eta$ and $B^{-s-1/2}\nabla_{x,c}\eta$, respectively. They are exactly the quantities controlled by (18). Differentiating the inserted weight has a smaller inverse-radius power. Input and output weights are comparable under the actual gated reslice, so the kernel summation is unchanged. This explains why the unprojected near row extends to (13) without postulating a weighted physical Gram derivative.

For $g=0$, equations (22)--(24) give the actual weak-kernel input used in the next section. For $g\ne0$, the separate extracted source in (23) must remain in all estimates at its own available weight. An arbitrary $g\in L^2_s$ cannot be silently promoted to a $5/2-s$ source when $s<5/4$.

## Actual threshold row

Take a positive child point energy $\nu$ and its actual finite-dimensional eigenspace $P_\nu$. Its vectors are Schwartz by the accepted rank-two theorem. Suppose the physical weak solution is homogeneous, $g=0$, and choose

$$
1<s<5/4,
\qquad a=5/2-s\in(5/4,3/2).
\tag{25}
$$

The global child projection is well defined on the weighted root in (24). Put $v_\nu=P_\nu u_i$ and $h_\nu=P_\nu f_i$. Then

$$
\boxed{
(D_\nu-z)v_\nu=h_\nu,
\qquad v_\nu\in L^2_{-s}(c),
\qquad h_\nu\in L^2_a(c),
\qquad \|h_\nu\|_a\le C_{\nu,s}M_s.
}
\tag{26}
$$

On $r_x\le a_0\rho$, this is the near row in (24) and weighted contraction. On the complement, insert the Schwartz child row against the global $\Omega^{1-s}f_i$. Because $r_x\ge a_0\rho$, every required extra center power is bounded by a sufficiently high child power, and the corresponding row norm tends to zero with arbitrary inverse powers of $\rho$. The same reasoning proves that $P_\nu[D_i,\theta(r_x/\rho)]u_i$ has arbitrary center weight if a genuine tube cutoff is introduced: its support lies in $r_x\asymp\rho$, and both the point row and the child Clifford symbol applied to it have Schwartz tails. Thus a weak noncompact interface term survives for the continuous channel, but not for this finite point row.

At the threshold $z=q\in\mathbb R$, $q^2=\nu$, the exact inverse is

$$
v_\nu=(D_\nu+q)K^{-1}h_\nu,
\qquad
\boxed{\quad v_\nu\in L^2_{a-2}=L^2_{1/2-s}.\quad}
\tag{27}
$$

To justify uniqueness, the difference from this particular solution has Fourier support at $p=0$. It is a polynomial solution of the constant-coefficient threshold equation. No nonzero polynomial belongs to $L^2_{-s}(\mathbb R^9)$ for $s\le9/2$, so the difference vanishes. There is no threshold radiation condition in this argument.

The weighted Newton estimate used here is

$$
K^{-1}:L^2_t(\mathbb R^9)\longrightarrow L^2_{t-2}(\mathbb R^9),
\qquad 0<t<2,
\tag{28}
$$

with the corresponding first-order numerator estimated separately. One proof pairs its Fourier multiplier $|p|^{-2}$ with a test vector and puts powers $|p|^{-t}$ and $|p|^{-(2-t)}$ on the two factors. The Fourier Hardy inequalities at orders $t$ and $2-t$ give the result. The high-frequency part of the Dirac numerator is lower order and preserves the claimed inhomogeneous weighted bound. At $t=2$, the Fourier Hardy inequality of order two gives the stronger conclusion $K^{-1}:L^2_2\to L^2$.

Equation (27) is one half-power improvement. It is not, by itself, square integrability for the initial exponent in (25). If the whole physical solution acquires the improved weight so that the actual source construction can be renewed, repeated application improves the exponent again; three such steps from $1<s<5/4$ reach $L^2$. The missing renewal for the other coupled channels is not supplied by (27).

The threshold row has zero limiting charge flux already at this stage. The multiplier $(D_\nu+q)K^{-1}$ is symmetric, and $a>1$ implies that the pairing of $h_\nu\in L^2_a$ with $v_\nu\in L^2_{a-2}$ is absolutely convergent. Hence

$$
\operatorname{Im}\langle h_\nu,v_\nu\rangle=0.
\tag{29}
$$

Apply the compactly supported charge Green identity and then let the radial cutoff tend to one. Equation (29) makes its limiting radial flux zero. A crude bound using only $v_\nu\in L^2_{-s}$ would not justify that conclusion when $s>1$.

For an open point channel $\mu<q^2$, the outgoing free inverse has nonnegative flux. Once a physical summed-flux argument proves that its on-shell trace vanishes, fixed-shell division improves the output to $L^2_{a-1}\subset L^2$. A closed point channel is handled by its strict spectral gap. These last statements specify what the actual coupled radiation argument must establish; they do not assume that the physical summed flux has already been decomposed into independent outgoing channels.

## Energy-filtered reconstruction graph

There is a separate ordinary-spectral-vector input for a degree-two Graf approach. Use the actual rank-two maps from [Child continuum propagation](child-continuum-propagation.md),

$$
T=I^*F_f,\qquad J=T^*,\qquad
E=D T-TQ_2,\qquad W=1-JT.
\tag{30}
$$

The actual synthesis column, not an abstract adjoint inference from the row estimate, gives

$$
\boxed{\quad
\|\langle r\rangle E^*v\|\le C\|v\|_{H^1},
\qquad v\in H^1.
\quad}
\tag{31}
$$

Indeed write $S_f=F_f^*$ and $D_f=\operatorname{diag}D$. The exact identity is

$$
E^*=JD-Q_2J
=-(Q_2S_f-S_fD_f)I-S_f[D_f,I].
\tag{32}
$$

The physical column of [Ordered line remainder row](block-line-row.md), together with the scalar connection in [Common frame connection](common-frame-connection.md), has on an annulus of size $R$ the bound

$$
C\left(R^{-1}\|\xi\|+R^{-3/2}\|\nabla\xi\|\right).
\tag{33}
$$

At rank two the common frozen charge annihilates its line and the common-band diagonal is zero. The scalar-column commutator $[D_f,I]$ is $O(R^{-1})$. The exact fast gates give $r^2=|b|^2+|t|^2$ with $|t|\le2$, so dyadic summation proves (31). The bounded core is included. Neither $TJ=1$ nor a Gram inverse has been used.

Let $G=\gamma(Q_2)$ with $\gamma\in C_c^\infty(\mathbb R)$. Then

$$
\boxed{
\|\langle r\rangle^{1/2}WG\|
+\|\langle r\rangle^{1/2}Q_2WG\|
\le C_\gamma.
}
\tag{34}
$$

The first term is the accepted all-form reconstruction estimate. For the second, retain the exact identity

$$
Q_2WG=WQ_2G+E^*TG-JEG.
\tag{35}
$$

The first term has the half-weight estimate because $Q_2G$ maps into the ordinary charge domain, using boundedness of $Q_2^2G$. The second uses (31) and $TG:L^2\to H^1$. The third uses the actual weight-$3/2$ row estimate and weighted boundedness of $J$. This proves (34) on the ordinary maximal charge domain by closedness. An ancillary center derivative commutes with these fixed child maps.

For a normalized local lift, a differential Graf field of degree two has size $O(\rho)$, and its neck current has derivative coefficient $O(1)$ rather than $O(\rho)$. The half-weight graph in (34), when available for the vector being compared, makes each discarded-current contribution small on an exterior neck. It is therefore a candidate input for an actual spectral commutator proof. Equation (34) is a proved rank-two operator estimate; applying it to a rank-three extracted vector still requires the actual energy-filter and local-compatibility bookkeeping. It is not being declared to hold for every unfiltered rank-three coefficient by analogy.

## Remaining radiation interface

Two estimates are still required for the physical rank-three LAP:

* A weighted a priori estimate for the actual forced operator, with only a compact physical core left on the right, uniformly in the nonreal spectral parameter approaching the chosen positive interval.
* Classification of the actual outgoing weak kernel, followed by removal of that compact term after projecting away the true physical point eigenspaces.

The point-threshold calculation above handles a real part of the second task. It does not handle the continuous-child and regular Cartan interface. To see the precise limitation of a naive decoupled Fredholm construction, take a free Dirac operator $D$, a genuine angular cutoff $\theta(x/R)$, and a wave packet

$$
u_R(x)=R^{s-d/2}e^{ip_0\cdot x}a(x/R)v_0,
\tag{36}
$$

where $a$ is supported on an annulus where $d\theta\ne0$. One may choose $p_0$ on a fixed positive characteristic shell. Then

$$
\|u_R\|_{-s}+\|Du_R\|_{-s}\asymp1,
\qquad
\|[D,\theta(x/R)]u_R\|_s\asymp R^{2s-1}.
\tag{37}
$$

Thus the derivative of a genuine tube cutoff is not a small map from the weighted charge graph into the source space, even as the interface is moved outward. Its source has only the natural weight $1-s$. The intrinsic $5/2-s$ gain in (15) does not apply to this new cutoff term. The Schwartz point row suppresses it as explained after (26); the continuous child row does not have that tail estimate.

The accepted eigenstate proof avoids precisely this difficulty by matching the physical and free differential neck currents and using their exact cancellation for common actual coefficients. A resolvent proof must establish the corresponding coupled radiation or spectral commutator construction on its own domain. Independent product resolvents, the eigenstate first moment, and finite point multiplicity do not supply it.

There is also a projection issue at a resonant rank-three point energy. The accepted rank-three eigenstate theorem currently guarantees a half-moment. Reduction in weighted spaces with $s>1$ needs sufficient weighted regularity of the true point vectors to pass orthogonality and to estimate the projected forcing. The threshold-row bootstrap is consistent with gaining the required additional moments, but its renewal for the full eigenstate must be proved; it is not a consequence of finite multiplicity alone.

The degree-two convex geometry is available from [Partition Graf geometry](partition-graf-geometry.md). A promising route combines it with (34) and a genuine energy-filtered physical conjugate operator. Directly importing the growing bounded escape $A_L$ into a Mourre theorem would leave an unproved regularity condition: the available norm bounds alone give only $\|[A_L,B_L]\|\le CL$ for $B_L=i[H_2,A_L]$, which is not uniform at $L\asymp\rho$. Self-adjointness, the required first and second commutators, and the actual coefficient matching must be established before that abstract theorem can be used. No physical rank-three LAP, even away from its internal thresholds, is concluded from this presently unfinished step.

## Fixed-child conjugate operator

There is a useful actual rank-two closure of one part of the preceding candidate construction. It is proved here only for $Q=Q_2$, $H=Q^2$ and the fixed physical child maps (30). It neither constructs a rank-three conjugate operator nor proves its channel matching. The argument uses the accepted rank-two propagation estimates and finite Schwartz point eigenspaces, with new self-adjointness and commutator deductions developed with `core_rank` and `core_count`.

Choose a target compact interval $\mathcal J\Subset(0,\infty)$ and real smooth compactly supported positive-energy functions $f,g$, with $f=1$ near $\mathcal J$ and $g=1$ near $\operatorname{supp}f$. In a larger compact positive window remove all its point eigenspaces by the finite Schwartz projection $P_*$. Put

$$
\Pi=1-P_*,\qquad F=f(H)\Pi,\qquad G=g(H)\Pi,
\qquad GF=F.
\tag{38}
$$

The notation $\Pi$ avoids assuming that the full continuous projection preserves any position weight. On $E_{\mathcal J}(H)\Pi$, both $F$ and $G$ are the identity. All operators in (38) commute with $Q$. Let

$$
A_0=\tfrac12(b\cdot p_b+p_b\cdot b),\qquad
D^2=-\tfrac12\Delta_b,\qquad i[D,A_0]=D,
\qquad A_d=FJA_0TF.
\tag{39}
$$

$A_0$ is the usual self-adjoint free dilation on the Weyl-equivariant Cartan space, including its finite fermion factor. The definition of $A_d$ is initially on the physical multiplication domain $D(\rho)$, where $\rho=\langle r\rangle$. The actual extraction, its Gram defect, and its charge defect are retained: $J=T^*$, $W=1-JT$, and $E=DT-TQ$.

### Position domain

Write $\beta=\langle b\rangle$, $N=\rho^2$, and $M=\beta^2$. The actual fixed-gate kernel has $r^2=|b|^2+|t|^2$. Consequently

$$
S:=MT-TN
\quad\text{is bounded from the physical space to the free space.}
\tag{40}
$$

Chartwise it is the same extraction with the insertion $-|t|^2$. The fixed fast gate, or directly the available Gaussian second moment, bounds that insertion; the core is bounded. Radial locality also gives $T:L^2_s(\rho)\to L^2_s(\beta)$ for the fixed weights below. This is an actual kernel moment assertion, stronger than mere comparability of the two radii.

The multiplication commutator $[Q,\rho]$ is bounded, and $[\rho,[Q,\rho]]=0$. The Duhamel formula for smooth compact functions of $Q$ therefore gives bounded first and second position commutators for $F$, and a bounded first position commutator for $QF$. The finite Schwartz subtraction in (38) has the same property. In particular $F$ preserves $D(N)$. Set $a=TF$. Then

$$
Ma-aN=SF+T[N,F],\qquad
[N,F]=2[\rho,F]\rho+[\rho,[\rho,F]].
\tag{41}
$$

For $u\in D(N)$, the right side has norm at most $C\|\rho u\|$. Moreover, $Da=TQF+EF$. The weighted row estimate for $E$, radial boundedness of $T$, and $[\rho,QF]\in\mathcal B$ imply

$$
\|\beta a u\|+\|\beta Da u\|\le C\|\rho u\|.
\tag{42}
$$

The free weighted elliptic estimate
$\|\beta\nabla v\|\le C(\|\beta Dv\|+\|v\|)$ now gives

$$
\boxed{\quad
\|A_0a u\|+\|(Ma-aN)u\|\le C\|\rho u\|,
\qquad \|A_du\|\le C\|\rho u\|.
\quad}
\tag{43}
$$

The elliptic estimate follows by applying free ellipticity to bounded radial truncations of $\beta v$ and passing by closedness. Thus no second slow derivative of a general physical spectral vector is assumed.

The symmetric operator $a^*A_0a$ is essentially self-adjoint by Nelson's commutator criterion with comparison operator $N$. Indeed, let $v=au$ and $C_a=Ma-aN$. Its commutator form against $N$ is the free form against $M$, together with two terms pairing $A_0v$ and $C_au$. Since $[A_0,M]=-2i|b|^2$, (42)--(43) yield

$$
\left|\langle A_du,Nu\rangle-\langle Nu,A_du\rangle\right|
\le C\|\rho u\|^2,
\qquad \|A_du\|\le C\|Nu\|.
\tag{44}
$$

One first uses a smooth physical multiplication core and then $D(N)$; the weighted bounds permit the required approximation. The resulting self-adjoint closure, still denoted $A_d$, contains $D(\rho)$ in its domain and satisfies (43) there. This supplies the missing self-adjointness assertion for the energy-filtered child dilation itself.

### Exact first commutator

For the following formula set

$$
a=TF,\qquad b=TQF,\qquad e=EF,\qquad d=EQF.
\qquad Da=b+e,\qquad Db=THF+d.
\tag{45}
$$

Here $b$ in (45) is an operator; $b$ in a radial multiplier or $A_0$ continues to denote the free coordinate. On the common smooth core, use these identities and $i[D,A_0]=D$. The result extends as a bounded form:

$$
\begin{aligned}
C_d:=i[H,A_d]
={}&2b^*b+b^*e+e^*b\\
&+i\bigl[(A_0b)^*e-e^*(A_0b)
       +(A_0a)^*d-d^*(A_0a)\bigr]\\
={}&2FHF+K,
\end{aligned}
\tag{46}
$$

where

$$
\begin{aligned}
K={}&-2FQWQF+b^*e+e^*b\\
&+i\bigl[(A_0b)^*e-e^*(A_0b)
       +(A_0a)^*d-d^*(A_0a)\bigr].
\end{aligned}
\tag{47}
$$

Products involving $A_0$ in (46)--(47) mean bounded weighted pairings, as justified next. In particular they do not assert that $E$ maps into $D(A_0)$. The term $-2FQWQF$ is the exact Gram contribution: $b^*b=FHF-FQWQF$.

Let $\mathcal H_s=L^2_s(\rho)$, $\mathcal H_s^0=L^2_s(\beta)$, and
$\mathcal X_s=\{u:u,Qu\in\mathcal H_s\}$. The actual annular all-form estimates, with scalar weights inserted by the charge product rule, give

$$
E:\mathcal X_s\longrightarrow\mathcal H^0_{s+3/2},
\qquad W:\mathcal X_s\longrightarrow\mathcal H_{s+1/2}.
\tag{48}
$$

Smooth compact charge filters preserve each of the fixed position weights used here, for example $|s|\le2$. Combining (48) with $DT=TQ+E$ gives

$$
\begin{aligned}
a,b &: \mathcal H_s\longrightarrow H^1_s(\beta),\\
e,d &: \mathcal H_s\longrightarrow\mathcal H^0_{s+3/2},\\
A_0a,A_0b &: \mathcal H_s\longrightarrow\mathcal H^0_{s-1}.
\end{aligned}
\tag{49}
$$

At $s=0$, these estimates already make every pairing in (47) bounded. On a fixed physical ball, the smooth energy filters and physical elliptic regularity give the required local graph compactness. The $3/2$ tails in (48) therefore make $e,d$ compact into $\mathcal H^0_1$; $WQF$ is compact into the unweighted physical space. Pairing these maps with $A_0a,A_0b:\mathcal H_0\to\mathcal H^0_{-1}$ proves that $K=K^*$ is compact.

More importantly, there is a full one-sided moment estimate, including mixed inner and outer spatial blocks:

$$
\boxed{\qquad \|\rho^\delta K\|<\infty,
\qquad 0<\delta\le\tfrac12.\qquad}
\tag{50}
$$

For clarity, duality applied to (49) gives

$$
(A_0b)^*:\mathcal H^0_{1+\delta}\to\mathcal H_\delta,
\qquad
e^*:\mathcal H^0_{\delta-3/2}\to\mathcal H_\delta.
\tag{51}
$$

Since $e:\mathcal H_0\to\mathcal H^0_{3/2}$ and
$A_0b:\mathcal H_0\to\mathcal H^0_{-1}$, both
$(A_0b)^*e$ and $e^*(A_0b)$ map into $\mathcal H_\delta$ precisely for the range needed in (50). The $a,d$ pair is identical. The $b^*e+e^*b$ pair has more room, and $FQWQF$ has the half moment by (48) and weighted boundedness of $FQ$. This proves (50) for the complete operator, not merely an exterior-to-exterior form.

To turn (46) into $H\in C^1(A_d)$ without an unbounded-domain shortcut, choose a bounded real smooth function $h(H)$ agreeing with $H$ on a neighborhood containing the supports in (38). It preserves $D(N)$ by its two position commutators. The bounded core commutator criterion therefore applies to $h(H)$ and the Nelson core of $A_d$, giving $h(H)\in C^1(A_d)$. The spectral subspace containing $\operatorname{supp}f$ reduces $A_d$, and $A_d$ is zero on its orthogonal complement, by the outer factors $F$ and self-adjointness. On that subspace $h(H)=H$; on its complement the conjugate group is the identity. Hence $H\in C^1(A_d)$ in the resolvent sense, with the bounded first commutator (46).

### Commutator regularity

The position bound (43) and interpolation of positive self-adjoint operator domains imply

$$
\|\langle A_d\rangle^\delta u\|
\le C_\delta\|\rho^\delta u\|,
\qquad 0\le\delta\le1.
\tag{52}
$$

Equivalently this follows from the quadratic-form comparison
$1+A_d^2\le C\rho^2$ and the fractional-power monotonicity inequality. By (50), $\langle A_d\rangle^\delta K$ is bounded for $0<\delta\le1/2$. Self-adjointness of $K$ gives the corresponding bound on the other side. Thus

$$
\|e^{itA_d}Ke^{-itA_d}-K\|
\le C_\delta|t|^\delta,
\qquad |t|\le1.
\tag{53}
$$

The main term $2FHF$ belongs to $C^1(A_d)$ by smooth functional calculus and the reducing finite point subtraction. Therefore the bounded first commutator in (46) is norm Hölder continuous under the conjugate flow. For any nonreal $z$, the first conjugation derivative of $(H-z)^{-1}$ is a product of two resolvents and $C_d$, and has the same positive Hölder exponent. Its second difference is consequently $O(|t|^{1+\delta})$. Integrating that estimate against $dt/t^2$ proves

$$
\boxed{\qquad H\in C^{1,1}(A_d).\qquad}
\tag{54}
$$

No bounded second commutator or $C^2$ assertion is needed. Compactness of $K$ alone would not suffice; the full moment in (50) supplies the quantitative regularity.

### Fixed escape correction

The accepted fixed-child smoothing estimate gives the bounded positive operator

$$
A_L(G)=\int_0^\infty e^{-itH}G\chi_L^2G e^{itH}\,dt,
\qquad
i[H,A_L(G)]=B_L:=G\chi_L^2G,
\tag{55}
$$

where $\chi_L=1$ on a physical ball of radius $L$, is zero outside radius $2L$, and $\|A_L(G)\|\le C_GL$. Only one fixed sufficiently large $L=L_0$ will be used. The integral is the bounded weak integral supplied by smoothing; it acts on the same finite-energy reduced subspace as $G$.

The following domain check suffices for its use in the correction:

$$
B_L\mathcal H\subset D(A_d),\qquad A_dB_L\in\mathcal B.
\tag{56}
$$

Indeed the charge row and weighted free ellipticity give, for the needed vectors,

$$
\|A_0Tu\|\le C\bigl(\|\rho Qu\|+\|u\|_{D(Q)}\bigr).
\tag{57}
$$

For $u=FB_Lv=FG\chi_L^2Gv$, its graph norm is bounded and

$$
\rho Qu=(QFG)\rho\chi_L^2Gv
            +[\rho,QFG]\chi_L^2Gv.
\tag{58}
$$

Both terms are bounded for fixed $L$. Here $QFG$ is directly a smooth compact function of $Q$ minus finite Schwartz terms, so its position commutator is bounded; an unbounded product $Q[\rho,F]$ is not used. Equations (57)--(58), followed by closedness, prove (56). Thus $B_L\in C^1(A_d)$.

Now fix $C_0\ge0$ and set

$$
A=A_d+C_0A_{L_0}(G).
\tag{59}
$$

It is self-adjoint on $D(A_d)$ by bounded perturbation and obeys the same type of $\rho$ bound as (43), with fixed constants. Its bounded first commutator is

$$
i[H,A]=2FHF+K+C_0B_{L_0}.
\tag{60}
$$

For completeness, the same bounded spectral substitute $h(H)$ used above proves $H\in C^1(A)$: the bounded escape is spectrally supported where $h(H)=H$, and (55) supplies its bounded commutator there. The norm moment proof (52)--(53) also applies with $A$ replacing $A_d$. Furthermore $B_{L_0}\in C^1(A)$, because (56) handles $A_d$ and its commutator with the bounded $A_{L_0}(G)$ is bounded. The term $2FHF$ is again $C^1(A)$. Therefore

$$
\boxed{\qquad A=A^*,\qquad H\in C^{1,1}(A).\qquad}
\tag{61}
$$

This argument does not require $[A_d,A_{L_0}]$ to be bounded. All constants may depend on the chosen fixed child-energy window and $L_0$.

Finally, $K=GKG$, since both the exact commutator and its main term have outer factors $F$ and $GF=F$. By (50) and self-adjointness,

$$
\|K-\chi_LK\chi_L\|\le CL^{-1/2}.
\tag{62}
$$

For $u=E_{\mathcal J}(H)\Pi u$, it follows that

$$
\langle u,Ku\rangle
\ge-\|K\|\,\|\chi_LGu\|^2-CL^{-1/2}\|u\|^2.
\tag{63}
$$

Choose $L_0$ so the last constant is at most $\inf\mathcal J$, and then choose $C_0\ge\|K\|$. Equations (60), (63), and $F=1$ on the target subspace give the actual strict reduced estimate

$$
\boxed{
E_{\mathcal J}(H)\Pi\,i[H,A]\,\Pi E_{\mathcal J}(H)
\ge(\inf\mathcal J)E_{\mathcal J}(H)\Pi.
}
\tag{64}
$$

Thus the fixed physical rank-two child has a self-adjoint, $C^{1,1}$ conjugate operator with a strict positive commutator after the specified finite point removal. This completes a child input for the proposed degree-two construction. It gives no uniform estimate for a growing $L_0$, no rank-three conjugate domain, and no rank-three limiting-absorption conclusion. The coupled continuous-child/Cartan interface and the actual rank-three point-projection regularity identified above remain open in this note.
