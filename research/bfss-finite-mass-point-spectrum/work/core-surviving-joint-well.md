# The joint scalar well after low color deletion

**Batch 89 continuation.** A [stabilizer-compatible occupation](core-joint-well-orbit-section.md) makes this well into a physical covariant orbit section and gives its exact projected orbit kinetic cost; a sufficiently narrow tube has an actual source-depletion bound. Separately, the [upper physical color barrier](core-physical-color-heat.md) applies to genuine low-energy well sources. The fiber mean bound $\langle C_G/(Nd)\rangle\le8$ alone does not prove that the present witness survives or is removed by that upper cut.

## Result and scope

The actual negative joint-potential witness survives deletion of a sufficiently small fixed color-Casimir band. The projected witness is generally non-Gaussian, but its needed moments can be estimated directly without a Wick assumption. At the original scalar-well location $r^2\to3$, $U\to4$, the optimized joint comparison potential on the surviving fermion space still has expectation strictly below $-6/5$.

This limits a proposed use of the [ordinary compressed heat target](core-low-casimir-spectral-deletion.md): deleting its small color band does not by itself make the joint multiplication potential positive. The result covers the explicit smaller range of deletion thresholds below. It does not exclude stronger deletion at every threshold allowed by the earlier buffer, estimate the actual compressed heat from below, or construct a physical low-energy source. The new derivation awaits independent review.

## Actual well witness and cutoff

Use the actual capped tuples $y_N$ and normalized full-Fock eigenvectors $\psi_N$ of [the joint well construction](core-joint-gauge-well-limitation.md). With $d=N^2-1$ and $h=d^{-1}$, they satisfy

$$
\begin{gathered}
r_N^2\longrightarrow3,\qquad U_N(y_N)\longrightarrow4,\qquad
\Phi_N(y_N)\psi_N=\mu_N\psi_N,\qquad \mu_N\longrightarrow-8,\\
\frac{\langle\psi_N,C_G\psi_N\rangle}{Nd}\le8,\qquad
\mathfrak a_{y_N}=\frac dN\|\Lambda_{y_N}\|\le a_\star,\qquad
\liminf\mathfrak a_{y_N}\ge\frac6\alpha>6,
\quad \alpha=\frac{63}{64}.
\end{gathered}
\tag{1}
$$

All color modes and both fermion parities remain. The fixed cap $a_\star$ may be the conservative $4M^2$ cap in the preceding color observation. Choose a fixed threshold satisfying

$$
0<c<\min\left\{\frac1{3840a_\star},\,
\frac{a_0^2}{960a_\star}\right\},
\qquad
P_N=\mathbf1_{\{C_G\le cNd\}},\qquad Q_N=I-P_N.
\tag{2}
$$

Here $a_0$ is any common scalar gap used on a bounded physical native well neighborhood. The second strict inequality permits a larger positive color buffer; the first is the stronger condition used in the present witness estimate. No coordinate-dependent projection is introduced.

The accepted outgoing-column bound and compressed-field bound give

$$
\begin{aligned}
\|\Phi_NP_N\|
&\le\sqrt{240a_\star}
\left(\sqrt c+\sqrt{2/d}\right),\\
\|P_N\Phi_NP_N\|&\le b_c:=\sqrt{240a_\star c}<\frac14.
\end{aligned}
\tag{3}
$$

Writing $p_N=\|P_N\psi_N\|^2$, the eigenvector equation implies

$$
\boxed{
p_N\le\frac{240a_\star}{\mu_N^2}
\left(\sqrt c+\sqrt{2/d}\right)^2,
\qquad
\limsup p_N\le\frac{15}{4}a_\star c<\frac1{1024}.
}
\tag{4}
$$

Indeed $\mu_NP_N\psi_N=P_N\Phi_N\psi_N$ and $\|P_N\Phi_N\|=\|\Phi_NP_N\|$. Thus the surviving vector is nonzero for all sufficiently large $N$.

Two uniform full-Fock bounds will also be used:

$$
0\le\frac{C_G}{Nd}\le24I,
\qquad
\|\Phi_N(y)\|\le4\sqrt2\,|y|,
\qquad
\Phi_N(y)^2\le32|y|^2I.
\tag{5}
$$

The Casimir maximum is attained in the top $16\rho$ representation and also follows from the sharp window in [the component Casimir calculation](core-component-casimir-buffer.md). For the field bound, its one-particle matrix $J_y=(Nd)^{-1/2}\sum_i\gamma_i\otimes\operatorname{ad}_{y_i}$ has dimension $16d$ and $\operatorname{Tr}J_y^2=32|y|^2/d$. Its full-Fock ground magnitude is $\operatorname{Tr}|J_y|/4$, so Hilbert--Schmidt Cauchy--Schwarz gives (5).

