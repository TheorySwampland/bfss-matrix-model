# Core conormal obstruction

Date: 2026-10-14. Batch: 034. Status: a new exact positive-form identity for the actual retained conormal, and a sharper conditional constrained-crossing criterion. The latter removes the full matching-matrix norm and any upper bound on the physical Poisson Gram from the sufficient derivative test. It still needs the actual conservative complementary gap and radiation-kernel motion bound. Neither the transverse zero nor a positive BFSS eigenvalue is proved. The deduction awaits independent review.

The unit [ENTRY](../ENTRY.md) was read in full. Inputs are [conormal-adapted core matching](conormal-adapted-core-matching.md), [polynomial-time core quasimode](polynomial-time-core-quasimode.md), [narrow-window core conormal](narrow-window-core-conormal.md), and the exact-pole Cauchy uniqueness in [stationary core spectral response](stationary-core-spectral-response.md). Their quasimode and matching constructions are used without rechecking unchanged arguments.

Batch 035 continuation: [quantitative pole conormal](quantitative-pole-conormal.md) proves an explicit complete-conormal lower bound $c h^2R^{-4}\exp[-C(1+R^3/h)]$ on every exact Dirichlet pole and an exponentially narrow spectral window. It does not exclude cancellation with the boundary part of a full constrained zero.

The batch-036 [core Fano reduction](core-fano-reduction.md) expresses actual core-source radiation as $-WF^{-1}$ and compares its width with the conormal distance from $A_b\ker T_b$. It retains singular dark compressions and relates $G^*G$ to total background spectral coupling without inferring a nonzero density at one energy.

## Result

Keep the fixed operator, interface, trace norm, retained window with $0<w\le1/2$, and adapted chart of the first input:

$$
P=P_h\ge0,\qquad
Z=\mathbf1_{[1-w,1+w]}(P_D)\mathscr H_{\rm int},
\qquad D=P_D|_Z,
\qquad G=R_\beta^{-1}C_Z^*.
\tag{1}
$$

Write $J:Z\to\mathscr H$ for extension by zero. It is an isometry in physical $L^2$, and its image belongs to the global physical form domain. Define the positive finite-dimensional compression

$$
K_-:=J^*(P+1)^{-1}J.
\tag{2}
$$

This uses the actual global BFSS resolvent at negative energy. Inverses below are ordinary finite-dimensional inverses on $Z$; no limiting absorption inverse or inverse of the conormal is used. The exact identity is

$$
\boxed{G^*G=D+1-K_-^{-1},
\qquad (D+1)^{-1}\le K_-\le I,
\qquad 0\le G^*G\le D.}
\tag{3}
$$

In particular,

$$
\boxed{\|G\|\le\sqrt{1+w}\le\sqrt{3/2}.}
\tag{4}
$$

This is independent of the interface radius, the window dimension, and the outgoing exterior conditioning. It is not a bound on the entire conservative boundary block.

There is a second consequence at an actual constrained zero. Use the core vector and notation of the adapted crossing construction,

$$
\|a\|=1,\quad x=(0,a),\quad
\lambda=\langle a,Da\rangle,\quad
d=\|(D-\lambda)a\|,\quad
\tau=\|Ga\|,\quad \eta=\sqrt{d^2+\tau^2}.
\tag{5}
$$

Suppose the actual constrained complementary block obeys

$$
\operatorname{dist}(0,\sigma(H_\perp(e)))\ge g>0
\tag{6}
$$

on the interval used for its Schur function. At a zero $e$ of that function let

$$
w=x+y,\qquad
y=-H_\perp(e)^{-1}v(e),\qquad
m=\|\Psi_e(y)\|.
\tag{7}
$$

The reconstruction is the complete actual radiation-free field. Then

$$
\boxed{\begin{aligned}
q_P[\Psi_e(y)]&=e m^2+\lambda-e,\\
\|\mathcal L(e)w\|
&\le\tau+\sqrt{e(e+1)m^2+\lambda-e}.
\end{aligned}}
\tag{8}
$$

The radical is nonnegative by the first line. This bounds the actual transverse residual without $\|A(e)\|$. No upper bound for $m$ is claimed.

Despite the possible size of $m$, it can be eliminated from the sufficient derivative test. Put

$$
c(e)=\frac{\nu(e)}{\sigma_+(T_b(e))},
\qquad
\alpha(e)=c(e)\frac{\eta}{g},
\qquad e\le e_+.
\tag{9}
$$

Under the constant-rank and differentiability hypotheses of the adapted chart, the following is sufficient for every constrained zero in the interval to have strictly negative derivative:

