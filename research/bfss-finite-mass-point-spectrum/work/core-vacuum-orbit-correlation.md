# The actual orbit correlation and its phase curvature

## Result

Fix the smooth inertia cutoff from [the actual orbit-source theorem](core-vacuum-orbit-source.md). Write $C=C_\kappa^0=P_0C_\kappa P_0$, $F=q^0+\omega+h/2$, and

$$
K=\frac{[C,F]}h,\qquad
A_\kappa=\sum_aC_a^2,\qquad
B_\kappa=\frac{[F,[A_\kappa,F]]}{2h^2}.
\tag{1}
$$

Here $C$ and $K$ are columns, $A_\kappa$ is a bounded multiplication operator, and $B_\kappa$ is the normalized, inertia-truncated vertical observable. The full inactive Fock factor is retained.

There are three new actual conclusions. First, the compressed commutator column $K$ is a uniform ambient native-form multiplier at every fixed $\kappa$. The two actual columns $C\psi$ and $K\psi$ have bounded native energy and inherit a differentiated radial source:

$$
\boxed{
\begin{gathered}
\|C\psi\|_{\mathcal H_{\mathsf A,\rm amb},\rm col}
+\|K\psi\|_{\mathcal H_{\mathsf A,\rm amb},\rm col}\le C_\kappa,\\
(\mathscr D+F)(C\psi)=Cr_h-hK\psi,\qquad
(\mathscr D+F)(K\psi)=Kr_h+hL_\kappa\psi,\\
\mathscr D(\mathscr D+F)(C\psi)=o_\kappa(h),\qquad
\mathscr D(\mathscr D+F)(K\psi)=o_\kappa(h),
\end{gathered}
}
\tag{2}
$$

where $r_h=(\mathscr D+F)\psi$ is the original actual source and $L_\kappa=[F,K]/h$ is a uniformly bounded $L^2$ column. No native-form bound for $L_\kappa$ is asserted.

Second, the complete weighted vertical correlation is the phase curvature of the original packet's conditional angular amplitude. Let $\xi$ be the amplitude in its accepted actual radial capture, set $\lambda=q^0+h/2$, and define

$$
\xi_\theta=\theta\!\left(\frac13\log(-\lambda/\eta),n\right)\xi,
\qquad
E_{\kappa,\theta}(t)
=\sum_a\|C_a e^{-it\lambda/h}\xi_\theta\|^2.
\tag{3}
$$

Then, on the buffered negative spectral interval carrying the actual mass,

$$
\boxed{
\langle\psi,\theta^2B_\kappa\psi\rangle
=\frac12E_{\kappa,\theta}''(0)+o_\kappa(1).
}
\tag{4}
$$

The radial overlap of the relevant spectral transitions is $1+O(h)$, not a vanishing factor. Thus radial averaging does not establish disappearance of this actual phase curvature. Equation (4) retains the radial observation boundary through the exact source identity below.

Third, the same orbit column has an actual angular Ward identity:

$$
\boxed{
\sum_a q_{L,\rm amb}[\theta C_a\psi]
=\frac12\operatorname{Re}\left\langle\psi,
x^{-2}\theta^2\sum_a[C_a,[J_h,C_a]]\psi\right\rangle+o_\kappa(h).
}
\tag{5}
$$

The covariant charge gap in the parallel [covariant transport theorem](core-vacuum-covariant-transport.md) gives a positive lower bound for the left side divided by $h$, proportional to $\|\theta C\psi\|^2$. This is a genuine actual excitation identity. Its matrix current has not been shown to absorb (4). No $o(1)$ vertical estimate, raw-response closure, or finite-mass point-spectrum conclusion is claimed. These seventy-first-batch derivations are pending independent review.

## Actual convention

Use the physical vacuum representative and inner support arrangement from [the strong vacuum source](core-vacuum-angular-gap.md), together with [the vertical source identity](core-vacuum-vertical-casimir.md). The logarithmic radial half-density is understood throughout:

$$
\begin{gathered}
\mathscr D=h\partial_r,\quad r=\log x,\quad
F=\lambda+\omega,\quad \lambda=q^0+h/2,\quad
\omega=\eta e^{3r},\\
d=N^2-1,\quad h=d^{-1},\quad s=\sqrt{d/N},\quad
\delta=hs,\quad X=s^2\Lambda,\\
C_\kappa=\delta f_\kappa(X)G,
\qquad f_\kappa(t)=\chi_\kappa(t)/\sqrt t.
\end{gathered}
\tag{6}
$$