## Moments of the surviving vector

Define the actual normalized projected vector and density

$$
v_N=\frac{Q_N\psi_N}{\sqrt{1-p_N}},
\qquad \rho_N^Q=|v_N\rangle\langle v_N|.
\tag{6}
$$

This density lies entirely in the surviving color subspace. It is not assumed quasifree or an eigenvector of the compressed field. The exact overlap gives

$$
\|\rho_N^Q-|\psi_N\rangle\langle\psi_N|\|_1
=2\sqrt{p_N}.
\tag{7}
$$

Consequently its normalized color moment obeys

$$
c_N^Q:=\frac{\operatorname{Tr}(\rho_N^QC_G)}{Nd}
\le\min\left\{8+48\sqrt{p_N},\frac8{1-p_N}\right\},
\qquad \limsup c_N^Q\le\frac{19}{2}<10.
\tag{8}
$$

The second bound uses $[Q_N,C_G]=0$ and positivity of the removed color moment. No commutation between $C_G$ and $\Phi_N$ is used. For the Yukawa mean there is a sharper estimate than trace-distance continuity. Put $x_N=P_N\psi_N$. The original eigenvector equation gives exactly

$$
\begin{aligned}
\mu_N^Q:=\langle v_N,\Phi_Nv_N\rangle
&=\frac{\mu_N(1-2p_N)+\langle x_N,\Phi_Nx_N\rangle}
{1-p_N}\\
&\le\mu_N+
\frac{(|\mu_N|+b_c)p_N}{1-p_N}.
\end{aligned}
\tag{9}
$$

Using (1), (3) and (4) therefore yields

$$
\boxed{
\limsup\mu_N^Q
\le-8+\frac{33}{4092},
\qquad
\operatorname{Tr}(\rho_N^Q\Phi_N^2)\le32r_N^2.
}
\tag{10}
$$

The second bound concerns the actual original field square $\Phi_N^2$. It is not replaced by the square of the mean or by $(Q_N\Phi_NQ_N)^2$.

## Optimized joint comparison on the surviving space

Retain the same actual matrix

$$
\mathcal D_y=240I-\frac{9C_G}{Nd}-\frac{\Phi_N(y)^2}{|y|^2}\ge0,
\qquad
\gamma_N=\frac{(9-2h)^2}{4},
\tag{11}
$$

and the preceding comparison potential

$$
\mathcal M_{\theta,u}(y)
=2U_N+2\Phi_N
+\theta\left[\frac{\gamma_N}{|y|^2}I
+2u\Phi_N-u^2\mathfrak a_y^2\mathcal D_y\right],
\qquad 0\le\theta\le1,\quad u\in\mathbb R.
\tag{12}
$$

Because $Q_N$ commutes with the scalar kinetic operator, restricting the accepted matrix form comparison gives this same potential compressed by $Q_N$. The projected density in (6) is therefore an allowed fiber test for that comparison. It is still only a fiber test, not a physical spatial source.

For all sufficiently large $N$, equations (8) and (10) give

$$
\operatorname{Tr}(\rho_N^Q\mathcal D_{y_N})\ge118,
\qquad
\limsup\frac{(\mu_N^Q)^2}
{\mathfrak a_{y_N}^2\operatorname{Tr}(\rho_N^Q\mathcal D_{y_N})}
\le\frac{96}{36\cdot118}=\frac4{177}.
\tag{13}
$$

The denominator bound uses $240-9\cdot10-32=118$. The numerator uses $|\mu_N^Q|^2\le32r_N^2\to96$. In particular the actual largest inertia eigenvalue is retained; only its proved lower bound from the realized active color block enters this upper estimate for the optimized gain.

Scalar completion of the square in $u$, followed by optimization over $\theta$, now proves

$$
\boxed{
\begin{aligned}
\limsup_{N\to\infty}\ \sup_{\substack{u\in\mathbb R\\0\le\theta\le1}}
\operatorname{Tr}(\rho_N^Q\mathcal M_{\theta,u}(y_N))
&\le-\frac54+\frac{11}{682}+\frac4{177}\\
&=-\frac{26585}{21948}< -\frac65.
\end{aligned}
}
\tag{14}
$$

The optimized bracket multiplying $\theta$ is positive, so allowing $\theta=1$ gives the most favorable pointwise upper bound. If the unused kinetic fraction is also replaced by scalar Hardy, the total Hardy coefficient becomes $\gamma_N/r_N^2$, while the remaining optimized gain is multiplied by at most one. The same bound (14) follows.

