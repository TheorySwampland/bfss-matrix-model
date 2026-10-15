# Threshold LAP scaling obstruction

Date: 2026-10-16. Batch: 053. Status: an actual dressed opening packet proves that a positive child threshold makes the global spatially weighted resolvent unbounded below the critical weight one, even after true parent pole subtraction. At weight one, the scaled global norm is at least $ch^{-2}$. This obstructs the proposed global loss below $h^{-4/3}$ on windows containing such thresholds. The obstruction is conditional on the presence of actual child eigenvalues in the growing window; no child eigenvalue is constructed. A captured product-channel source has a different, uniform $h^{-1}$ estimate, proved below without child spectral separation. A companion supplies a physical compressed response for the complete prepared channel; its identification with the original stationary extractor remains open. The threshold argument was independently reviewed for scaling, the exact parent projection identity, the critical exponent, and the child-sequence quantifiers.

The unit [entry](../ENTRY.md) and [batch 052](../output/batch-052.md) were read in full. The physical inputs are the finite-source column in [opening threshold fast dressing](opening-threshold-fast-dressing.md), [all-label eigenfunction decay](su3-all-label-polynomial-decay.md), the [unrestricted threshold endpoint](su3-positive-threshold-endpoint.md), and the exact dilation and source comparison in [binary completed-source real boundary](binary-completed-source-real-boundary.md). No unchanged test or source-jet calculation is repeated.

## Actual scaled threshold

Keep the exact binary scaling

$$
L=h^{-2/3},\qquad
H_h=L^{-1}U_LH_3U_L^*,\qquad
\rho_h(x)=\langle x\rangle.
\tag{1}
$$

The original coordinate is $X=Lx$. If $\tau>0$ is an actual child eigenvalue of $H_2$, its opening threshold is

$$
\tau_h=\tau/L=h^{2/3}\tau.
\tag{2}
$$

A fixed scaled energy interval $I\Subset(0,\infty)$ contains this threshold precisely when $\tau\in LI$. The parent pole projection is also the actual dilated one. Let $P_h$ be any fixed finite sum of true parent eigenprojections in a positive neighborhood of $I$, and set $Q_h=1-P_h$. The moment theorem gives, for every fixed $q<5/2$,

$$
\rho_h^qP_h\in\mathcal B(\mathscr H_h),
\tag{3}
$$

with a finite constant that may depend on $h$ and the selected poles. No bound on that constant or on the rank of $P_h$ is assumed. The projection is fixed before a packet radius tends to infinity.

For $\theta>0$, define the pointwise reduced weighted norm

$$
C_{h,\theta}(e,\eta)
=\left\|\rho_h^{-\theta}Q_h
(H_h-e-i\eta)^{-1}Q_h\rho_h^{-\theta}\right\|,
\qquad \eta>0.
\tag{4}
$$

The assertions below already hold with all local true parent poles removed. They do not use an unsubtracted parent eigenvalue to make (4) large.

## Dressed annular packet

Choose a normalized smooth scalar function $\varphi$ supported in $1<|y|<2$ and one unit vector in the complete child eigenspace $\mathscr E_\tau$. A fixed center Clifford vector is included. In original coordinates, let

$$
f_{\mathcal R}(y)=\mathcal R^{-9/2}\varphi(y/\mathcal R)
\otimes e_\tau,
\qquad \|f_{\mathcal R}\|=1.
\tag{5}
$$

The actual finite-source column $W_\tau=I_\tau+X_7$ from the opening-dressing note is a local differential column on this class. It has the true internal and fast output cutoffs, is covariant, and obeys

$$
\begin{aligned}
\|W_\tau f_{\mathcal R}-I_\tau f_{\mathcal R}\|
&\le C_\tau\mathcal R^{-3/2},\\
(H_3-\tau)W_\tau f_{\mathcal R}
&=W_\tau T_yf_{\mathcal R}+B_7f_{\mathcal R},\\
\|B_7f_{\mathcal R}\|&\le C_\tau\mathcal R^{-3}.
\end{aligned}
\tag{6}
$$

