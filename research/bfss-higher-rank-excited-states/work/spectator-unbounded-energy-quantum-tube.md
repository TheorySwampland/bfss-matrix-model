# Spectator unbounded-energy quantum tube

Date: 2026-10-20. Batch: 063. Status: an all-occupied-energy logarithmic estimate with a bounded observable, an actual minimal-domain form limit, and an unweighted genuine-normal collar at a common quantum resolution; new results await independent review. The unit [ENTRY](../ENTRY.md) was read fully. The input is the accepted [occupied-region estimate](spectator-occupied-region-quantum-tube.md), including its full Clifford fiber, symplectic occupied base, and canonical transfer. No unchanged certificate, coefficient computation, or proof is rerun.

## Result

Retain the actual operator

$$
P_{h,\zeta}
=\tfrac12(hD)^{\mathsf T}G(hD)+\mathcal V_4+hF-\zeta h^{4/3},
\qquad \zeta\in\mathbb R,
\tag{1}
$$

on its inherited minimal domain, with all 45 configuration variables and the complete finite Clifford fiber. Write

$$
q_N=(b,c)\in\mathbb R^{37},\qquad
p_N=(p_b,p_c)\in\mathbb R^{37},
\qquad
S_h=\tfrac12|hD_s|^2+\tfrac\kappa4|s|^4.
\tag{2}
$$

Fix \(E_0>0\), independent of \(h\), and fixed nested compact occupied shape regions strictly inside the dimensionless open region of the input theorem. The shape restrictions include small shear eccentricity, shear-plane distance from the physical Cartan orbit, independent \(|H_a/H_s-1|\), and spin angular momentum. The spin plane is unrestricted. All occupied phases over those shape regions are included. The occupied energy has a lower bound and no upper bound.

Set

$$
E_j=2^jE_0,\qquad
t_j=2^j,\qquad
h_j=hE_j^{-3/4}=h_0t_j^{-3/4},\qquad
H=E_0h_0=hE_0^{1/4}.
\tag{3}
$$

Fix \(0<\nu<1/3\). For

$$
h_0^{-\nu}\le R\le\epsilon h_0^{-1/3},
\qquad
r_j=\sqrt{h_j}\,R,
\qquad
L=\log(K_0^2R^2),
\tag{4}
$$

there are uniformly bounded inner operators \(X_j\), genuine-normal collar operators \(\Gamma_j\), and exact occupied-energy spectral cutoffs \(F_j=f(S_h/E_j)\). Their positive sums

$$
\mathcal M_{h,R}(u)=\sum_{j\ge0}\|X_jF_ju\|^2,
\qquad
\mathcal C_{h,R}(u)=\sum_{j\ge0}\|\Gamma_jF_ju\|^2
\tag{5}
$$

are finite for every \(u\in L^2\), with

$$
\mathcal M_{h,R}(u)+\mathcal C_{h,R}(u)\le C\|u\|^2.
\tag{6}
$$

For every actual minimal-domain vector,

$$
\boxed{
\frac{cH}{L}\mathcal M_{h,R}(u)
\le
C\|P_{h,\zeta}u\|\,\|u\|
+CH\mathcal C_{h,R}(u)
+CH\,\mathcal E_N(h_0,R)\|u\|^2,
}
\tag{7}
$$

where \(N\) is arbitrarily large and

$$
\mathcal E_N(h_0,R)
=h_0R^2+\frac{\sqrt{h_0}}R
+\frac{\sqrt{h_0}}{R^3}
+h_0+\frac{\sqrt{h_0}}L+R^{-N}.
\tag{8}
$$

Constants can depend on the fixed shape regions, \(E_0,\nu,N\), and fixed \(\zeta\), but not on the upper occupied energy or the number of bands. Uniformly in (4),

$$
L\,\mathcal E_N(h_0,R)\longrightarrow0.
\tag{9}
$$

The collar in (5) is unweighted in energy. No occupied-energy moment or extra collar-form domain is required. The statement controls the positive dyadic frame (5); it does not identify it with an ordinary Euclidean Husimi mass at unbounded energy.

At the endpoint \(R=\epsilon h_0^{-1/3}\), a normalized family with \(\liminf\mathcal M_{h,R}>0\) and residual \(o(h^{4/3})\) satisfies

