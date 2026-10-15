# Full transverse logarithmic propagation

Date: 2026-10-16. Batch: 053. Status: explicit exponential bounds for the actual ambient variational flow, its full 32-mode constrained normal cocycle, the complete Clifford transport, and every prescribed finite derivative of the flow. The bounds remain valid when the central trajectory reaches unbounded separation. They give a genuine logarithmic time window, quantitative phase-slice conditioning, and a concrete packet-localization budget. The physical same-source current continuation is in [exact current transport](exact-current-transport.md). These deductions await independent review.

The unit [ENTRY](../ENTRY.md) was read in full. The source and departure datum remain those of [target-height compact core response](target-height-compact-core-response.md), and the normal bundle is the one constructed in [full transverse central return](full-transverse-central-return.md). No numerical continuation or unchanged certificate is rerun.

## Energy bound without a compact excursion assumption

Use the Hilbert--Schmidt norm on Hermitian matrices and the Euclidean sum norm on nine matrix tuples. The scalar principal Hamiltonian is

$$
p(X,P)=\frac12\|P\|^2+\frac12\sum_{I<J}\|[X_I,X_J]\|^2.
\tag{1}
$$

Fix a compact set of initial phase points and a positive number $E_*$ bounding their scalar energies, including a fixed initial neighborhood needed for differentiation. Conservation of (1) gives

$$
\|P(t)\|\le\sqrt{2E_*},\qquad
\|X(t)\|\le C_0+\sqrt{2E_*}\,t,\qquad
\left(\sum_{I<J}\|[X_I,X_J]\|^2\right)^{1/2}
\le\sqrt{2E_*}.
\tag{2}
$$

Thus the full Hessian need not be uniformly bounded: its positive oscillator part can grow quadratically in time. Applying ordinary Gronwall directly to its entries loses the structure needed below.

For a variation $Y$, define

$$
(L_XY)_{IJ}=[Y_I,X_J]+[X_I,Y_J].
\tag{3}
$$

The exact configuration Hessian has the decomposition

$$
D^2V(X)=L_X^*L_X+B_X,\qquad
\langle B_XY,Y\rangle
=-2\sum_{I<J}\operatorname{Tr}[X_I,X_J][Y_I,Y_J].
\tag{4}
$$

The elementary commutator bound $\|[A,B]\|\le2\|A\|\|B\|$ gives the safe constants

$$
\|B_X\|\le4\sqrt{E_*},\qquad
\|L_P\|\le4\sqrt{E_*},\qquad
\|L_X\|\le2\sqrt2\|X\|.
\tag{5}
$$

For the actual ambient variational equation $\dot Y=Q,\ \dot Q=-(L_X^*L_X+B_X)Y$, put

$$
\mathcal E_Y=\|Q\|^2+\|L_XY\|^2+\|Y\|^2.
\tag{6}
$$

Differentiating (6) cancels the potentially large $L_X^*L_X$ terms exactly:

$$
\mathcal E_Y'
=2\langle Q,(I-B_X)Y\rangle
+2\langle L_XY,L_PY\rangle,\qquad
|\mathcal E_Y'|\le(1+8\sqrt{E_*})\mathcal E_Y.
\tag{7}
$$

Set

$$
\kappa=\frac{1+8\sqrt{E_*}}2,\qquad
b_s=(1+8\|X(s)\|^2)^{1/2}.
\tag{8}
$$

If $S(t,s)=D\phi^{t-s}(\gamma(s))$ is the complete 144-dimensional symplectic variational flow, then

$$
\|S(t,s)\|\le b_s e^{\kappa|t-s|},\qquad
\|S(t,s)^{-1}\|\le b_t e^{\kappa|t-s|}.
\tag{9}
$$

In particular, uniformly over the fixed initial compact family,

$$
\|S(t,0)\|\le Ce^{\kappa t},\qquad
\|S(t,0)^{-1}\|\le C(1+t)e^{\kappa t}.
\tag{10}
$$

This argument applies to the complete BFSS scalar energy shell, not merely to a selected central transverse block. Large positive frequencies are included in the energy (6); indefinite bounded terms remain in (7).

## Finite derivative hierarchy

Write the ambient vector field as $f(X,P)=(P,-\nabla V(X))$. Along the set under consideration,

$$
\|D^2f(\gamma(t))\|\le C(1+t),\qquad
\|D^3f\|\le C,\qquad D^jf=0\quad(j\ge4).
\tag{11}
$$

For each fixed $m\ge1$, differentiating the flow equation $m$ times and using variation of constants with (9) gives

$$
\|D^m\phi^t\|
\le C_m(1+t)^{2(m-1)}e^{m\kappa t}.
\tag{12}
$$