The real smooth cutoff vanishes on $[0,\kappa]$ and equals one on $[2\kappa,\infty)$. We keep $\kappa>0$ fixed. No conclusion is obtained by sending $\kappa$ to zero. In particular, the known low-inertia charge bound does not control the omitted normalized orbit energy.

The original actual inputs include

$$
\begin{gathered}
\|\psi\|_{\mathcal H_{\mathsf A}}\le C,\quad
\|F\psi\|+\|\mathscr D\psi\|=O(\sqrt h),\quad
r_h=o(\sqrt h),\quad \mathscr Dr_h=o(h),\\
\theta J_h\psi=-\theta Fr_h+o(h),\quad
\|Fr_h\|=O(h),\quad j_h[r_h]=O(h^2),\quad
\|h\nabla_S\psi\|=O(1).
\end{gathered}
\tag{7}
$$

The enclosing cutoff is one near $\operatorname{supp}\theta$, and all coefficient estimates are on the existing fixed good-gap enlargement. The scalar gauge-invariant observation satisfies $\mathscr D\theta=O(h)$ and $\|\nabla_S\theta\|\le Cs$. The ambient form is the original full Hamiltonian form, with the original global or native Dirichlet boundary condition. The complete sixteen-charge identity

$$
q_{L,\rm amb}[z]=\frac1{16}\sum_\alpha\|Q_\alpha z\|^2
\tag{8}
$$

holds for ambient sections by the spin trace of the full Gauss remainder. It is not the same-charge physical identity applied to a covariant component.

## Native commutator column

The accepted cutoff orbit column $C_\kappa$ is a native multiplier. The parallel [covariant transport calculation](core-vacuum-covariant-transport.md) also gives native bounds for its adjoint row and for the full normalized force commutator

$$
K_\kappa^{\rm full}=[C_\kappa,q_{\rm full}]/h.
\tag{9}
$$

The coefficient mechanism can be stated explicitly. The constant full force column $\delta\mathcal F=(\delta\mathcal J(A_j))_j$ is a native multiplier: in $[Q_\alpha/\sqrt h,\delta\mathcal F]$, the kinetic Lie--Clifford matrix has norm $C\sqrt N$, canceled by $\delta/\sqrt h=N^{-1/2}$, and the potential Clifford column satisfies $\sum_j|A_j\mathcal B_\alpha|^2\le CN|\mathcal B_\alpha|^2$. Moreover

$$
K_\kappa^{\rm full}
=-iM_\kappa(\delta\mathcal F),\qquad
M_\kappa=\frac{s}{\eta}f_\kappa(X)R^*.
\tag{10}
$$

The color-only matrix $M_\kappa$ has bounded norm. Its Clifford-contracted derivative is $O_\kappa(\sqrt d)$: differentiating $f_\kappa(X)R^*$ gives the divided-difference block $O_\kappa(\sqrt d)\|R\|=O_\kappa(\sqrt N)$ and the Lie--Clifford derivative block $O_\kappa(\sqrt N)$, followed by the factor $s$. Multiplication by $\sqrt h$ in the charge commutator makes this bounded. The adjoint coefficient has the same derivative bound.

For the constant columns $\delta G$ and $\delta\mathcal F$, the adjoint row issue is resolved by the self-adjoint block

$$
M=\begin{pmatrix}0&D^*\\D&0\end{pmatrix},
\qquad D=\delta G\quad\text{or}\quad D=\delta\mathcal F.
\tag{11}
$$

The block is constant in position. Its commutator with the ambient Hamiltonian $\mathsf A=L/h$ is a bounded multiplication operator, using the full force and current columns. Consequently $e^{itM}$ preserves the kinetic form and changes the potential form by at most $C|t|\|z\|^2$. Recovering $M$ by a smooth Fourier function equal to the identity on its bounded spectrum proves native bounds for both $D$ and $D^*$. The color coefficient $f_\kappa(X)$ and its adjoint are native multipliers by the same contracted derivative estimate. Thus the row bounds are proved; they are not inferred just by taking the Hilbert-space adjoint of an arbitrary native multiplier.

The remaining compression issue is handled by one exact block identity. Put