$$
\mathcal C_{h,R}(u_h)\ge\frac{c}{\log(1/h)}.
\tag{10}
$$

Conversely, if the inner mass stays positive and \(\mathcal C_{h,R}=o(1/L)\), then

$$
\|P_{h,\zeta}u_h\|\ge\frac{c\,hE_0^{1/4}}{L}.
\tag{11}
$$

Thus escape solely through \(H_s\to\infty\), while remaining in the common-resolution tube and the certified occupied shape region, does not remove the genuine-normal collar alternative.

## Physical tube

The quartic dilation for band \(E_j\) uses

$$
q=E_j^{1/4}Q,\qquad
p=E_j^{1/2}\Pi.
\tag{12}
$$

The \(j\)-th inner tube has, up to uniform constants from the accepted adapted normal coordinates,

$$
E_j^{-1/2}|q_N|^2+E_j^{-1}|p_N|^2\lesssim r_j^2.
\tag{13}
$$

The symbol of \(\Gamma_j\) is supported in a fixed-ratio annulus for the left side of (13), between \(r_j^2/B^2\) and \(B^2r_j^2\), with a fixed padded occupied shape cutoff. Only these 74 normal phase variables enter the annulus. Changing an occupied energy, angular momentum, or polarization inside the allowed shape region creates no additional leading collar.

Equivalently, because \(H_s\asymp E_j\) on a band, (13) is

$$
\rho_{H_s}(q_N,p_N)^2
:=
H_s^{1/4}|q_N|^2+H_s^{-1/4}|p_N|^2
\lesssim hR^2.
\tag{14}
$$

At the largest common resolution,

$$
hR^2=\epsilon^2h^{1/3}E_0^{1/2},
\tag{15}
$$

and the separate physical widths are

$$
\begin{aligned}
|q_N|&\lesssim
\epsilon E_0^{1/4}h_0^{1/6}t_j^{-1/8},\\
|p_N|&\lesssim
\epsilon E_0^{1/2}h_0^{1/6}t_j^{1/8}.
\end{aligned}
\tag{16}
$$

Their product has size \(\epsilon^2h^{1/3}E_0^{1/2}\), independent of \(j\). Position narrows and momentum broadens at increasing occupied energy. Both are narrower, by \(t_j^{-1/4}\), than their counterparts in the individually maximal reference tube \(r_j=\epsilon h_j^{1/6}\). The energy-dependent expression (14) describes a family of tubes; replacing the fixed number \(E_j\) by the phase-space function \(H_s\) is not being asserted to define a canonical transformation.

## Exact scaling and spectral frame

Let \(\mathscr U_E\) be the \(L^2\)-unitary configuration dilation

$$
(\mathscr U_Ev)(q)=E^{-45/8}v(E^{-1/4}q).
\tag{17}
$$

Quartic homogeneity, linearity of the Clifford coefficient, and the exponent of the spectral parameter give the exact relation

$$
\mathscr U_E^{-1}P_{h,\zeta}\mathscr U_E
=E\,P_{hE^{-3/4},\zeta}.
\tag{18}
$$

In particular, no Clifford eigenspace is selected by scaling. The constant real scalar spectral term commutes with every observable below.

Choose a fixed real smooth \(f\) supported in a compact subinterval of \((0,\infty)\), with dyadic dilates covering \([E_0,\infty)\). The profiles can be chosen so that

$$
\sum_{j\ge0}f(\lambda/E_j)^2\le M
\quad(\lambda\ge0),\qquad
\sum_{j\ge0}f(\lambda/E_j)^2\ge c_0
\quad(\lambda\ge E_0).
\tag{19}
$$

The positive confining shear operator \(S_h\) is self-adjoint independently of the indefinite full operator. Its spectral calculus supplies

$$
F_j=f(S_h/E_j),\qquad
\sum_{j\ge0}F_j^2\le MI.
\tag{20}
$$

Thus \(T:u\mapsto(F_ju)_{j\ge0}\) is a bounded map into the Hilbert direct sum. Uniform bounds for \(X_j,\Gamma_j\) immediately prove (6). Fixed padded spectral profiles obey the same Bessel bound when needed.