Here is the relevant induction. Each forcing term is either $D^2f$ times two lower flow derivatives whose orders sum to $m$, or $D^3f$ times three such derivatives. The factor $b_s$ in the propagation from $s$ to $t$ contributes at most another $1+s$. For a two-factor term the polynomial power is at most $2+2(m-2)=2(m-1)$, and its exponential factor before integration is $e^{\kappa(t-s)}e^{m\kappa s}$. The time integral costs a fixed $m$-dependent constant because $m>1$. The three-factor term has a smaller polynomial power. This proves (12), with the case $m=1$ supplied by (10).

The inverse flow on the image of the initial compact set satisfies

$$
\|D^m\phi^{-t}\|\le C_m(1+t)^{q_m}e^{m\kappa t}
\tag{13}
$$

for a finite integer $q_m$. Running the same hierarchy backward introduces polynomial factors from the starting position $\|X(t)\|=O(1+t)$, but does not replace $m\kappa$ by an unspecified exponential rate. This precise dependence on derivative order is useful for the logarithmic symbol budget.

## Actual normal cocycle

On the nonaxial central family,

$$
X_i=xT_i,\quad P_i=\dot xT_i\quad(i\le3),\qquad
(X_4,X_5)=d(D,E),\quad(P_4,P_5)=\dot d(D,E).
\tag{14}
$$

Let $\mathcal O_t$ be the 38-dimensional combined color and spatial orbit tangent. Let $K$ be the fixed four-dimensional tangent space of the exact central subsystem, using orthonormal ambient position and momentum coordinates. The proof of the preceding batch implies the following stronger concrete representation. The space $K$ is $J$-invariant and Euclidean orthogonal to $\mathcal O_t$: color orthogonality follows from $\operatorname{Tr}A[\xi,A]=0$, and spatial orthogonality follows from the orthogonality of the five color matrices and the vanishing diagonal of an antisymmetric spatial generator.

Since the moment maps vanish, $\mathcal O_t$ is isotropic. A canonical horizontal representative of the constrained normal quotient is therefore

$$
\mathcal N_t=(\mathcal O_t\oplus J\mathcal O_t\oplus K)^\perp,
\qquad \dim\mathcal N_t=64.
\tag{15}
$$

It is $J$-invariant. Its orthogonal projection has norm one. Since the exact flow preserves the moment maps and the central subsystem, the induced normal symplectic map and its inverse are

$$
\Phi_{\mathcal N}(t,s)=P_{\mathcal N_t}S(t,s)|_{\mathcal N_s},
\qquad
\Phi_{\mathcal N}(t,s)^{-1}
=P_{\mathcal N_s}S(t,s)^{-1}|_{\mathcal N_t}.
\tag{16}
$$

For example, $S(t,s)n$ is orthogonal symplectically to both $\mathcal O_t$ and $K$, so its difference from the horizontal representative belongs to $\mathcal O_t$. This proves (16). Consequently (9)--(10) hold for the full 32-mode cocycle with no extra orbit-Gram loss.

The exact involution of the preceding batch commutes with the ambient flow, the horizontal projection, and $J$. Thus its 22-even/10-odd split is preserved. In orthonormal symplectic endpoint frames, metaplectic conjugation gives, for every prescribed fixed mixed word of length $k+\ell$,

$$
\|Z_+(t)^kZ_-(t)^\ell v_2(t)\|
\le C_{k,\ell}e^{(k+\ell)\kappa t}
h^{k/2+\ell/3}.
\tag{17}
$$

Finite sums of word orderings are understood. Equation (17) uses the departure moment bounds and the full quadratic transport; no massive-mode projection is made. At $t=c\log(1/h)$, its even and odd width bounds are respectively $O(h^{1/2-\kappa c})$ and $O(h^{1/3-\kappa c})$. In particular, both shrink for $c<1/(3\kappa)$.

## Quantitative phase conditioning

The central energy and equations are

$$
E=3\dot x^2+2\dot d^2+3x^4+12x^2d^2,\qquad
\ddot x=-(2x^2+4d^2)x,\qquad
\ddot d=-6x^2d.
\tag{18}
$$

For $\ddot y=-q(t)y$, $q\ge0$, use