For each fixed sufficiently large rank, keep $v_N$ fixed and vary the tuple in a small full-dimensional neighborhood of $y_N$. Its radius, quartic energy, field moments and inertia vary continuously, and the denominator in (13) stays positive. The optimized expectation consequently remains negative on such a neighborhood. No rank-uniform size, physical source mass or heat weight of that neighborhood is inferred.

## Larger deletion interval

The coefficient $-6/5$ used a conservative small cut. The same actual projection permits a stronger moment estimate and a larger interval. Relax the first bound in (2) and put

$$
s_c=\sqrt{\frac{15}{4}a_\star c},
\qquad 0<s_c<\sqrt{55/82},
\qquad c<\frac{a_0^2}{960a_\star}.
\tag{15}
$$

Now $\limsup\sqrt{p_N}\le s_c$, $b_c=8s_c$, and the exact mean formula gives $\limsup\mu_N^Q\le-8+8s_c^2/(1-s_c)$. Commutation of the color cut gives $\limsup c_N^Q\le8/(1-s_c^2)$. The full outgoing column also bounds the second field moment more sharply:

$$
\begin{aligned}
\langle v_N,\Phi_N^2v_N\rangle
&=\frac{\mu_N^2(1-2p_N)+\|\Phi_NP_N\psi_N\|^2}{1-p_N}\\
&\le\mu_N^2
\quad\text{for all sufficiently large }N.
\end{aligned}
\tag{16}
$$

Indeed $\|\Phi_NP_N\|^2/\mu_N^2$ has upper limit at most $s_c^2<1$, so its contribution in the numerator is at most $\mu_N^2p_N$. This uses the actual field square, not the square of the compressed field. The limiting denominator is therefore at least $656/3-72/(1-s_c^2)>0$, and the numerator in the optimized gain is at most $64$. Consequently

$$
\boxed{
\limsup_N\sup_{u,\theta}
\operatorname{Tr}(\rho_N^Q\mathcal M_{\theta,u}(y_N))
\le-\frac54+\frac{16s_c^2}{1-s_c}
+\frac{2(1-s_c^2)}{3(55-82s_c^2)}.
}
\tag{17}
$$

Both positive terms increase with $s_c$ in this interval. Taking $s_c\le6/25$ gives the explicit larger range

$$
\boxed{
0<c<\min\left\{\frac{48}{3125a_\star},\,
\frac{a_0^2}{960a_\star}\right\}
\quad\Longrightarrow\quad
\limsup_N\sup_{u,\theta}
\operatorname{Tr}(\rho_N^Q\mathcal M_{\theta,u}(y_N))
\le-\frac{4454899}{179111100}<0.
}
\tag{18}
$$

For the simpler intermediate choice $s_c\le1/5$, the same bound is $-11317/25860$. These constants are the exact values of (17) at the stated rational parameters. The larger interval still does not cover every threshold permitted by the positive-block theorem. It concerns the same joint multiplication potential, with the full physical kinetic issue untouched.

## Meaning for the compressed core

The buffered deletion and the surviving-well witness are compatible. The first observes genuine low-energy physical sources and makes the ordinary compressed Hamiltonian sufficient for their low-energy capacity test. The second supplies a realized negative eigenvalue test for one specific multiplication-potential comparison on that surviving space. A comparison retaining kinetic energy and spatial variation of the projected fermion state may still gain more.

The result does not undo low-band source depletion, nor does it prove that the true compressed spectrum has a negative value: the physical compressed Hamiltonian remains nonnegative. The pointwise density need not extend to a low-energy covariant section. It also does not show that every larger allowed Casimir deletion leaves the same witness. Its exact contribution is the explicit surviving negative joint-potential certificate in (14) and (18), with no Gaussian assumption after projection.

The [soft-component witness](core-component-surviving-soft-current.md) examines a separate matrix mechanism: a nonzero compressed current can remain in an actual soft component direction. Its radius and scope are kept separate from the shrinking scalar-well family used here.

## Provenance

The own-unit entry was reread in full for this continuation. The actual eight-direction well witness, full outgoing color column and maximal color representation are accepted own-unit results. Projection of that witness, its exact Yukawa-mean formula, the non-Gaussian moment bounds and the surviving optimized potential are derived here. Exact rational arithmetic checked (14), its margin $1237/109740$ below $-6/5$, and both rational parameter values in (17)–(18). No new numerical spectral certificate, external source, other-unit research, forum or AGENTS2.md is used. The Markdown style skill is applied. No unchanged proof is broadly re-audited. The original increasing-rank finite-mass point-spectrum question remains unresolved.