The local occupied cutoffs may be chosen in the original product form, with the normal cutoff independent of the occupied variables. A padded shear spectral cutoff is then microlocally the identity on the occupied support with error \(O(h_j^M)\) for every fixed \(M\), uniformly in the shrinking normal scale: the comparison takes place only in the occupied shear factor. There is no need to differentiate the normal cutoff in that comparison. This also holds with any fixed polynomial operator weight after increasing \(M\).

## Two-parameter local estimate

The accepted fixed-band theorem used \(r\ge t^{1/2-\nu}\) to turn separated-support errors into arbitrary powers of \(t\). That lower bound is not uniform for \(t=h_j\) as \(j\to\infty\) with (4). Here the independent parameters are

$$
0<t\le h_0,\qquad
r=\sqrt t\,R,\qquad
\theta=\frac t{r^2}=R^{-2}.
\tag{21}
$$

The required replacements are explicit. Normal dilation to scale \(r\) gives the effective Weyl parameter \(\theta\). Heat estimates and the logarithmic positive commutator use \(r/\sqrt t=R\), while fixed occupied symbols retain parameter \(t\). On the entire range (4),

$$
\theta\longrightarrow0,\qquad
\frac{r^3}{\sqrt t}=tR^3\le h_0R^3\le\epsilon^3.
\tag{22}
$$

The second inequality is precisely the small quartic-normal remainder condition in the accepted construction.

In a local adapted chart, the observable depends only on the selected hyperbolic variables. Consequently \(p_\Sigma^w\) and the complementary quadratic \(Q_{\rm rest}^w\) commute with it exactly. The selected quadratic commutator has size \(t/L\). The normal quartic error has size

$$
C\frac{\sqrt t\,r^3}{L}
\le C\epsilon^3\frac tL,
\tag{23}
$$

and is absorbed by choosing \(\epsilon\) small. Separate scalar parity is what makes this remainder quartic. The full Clifford heat error is \(Ct^{3/2}/L\); the fixed canonical-transfer error is \(Ct^2\). The occupied invariant cutoff has classical drift \(O(r^2)\), contributing \(Ctr^2+Ct^2\). The genuine normal boundary has leading size \(t\), with the explicit remainders \(t^2/r+t^3/r^3\).

Separated-support replacements at the shrinking scale occur in these commutator or boundary pairings. Their normalized operators already carry \(t\). In particular, normal cutoffs are commuted with the original polynomial operator before any off-diagonal replacement, and the quartic term is transferred with its normal cubic derivative weight. Normal integration by parts therefore gives

$$
C_Nt\,\theta^N,
\tag{24}
$$

rather than a bare \(C_N\theta^N\). There is no separate estimate of a transported \(p_\Sigma u\): its exact commutation in the adapted chart is retained. Such a separate estimate would destroy the factor \(t\) needed for the infinite energy sum.

It follows that the properly compact-phase localized, bounded, self-adjoint reference observable \(B_{t,r}\) has the bounded-form lower estimate

$$
\begin{aligned}
\langle v,i[P_{t,\zeta},B_{t,r}]v\rangle
\ge{}&
\frac{ct}{L}\|X_{t,r}v\|^2
-Ct\|\Gamma_{t,r}v\|^2\\
&-C\left(
tr^2+\frac{t^2}{r}+\frac{t^3}{r^3}
+t^2+\frac{t^{3/2}}L+tR^{-N}
\right)\|v\|^2 .
\end{aligned}
\tag{25}
$$

The integer \(N\) in the last term has been renamed. Fixed-support arbitrary powers of \(t\) may be included in the displayed remainder. Proper compact-phase sandwiches make the local commutator a bounded operator for each fixed \(t,r\), so (25), first proved on the smooth core, holds for all \(L^2\) inputs. This fact does not assert that an unsandwiched occupied spectral cutoff preserves the full minimal domain.

Scale \(B_{h_j,r_j}\) back with (17) and call the resulting physical observable \(B_j\). The same notation \(X_j,\Gamma_j\) denotes the scaled inner and collar operators. All have uniform operator norms.

## Bounded infinite observable

Set

$$
a_j=t_j^{-1/4}.
\tag{26}
$$

The central cancellation is

$$
a_jE_jh_j=H.
\tag{27}
$$

For a finite energy sum define

$$
C_J=\sum_{j=0}^J a_jF_jB_jF_j.
\tag{28}
$$

Every \(C_J\) is bounded and self-adjoint. In fact,

