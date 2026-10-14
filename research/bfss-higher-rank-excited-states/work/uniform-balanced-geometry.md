# Uniform balanced geometry

Date: 2026-10-14. Batch: 036. Status: a uniformly controlled, parameter-holomorphic deformation geometry and a closed bosonic form family. A common closed form for the full supersymmetric Hamiltonian is not proved. These new deductions await independent review. The [entry](../ENTRY.md) was read in full.

Batch 037 continuation: an explicit [compact child chart](compact-child-balanced-chart.md) and [full local form estimate](compact-child-balanced-form.md) control supersymmetric cancellation on a binary exterior tube with a fixed compact noncommuting child. This local construction has not been glued to the global family below or extended uniformly through unbounded child valleys.

## Result

The unbounded derivative of the specific [quartic-Hessian field](softened-balanced-dilation.md) is avoidable. At each fixed rank there is a gauge, Spin(9), and conjugation-equivariant family of maps $\Phi_s$ with the following properties for sufficiently small complex $s$:

\[
\begin{aligned}
\Phi_0(X)&=X,\\
\|D\Phi_s-I\|_\infty&\le C_N|s|,\\
\|D^2\Phi_s\|_\infty&\le C_N|s|/\mu,\\
|\Phi_s(X)-e^sX|&\le C_N|s|\operatorname{dist}(X,\mathcal C).
\end{aligned}
\tag{1}
\]

Here $\mu>0$ is a fixed absolute length, $\mathcal C$ is the complete commuting variety, and the second derivative is a bounded weak derivative. The maps are $C^{1,1}$ in $X$ and holomorphic in the parameter. For real $s$ they are global bi-Lipschitz diffeomorphisms. A group law in $s$ is not asserted or needed.

At every commuting tuple $c$, including a collision,

\[
\Phi_s(c)=e^sc.
\tag{2}
\]

On a physical normal root direction of separation $d$, their differential is

\[
g_s(d)=e^s\left(\frac{\mu^2+d^2}{\mu^2+e^{2s}d^2}\right)^{3/4}.
\tag{3}
\]

Thus every internal commuting separation expands, the normal differential tends to $e^{-s/2}$ at large gap, and its collision value is $e^s$. This uses a different softening from the preceding Hessian field.

A general infinitesimal gauge identity also gives

\[
|V_4(\Phi_s(X))-V_4(X)|\le C_N|s|V_4(X),
\tag{4}
\]

where the potential on complex tuples denotes its polynomial extension, not an absolute square. Consequently the transformed bosonic operator has a holomorphic common closed sectorial form on the original bosonic form domain. This does not establish the corresponding statement for the physical supersymmetric form, whose cancellation allows a larger domain.

## Compatible jet on the commuting variety

Put

\[
\mathcal F(X)_{IJ}=-i[X_I,X_J]\quad(I<J),\qquad
V_4(X)=\frac12\|\mathcal F(X)\|^2,
\qquad J_X=D\mathcal F(X).
\tag{5}
\]

Use the trace norm on the Hermitian matrix components. The map $\mathcal F$ is homogeneous quadratic and $J_X$ is linear in $X$. At a commuting tuple,

\[
L_c=D^2V_4(c)=J_c^*J_c\ge0.
\tag{6}
\]

If $c,d\in\mathcal C$ and $\delta=d-c$, the exact quadratic identity is

\[
J_c\delta=-\mathcal F(\delta),
\qquad \|J_c\delta\|\le C_N|\delta|^2.
\tag{7}
\]

For $t\ge0$ define the analytic scalar function

\[
G_s(t)=e^s\left(\frac{\mu^2+t}{\mu^2+e^{2s}t}\right)^{3/4},
\qquad C_s(t)=G_s(t)-e^s.
\tag{8}
\]

Choose the branch continuously at $s=0$, on a fixed small disc where the denominator stays uniformly away from the negative real axis relative to its modulus. The desired value and derivative at $c$ are

\[
f_s(c)=e^sc,\qquad A_s(c)=G_s(L_c).
\tag{9}
\]

Uniform scalar bounds give

\[
|C_s(t)|\le C|s|\min(t/\mu^2,1),
\qquad
\sup_{t>0}\frac{|C_s(t)|}{\sqrt t}\le C|s|/\mu.
\tag{10}
\]

Combining the second estimate with (7), through the polar decomposition of $J_c$, yields the essential first-order compatibility:

\[
\begin{aligned}
|f_s(d)-f_s(c)-A_s(c)(d-c)|
&=|C_s(L_c)\delta|\\
&\le C_N|s|\mu^{-1}|d-c|^2.
\end{aligned}
\tag{11}
\]

The derivative jets are uniformly Lipschitz as well:

\[
\|A_s(c)-A_s(d)\|\le C_N|s|\mu^{-1}|c-d|.
\tag{12}
\]

For completeness, this bound does not follow by bounding $L_c-L_d$, which would introduce the unwanted factor $|c|+|d|$. Instead form the self-adjoint block matrix

\[
\mathcal B_c=\begin{pmatrix}0&J_c^*\\J_c&0\end{pmatrix},
\qquad \|\mathcal B_c-\mathcal B_d\|\le C_N|c-d|.
\tag{13}
\]