The last line is the actual $L^2$ finite-source remainder, not the weaker unrestricted form-dual estimate. Every fixed outer Sobolev norm of (5) is uniformly bounded, while $T_yf_{\mathcal R}$ has norm $\mathcal R^{-2}\|T\varphi\|$. Thus (6) applies without a new jet or an angular cutoff. For sufficiently large $\mathcal R$, the fixed inner cutoff is identically one on this packet.

Dilate (6) with $\mathcal R=LR$ and normalize the resulting physical vector. Denote it by $v_{h,R}\in D(H_h)$. The center kinetic operator after dilation is $T_h=-h^2\Delta_y/2$, and

$$
\begin{aligned}
\|v_{h,R}\|&=1,\qquad \rho_h\asymp R
\quad\text{on its physical support},\\
\|(H_h-\tau_h)v_{h,R}\|
&\le C_\varphi h^2R^{-2}+C_{h,\tau}R^{-3}.
\end{aligned}
\tag{7}
$$

The leading constant can be chosen independently of $h$ and $\tau$. The second constant and the onset radius may depend arbitrarily on both. The physical norm and radial comparisons follow from the normalized fast/child column and its proper-tube support. As $R\to\infty$ at fixed $h,\tau$, all internal and fast radii are negligible compared with the center radius; hence the leading weighted norm is the fixed weighted norm of $\varphi$.

In particular, for $0<\theta\le1$,

$$
\begin{aligned}
\|\rho_h^{-\theta}v_{h,R}\|&\ge c_\varphi R^{-\theta},\\
\|\rho_h^\theta(H_h-\tau_h-i\eta)v_{h,R}\|
&\le C_\varphi\bigl(h^2R^{\theta-2}+\eta R^\theta\bigr)
+C_{h,\tau}R^{\theta-3}.
\end{aligned}
\tag{8}
$$

All terms in (8) belong to the physical Hilbert space. No formal conormal source or inverse on a nongapped regular complement is used.

## True parent pole subtraction

Choose once and for all

$$
\max\{\theta,\,2-\theta\}<q<\tfrac52.
\tag{9}
$$

For each vector $\psi_j$ in an orthonormal basis of $\operatorname{Ran}P_h$, (3) and annular support give

$$
|\langle\psi_j,v_{h,R}\rangle|
\le C_{h,j,q}R^{-q}.
\tag{10}
$$

Since the sum is finite, the weighted output correction satisfies

$$
\|\rho_h^{-\theta}P_hv_{h,R}\|=O_{h,P_h}(R^{-q})
=o(R^{-\theta}).
\tag{11}
$$

The weighted source correction also obeys

$$
\begin{aligned}
\|\rho_h^\theta P_h(H_h-\tau_h-i\eta)v_{h,R}\|
&\le C_{h,P_h}(1+\eta)R^{-q}\\
&=o(h^2R^{\theta-2})
\end{aligned}
\tag{12}
$$

when $h$ is fixed, $R\to\infty$, and $\eta\le1$. The strict inequality $q>2-\theta$ is precisely what is needed. The moment constants can be large; choosing the annulus afterward absorbs them. In particular a parent eigenprojection at $\tau_h$ is treated by the same argument.

Thus replacing the packet and source in (8) by their exact $Q_h$ components leaves the leading weighted ratio unchanged. This is stronger than weak convergence of the packet, which alone would not control that ratio.

## Sharp weighted lower bound

Set

$$
\eta_R=h^2R^{-2},\qquad
g_{h,R}=\rho_h^\theta Q_h
(H_h-\tau_h-i\eta_R)v_{h,R}.
\tag{13}
$$

Because $Q_h$ is a true reducing projection, the exact resolvent identity gives

