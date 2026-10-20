# Spectator planar tail graph bound

Date: 2026-10-20. Batch: 069. Status: an explicit local tail graph and an exact radial-phase/axial-sign criterion for the full twelve-dimensional fixed system. The accepted physical parameter rectangle is

$$
\mu\in[0.456885,0.457115],\qquad
\kappa\in[0.7265196,0.7266804].
\tag{1}
$$

The unit [ENTRY](../ENTRY.md) was reread fully. This note uses the complete potential and mass matrix in [planar shear matching, equations (2)–(3)](spectator-planar-shear-matching.md#actual-axial-equation). The [polynomial coefficient bound](spectator-planar-tail-polynomial-bound.py) and the original [graph arithmetic bound](spectator-planar-tail-graph-bound.py) were each executed once with exact rational comparisons. The continuation-only extension below has a separate new arithmetic branch. No finite-flight enclosure is asserted here.

The useful inner criterion is particularly simple. At any fixed physical state, choose a reference remaining time \(u_0>0\) and form the coordinates below. If

$$
d_0\le0.015,\qquad |U_{r,0}|\le0.0001,\qquad |U_{a,0}|\le0.003,
\tag{2}
$$

there is a unique exact radial phase in \(|\log(u/u_0)|\le0.001\). At this phase, the exact axial matching residual has the same sign as \(U_{a,0}\), with absolute value greater than \(0.0016\), whenever \(|U_{a,0}|\ge0.002\). This is a bound against the actual stable graph, without replacing that graph by a finite Taylor jet.

## Adapted coordinate

Use \(u=T-t>0\), \(\tau=-\log u\), and \(\bar q=uq\), so

$$
\bar q'=u^2\dot q-uq.
\tag{3}
$$

After translating \(\tau\), the state at which the graph is evaluated is at \(\tau=0\). Write

$$
r_*=\sqrt{\frac2{3\mu}},\qquad
R=\bar r-r_*,\qquad
a=uA,\quad p=uP,\quad k=uh,\quad Z=uz,\quad B=ub.
$$

The rectangle (1) gives \(1.207<r_*<1.209\). Define

$$
U_r=\frac{R'+4R}{5},\quad \rho=\frac{R-R'}5,\qquad
U_a=\frac{a'+5a}{7},\quad \sigma=\frac{2a-a'}7,
$$

$$
p_1=2p+p',\qquad p_2=-p-p'.
\tag{4}
$$

For \(x=k,Z,B\), set

$$
y_x=\frac{x'+3x/2}{\nu_x},\qquad
\nu_h^2=\frac3{20},\quad \nu_z^2=\frac{29}{140},\quad
\nu_b^2=\frac{11}{20}.
\tag{5}
$$

All norms in the proof are Euclidean norms in the following coordinates:

$$
X=(U_r,\rho,U_a,\sigma,p_1,p_2,k,y_k,Z,y_Z,B,y_B),
$$

$$
U=(U_r,U_a),\qquad
Y=(\rho,\sigma,p_1,p_2,k,y_k,Z,y_Z,B,y_B),\qquad d=|Y|.
\tag{6}
$$

In this orthogonal stable/unstable splitting, the exact rescaled equation is

$$
X'=LX+N_2(X)+N_3(X).
\tag{7}
$$

The unstable rates are \(1,2\). The stable rates are \(-4,-5,-1,-2\), together with three normal rotation blocks of real part \(-3/2\). Consequently

$$
\|e^{L_s t}\|\le e^{-t},\qquad
\|e^{-L_u t}\|\le e^{-t}\qquad (t\ge0).
\tag{8}
$$

If the earlier helper reports the unadapted stable norm

$$
\epsilon^2=\rho^2+\sigma^2+p^2+(p')^2+k^2+(k')^2+Z^2+(Z')^2+B^2+(B')^2,
$$

then

$$
d<4.8\epsilon.
\tag{9}
$$

Indeed the planar-shear transformation has squared Frobenius norm \(7\); each oscillator transformation has squared Frobenius norm at most \(1+13/(4\nu_h^2)=68/3<4.8^2\). In particular, \(\epsilon\le0.005\) implies \(d<0.024\), while \(\epsilon\le0.003125\) implies \(d<0.015\). The previously observed diagnostic size \(0.002929\) corresponds to \(d<0.0140592\); a validated enclosure is still required to use that numerical observation.

## Polynomial bound

Uniformly on (1), the homogeneous polynomials in (7), regarded as symmetric multilinear maps, satisfy

$$
\|N_2\|\le10,\qquad \|N_3\|\le17.
\tag{10}
$$

Thus \(|N(X)|\le10|X|^2+17|X|^3\) and

$$
\|DN(X)\|\le20|X|+51|X|^2.
\tag{11}
$$

The two unstable component maps have the sharper multilinear bounds

$$
C_{r,2}=2,\quad C_{r,3}=\frac32,\qquad
C_{a,2}=\frac{57}{20},\quad C_{a,3}=\frac{21}{10}.
\tag{12}
$$

Here the radial and axial forcing rows are respectively \(f_r/5\) and \(f_a/7\).

For a reproducible coefficient calculation, put

$$
x=(R/\sqrt2,a/\sqrt2,p/\sqrt2,k,Z,B).
$$

The map \(X\mapsto x\) has operator norm one. For the six forcing rows
\((f_r/5,f_a/7,f_p,f_h/\nu_h,f_z/\nu_z,f_b/\nu_b)\), upper bounds \(q_i^2\) for the squared quadratic matrix norms are

$$
\left(
\frac{216\mu}{25},\
\frac{864\mu}{49},\
\frac{144\mu}{5},\
384\mu^3,\
\frac{21504\mu}{7105},\
\frac{192\mu}{55}
\right).
\tag{13}
$$

The cubic symmetric tensor Frobenius norms squared are

$$
\begin{aligned}
t_r^2&=\frac{1345846}{459375}\mu^2+\frac{22416}{625}\mu^4,\\
t_a^2&=\frac{22968}{1225}\mu^2+\frac{32}{147}\kappa^2+\frac{32}{1323},\\
t_p^2&=\frac{34}{3}\kappa^2+\frac{4992}{25}\mu^2,\\
t_h^2&=\frac{20}{3}\left(\frac{1104079}{91875}\mu^2+
\frac{282432}{625}\mu^4\right),\\
t_z^2&=\frac{90112}{25375}\mu^2+\frac{5376}{3625}\mu^4,\\
t_b^2&=\frac{20}{11}(\kappa-4/7)^2+\frac{20}{33}\kappa^2+
\frac{15952}{4125}\mu^2+\frac{320}{297}.
\end{aligned}
\tag{14}
$$

The output multiplicities are \(w=(2,2,2,1,1,1)\), because the first three forcing rows each occur with opposite signs in two coordinates. Direct differentiation of the accepted potential gives (13)–(14). For the quadratic \(h\) row, the \(p/\sqrt2\) diagonal entry has magnitude \(24\mu^2r_*\); it dominates the remaining block since \(\sqrt{30}<6\) and \(\mu>2/5\). The other quadratic norms follow from diagonal or single off-diagonal blocks. For a cubic monomial \(c x^\alpha\), its contribution to the squared symmetric tensor Frobenius norm is \(c^2/\binom3\alpha\).

All expressions in (13)–(14) are increasing over (1). Exact rational evaluation at its upper corner gives

$$
\sum_iw_iq_i^2<9.488^2<10^2,\qquad
\sum_iw_it_i^2<16.101^2<17^2,
$$

and the separate row comparisons (12). These tensor estimates control off-diagonal arguments as well as \(N_j(X)\), which justifies the derivative bound (11).

## Quantified graph

Use the Banach norm

$$
\|X\|_{1/2}=\sup_{t\ge0}e^{t/2}|X(t)|.
\tag{15}
$$

For prescribed \(Y(0)=Y_0\), define the Lyapunov–Perron map

$$
\begin{aligned}
\Phi_sX(t)&=e^{L_st}Y_0+
\int_0^t e^{L_s(t-s)}N_s(X(s))\,ds,\\
\Phi_uX(t)&=-\int_t^\infty e^{L_u(t-s)}N_u(X(s))\,ds.
\end{aligned}
\tag{16}
$$

On \(\|X\|_{1/2}\le R\), the quadratic stable Green integral has weighted norm at most \((2/e)R^2<(3/4)R^2\), and its unstable counterpart has norm at most \(R^2/2\). The Euclidean direct sum is therefore bounded by
\(\sqrt{13}R^2/4<0.91R^2\). The corresponding cubic bounds are \(R^3/2\) and \(2R^3/5\), whose direct sum is \(\sqrt{41}R^3/10<0.65R^3\). Hence

$$
\|\Phi X\|_{1/2}
\le d+9.1R^2+11.05R^3,
$$

$$
\operatorname{Lip}(\Phi)\le K(R):=18.2R+33.15R^2.
\tag{17}
$$

The estimates add the stable and unstable pieces in Euclidean norm; taking only the larger piece would be insufficient.

Two explicit contractions follow:

| Chart | \(R\) | Allowed \(d\) | \(d+9.1R^2+11.05R^3\) | \(K(R)\) |
| --- | --- | --- | --- | --- |
| Outer | \(0.04\) | \(0.0245\) | \(0.0397672\) | \(0.78104\) |
| Inner | \(0.02\) | \(0.016\) | \(0.0197284\) | \(0.37726\) |

Banach contraction gives a unique tail in each indicated ball, depending continuously and smoothly on \(Y_0\) and the parameters. Its initial unstable component defines the exact graph \(U=g(Y_0)\). On the common domain the two constructions agree by uniqueness in the outer ball.

The component integral at \(t=0\), with (12), gives

$$
|g_r|\le\frac{2R^2}{1+1}+\frac{(3/2)R^3}{1+3/2}
=R^2+\frac35R^3,
$$

$$
|g_a|\le\frac{(57/20)R^2}{2+1}+
\frac{(21/10)R^3}{2+3/2}
=\frac{19}{20}R^2+\frac35R^3.
\tag{18}
$$

Differentiating (16) gives \(\|D_{Y_0}X\|_{1/2}\le(1-K(R))^{-1}\). In particular,

$$
\|Dg_r\|\le
\frac{2R+(9/5)R^2}{1-K(R)}.
\tag{19}
$$

The resulting convenient strict bounds are

| Chart | \(|g_r|\) | \(|g_a|\) | \(\|Dg_r\|\) |
| --- | --- | --- | --- |
| Outer | \(<0.00164\) | \(<0.00156\) | \(<0.379\) |
| Inner | \(<0.000405\) | \(<0.000385\) | \(<0.066\) |

These are genuine graph bounds, not asymptotic remainder notation. Every tail on the graph tends to the planar equilibrium in rescaled coordinates and has \(r(t)\sim r_* /(T-t)\); it therefore gives a finite-time planar blowup. The fixed-space symmetry keeps \(J=0\), and an initial state with \(H=0\) retains that condition by the exact Hamiltonian flow.

## Exact phase adjustment

Fix a physical state \((q,\dot q)\), a reference \(u_0>0\), and let

$$
\ell=\log(u/u_0).
$$

The state is held fixed while \(u\) varies. Differentiation of (3)–(6) gives the exact scaling generator

$$
\begin{aligned}
\partial_\ell U_r&=r_*+\frac75U_r-\frac35\rho,&
\partial_\ell\rho&=-\frac25U_r+\frac85\rho,\\
\partial_\ell U_a&=\frac{10U_a-4\sigma}{7},&
\partial_\ell\sigma&=\frac{-3U_a+11\sigma}{7},\\
\partial_\ell p_1&=p_1-p_2,&
\partial_\ell p_2&=2p_2,\\
\partial_\ell x&=x,&
\partial_\ell y_x&=2y_x-\frac{x}{2\nu_x}.
\end{aligned}
\tag{20}
$$

The stable block in this generator has operator norm less than \(2.5\); the largest oscillator norm is \(\sqrt6<2.5\). Its forcing from \(U\) has norm at most \(|U|/2\). Thus

$$
|\partial_\ell Y|\le2.5d+\frac12|U|.
\tag{21}
$$

The following table states two sufficient phase boxes:

| Chart | Initial \(d_0\) | Initial \(|U_{r,0}|\) | Initial \(|U_{a,0}|\) | Allowed \(|\ell|\) |
| --- | --- | --- | --- | --- |
| Outer | \(\le0.024\) | \(\le0.0001\) | \(\le0.003\) | \(\le0.002\) |
| Inner | \(\le0.015\) | \(\le0.0001\) | \(\le0.003\) | \(\le0.001\) |

A closed bootstrap using (20)–(21) yields

| Chart | \(d\) | \(|U_r|\) | \(|U_a|\) | \(|\partial_\ell Y|\) | \(\partial_\ell U_r\) | \(|\partial_\ell U_a|\) |
| --- | --- | --- | --- | --- | --- | --- |
| Outer | \(<0.0242\) | \(<0.0026\) | \(<0.0031\) | \(<0.063\) | \((1.18,1.23)\) | \(<0.0183\) |
| Inner | \(<0.0151\) | \(<0.0014\) | \(<0.0031\) | \(<0.04\) | \((1.19,1.23)\) | \(<0.014\) |

For example, the outer bounds give \(d<0.024+0.002(0.063)<0.0242\), \(|U_r|<0.0001+0.002(1.23)<0.0026\), and \(|U_a|<0.003+0.002(0.0183)<0.0031\). The corresponding inner inequalities are also strict. The bootstrap bounds therefore hold throughout the closed phase interval, and \(Y\) stays within the appropriate graph domain.

Define the exact radial residual

$$
F(\ell)=U_r(\ell)-g_r(Y(\ell)).
\tag{22}
$$

In the outer box its derivative is greater than
\(1.18-0.379(0.063)>1.15\); in the inner box it is greater than
\(1.19-0.066(0.04)>1.187\). Moreover, \(F\) has strictly opposite signs at the two ends of the phase interval. For the inner box, for example,

$$
U_r(0.001)>-0.0001+0.001(1.19)=0.00109>0.000405>|g_r|,
$$

and the negative end has the opposite inequality. For the outer box use \(0.002(1.18)-0.0001=0.00226>0.00164\).

Therefore there is exactly one \(\ell_*\) in the stated interval satisfying \(F(\ell_*)=0\). This phase, and the remaining scalar

$$
D(q,\dot q;u_0)
=U_a(\ell_*)-g_a(Y(\ell_*)),
\tag{23}
$$

depend continuously on the physical state, the positive reference \(u_0\), and the accepted parameters. The local implicit function theorem also gives smooth dependence wherever the parameters are expressed in a smooth chart.

## Exact sign criterion

Let \(s\in\{-1,1\}\), assume one of the phase boxes above, and additionally suppose

$$
0.002\le sU_{a,0}\le0.003.
\tag{24}
$$

In the outer box,

$$
|U_a(\ell_*)-U_{a,0}|<0.00004,\qquad |g_a|<0.00156,
$$

so \(sD>0.0004\). In the inner box,

$$
|U_a(\ell_*)-U_{a,0}|<0.000014,\qquad |g_a|<0.000385,
$$

and therefore

$$
\boxed{sD>0.0016.}
\tag{25}
$$

The negative planar ray uses the exact parity
\((r,h,\dot r,\dot h)\mapsto(-r,-h,-\dot r,-\dot h)\) before forming the coordinates. This preserves the accepted potential, energy, and fixed-space condition.

For application to an occupied shooting curve, a separate validated finite-flight argument must provide a continuous family of physical states and a continuous choice of \(u_0>0\), contained in one phase box, with its two endpoint \(U_a\) values satisfying (24) for opposite signs. Then (23) and the intermediate value theorem produce a member with \(D=0\); its exact radial and axial coordinates both lie on the local graph, which attaches it to an actual planar blowup tail. Endpoint estimates alone do not establish continuity through the intervening flight. No quantum boundary condition or normalizable state follows from this classical attachment criterion.

## Continuous family phase

The radial phase needed for continuity along an entire shooting family also exists under the alternative input bounds

$$
d_0\le0.005,\qquad |U_{r,0}|\le0.0001,\qquad
|U_{a,0}|\le0.0054,\qquad |\ell|\le0.001.
\tag{26}
$$

This extension uses the already established inner graph on \(d\le0.016\), with \(|g_r|<0.000405\) and \(\|Dg_r\|<0.066\). It imposes no sign condition on the interior of the shooting family.

Bootstrap

$$
d<0.0051,\qquad |U_r|<0.0014,\qquad |U_a|<0.0055.
$$

Then \(|U|<0.0057\), and the exact generator (20) gives

$$
|\partial_\ell Y|<0.016,\qquad
1.20<\partial_\ell U_r<1.23,\qquad
|\partial_\ell U_a|<0.011.
\tag{27}
$$

The bootstrap closes strictly because
\(0.005+0.001(0.016)<0.0051\),
\(0.0001+0.001(1.23)<0.0014\), and
\(0.0054+0.001(0.011)<0.0055\).
In particular, the entire phase interval stays within the inner graph domain. Its exact radial residual satisfies

$$
\partial_\ell F>
1.20-0.066(0.016)>1.198,
$$

$$
F(0.001)>0.000695,\qquad
F(-0.001)<-0.000695.
\tag{28}
$$

Thus every state in (26) has exactly one radial root in the stated phase interval. The root and the exact axial residual (23) are continuous over any continuous family satisfying (26), including continuous reference \(u_0>0\) and parameters. Endpoint states satisfying the original inner sign hypotheses (24) retain their previously proved margins \(sD>0.0016\). The whole-family axial bound \(0.0054\) is used only for radial phase existence and continuity; the sharper axial bounds are required only at the two sign endpoints.

This continuation-only extension was checked by `uv run python spectator-planar-tail-graph-bound.py family`, which evaluates just the new rational bootstrap and radial comparisons. It does not rerun the polynomial coefficient certificate or the preceding graph calculations.