The function in (8) can be written

\[
G_s(\mathcal B_c^2)
=e^s\exp\left[-\frac32\int_0^s
\frac{e^{2u}\mathcal B_c^2}{\mu^2+e^{2u}\mathcal B_c^2}\,du\right].
\tag{14}
\]

The integrand is $I$ minus one half the sum of $(I+i e^u\mathcal B_c/\mu)^{-1}$ and $(I-i e^u\mathcal B_c/\mu)^{-1}$. Each inverse is uniformly bounded for the stated parameters. The resolvent identity bounds its difference at $c,d$ by $C\|\mathcal B_c-\mathcal B_d\|/\mu$. The integral and the elementary exponential difference identity prove (12). Taking the configuration block gives precisely the required function of $L_c$.

## Uniform extension

Here is a direct extension construction. Cover $\mathcal X\setminus\mathcal C$ by Whitney cubes $Q$ whose side length $\ell_Q$ is comparable to their distance from $\mathcal C$. Use a smooth partition $\rho_Q$ with bounded overlap and $|D^k\rho_Q|\le C_k\ell_Q^{-k}$ on enlarged cubes. Choose $c_Q\in\mathcal C$ at distance $O(\ell_Q)$ from $Q$. These choices are independent of $s$.

Outside $\mathcal C$, set

\[
\Phi_s^{(0)}(X)
=e^sX+\sum_Q\rho_Q(X)C_s(L_{c_Q})(X-c_Q),
\tag{15}
\]

and set $\Phi_s^{(0)}(c)=e^sc$ on $\mathcal C$. The norm bound in (10) immediately gives the last line of (1). Differentiating (15) once gives a bound $C_N|s|$ for $D\Phi_s^{(0)}-e^sI$, including the terms where a derivative falls on the partition: their factor $\ell_Q^{-1}$ cancels $|X-c_Q|=O(\ell_Q)$.

To justify the derivative at $\mathcal C$ and the uniform second derivative, compare the affine jets of neighboring cubes. Equations (11) and (12) bound their value difference by $C_N|s|\ell_Q^2/\mu$ and their derivative difference by $C_N|s|\ell_Q/\mu$. If $\ell_Q\ge\mu$, the cruder bounds $C_N|s|\ell_Q$ and $C_N|s|$ are better. Using the partition identities $\sum D\rho_Q=\sum D^2\rho_Q=0$, the second derivative is therefore bounded by

\[
C_N|s|/\max(\mu,\ell_Q)\le C_N|s|/\mu.
\tag{16}
\]

Near a point $c\in\mathcal C$, the same comparison gives value error $O(|s||X-c|^2/\mu)$ and derivative error $O(|s||X-c|/\mu)$ relative to its assigned affine jet. Thus the extension is $C^{1,1}$, with value and derivative (9). This argument works at every singular stratum and uses no smooth retraction onto $\mathcal C$.

Average $g^{-1}\Phi_s^{(0)}(gX)$ over the compact orthogonal gauge and spatial group, and over the finite outer-conjugation action. The jets (9) are already equivariant, so this average preserves them and all bounds in (1). Denote the averaged family by $\Phi_s$. It need only be $C^{1,1}$ at the commuting variety; no $C^\infty$ assertion there is made.

All parameter dependence occurs in (8). Its locally uniform analytic bounds, the fixed partition, and the bounded group average prove holomorphy in the norm consisting of linear-growth control, bounded first derivative, and bounded Lipschitz constant of that derivative. For real $s$, the construction is real. Taking $s$ small enough that $\|D\Phi_s-I\|_\infty<1/2$, the contraction equation $X=Y-(\Phi_s(X)-X)$ proves global invertibility. Its inverse is also $C^{1,1}$ and bi-Lipschitz. The Jacobian is uniformly bounded above and below.

## Full quartic control from equivariance

There is a useful stronger fact that does not depend on the extension construction. Let $G:\mathcal X\to\mathcal X_{\mathbb C}$ be any differentiable gauge-equivariant map with $\|DG\|\le\varepsilon$. Differentiating gauge equivariance gives, for every Hermitian color generator $A$,

\[
[A,G_J(X)]=\sum_K D_KG_J(X)[A,X_K].
\tag{17}
\]

The differential is extended complex linearly; hence (17) also holds for complex $A$. Applying it first with $A=X_I$, and then with $A=G_I(X)$, proves

\[
\begin{aligned}
\|([X_I,G_J])_{IJ}\|&\le\varepsilon\|([X_I,X_J])_{IJ}\|,\\
\|([G_I,G_J])_{IJ}\|&\le\varepsilon^2\|([X_I,X_J])_{IJ}\|.
\end{aligned}
\tag{18}
\]

Here the norm includes all ordered spatial pairs, so the first bound is obtained by applying the full differential separately to each commutator row; the second applies it once more. Expanding the commutator of $X+G$ gives

\[
\|\mathcal F(X+G)-\mathcal F(X)\|
\le(2\varepsilon+\varepsilon^2)\|\mathcal F(X)\|.
\tag{19}
\]