$$
\rho_h^{-\theta}Q_h(H_h-\tau_h-i\eta_R)^{-1}
Q_h\rho_h^{-\theta}g_{h,R}
=\rho_h^{-\theta}Q_hv_{h,R}.
\tag{14}
$$

Equations (8), (11), and (12) now prove, for sufficiently large $R$ at each fixed $h,\tau,P_h$,

$$
\boxed{
C_{h,\theta}(\tau_h,\eta_R)
\ge c_\theta h^{-2}R^{2-2\theta},
\qquad 0<\theta\le1.
}
\tag{15}
$$

The constant $c_\theta>0$ is independent of $h$ and $\tau$; only the onset is allowed to depend on them. Consequently

$$
\boxed{\begin{aligned}
0<\theta<1:\quad
&\sup_{0<\eta\le1}C_{h,\theta}(\tau_h,\eta)=\infty,\\
\theta=1:\quad
&\sup_{0<\eta\le1}C_{h,1}(\tau_h,\eta)\ge c h^{-2}.
\end{aligned}}
\tag{16}
$$

The second conclusion is compatible with the qualitative endpoint theorem. It gives a necessary size of its semiclassical constant. It is independent of an unknown Fredholm inverse or of the regular reference's chosen penalty.

Equivalently, substituting $R=h/\sqrt\eta$ in the same argument yields the fixed-$h$ height asymptotic

$$
\liminf_{\eta\downarrow0}
h^{2\theta}\eta^{1-\theta}
C_{h,\theta}(\tau_h,\eta)\ge c_\theta.
\tag{17}
$$

There is also a nearby-energy version: replace $\eta_R$ by $|e-\tau_h|+\eta=h^2R^{-2}$ in (8). For fixed $h,\tau,P_h$ and sufficiently small $|e-\tau_h|+\eta$,

$$
C_{h,\theta}(e,\eta)
\ge c_\theta h^{-2\theta}
\bigl(|e-\tau_h|+\eta\bigr)^{\theta-1}.
\tag{18}
$$

The onset in (18) is not asserted uniform as $\tau$ grows. For $\theta<1$, merely deleting the exact threshold point from an energy interval still leaves an infinite essential supremum near it.

## High-energy consequence

The desired global sufficient condition for the completed binary coefficient was

$$
C_{\rm LAP}(h,I,\theta)=O(h^{-\beta}),\qquad
\beta<\tfrac43,
\qquad \tfrac12<\theta<1.
\tag{19}
$$

If $I$ contains an actual $\tau_h$, (16) rules out any finite constant in (19). Raising the weight to one does not repair this particular rate target: the global endpoint constant must be at least $ch^{-2}$. Even if the completed source had the additional endpoint moment, a global estimate of size $h^{-2}$ in the existing square-root trace argument would give only an $O(h^4)$ upper bound, rather than $o(h^{13/3})$. This is a limitation of that global argument, not a lower bound on the actual coefficient error.

The mechanism is explicit. The large total energy $\tau\sim L$ can remain entirely in the child eigenstate while the escaping center kinetic energy tends to zero. The assembled child current annihilates that point eigenspace, and the outer current sees only the small kinetic energy of (5). Increasing the total energy therefore does not supply a uniform positive escaping velocity on this sector. Fast dressing removes the larger raw coupling but preserves this actual free leading channel.

The quantifiers matter. A fixed original eigenvalue $\tau$ has $\tau_h\to0$ as $h\to0$ and eventually leaves a fixed positive interval $I$. An obstruction along a sequence $h\to0$ inside such an $I$ requires actual positive child eigenvalues tending to infinity. If such a sequence $\tau_j$ exists, choosing any $E_*\in\operatorname{int}I$ and

$$
h_j=(E_*/\tau_j)^{3/2}
\tag{20}
$$

places $\tau_{j,h_j}=E_*$ and proves the rate obstruction along that sequence. Neither existence nor unboundedness of the positive SU(2) point spectrum is assumed or deduced. If the growing windows $LI$ contain no such eigenvalues, this threshold obstruction is absent; no quantitative high-energy bound follows from its absence alone.