$$
\boxed{
2\alpha(e)\left(\tau+\frac{\eta}{\sqrt g}\right)
+e_+(e_++1)\alpha(e)^2<1.
}
\tag{10}
$$

If the interval is $[\lambda-r,\lambda+r]$ with $r>\eta^2/g$, the existing endpoint sign argument and (10) give exactly one constrained zero. To obtain a BFSS eigenvector one must still establish

$$
\mathcal L(e_c)w(e_c)=0.
\tag{11}
$$

Equation (10) is a different sufficient criterion, not a claim of uniform improvement for every possible set of constants. It removes the prior independent requirement on $\|A(e)\|$ and requires no upper bound on the physical Poisson Gram. It retains the conservative gap and the actual motion ratio $c(e)$.

## Negative-energy compression

Let $\mathscr V=D(q_P)$ with

$$
\|u\|_{\mathscr V}^2=q_P[u]+\|u\|^2.
\tag{12}
$$

For boundary value $b$, let $E_\beta b$ be the minimizer defining the fixed trace norm: it has trace $b$, satisfies $J^*E_\beta b=0$, and has $\mathscr V$ norm $\beta(b)$. Existence follows from minimization in the closed affine subspace of the physical form Hilbert space.

Every physical form vector with retained interior coordinate $a$ has a unique decomposition

$$
u=Ja+E_\beta b+v_0,
\tag{13}
$$

where $v_0$ has zero trace and $J^*v_0=0$. The minimization defining $E_\beta$ makes it $\mathscr V$-orthogonal to every such $v_0$. Also $Ja$ is $\mathscr V$-orthogonal to $v_0$: integration against its interior Dirichlet equation gives $\langle(D+1)a,(v_0)_{\rm int}\rangle=0$.

The remaining mixed term is the complete conormal. With the common orientation convention of the adapted chart,

$$
q_P(E_\beta b,Ja)+\langle E_\beta b,Ja\rangle
=\langle b,Ga\rangle_\beta.
\tag{14}
$$

Changing that common sign would change $G$ to $-G$ and leave all conclusions unchanged. Minimizing (13) over $v_0$ and then over $b$ therefore gives

$$
\inf_{J^*u=a}\|u\|_{\mathscr V}^2
=\langle a,(D+1-G^*G)a\rangle.
\tag{15}
$$

The same constrained Hilbert-space minimization has minimizer

$$
u_a=(P+1)^{-1}J K_-^{-1}a
\tag{16}
$$

and minimum $\langle a,K_-^{-1}a\rangle$. The finite matrix $K_-$ is strictly positive because the global resolvent is positive and $J$ is injective. Equating the two minima proves the identity in (3).

Since $P\ge0$, the global resolvent satisfies $0<(P+1)^{-1}\le I$, hence $K_-^{-1}\ge I$ and $G^*G\le D$. The other order bound follows either from $G^*G\ge0$ or by using $u=Ja$ as a trial in (15). The nonnegative global BFSS form is essential here; no positivity of an unbounded-free-boundary interior form has been substituted.

For an actual pole subspace $Z_e=\ker(D-e)$ inside the retained window, define

$$
\kappa_e^2=
\lambda_{\min}\left(
\left.\Pi_e\,[D+1-K_-^{-1}]\,\Pi_e\right|_{Z_e}
\right).
\tag{17}
$$

The established Cauchy uniqueness for a single exact Dirichlet energy gives

$$
0<\kappa_e\le\sqrt e,
\qquad
\|Ga\|\ge\kappa_e\|a\|\quad(a\in Z_e).
\tag{18}
$$

Thus (17) identifies an actual finite quantity which would quantify pure-pole exclusion. No lower rate for $\kappa_e$ as $h\to0$ is proved. The full window may combine distinct energies, so positivity of (17) on each pole space does not assert that $G$ is injective on the entire window.

The negative-energy expression avoids a positive-energy outgoing inverse, but it is **not** automatically well conditioned for extracting a tiny conormal. It subtracts positive matrices whose difference can be superalgebraically small on the filtered core vector. Certified relative control of that difference, or a direct evaluation of the equivalent conormal quadratic form, is needed to turn (17) into a usable lower bound.

## Transverse estimate

At the constrained zero, both $x$ and $y$ are in the exact radiation-free space. The adapted physical Gram makes their reconstructed fields orthogonal:

$$
\Psi_e(x)=Ja,\qquad
\langle Ja,\Psi_e(y)\rangle=0,
\qquad
\|\Psi_e(w)\|^2=1+m^2.
\tag{19}
$$

For radiation-free coordinates the complete matching form is the physical form $q_P-e\langle\cdot,\cdot\rangle$ of their reconstructions. The constrained equation can therefore be tested with $x$ and with $y$. Testing with $x$ gives