For $G=\Phi_s-X$, (1) makes $\varepsilon=O(|s|)$. The elementary bound for the difference of the complex bilinear squares in (5) proves (4). In particular, for sufficiently small complex parameters the quartic multiplier is uniformly sectorial and comparable to the original real quartic form. This conclusion holds over the entire ambient space, not just near regular commuting tuples.

## Bosonic form family

For real $s$, the Jacobian half-density gives the exact unitary coordinate change. Write $A_s=D\Phi_s$, $j_s=\det A_s$, and use the branch of $j_s^{1/2}$ equal to one at $s=0$. The pullback kinetic form contains the metric $A_s^{-1}A_s^{-T}$ and derivatives of $j_s^{-1/2}$. Bounds (1) give uniform invertibility, $A_s^{-1}A_s^{-T}=I+O(|s|)$, and $D j_s^{\pm1/2}=O(|s|/\mu)$ in $L^\infty$.

Continue this form analytically in $s$, keeping the test function conjugation separate from the analytic coefficients. Cauchy–Schwarz gives

\[
|t_s[u]-t_0[u]|
\le C_N|s|\bigl(t_0[u]+\mu^{-2}\|u\|^2\bigr).
\tag{20}
\]

Together with (4), this proves a common closed sectorial form family for the transformed bosonic Hamiltonian on

\[
\mathcal Q_{\rm bos}=H^1(\mathcal X)\cap D(V_4^{1/2}),
\tag{21}
\]

after a fixed additive shift. The weak second-derivative bound suffices for this divergence-form construction; a pointwise third derivative of $\Phi_s$ is not used. Gauge invariance and the other symmetries survive restriction of the forms. This is an actual global bosonic result, not merely a product-oscillator calculation.

## Normal cancellation and remaining supersymmetric estimate

At $c\in\mathcal C$, the zero eigenspace of $L_c$ has differential $e^s$. On a physical root normal plane its eigenvalue is $d^2$, giving (3). The infinitesimal normal rate is

\[
\left.\partial_s g_s(d)\right|_{s=0}
=1-\frac32\frac{d^2}{\mu^2+d^2}.
\tag{22}
\]

It tends to $1$ at collision and to $-1/2$ at large separation. For $s=i\theta$ the balanced oscillator parameter is

\[
b_\theta(d)=e^{i\theta}g_{i\theta}(d)^2
=e^{3i\theta}\left(\frac{\mu^2+d^2}{\mu^2+e^{2i\theta}d^2}\right)^{3/2}.
\tag{23}
\]

For $0\le\theta<\pi/6$, its argument lies in $[0,3\theta]$ and its modulus in $[1,(\cos\theta)^{-3/2}]$. Moreover

\[
b_\theta(d)=1+O_\theta(\mu^2d^{-2}),
\qquad
d\bigl(|b_\theta-1|+|b_\theta^{-1}-1|\bigr)\le C_\theta\mu.
\tag{24}
\]

Thus the previous leading-oscillator proof applies with this new softening: the Gaussian is square integrable, its bosonic ground energy cancels the same fermionic ground energy exactly, and the model form is sectorial on its nonnegative fast-plus-slow domain after a bounded shift. This is consistent with the global geometry above.

However, neither (20) nor (4) bounds the transformed full form in the original supersymmetric form norm. The latter permits bounded-energy valley vectors for which kinetic and quartic expectations separately grow without bound. An estimate in $\mathcal Q_{\rm bos}$ cannot be substituted for an estimate in that larger physical form domain. Adding the linear fermion multiplier to a closed bosonic form also does not supply the missing coercivity, because its negative part cancels the growing oscillator energy.

There is a specific remaining geometric demand in a binary cone. When the external gap tends to infinity while a noncommuting child remains in a fixed compact region, the external normal differential must preserve the leading fast cancellation uniformly over that child region. The jets (9) prescribe it on fully commuting configurations only. Their global Lipschitz bound allows an $O(1)$ change as that child moves within its compact noncommuting core, which is too large to infer a bounded supersymmetric form error at an arbitrarily large external gap. The quartic bound (4) does not repair this cancellation issue.

One therefore needs a cluster-compatible refinement of the differential, or another direct supercharge/form estimate controlling that region and its nested analogues. The present family removes the unbounded-Jacobian obstruction and establishes uniform complex-parameter geometry and actual bosonic forms. It does not yet construct an analytic realization of the full BFSS Hamiltonian on a common physical domain, clear the positive real essential spectrum, or decide point spectrum.

The proof uses the displayed quadratic identity, resolvent identity, and explicit extension construction. New exact symbolic checks with `uv run --with sympy` verified the logarithmic derivative of (3) and the scalar resolvent decomposition used in (14). No prior coefficient certificate was rerun and no external deformation theorem is assumed to cover the missing supersymmetric step.

## Batch 038 continuation

The subsequent [global SU(2) form](su2-global-balanced-form.md) proves full supersymmetric common-domain closure at rank two using a more explicit principal-axis geometry and fixed-width IMS gluing. The global higher-rank construction still needs recursive external-fast cancellation; bosonic form control alone does not supply it.