## Captured product source

The bad packets in (15) have center momentum $p_h=-ih\nabla_y$ of size $h/R$. They are outside the fixed captured momentum annulus used by the binary preparation. If $a\in C_c^\infty(\mathbb R^9)$ vanishes for $|p|<v_{\min}$, then for every fixed $N$,

$$
\|a(p_h)\varphi_R\|
\le C_N(h/R)^N,
\qquad \varphi_R(y)=R^{-9/2}\varphi(y/R).
\tag{21}
$$

This follows directly from the Fourier scaling and the smoothness of $\varphi$. The exact opening extraction of the column in (6) is its original slow packet, since $I_\tau^*X_7=0$. Thus the global counterexample does not itself disprove a source-specific captured estimate.

There is a useful uniform model estimate. Let $A_h\ge0$ be the complete actual child Hamiltonian, including its entire spectral measure, and set

$$
K_h=A_h+T_h,\qquad T_h=-\tfrac{h^2}{2}\Delta_y,
\qquad w_\theta(y)=\langle y\rangle^{-\theta}.
\tag{22}
$$

For a fixed smooth momentum factor $a$ supported in
$v_{\min}\le|p|\le v_{\max}$, every fixed compact energy interval $I$, and $\theta>1/2$,

$$
\boxed{
\sup_{e\in I,\,0<|\eta|\le1}
\|w_\theta(K_h-e-i\eta)^{-1}a(p_h)w_\theta\|
\le C_{I,a,\theta}h^{-1}.
}
\tag{23}
$$

The constant is independent of the child spectral type, multiplicity, threshold spacing, and $h\in(0,1]$. This is an outer-weight product estimate; it is not a global physical LAP asserted by relabeling $K_h$ as $H_h$.

To prove (23), decompose only by the exact child spectral measure. For each child spectral value $\lambda$, the center inverse is
$(-h^2\Delta_y/2-(e-\lambda)-i\eta)^{-1}a(p_h)$.
If $e-\lambda$ is outside a fixed enlargement of the kinetic support of $a$, its multiplier is smooth with uniformly bounded derivatives and compact momentum support. Its semiclassical kernel has uniformly bounded weighted $L^1$ norms, so the weighted norm is $O(1)$.

In the remaining case the kinetic energy stays in a fixed compact subset of $(0,\infty)$. The free weighted estimate there is $O(h^{-1})$. One elementary proof partitions the compact momentum annulus into finitely many cones with one nonzero momentum component. Factoring the corresponding simple characteristic root gives a one-dimensional outgoing inverse with operator-valued kernel of norm at most $C/h$. Its transverse propagator is unitary, or contractive off the real axis. The integral $\int\langle y_j\rangle^{-2\theta}dy_j$ is finite, and all smooth momentum factors preserve these weights uniformly in $h$. This gives the stated bound on each cone, uniformly in the kinetic energy. Taking the essential supremum in $\lambda$ proves (23), without removing any child atom.

In particular the exact opening value $\lambda=e$ is elliptic on this captured momentum annulus and has an $O(1)$ bound. The $h^{-1}$ part comes from positive center kinetic energy, where its velocity is uniformly separated from zero. This separates the true source geometry from the low-momentum packets responsible for (16).

The full physical interaction and compact return need not preserve $a(p_h)$, so (23) alone is a product-channel estimate. The companion [binary prepared spectral response](binary-prepared-spectral-response.md) nevertheless proves an actual physical $C/h$ compression and a mixed $L^2$ boundary estimate using the complete prepared channel bra. Identifying that bra with the original stationary extractor $\Gamma$ remains open. Thus physical source-specific control is available while (16) rules out the proposed subcritical global norm across actual thresholds. No point separation or uncontrolled local inverse has been substituted for either conclusion.