$$
\mathscr R_q=(1-P_0)q_{\rm full}P_0/h.
\tag{12}
$$

Then

$$
\boxed{
K=P_0K_\kappa^{\rm full}P_0
-P_0C_\kappa(1-P_0)\mathscr R_q
+\mathscr R_q^*(1-P_0)C_\kappa P_0.
}
\tag{13}
$$

No unknown projection error has been divided by $h$. The fixed active CAR expansion from [the negative vacuum equation](core-negative-vacuum-equation.md) is

$$
\begin{gathered}
\mathscr R_\Phi
=\sum_i\beta_i^*P_0F_iP_0
+\sum_{i<j}\beta_i^*\beta_j^*f_{ji}P_0,
\qquad f_{ji}=\{\beta_j,F_i\},\\
F_i=is\,c(Az_i)
=\sum_l(H^{-1/2})_{il}
\left(\frac{W_l}{2\nu}-i\nu_d c(V_l)\right),
\qquad \mathscr R_q=\nu_d^{-1}\mathscr R_\Phi.
\end{gathered}
\tag{14}
$$

Here $\beta_i$ are the normalized active annihilators, $W_l$ are the complete force multipliers, and the other symbols are the fixed normalized active coefficients of that calculation. The accepted complete force multiplier estimates bound $W_l$ in the native form. The remaining factors are uniform native multipliers, and the pair coefficients $f_{ji}$ are scalar with bounded derivatives. The explicit finite sum proves

$$
\|\mathscr R_q\|_{\mathcal H\to\mathcal H}
+\|\mathscr R_q^*\|_{\mathcal H\to\mathcal H}\le C.
\tag{15}
$$

For the adjoint, use the adjoint of the displayed finite CAR expansion and the already bounded factors; no automatic adjoint principle is assumed. These estimates extend to the ambient form: their Clifford derivative estimates use the ordinary kinetic bound supplied by (8), and do not require a componentwise physical same-charge identity. The same finite CAR product proves the ambient native multiplier bound for $P_0$.

Equations (9)--(15) prove that $K$ is a uniform native column at fixed $\kappa$. The explicit adjoint factorization also gives its native row. In particular $C$, $K$, and $A_\kappa=C^*C$ have the required native mappings. This removes the earlier row obstruction for these particular orbit and force columns; it does not assert such a result for an arbitrary raw-response contraction.

## Finite-frequency radial transport

On the inactive fiber, each entry of $C$ has Clifford degree zero or two. The compressed Yukawa multiplier has $q^0=\lambda_0I+\mathcal J(Z_0)$ with $\|Z_0\|\le Ch$ on one-particle space. Thus the adjoint action of $q^0$ on this operator column has frequencies in an interval $[-Lh,Lh]$, with $L$ fixed. A fixed smooth Fourier multiplier equal to the required power on this interval gives, directly on the entire column,

$$
\boxed{
\|\operatorname{ad}_F^mC\|_{\rm col}
\le C_{\kappa,m}h^m\qquad(m\text{ fixed}).
}
\tag{16}
$$

Unitary conjugation preserves the column norm. This proof does not iterate a first-order off-vacuum error. Products such as $A_\kappa$ have only a fixed multiple of this frequency band. In particular

$$
\|K\|_{\rm col}+\|L_\kappa\|_{\rm col}
+\|B_\kappa\|\le C_\kappa,
\qquad L_\kappa=[F,K]/h.
\tag{17}
$$

All of $C$, $K$, and $L_\kappa$ are angular. Therefore the two equations in (2) follow by commuting with $\mathscr D+F$. Differentiating them uses only the bounded columns and (7):

$$
\begin{aligned}
\mathscr D(\mathscr D+F)(C\psi)
&=C\mathscr Dr_h-hK\mathscr D\psi=o_\kappa(h),\\
\mathscr D(\mathscr D+F)(K\psi)
&=K\mathscr Dr_h+hL_\kappa\mathscr D\psi=o_\kappa(h).
\end{aligned}
\tag{18}
$$

Both undifferentiated residuals are $o_\kappa(\sqrt h)$. The columns are adjoint covariant; their components have not been substituted into a physical scalar charge identity. Native boundedness implies fixed-$\mathsf A$ norm tightness for both columns, but no form-smallness of the displayed residuals is claimed.