$$
C=T^*\operatorname{diag}(a_jB_j)T,\qquad
\|C-C_J\|\le CM\,2^{-(J+1)/4}.
\tag{29}
$$

This gives convergence in operator norm and a uniform bound for \(C\). In particular, the full residual is paired with \(C_Ju\) before any termwise norm estimate:

$$
|\langle u,i[P_{h,\zeta},C_J]u\rangle|
\le C\|P_{h,\zeta}u\|\,\|u\|.
\tag{30}
$$

There is no residual multiplied by an unbounded number of occupied-energy bands.

The main part of the finite commutator is

$$
\sum_{j=0}^J a_jF_j\,i[P_{h,\zeta},B_j]F_j.
\tag{31}
$$

Apply the bounded-form statement (25) to \(F_ju\), without asserting \(F_ju\in D(P_{\min})\). Equations (27) and (20) sum every local remainder. For example,

$$
\sum_j a_jE_jh_jR^{-N}\|F_ju\|^2
\le MH R^{-N}\|u\|^2.
\tag{32}
$$

This is a spectral Bessel sum, not a sum of identical global norm errors. Also

$$
\begin{gathered}
r_j^2\le h_0R^2,\qquad
\frac{h_j}{r_j}\le\frac{\sqrt{h_0}}R,\qquad
\frac{h_j^2}{r_j^3}\le\frac{\sqrt{h_0}}{R^3},\\
h_j\le h_0,\qquad
\frac{\sqrt{h_j}}L\le\frac{\sqrt{h_0}}L.
\end{gathered}
\tag{33}
$$

These inequalities yield (8) for the main commutator sum.

## Occupied spectral boundary

The extra terms from commuting \(P\) with \(F_j\) require their actual operator structure. The accepted parity and quartic decomposition give

$$
P_{h,\zeta}
=S_h+P_{\rm rest,h,\zeta}
+\sum_{ik}s_is_kR_{ik}(c,b)+hF_s(s),
\tag{34}
$$

where the \(R_{ik}\) are quadratic and \(P_{\rm rest}\) commutes with every function of \(S_h\). Therefore

$$
[P_{h,\zeta},F_j]
=\sum_{ik}R_{ik}(c,b)[s_is_k,F_j]+h[F_s(s),F_j].
\tag{35}
$$

The multipliers \(R_{ik}\) are globally unbounded. They are used only next to the fully localized \(B_j\).

In normalized band variables, the confining factor estimate

$$
\|[Q_iQ_k,f(S_t)]\|
+\|[F_s(Q),f(S_t)]\|\le Ct
\tag{36}
$$

follows from the resolvent functional calculus and
\([S_t,Q_iQ_k](S_t+1)^{-1}=O(t)\); the corresponding estimate for the linear coefficient is weaker and follows in the same way. The compact support of \(f\) permits the needed graph weights. Normal quadratic multiplication next to \(B_{t,r}\) has norm \(C(r^2+t)\), including its cutoff and quantization error. Exact scaling then gives

$$
\|[P_{h,\zeta},F_j]B_jF_j\|
\le CE_jh_j(r_j^2+h_j).
\tag{37}
$$

The Clifford contribution is included: its additional factor \(h_j\) gives the \(E_jh_j^2\) term.

The two adjoint spectral-boundary series converge in operator norm, since

$$
\begin{aligned}
\sum_{j\ge0}a_j
\|[P_{h,\zeta},F_j]B_jF_j\|
&\le CH\sum_{j\ge0}(r_j^2+h_j)\\
&\le CH(h_0R^2+h_0).
\end{aligned}
\tag{38}
$$

This proves that the energy boundary has already been absorbed in (8). No estimate of an unbounded normal quadratic multiplier on \(u\) is used. It also explains why replacing exact spectral sandwiches by unrelated bandwise global norm errors would be insufficient.

## Minimal-domain limit

For each fixed \(h>0\) and finite \(j\), the compact spectral support of \(F_j\) selects a finite-dimensional subspace in the confining shear factor, with Schwartz eigenfunctions. The remaining proper compact-phase sandwiches in \(B_j\) make \(F_jB_jF_j\) map the full Hilbert space into Schwartz functions in all configuration variables. Radial truncation of such functions converges in the polynomial graph norm, so their image lies in the inherited minimal domain.