$$
q_P(Ja,\Psi_e(y))=e-\lambda,
\tag{20}
$$

which is real. Testing with $y$ then gives the first line of (8). These are identities for the actual BFSS form, including the closed-channel and complementary fields.

Let $s_y$ be the complete boundary source of $\Psi_e(y)$. Its retained interior source is harmless in the following pairing because $J^*E_\beta b=0$. Green's identity gives

$$
\langle b,s_y\rangle
=q_P(E_\beta b,\Psi_e(y))
-e\langle E_\beta b,\Psi_e(y)\rangle.
\tag{21}
$$

Cauchy–Schwarz applied to the two-component form vector $(P^{1/2}u,u)$ yields

$$
|\langle b,s_y\rangle|
\le\beta(b)
\sqrt{q_P[\Psi_e(y)]+e^2\|\Psi_e(y)\|^2}.
\tag{22}
$$

The pure core field has boundary source $Ga$. At a constrained zero the total retained interior source is zero, the high boundary source is zero by the exact Schur lift, and the remaining boundary source is exactly the transverse vector $\mathcal L(e)w$. Consequently

$$
\mathcal L(e)w=Ga+s_y
\tag{23}
$$

in the fixed trace Riesz representation. Equations (20)–(23) prove (8). This argument estimates the complete conormal source; it does not estimate a normal derivative using an $L^2$ tail alone.

## Crossing derivative

At a zero of the scalar constrained Schur function, its derivative is the constrained derivative form on $w$. The frozen physical identity and the moving boundary frame give

$$
f'(e)=-(1+m^2)
+2\operatorname{Re}\langle\Gamma b_y,\mathcal L(e)w\rangle,
\tag{24}
$$

where $b_y$ is the boundary coordinate of $y$. The gap assumption gives

$$
\|b_y\|\le\|y\|\le\eta/g,
\qquad |\lambda-e|\le\eta^2/g.
\tag{25}
$$

Using $\|\Gamma\|\le c(e)$, (8), and $C_+=e_+(e_++1)$ in (24),

$$
\begin{aligned}
f'(e)
&\le-1-m^2+2\alpha\tau
+2\alpha\sqrt{C_+m^2+\eta^2/g}\\
&\le-1-m^2+2\alpha\tau
+2\alpha\sqrt{C_+}\,m+2\alpha\eta/\sqrt g\\
&\le-1+2\alpha(\tau+\eta/\sqrt g)+C_+\alpha^2.
\end{aligned}
\tag{26}
$$

The final step completes the square in $m$. Thus a large physical response does not require a separate upper bound in this argument: the negative physical norm in the derivative also becomes large. Condition (10) follows. Combined with the opposite endpoint signs, strict negativity at every zero gives uniqueness of the constrained crossing, as in the earlier scalar argument.

For the actual normalized filtered vector,

$$
\eta_h=O(h^{1+\epsilon}),\qquad \tau_h=O(h^\infty),
\qquad 0<\epsilon<1/8.
\tag{27}
$$

If the still-unevaluated actual quantities on the required constant-rank interval obey

$$
g_h\ge c_0h^\gamma,
\qquad
c_h(e)\le C_0h^{-b},
\qquad \gamma,b\ge0,
\tag{28}
$$

then a sufficient exponent condition for (10) is

$$
\boxed{\gamma+b<1+\epsilon.}
\tag{29}
$$

Indeed $\alpha_h=O(h^{1+\epsilon-\gamma-b})$, and the other polynomial term in (10) is $O(h^{2+2\epsilon-3\gamma/2-b})$, which also vanishes under (29). The crossing remains within $O(h^{2+2\epsilon-\gamma})$ of the actual Rayleigh value, provided the requisite interval exists. No estimate (28) is supplied by (3), and crossing a radiation threshold needs the separate threshold treatment.

## Remaining obstruction

The new estimate improves the conditional derivative step and supplies the exact negative-resolvent expression for the conormal Gram. It does not show $\|\mathcal L(e_c)w(e_c)\|\to0$: the physical mass $m$ may be large. More decisively, even a vanishing upper bound along a sequence would not establish the equality (11) at any finite $h$.

For a pure exact-pole constrained zero, the same source is simply $Ga$, and (18) makes it nonzero. The existing qualitative pure-pole exclusion is therefore preserved and given a concrete quantitative target. For the filtered multi-energy core vector, (3) is compatible with its superalgebraically small conormal, while its conservative spectral residual remains $O(h^{1+\epsilon})$. Neither positivity nor supersymmetry has removed the transverse matching equation.