The exact normalized source identity from the preceding batch now has bounded cutoff columns throughout. Write $Z=C\psi$, $R_h=Cr_h$, and $a=\theta^2$. Then

$$
\begin{aligned}
h\langle\psi,aB_\kappa\psi\rangle
={}&-2\operatorname{Re}\langle\mathscr DZ,aK\psi\rangle
+\operatorname{Re}\langle R_h,aK\psi\rangle\\
&-\operatorname{Re}\langle Z,aKr_h\rangle
-\operatorname{Re}\langle Z,(\mathscr Da)K\psi\rangle.
\end{aligned}
\tag{19}
$$

The radial boundary term is generally $O(h)$ and remains part of the target. Equation (18) improves the actual differentiated source, but does not by itself prove that the complete right side of (19) is $o(h)$.

## Actual radial compression

We use the accepted actual radial capture from [the negative vacuum equation](core-negative-vacuum-equation.md). Choose nested fixed negative intervals with a buffer around the interval carrying $\lambda=q^0+h/2$. Spectral mass outside that interval tends to zero. A smooth negative clamp may be used outside the buffer; no angular derivative of a sharp spectral projection is taken here. On the carrying interval,

$$
\psi=V_h\xi+o_{L^2}(1),
\qquad
(V_h\xi)(r,n)=g_{\lambda,\eta,h}(r)\xi(n),
\tag{20}
$$

where functional calculus in $\lambda$ is understood and

$$
\begin{gathered}
g_{\lambda,\eta,h}(r)
=\left(\frac{3b^\alpha}{\Gamma(\alpha)}\right)^{1/2}
\exp\!\left(-\frac{\lambda r}h-\frac{\eta e^{3r}}{3h}\right),\\
\alpha=-\frac{2\lambda}{3h},\qquad b=\frac{2\eta}{3h}.
\end{gathered}
\tag{21}
$$

The residual in (7) and the radial gap $(\mathscr D+F)(\mathscr D+F)^*\ge ch$ give (20). It is the capture of the original actual representative, with its original observation cutoff. No angular or native-form approximation by $V_h\xi$ is inferred. The uniformly bounded observable $B_\kappa$ is exactly the kind of observable for which this $L^2$ capture is sufficient.

For an angular matrix $B$, the compression $\Phi_h(B)=V_h^*BV_h$ is the double-operator integral with kernel

$$
k_h(\lambda,\mu)
=\frac{\Gamma((\alpha_\lambda+\alpha_\mu)/2)}
{\sqrt{\Gamma(\alpha_\lambda)\Gamma(\alpha_\mu)}}.
\tag{22}
$$

The scalar $\eta$ cancels from this overlap. Put $\bar\lambda=(\lambda+\mu)/2$ and $u=(\lambda-\mu)/h$. On the fixed negative interval and the fixed transition band $|u|\le L$,

$$
k_h(\lambda,\mu)
=1+\frac{hu^2}{12\bar\lambda}+O(h^2),
\tag{23}
$$

with all fixed derivatives in $(\bar\lambda,u)$ bounded uniformly after dividing the remainder by $h^2$. This follows by the centered Taylor expansion of $\log\Gamma$ and the large positive shape $\alpha\asymp h^{-1}$.

A matrix-element estimate alone would not justify a uniform operator bound. To obtain that bound, multiply the coefficient in (23) by fixed smooth cutoffs in $\bar\lambda$ and $u$, equal to one on the needed buffered band. Its two-dimensional Fourier transform has uniformly bounded $L^1$ norm. Each Fourier term acts on $B$ by

$$
B\longmapsto
e^{i(\zeta/2+\tau/h)\lambda}\;
B\;e^{i(\zeta/2-\tau/h)\lambda},
\tag{24}
$$

which preserves its norm. Hence, for the finite-band observable $B_\kappa$,

$$
\|\Phi_h(B_\kappa)-B_\kappa\|
\le C_\kappa h.
\tag{25}
$$

The same bound holds for operator columns by the corresponding left and right unitary actions. Buffers ensure that the $O(h)$ transitions starting in the carrying interval remain inside the negative interval where (21)--(23) apply. The discarded actual mass is controlled in $L^2$ using the bounded observable, without differentiating its spectral cutoff.