For every finite \(J\), the commutator identity and the inequality obtained from (25), (31), and (38) consequently extend from the core to every \(u\in D(P_{\min})\). The infinite observable is handled through the form

$$
\mathfrak c_C(u)
=i\bigl(
\langle P_{h,\zeta}u,Cu\rangle
-\langle Cu,P_{h,\zeta}u\rangle
\bigr),
\qquad u\in D(P_{\min}).
\tag{39}
$$

Inner products are linear in the second argument. Operator-norm convergence in (29) proves

$$
\mathfrak c_{C_J}(u)\longrightarrow\mathfrak c_C(u),
\qquad
|\mathfrak c_C(u)|\le C\|P_{h,\zeta}u\|\,\|u\|.
\tag{40}
$$

The positive inner and collar sums converge monotonically and are bounded by (6). The spectral-boundary series converges by (38). Passing to the limit yields (7) for the actual minimal domain.

No domain invariance of the single \(F_j\), and no operator-domain assertion \(Cu\in D(P_{\min})\), is needed. In particular, applying a bandwise residual estimate to \(F_ju\) would be an unjustified shortcut: (35) contains unbounded transverse multipliers. The complete observable is formed before using the graph identity.

## Individually maximal tube

For comparison, keep the largest local radii

$$
\widehat r_j=\epsilon h_j^{1/6},\qquad
L_j=\log(K_0^2\widehat r_j^2/h_j)
=L_0+\tfrac j2\log2,
\tag{41}
$$

where \(L_0=\log(K_0^2\epsilon^2h_0^{-2/3})\). The same exact spectral construction yields two different conclusions.

With \(a_j=t_j^{-1/4}\), both the observable and collar are bounded and

$$
cH\sum_j\frac{\|\widehat X_jF_ju\|^2}{L_j}
\le C\|P_{h,\zeta}u\|\,\|u\|
+CH\sum_j\|\widehat\Gamma_jF_ju\|^2
+o(H/L_0)\|u\|^2.
\tag{42}
$$

The positive mass is now weakened at high energy.

Alternatively choose

$$
\widehat a_j=t_j^{-1/4}\frac{L_j}{L_0}.
\tag{43}
$$

These weights still tend to zero and are summable uniformly for small \(h\), so the observable remains bounded. The resulting estimate is

$$
\frac{cH}{L_0}\sum_j\|\widehat X_jF_ju\|^2
\le C\|P_{h,\zeta}u\|\,\|u\|
+CH\sum_j\frac{L_j}{L_0}\|\widehat\Gamma_jF_ju\|^2
+o(H/L_0)\|u\|^2.
\tag{44}
$$

Here the collar is a genuine positive energy-weighted form. It can be infinite on the minimal domain; (44) is informative when that displayed form is finite, without an additional approximation assumption. Its unbounded logarithmic weight cannot be silently dropped. In the local hyperbolic model, the travel time between the quantum core and the outer radius is proportional to \(L_j\), whereas crossing a fixed-ratio collar takes bounded time. This is the same ratio as the positive term and collar term in the logarithmic commutator. It explains the obstruction within this escape construction, without asserting a BFSS spectral counterexample or an impossibility theorem for every other observable.

The common-resolution choice (4) removes the weight by making that travel logarithm the same in every band. Its narrower high-energy geometry is therefore part of the theorem, not a disposable feature of the proof.

## Remaining issue

At the endpoint of (4),

$$
Hh_0R^2=\epsilon^2Hh_0^{1/3}=\epsilon^2h^{4/3},
\tag{45}
$$

and every other term in (8) is \(o(H/L)\). This proves (10) and (11), with no occupied-energy upper bound. It does not control mass outside the certified occupied shape region, or beyond the actual normal collars.

In particular, neither the spectral frame nor the infinite graph-form limit gives a no-return statement after a normal excursion. The separate [tetrahedral-channel return result](spectator-tetrahedral-channel-return.md) proves recurrence from a finite-area section in an exact scalar channel, including almost-everywhere return to arbitrarily thin \((c,p_c)\) collars for the channel's invariant section measure. That measure and return map have not been matched to the full quantum collar flux (5), which retains all perpendicular directions and the Clifford fiber. Turning the forced collar mass into a global spectral obstruction still requires that exterior propagation or return argument.
