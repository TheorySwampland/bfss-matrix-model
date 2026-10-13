# Local virtual band coefficient

Date: 2026-10-14. Status: the interior local-symbol comparison left open in [second-order band dressing](second-order-band-dressing.md#local-virtual-coefficient) is proved here at fixed occupation and fixed energy margins. A finite-occupation approximate Sylvester solution has an $O(h^2)$ residual against the actual complementary operator; the actual spectral gap then gives the weighted error required for the $O(h^3)$ virtual-coefficient comparison. No global perturbation estimate of the unbounded complement is used. The research [entry](../ENTRY.md) was reread in full. No particular long-pair matrix element is evaluated in this note.

## Result

Retain the actual operators and cutoffs of [the second-order theorem](second-order-band-dressing.md#result):

$$
H=\begin{pmatrix}A&C^*\\ C&D\end{pmatrix},\qquad
D\ge d>0,\qquad
\|D^{-1/2}C(A+1)^{-1/2}\|\le Ch,
\tag{1}
$$

where the matrix notation denotes the exact form decomposition. The exact filtered Sylvester solution and virtual correction are

$$
DX-XA=C\rho(A),\qquad
K=-\frac12\left[(C\rho(A))^*X+X^*C\rho(A)\right].
\tag{2}
$$

Choose fixed margins

$$
\operatorname{supp}\rho\cap[0,\infty)\subset[0,\Lambda_2],
\qquad \Lambda_2<\Lambda_3<d,
\tag{3}
$$

and a real smooth cutoff $\theta$ equal to one near $\operatorname{supp}\rho\cap[0,\infty)$, with support on the nonnegative axis below $\Lambda_3$. All cutoffs can be extended smoothly over a fixed negative interval. The retained cutoff $M$ is fixed and is chosen large enough that the principal fast complement has a lower bound $d_f>\Lambda_3$ as well. This is the same regular fast-energy estimate used to choose the actual complementary gap; increasing $M$ once, if necessary, preserves the fixed-cutoff regime.

Work in a fixed regular physical coordinate patch compactly inside the slow base. Put $P_0=P_M$, and choose a fixed $N>M$ large enough to contain the range of every term in the complete first mixed coefficient. Write $R=P_N-P_M$. In compatible local orthonormal oscillator frames, define

$$
\begin{aligned}
a_0(b,\xi)&=\tfrac12|\xi|_b^2+H_f(b)|_{P_0},\\
d_0(b,\xi)&=\tfrac12|\xi|_b^2+H_f(b)|_R,\\
c_1(b,\xi)&=
\mathcal B_{RP}\cdot\xi
+R(S_t)_{ij}P_0\,\xi_i\xi_j
+R[V_3+V_F(t)]P_0,\\
F(b,\xi)&=c_1(b,\xi)\rho(a_0(b,\xi)).
\end{aligned}
\tag{4}
$$

Here $\mathcal B=-i(\nabla^{\mathcal F}-\nabla^{\rm d})$ is the off-block connection in the Hermitian momentum convention, with $\nabla^{\rm d}$ preserving the retained/complementary splitting. The coefficient is the complete mixed symbol, including connection, shape, cubic potential, and fast-linear Yukawa terms. It is not a selected bosonic vertex.

There is a smooth, compact-momentum-support finite matrix symbol

$$
x_1(b,\xi)=\int_0^\infty
e^{-td_0(b,\xi)}F(b,\xi)e^{ta_0(b,\xi)}\,dt,
\qquad d_0x_1-x_1a_0=F.
\tag{5}
$$

Let $\operatorname{Op}_h$ denote interior Weyl quantization in a local half-density frame, with a fixed proper-support kernel cutoff. The actual complementary realization $E_{R,h}$ constructed below has range in $Q=1-II^*$. For any fixed interior multiplier $\zeta$, set

$$
X_{\rm app}
=hE_{R,h}\operatorname{Op}_h(\zeta x_1)\theta(A).
\tag{6}
$$

Its output is compactly inside the slow patch and has the actual fast cutoff. The statements are

$$
\boxed{
\operatorname{Ran}X_{\rm app}\subset D(H)\cap\operatorname{Ran}Q
\subset D(D),\qquad
\|D^{1/2}X_{\rm app}\|\le Ch,
}
\tag{7}
$$

and

$$
\boxed{
\|DX_{\rm app}-X_{\rm app}A-\zeta C\rho(A)\|
\le Ch^2.
}
\tag{8}
$$

The difference in (8) is a genuine bounded Hilbert-space operator after the stated local construction. In particular, its $D^{-1/2}$-weighted norm is $O(h^2)$. The exact solution therefore satisfies

$$
\boxed{\|D^{1/2}(\zeta X-X_{\rm app})\|\le Ch^2.}
\tag{9}
$$

This is a local comparison with the global exact Sylvester solution. A compactly supported approximation is not asserted to approximate the global source $C\rho(A)$ without its multiplier $\zeta$.

Define the Hermitian local virtual symbol

$$
\boxed{\kappa_2(b,\xi)=-\frac12(F^*x_1+x_1^*F).}
\tag{10}
$$

For each fixed smooth multiplier $\psi$ supported inside the patch,

$$
\boxed{
\|\psi K\psi-h^2\operatorname{Op}_h(\psi^2\kappa_2)\|
\le Ch^3.
}
\tag{11}
$$

The cutoffs in $F$ and $x_1$ cover the entire spectral support of the exact $K$, rather than only one narrower incoming energy window. Thus (11) is a bounded operator estimate on the retained Hilbert space, including the adjoint half of the virtual correction. All statements are uniform at fixed $M,N$, fixed interior supports, and fixed gaps in (3).

## Finite complementary realization

Use the exact fixed-band isometries $J_{h,M}$ and $J_{h,N}$ with a common fast cutoff. Their ranges are the cutoff spans of the corresponding finite oscillator spaces. Define

$$
E_{0,h}=QJ_{h,N}|_R,
\qquad E_{R,h}=E_{0,h}(E_{0,h}^*E_{0,h})^{-1/2}.
\tag{12}
$$

The finite Gram matrix differs from the identity by an arbitrarily high power of $h$, with every prescribed finite collection of base derivatives and oscillator moments. Consequently $E_{R,h}$ is an exact isometry into the actual complement and agrees with the uncut complementary inclusion followed by the fast cutoff to the same accuracy.

The connection generator changes occupation by a bounded number, as do multiplication by $S_t$, $V_3$, and $V_F(t)$. Therefore a fixed $N$ contains the range of $c_1$ for every point in the compact patch. The principal fast Hamiltonian preserves this finite range. Inverting the fiber Sylvester equation in (5) consequently does not create higher occupation.

For a compact-phase symbol $z$ with compact interior output support, $E_{R,h}\operatorname{Op}_h(z)$ maps into smooth slow functions with finite fast realization and actual compact fast support. These vectors belong to $D(H)$. Projection in (12) subtracts another finite, smoothly varying, compact-fast realization with the same interior slow support, so the statement remains true after the exact complementary projection. Thus

$$
DE_{R,h}\operatorname{Op}_h(z)
=QHE_{R,h}\operatorname{Op}_h(z).
\tag{13}
$$

This proves the domain assertion needed for (7) directly on the constructed range. It does not require $Q$ to preserve every vector in $D(H)$. The outer energy filter $\theta(A)$ in (6) does not change that compact output support, since it is applied before the properly supported local operator.

## Fiber equation

The principal fast complement obeys $H_f|_R\ge d_f>\Lambda_3$. On the right spectral support of $\rho(a_0)$, the source energy is at most $\Lambda_2$. Hence the integral in (5) and all its prescribed derivatives converge uniformly. Derivatives introduce only finite powers of $t$ in an exponentially convergent integral. The construction is smooth through every retained principal-energy crossing; no choice of an eigenline is needed.

The factor $\rho(a_0)$ has compact momentum support because $a_0=|\xi|_b^2/2+H_f|_{P_0}$ and $H_f\ge0$. It also gives

$$
x_1\theta(a_0)=x_1.
\tag{14}
$$

The scalar kinetic energy occurs on both sides of the Sylvester equation and cancels in the energy denominators. In principal fast eigenframes, write $\lambda_a$ for a retained fast energy and $\lambda_q$ for a target in $R$, and set $\rho_a=\rho(|\xi|_b^2/2+\lambda_a)$. On the active source support,

$$
(x_1)_{qa}=\frac{(c_1)_{qa}\rho_a}{\lambda_q-\lambda_a},
\tag{15}
$$

and

$$
(\kappa_2)_{ab}
=-\frac{\rho_a\rho_b}{2}
\sum_{q\in R}\overline{(c_1)_{qa}}(c_1)_{qb}
\left[\frac1{\lambda_q-\lambda_a}
+\frac1{\lambda_q-\lambda_b}\right].
\tag{16}
$$

Every denominator used where its cutoff is nonzero has a fixed positive gap. Outside this support, the smooth Sylvester formula (5) defines the extension; no expression $0/0$ is used. Formula (16) exhibits both source energies and the required Hermitian symmetrization. It agrees with a single stationary denominator only when the relevant retained energy is a common scalar.

## Interior calculus

Two local facts are needed. Both concern finite occupation, so the unbounded complement is absent from their proof.

First, Taylor expansion of the actual tubular differential expression on an interior finite-band source gives

$$
\|(C-hE_{R,h}\operatorname{Op}_h(c_1))f\|
\le Ch^2\|f\|_{H_h^2},
\tag{17}
$$

for $f$ supported in a fixed compact subpatch. The order-$h$ differential coefficient is the symmetrically ordered connection and shape expression in [the preceding note](second-order-band-dressing.md#local-virtual-coefficient), whose leading symbol is (4). The next coefficient has semiclassical differential order at most two and bounded matrix elements. Differentiating the exact metric and density remainders is legitimate on these finite oscillator inputs; every resulting polynomial fast moment is bounded. The cutoff and Gram errors have arbitrarily high order even after these differentiations.

Second, for each fixed smooth compactly supported scalar energy function $r$, local functional calculus gives

$$
\eta r(A)=\operatorname{Op}_h(\eta r(a_0))+O_{L^2\to H_h^2}(h)
\tag{18}
$$

inside the patch, with a proper-support convention and a larger input cutoff understood. The part with input outside that larger cutoff is $O(h^m)$ for every fixed $m$, also in the local $H_h^2$ graph.

Here is a direct justification of the precision in (18). Extend the finite-band coefficients smoothly from a larger interior patch to uniformly elliptic coefficients on a boundary-free coordinate model. The two local differential expressions agree before the associated wave reaches the patch boundary. Smooth wave functional calculus, with a fixed positive shift if needed, makes the interior Dirichlet/extension difference $O(h^m)$ for every fixed $m$. Applying the same argument to $\lambda r(\lambda)$ and using the uniform local elliptic estimate gives the $H_h^2$ version of that comparison.

For the extended operator, the matrix resolvent symbol $(a_0-z)^{-1}$ is the leading parametrix. The first Weyl product error is $h$ times a symbol whose seminorms are bounded by fixed powers of $|\operatorname{Im}z|^{-1}$; the order-$h$ differential coefficient has the same bound after composition with that inverse. An almost-analytic integral gives the norm error $O(h)$ for $r(A)-\operatorname{Op}_h(r(a_0))$. Applying the calculation also to $\lambda r(\lambda)$ and using $A\operatorname{Op}_h(r(a_0))=\operatorname{Op}_h(a_0r(a_0))+O(h)$ gives the required $H_h^2$ error. All symbols in this last identity have compact momentum support. Matrix crossings cause no singularity because the resolvent estimate uses $|\operatorname{Im}z|$, not a retained spectral gap.

The same argument gives separated-support tails

$$
\|(1-\eta)r(A)\psi\|_{L^2\to H_h^2}=O(h^m)
\quad\text{for every fixed }m
\tag{19}
$$

when $\eta=1$ on a neighborhood of the support of the interior input multiplier $\psi$. Thus neither $\rho(A)$ nor $\theta(A)$ is silently treated as spatially supported. Their nonlocal tails are controlled before applying the interior coefficient expansion.

Equations (17)–(19) imply the bounded local mixed comparison

$$
\zeta C\rho(A)
=hE_{R,h}\operatorname{Op}_h(\zeta F)+O(h^2).
\tag{20}
$$

On the compact momentum support of a symbol $z$, applying the actual Hamiltonian to the finite target range also gives

$$
\begin{aligned}
DE_{R,h}\operatorname{Op}_h(z)
&=E_{R,h}\operatorname{Op}_h(d_0z)+O(h),\\
E_{R,h}\operatorname{Op}_h(z)A\theta(A)
&=E_{R,h}\operatorname{Op}_h(za_0)\theta(A)+O(h).
\end{aligned}
\tag{21}
$$

The errors are bounded Hilbert-space operators. The nonlinear metric, higher fast polynomial, and moving-frame terms only act on a fixed finite oscillator range and on a bounded semiclassical momentum range. This is where the construction avoids a global relative comparison of $D$ with a harmonic operator.

## Actual residual

Insert (21) into (6). The fiber equation gives

$$
\begin{aligned}
DX_{\rm app}-X_{\rm app}A
&=hE_{R,h}\operatorname{Op}_h
\bigl(\zeta(d_0x_1-x_1a_0)\bigr)\theta(A)+O(h^2)\\
&=hE_{R,h}\operatorname{Op}_h(\zeta F)\theta(A)+O(h^2)\\
&=\zeta C\rho(A)+O(h^2).
\end{aligned}
\tag{22}
$$

The last step uses (18), (20), and $F\theta(a_0)=F$. Derivatives of the interior multiplier and proper-support cutoff have the first Weyl-product gain $h$, multiplied by the explicit $h$ in (6); they contribute at most $O(h^2)$. The finite-band graph bounds give $\|D^{1/2}X_{\rm app}\|=O(h)$. This proves (7)–(8).

To compare with the exact solution, put $Y=\zeta X$. Its weak equation is

$$
DY-YA=\zeta C\rho(A)+[D,\zeta]X.
\tag{23}
$$

The exact slow-cutoff estimate from [the locality construction](second-order-band-dressing.md#locality-of-dressing) is
$\|[D,\zeta]v\|\le Ch\|D^{1/2}v\|$. Since $\|D^{1/2}X\|\le Ch$, the last term in (23) has $D^{-1/2}$-weighted norm $O(h^2)$.

Both $Y$ and $X_{\rm app}$ have exact right spectral support in $E_3=\mathbf1_{[0,\Lambda_3]}(A)$: the former inherits the support of $X$, and the latter has the explicit factor $\theta(A)$. If $Z=Y-X_{\rm app}$ and $R_Z=DZ-ZA$, then

$$
D^{1/2}Z
=\sum_{n=0}^{\infty}D^{-n}
\bigl[D^{-1/2}R_Z\bigr]A^nE_3.
\tag{24}
$$

The series has ratio at most $\Lambda_3/d<1$, proving (9). In particular, multiplication by a spatial cutoff is never assumed to preserve a source spectral subspace: the multiplier here is on the **output** of $X$. The approximate operator has its right support imposed by $\theta(A)$.

## Virtual correction

Set $B=C\rho(A)$. The existing exact locality estimates imply

$$
\|D^{-1/2}[\zeta,B]\|\le Ch^2,
\qquad
\|D^{1/2}[\zeta,X]\|\le Ch^2.
\tag{25}
$$

The first follows from $[\zeta,C]\rho+C[\zeta,\rho(A)]$, and the second from the commutator Sylvester equation. All commutators use the same slow multiplier in the two physical blocks.

Choose a larger cutoff $\zeta=1$ near the support of $\psi$. Equations (25) show that the complementary-output tails of $B\psi$ and $X\psi$ outside this larger interior patch have weighted norms $O(h^2)$. Thus their omission in the form pairing defining $\psi K\psi$ costs $O(h^3)$, since the other factor has size $O(h)$ in the dual weighted norm.

Inside the larger patch, (9) and (20) replace the exact factors by $hE_{R,h}\operatorname{Op}_h(F)$ and $hE_{R,h}\operatorname{Op}_h(x_1)$, with errors $O(h^2)$ in their respective weighted norms. Their product error is $O(h^3)$. Since $E_{R,h}^*E_{R,h}=1$, the leading product is the finite-matrix Weyl product; replacing that product by its zeroth-order symbol costs another $h$, multiplied by $h^2$. This proves (11).

The same pairing also gives

$$
\|[\psi,K]\|\le Ch^3.
\tag{26}
$$

Consequently a nested-cutoff version of (11) controls a single interior-supported input, including its exterior retained output, with $O(h^3)$ error. The one-sided symbol is extended only over a slightly larger fixed interior patch. No approximation of $K$ up to the artificial Dirichlet boundary is claimed.

## Use and limit

The complete local second-order effective coefficient consists of the direct compressed coefficient in [the preceding theorem](second-order-band-dressing.md#compressed-coefficient) together with (10). In a region where $\rho(a_0)=1$ on the chosen retained energies, the energy-filter factors in (16) equal one, but the two denominators and the complete momentum-dependent $c_1$ remain. Denominator derivatives and first Weyl-product corrections enter the next order $h^3$; they do not change (10).

For an effective trajectory whose energy-filtered mass stays in the specified interior patch with a sufficiently small tail, replacing $K$ by $h^2\operatorname{Op}_h(\kappa_2)$ contributes $O(h^3)$ to the localized generator and hence $O(h^2)$ on fixed semiclassical times. On the shrinking crossing interval this evolution error is smaller still. Matching the dressed, filtered endpoints and controlling the localization tail remain part of that application, exactly as in the second-order dynamical theorem.

This closes its stated local-symbol precision input. It does not evaluate the long-pair entry of the combined second-order matrix, prove that such an entry survives all symmetry and frame cancellations, or determine its coherent passage integral. An order-$h$ frame change still transforms the local second-order coefficient and its endpoint dressing together. The exact global Sylvester operator remains the definition outside the fixed interior symbol calculation.

The argument needs neither a global $O(h)$ relative perturbation estimate for the unbounded complement nor a reference complementary resolvent with the same artificial boundary. It relies instead on finite occupied input, exact interior domains, the strict actual gap, and the explicit right energy cutoff. Constants are not asserted uniform for growing occupation cutoff, a closing energy margin, approach to a collision, or approach to the tube boundary.