For the actual scalar observation, let $r_\lambda=\frac13\log(-\lambda/\eta)$ and $\theta^\#=\theta(r_\lambda,n)$. The conditional Gamma law has $\mathbb E(r-r_\lambda)^2=O(h)$, so the fixed radial derivative bound gives

$$
\|\theta V_h-V_h\theta^\#\|\le C\sqrt h.
\tag{26}
$$

Since $\theta$ commutes with the angular matrix $B_\kappa$, (20), (25), and (26) imply

$$
\langle\psi,\theta^2B_\kappa\psi\rangle
=\langle\theta^\#\xi,B_\kappa\theta^\#\xi\rangle+o_\kappa(1).
\tag{27}
$$

The order of $\theta^\#$ and $B_\kappa$ has been preserved. Equation (27) does not remove the boundary term from (19); it computes their complete combination through the actual amplitude.

## Phase curvature and radial variance

The all-orders fixed-degree bound (16) makes $E_{\kappa,\theta}$ in (3) uniformly smooth to every fixed order. Direct differentiation yields

$$
\frac12E_{\kappa,\theta}''(0)
=\left\langle\xi_\theta,
\frac{[\lambda,[A_\kappa,\lambda]]}{2h^2}\xi_\theta
\right\rangle
=\langle\xi_\theta,B_\kappa\xi_\theta\rangle.
\tag{28}
$$

This proves (4). The relevant $\lambda$ transitions differ by $O(h)$, while the radial width is $O(\sqrt h)$. Their overlap in (23) tends to one. The native tightness and differentiated radial residual in (2) do not, by themselves, force the phase curvature in (28) to vanish.

There is also a positive compression variance, which locates the first radial correction. On the buffered radial-kernel subspace, the same uniform Fourier expansion gives

$$
\boxed{
\sum_a\left[\Phi_h(C_a^2)-\Phi_h(C_a)^2\right]
=\frac h6(-\lambda)^{-1/2}
\left(\sum_aK_a^*K_a\right)(-\lambda)^{-1/2}
+O_\kappa(h^2).
}
\tag{29}
$$

The left side is exactly
$\sum_aV_h^*C_a(1-V_hV_h^*)C_aV_h\ge0$.
To see the coefficient, apply (23) to $C_a^2$ and $C_a$ and use
$\operatorname{ad}_\lambda^2(C_a^2)-\operatorname{ad}_\lambda^2(C_a)C_a-C_a\operatorname{ad}_\lambda^2(C_a)=2[\lambda,C_a]^2$.
The negative sign of $\lambda$ converts this into the positive expression in (29). Replacing a one-sided $(-\lambda)^{-1}$ by the displayed symmetric factors costs $O_\kappa(h^2)$ by the finite-frequency bound. The expansion is dimension uniform by (24).

Equation (29) is a statement about compression to the conditional radial kernel. The actual error in (20) is only $o(1)$, which is insufficient to transfer this order-$h$ asymptotic to the actual normalized leakage of $C\psi$. In particular the positive variance cannot yet be used as an actual absorption estimate for the order-one curvature in (4).

## Actual angular Ward identity

The proof of (5) uses the actual inner strong equation, rather than the radial capture. First note the ordinary derivative-column estimate

$$
\|\nabla_SC\|_{\rm col}\le C_\kappa\sqrt d.
\tag{30}
$$

Indeed, if $R_j=\partial_jR$, the full color Casimir gives both $\sum_jR_j^*R_j\le CN I$ and $\sum_jR_jR_j^*\le CN I$ in the relevant fixed spatial block. Since $\|R\|\le M/s$,
$\|\nabla_SX\|_{\rm col}\le Cs\sqrt N=C\sqrt d$.
The Fourier divided-difference formula preserves this bound for $f_\kappa(X)$. Multiplication by $\delta G$ has bounded column norm. The two derivatives of $P_0$ in $C=P_0C_\kappa P_0$ also have column norm $O(\sqrt d)$, by the fixed active CAR frame. This proves (30) on the full inactive factor.

Put $H_C=\sum_aC_a^2$. Equations (16)--(17) imply $\|H_C\|\le C_\kappa$ and $\|[F,H_C]\|\le C_\kappa h$. Thus the actual strong source has the improved pairing

$$
\operatorname{Re}\langle aH_C\psi,J_h\psi\rangle
=-\operatorname{Re}\langle FaH_C\psi,r_h\rangle+o(h)
=o_\kappa(h),
\tag{31}
$$