$$
W_y=y^2+\frac{\dot y^2}{1+q},\qquad
|W_y'|\le
\left(1+\frac{|q'|}{1+q}\right)W_y.
\tag{19}
$$

For $q_x=2x^2+4d^2$, write $q_x=|(\sqrt2x,2d)|^2$. Then $|q_x'|/(1+q_x)\le\sqrt{2\dot x^2+4\dot d^2}\le\sqrt{2E}$. For $q_d=6x^2$, the analogous bound is $\sqrt6|\dot x|\le\sqrt{2E}$. Hence, putting $a=(1+\sqrt{2E_*})/2$,

$$
x(t)^2+\dot x(t)^2\ge W_{x,0}e^{-2at},\qquad
d(t)^2+\dot d(t)^2\ge W_{d,0}e^{-2at},
\tag{20}
$$

where

$$
W_{x,0}=x_0^2+\frac{\dot x_0^2}{1+2x_0^2+4d_0^2},
\qquad
W_{d,0}=d_0^2+\frac{\dot d_0^2}{1+6x_0^2}.
\tag{21}
$$

Both prefactors have positive minima over the fixed compact nonaxial departure family.

There is also a direct orbit-Gram estimate. Use the fixed Lie complement to the inactive spatial $\mathfrak{so}(4)$, with norm $\operatorname{Tr}\xi^2+\tfrac12\operatorname{Tr}\Omega^*\Omega$, and let $A_t$ be its infinitesimal orbit map. Then

$$
A_t^*A_t\ge
\frac29\min(x^2+\dot x^2,d^2+\dot d^2)\,I
\ge c_0e^{-2at}I.
\tag{22}
$$

A block derivation records why this is uniform even when the two central phase vectors are parallel. Write $\xi=\alpha_iT_i+\beta D+\gamma E+\sigma_iS_i$, with $S_1=S_{23},S_2=S_{31},S_3=S_{12}$ and every color basis vector of squared norm two. Put $u=(x,\dot x)$, $z=(d,\dot d)$, $A=|u|$, $B=|z|$. Projection of the orbit variation onto the color complement of $\operatorname{span}\{T_i,D,E\}$ has squared norm exactly

$$
8B^2|\alpha|^2+12A^2(\beta^2+\gamma^2)+4A^2|\sigma|^2.
\tag{23}
$$

The remaining spatial $TT$ block contributes $4A^2|\omega+L\alpha|^2$, where $L$ is an orthogonal signed permutation. Together with the first term of (23), it controls $2\min(A^2,B^2)(|\alpha|^2+|\omega|^2)$. The mixed $TC$ block consists of two arrays with forms $uH\sigma\pm z\Omega_{TC}$ and $zH\sigma\pm u\Omega_{TC}$, with fixed signs and $\|H\sigma\|=2|\sigma|$, and twice their squared norms. If $A\ge B$, the second array gives $A\|\Omega_{TC}\|\le\|R_2\|+2B|\sigma|$; if $A\le B$, the first gives the corresponding inequality with $A,B$ exchanged. Thus the mixed block plus $4A^2|\sigma|^2$ controls $\tfrac49\min(A^2,B^2)(|\sigma|^2+\|\Omega_{TC}\|^2)$. The remaining active--inactive and $CC$ spatial blocks directly control their coefficients with constants at least two. Converting the color coefficient norm to the stated invariant Lie norm proves the safe constant $2/9$ in (22).

Formula (22), the polynomial orbit map, and the finite-dimensional implicit-function construction give finite-order phase-slice jets bounded by $C_me^{C_mt}$, on chart radii bounded below by $ce^{-Ct}$. One may use $P_{\mathcal O}=A(A^*A)^{-1}A^*$ and (15) to construct the horizontal projector. Its Kato frame equation has a skew, $J$-commuting, parity-preserving generator; the frame stays orthonormal instead of acquiring a double exponential norm. The six residual $SO(4)$ moment constraints and their quantum covariance remain. No smooth nonlinear quotient by this residual group is asserted.

The color phase matrix $Z=(X_1,\ldots,X_9,P_1,\ldots,P_9)$ has its five nonzero singular values $\sqrt{2(x^2+\dot x^2)}$, three times, and $\sqrt{2(d^2+\dot d^2)}$, twice. Therefore its distance from every color phase matrix of rank at most three is at least $ce^{-at}$. In particular,

$$
\operatorname{dist}(\gamma(t),\text{breathing-core group orbit})
\ge ce^{-at}.
\tag{24}
$$

This is a quantitative growing-time estimate. The stronger parabolic access-time estimate is a separate property of the local incoming core dynamics.

## Complete Clifford evolution and nonlinear accuracy

In the fixed ambient Clifford frame,

$$
F(\gamma(t))=x(t)F_T+d(t)F_C,\qquad
i\partial_tC_\gamma=F(\gamma(t))C_\gamma,\qquad
C_\gamma^*C_\gamma=I.
\tag{25}
$$

Although $\|F(\gamma(t))\|=O(1+t)$, its complete propagator has norm one. Unitary Duhamel differentiation and (12) imply

$$
\|D^m C_\gamma(t)\|\le C_m(1+t)^{r_m}e^{m\kappa t}
\tag{26}
$$

for each fixed derivative order in the initial data. The noncommuting matrices $F_T,F_C$ are retained. Passing to a physical moving frame retains its endpoint representation lifts and Hermitian connection; it does not select an eigenline.

The exact parity still rules out a purely odd scalar cubic. Thus the first nonlinear normal correction has a small power of $h$, rather than the order-one expression $(h^{1/3})^3/h$. In an actual reduced symplectic chart, the finite chart-jet bounds following (22), together with (17), give finite constants $\Gamma_3,\Gamma_4,\Gamma_F$ such that a Duhamel comparison with the full quadratic and central-Clifford approximation is bounded by

$$
C(1+T)^q
\left(
h^{1/6}e^{\Gamma_3T}
+h^{1/3}e^{\Gamma_4T}
+h^{1/3}e^{\Gamma_FT}
\right).
\tag{27}
$$

Only moments of the quadratic approximation enter this comparison; nonlinear preservation of Schwartz seminorms is unnecessary. Write $ce^{-\Gamma_{\rm chart}T}$ for a lower bound on the available chart radius. Insert a cutoff inside that radius and use the fixed higher moments to control its tail. Equation (27) gives a sufficient small-$c$ logarithmic window whenever $c<\min\{(6\Gamma_3)^{-1},(3\Gamma_4)^{-1},(3\Gamma_F)^{-1},[3(\kappa+\Gamma_{\rm chart})]^{-1}\}$. The constants here include chart jets and are not identified with $\kappa$. Outside this window the estimate ceases to prove accuracy; it does not prove packet spreading or instability.

For the physical detector, there is a more explicit route which avoids using (27). It transports a scalar ambient observable under the exact full quantum dynamics. The next budget therefore controls the actual nonlinear physical propagation, with the complete Clifford operator retained, even when no quantitative reduced-chart normal approximation has been evaluated.

## Explicit logarithmic detector budget

Take

$$
\alpha=\frac1{64},\qquad
0\le T\le\frac{\log(1/h)}{192\kappa}.
\tag{28}
$$

A smooth invariant departure cutoff of transverse phase radius $h^\alpha$ contains the prepared current up to any prescribed finite cutoff accuracy allowed by its fixed moment ladder. This radius is larger than both prepared widths. Equations (12)--(13) show that its exact classical pullback has symbol derivatives bounded by

$$
|\partial^m a_t|
\le C_m(1+T)^{q_m}h^{-\delta m},
\qquad
\delta=\alpha+\frac1{192}=\frac1{48}.
\tag{29}
$$

The central-flow image of its support has transverse radius at most

$$
C(1+T)^q h^{\alpha-1/192}
=C(1+T)^q h^{1/96}.
\tag{30}
$$

Since $a\le\kappa$, (24) gives a central distance at least $ch^{1/192}$ over this interval. The ratio of (30) to this distance tends to zero. Thus the entire controlled logarithmic tube remains separated from the shrinking breathing-core port; no actual return amplitude into that port is produced within this window.

For completeness, the first full-operator Egorov step already suffices at the response accuracy used here. For the exact polynomial operator $P_h=\operatorname{Op}_h(p)+hF(X)$ and a scalar $a_t$, the matrix commutator $[F,a_t]$ vanishes pointwise. After the scalar Hamilton transport is canceled, the only Weyl defects are a term $h\{F,a_t\}$ and the cubic Moyal term $h^2D^3p\,D^3a_t$. Higher terms vanish because $F$ is linear and $p$ is quartic. Rescaled $L^2$ symbol bounds, with $\delta<1/2$, and unitary Duhamel comparison give

$$
\left\|V(t)\operatorname{Op}_h(a_0)V(t)^*
-\operatorname{Op}_h(a_t)\right\|
\le C(1+T)^q
\left(h^{1-\delta}+h^{2-3\delta}\right)
=O(h^{31/32}).
\tag{31}
$$

Here $V(t)=\exp[-it(P_h-1)/h]$, up to the harmless scalar original-energy offset. The last bound absorbs the logarithmic factors by $h^{-1/96}$. Compact-group averaging and the exact bounded physical representation projectors preserve this operator estimate. Consequently no degenerating local gauge chart enters its derivative budget.

The detailed physical current identity, source normalization, and detector comparison using (31) belong to [exact current transport](exact-current-transport.md). They keep the same batch-051 source and its existing error, while transporting its complete current under $V(t)$. The result here supplies the actual dynamical and symbol bounds required for that growing-time continuation.

The logarithmic interval is genuinely increasing with $h^{-1}$, but it remains far shorter than a power of $h^{-1}$. Neither (17), (27), nor (31) controls an arbitrary coherent sequence of later returns, a candidate real-energy reflection multiplier, or a positive breakup width. Their concrete content is full-mode propagation and physical localization through the interval (28), without a bounded-excursion assumption or a scalar surrogate for the transverse dynamics.