for any bounded scalar $a$ supported in the inner region. The last equality uses $F\psi=O(\sqrt h)$, $r_h=o(\sqrt h)$, and the commutator bound for $H_C$. It does not require $J_h\psi=o(h)$.

For each self-adjoint $C_a$, the exact weighted matrix identity is

$$
\begin{aligned}
\frac12\operatorname{Re}\langle\psi,a[C_a,[J_h,C_a]]\psi\rangle
={}&\operatorname{Re}\langle aC_a\psi,J_hC_a\psi\rangle
-\operatorname{Re}\langle aC_a^2\psi,J_h\psi\rangle\\
&-\frac12\operatorname{Re}\langle[J_h,a]\psi,C_a^2\psi\rangle.
\end{aligned}
\tag{32}
$$

Take first $a=\theta^2$. Scalar IMS changes the sum of the first terms into $\sum_aj_h[\theta C_a\psi]$ with error $O_\kappa(h^2s^2)=o(h)$. The sum of the second terms is $o(h)$ by (31). For the remaining term use skew-adjointness of $[J_h,a]$ to move one $C_a$:

$$
\operatorname{Re}\langle[J_h,a]\psi,C_a^2\psi\rangle
=-\operatorname{Re}\langle[[J_h,a],C_a]\psi,C_a\psi\rangle,
\qquad [[J_h,a],C_a]=-2h^2\nabla_Sa\cdot\nabla^0C_a.
\tag{33}
$$

After summation, (30) bounds this by $C_\kappa h^2s\sqrt d=O_\kappa(h^{5/4})=o(h)$. Hence

$$
\sum_aj_h[\theta C_a\psi]
=\frac12\operatorname{Re}\left\langle\psi,
\theta^2\sum_a[C_a,[J_h,C_a]]\psi\right\rangle+o_\kappa(h).
\tag{34}
$$

No sign for $J_h$ on arbitrary covariant components was needed. The displayed double commutator retains all matrix transport terms.

The algebraic radial factorization of the ambient vacuum form applies componentwise, and (2) gives $(\mathscr D+F)(\theta C\psi)=o_\kappa(\sqrt h)$. Replacing $\theta$ by $x^{-1}\theta$ in (34) therefore proves (5). The inner source, both scalar observation errors, and the moving vacuum derivatives have all been retained in this passage.

Finally, $\theta C\psi$ is an adjoint-covariant column supported in color inertia $X\ge\kappa$. The parallel covariant gap applies to precisely such ambient columns:

$$
q_{\mathsf A,\rm amb}[\theta C\psi]
\ge g_\kappa\|\theta C\psi\|^2,
\qquad g_\kappa>0.
\tag{35}
$$

It follows from the native covariant inequality
$\kappa x_-^2\|z\|^2\le C\sqrt{q_{\mathsf A}[z]}\sqrt{q_{\mathsf A}[z]+\|z\|^2}$;
one can take $g_\kappa=(\sqrt{1+4\kappa^2x_-^4/C^2}-1)/2$.
Vacuum compression preserves the color cutoff and covariance. Its $O(\sqrt h)$ $L^2$ error also preserves the established nonzero actual amplitude where that observation has nonzero mass. Thus (5) and (35) give a nonzero actual angular source energy on such observations.

## Remaining correlation

This batch establishes native control of the actual first commutator descendant, a legitimate differentiated radial transport for both orbit and force columns, the phase-curvature identity (4), and the actual positive Ward energy (5), (35). The parallel covariant transport note further develops the constant color column and its force source. None of these facts permits omission of the kinetic matrix current in a second source equation.

Two distinctions remain essential. The finite-width radial average in (22) does not remove the phase curvature; its overlap tends to one on the relevant transition band. Conversely, the positive order-$h$ variance in (29) has not been transferred to the actual packet at that order. A valid absorption argument must bridge that precision gap, or use the actual Ward energy to control the complete phase curvature including its matrix current. The untruncated low-inertia contribution also remains outside the fixed-$\kappa$ theorem.

Accordingly the source combination in (19) is still only known to be $O(h)$, and its $o(h)$ improvement is open. The actual fixed-$\mathsf A$ norm tightness of these covariant columns is not yet a fixed-band vanishing or tightness theorem for the original physical raw contraction.
