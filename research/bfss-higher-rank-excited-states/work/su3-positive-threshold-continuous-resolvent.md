# SU(3) positive threshold continuous resolvent

Date: 2026-10-16. Batch: 052. Status: the actual fixed-reference return gives a pole-subtracted physical limiting absorption principle through every positive SU(2) point threshold, with no angular restriction. The subtraction is the true orthogonal parent eigenprojection. The regular inverse has separate norm-continuous upper and lower boundary values for every spatial weight greater than one. The proof uses compactness and physical orthogonality, without differentiating the reference inverse or its Fredholm matrix. These deductions await independent review.

The unit [entry](../ENTRY.md) was reread in full. The construction uses the [actual penalty reference](positive-threshold-penalty-reference.md), [opening elimination](smooth-opening-return-elimination.md), [complete bordered return](positive-threshold-bordered-return.md), [optical source and kernel identification](positive-threshold-optical-source.md), and [radiation-free source division](radiation-free-source-division.md). The existing [all-label eigenfunction decay](su3-all-label-polynomial-decay.md) supplies the physical eigenvector moments used below.

## Statement

Put $H=H_3$, $\rho=\langle X\rangle$, and
$$
\mathcal H_a=\{u:\rho^a u\in L^2_{\rm phys}\},
\qquad
\Sigma_2^+=\sigma_{\rm p}(H_2)\cap(0,\infty).
\tag{1}
$$
Fix $\tau\in\Sigma_2^+$. Let $P_\tau$ be the orthogonal projection onto $\ker(H-\tau)$ and put $Q_\tau=1-P_\tau$. On a sufficiently small compact interval $J$ containing $\tau$, for every $s>1$,
$$
\boxed{
\sup_{\lambda\in J,\ 0<|\eta|\le1}
\|\rho^{-s}Q_\tau(H-\lambda-i\eta)^{-1}Q_\tau\rho^{-s}\|
<\infty.
}
\tag{2}
$$
The two boundary values exist and are norm continuous on $J$. In particular,
$$
\boxed{
(H-z)^{-1}
=-\frac{P_\tau}{z-\tau}+\mathcal R_{\rm reg}(z),
\qquad
\mathcal R_{\rm reg}(z)=Q_\tau(H-z)^{-1}Q_\tau,
}
\tag{3}
$$
where $\mathcal R_{\rm reg}$ extends continuously in $\mathcal B(\mathcal H_s,\mathcal H_{-s})$ to each closed half-neighborhood, including $\tau$. The approach may be tangential. The two regular limits at $\tau$ may differ because other channels are open.

Every proper child eigenspace is retained with its complete multiplicity; the continuous child and all parent angular types remain present. The constants concern one fixed threshold and fixed physical reference. No bound uniform in the threshold, a growing energy window, a semiclassical parameter, or the inner radius is asserted. This theorem neither constructs nor excludes a positive eigenvector.

It suffices to prove the assertion for
$$
1<b<\frac54.
\tag{4}
$$
For an arbitrary $s>1$, choose $b<\min\{s,5/4\}$ and compose with the natural weighted inclusions.

## Exact fixed-space return

Keep the actual reference
$$
H_{\rm r}=H+\mathcal I\mathcal I^*,
\qquad
\mathcal I=(\sqrt\gamma I,\Psi),
\qquad
G(z)=(H_{\rm r}-z)^{-1},
\tag{5}
$$
with the normalized cut opening embedding and every finite rank correction coordinate. Its full physical weighted inverse is continuous near $\tau$. No part of this reference changes in the argument.

Write
$$
D(z)=T+\gamma-(z-\tau),\qquad
\mathcal A(z)=\operatorname{diag}(D(z)^{1/2},1),
\qquad
\mathbf X_a=L^2_a(\mathscr H_{\rm o})\oplus\mathbb C^m.
\tag{6}
$$
The massive square root uses the fixed holomorphic branch. The complete symmetric return is
$$
\mathcal L(z)
=\mathcal A(z)\bigl(1-\mathcal I^*G(z)\mathcal I\bigr)\mathcal A(z)
=\mathcal L_0(z)+\mathcal V(z),
\qquad
\mathcal L_0(z)=\operatorname{diag}(T-(z-\tau),1).
\tag{7}
$$
The opening and bordered notes prove the actual bounded map
$$
\mathcal V(z):\mathbf X_{-b}\longrightarrow\mathbf X_b,
\tag{8}
$$
with norm-continuous boundary values. Massive normalization removes the derivative order of the raw form error before (8) is used. The true Gram collar, off-diagonal finite blocks, and finite diagonal block are all included.

Let
$$
\mathbf R_0^\pm(z)=
\operatorname{diag}\bigl((T-(z-\tau)\mp i0)^{-1},1\bigr)
\tag{9}
$$
on a real boundary, with the corresponding ordinary free inverse off the real axis. The finite-fiber nine-dimensional free inverse maps $L^2_b$ continuously to $L^2_{-b}$ through zero for $b>1$. It is compact between those spaces: insert an intermediate weight $1<b_0<b$, truncate the two spatial ends using the strict weight difference, and apply local elliptic regularity and Rellich compactness to the remaining block. The compactness is uniform under the norm-continuous free boundary limit.

Thus the bounded fixed-space return
$$
\boxed{
\mathcal B(z)=1+\mathbf R_0(z)\mathcal V(z)
=1+\mathcal K(z)
\quad\text{on }\mathbf X_{-b}
}
\tag{10}
$$
is Fredholm of index zero, with $\mathcal K(z)$ compact and norm continuous on each closed half-neighborhood. Equation (10), rather than an unqualified product on arbitrary weighted free waves, defines the boundary return. At $\tau$, it is equivalent to the full graph equation $\mathcal L^\pm(\tau)x=0$. At positive nonzero free energy it includes the selected outgoing or incoming branch.

The actual reconstruction and extraction are
$$
\begin{aligned}
\mathcal J(z)&=G(z)\mathcal I\mathcal A(z)
=\bigl(\sqrt\gamma[P(z)-G(z)F(z)],\,G(z)\Psi\bigr),\\
\mathcal C(z)&=\mathcal A(z)^{-1}\mathcal I^*,\\
\mathfrak b(z)&=\mathbf R_0(z)\mathcal J(\bar z)^*,
\end{aligned}
\tag{11}
$$
where $P=J_dD^{-1/2}$ and $F=ED^{-1/2}$. The first equality in (11) has the exact weighted interpretation supplied by its second expression. In particular,
$$
\begin{aligned}
G(z)&:\mathcal H_b\longrightarrow\mathcal D_{-b},\\
\mathcal J(z)&:\mathbf X_{-b}\longrightarrow\mathcal D_{-b},\\
\mathcal C(z)&:\mathcal H_{-b}\longrightarrow\mathbf X_{-b},\\
\mathfrak b(z)&:\mathcal H_b\longrightarrow\mathbf X_{-b}.
\end{aligned}
\tag{12}
$$
All four families are bounded and norm continuous up to the chosen boundary. The extraction bound retains the physical cutoffs and the massive factor; it does not require unweighted control of the unknown physical state.

For a nonreal $z$ and the actual solution $u=(H-z)^{-1}g$, its exact coordinate $x=\mathcal C(z)u$ satisfies
$$
\boxed{
\mathcal B(z)x=\mathfrak b(z)g,
\qquad
u=G(z)g+\mathcal J(z)x.
}
\tag{13}
$$
These follow first on the physical operator domain and then on the displayed weighted spaces. They are the identities used below; no arbitrary choice of a Fredholm null coordinate replaces physical extraction.

## Actual threshold kernel

The opening bootstrap gives an $L^2$ opening field for every element of $\ker\mathcal B^\pm(\tau)$. The complete optical identity produces the actual regular source
$$
\mathfrak F(f,c)=\Psi c-\sqrt\gamma\,F(\tau)f
\in\mathcal Y_{3+q},
\qquad q>0,
\tag{14}
$$
with zero imaginary reference pairing. The radiation-free source-division theorem then puts its regular response in $D(Q)$. Physical reconstruction therefore belongs to $D(H)$ and solves $(H-\tau)u=0$.

Conversely, an actual threshold eigenvector has every spatial moment below $5/2$. Its extraction gives a return coordinate, and the reference identity reconstructs it. Hence
$$
\boxed{
\mathcal J^\pm(\tau):
\ker\mathcal B^\pm(\tau)\ \longrightarrow\ \ker(H-\tau)
\text{ is an isomorphism}.
}
\tag{15}
$$
The two coordinate kernels and their physical reconstructions agree. This uses the full optical/source argument, not compactness alone.

Choose any basis of this finite coordinate kernel, and let $U$ be its physical reconstruction. Put
$$
G_U=U^*U>0,\qquad
P_\tau=U G_U^{-1}U^*.
\tag{16}
$$
This is the true orthogonal physical eigenprojection. The established eigenvector moments, together with the weighted charge identity, give $U\mathbb C^d\subset\mathcal D_b$ for (4). Consequently $P_\tau$ and $Q_\tau$ act boundedly on $\mathcal H_b$ and $\mathcal H_{-b}$. In particular physical orthogonality survives convergence in $\mathcal H_{-b}$.

## Uniform projected bound

Suppose no bounded reduced inverse exists in any neighborhood of $\tau$ on one chosen branch. There are nonreal $z_n\to\tau$ on that branch and physical sources $f_n$ of bounded $\mathcal H_b$ norm for which
$$
a_n=\|Q_\tau(H-z_n)^{-1}Q_\tau f_n\|_{-b}\longrightarrow\infty.
$$
Normalize the actual responses and sources:
$$
u_n=a_n^{-1}Q_\tau(H-z_n)^{-1}Q_\tau f_n,
\qquad
g_n=a_n^{-1}Q_\tau f_n.
\tag{17}
$$
Then
$$
\|u_n\|_{-b}=1,\qquad
Q_\tau u_n=u_n,\qquad
(H-z_n)u_n=g_n,\qquad
g_n\longrightarrow0\text{ in }\mathcal H_b.
\tag{18}
$$
The physical extraction $x_n=\mathcal C(z_n)u_n$ is bounded in $\mathbf X_{-b}$ by (12). Equation (13) gives
$$
x_n=-\mathcal K(z_n)x_n+o(1).
\tag{19}
$$
Norm continuity and compactness of $\mathcal K$ make a subsequence converge strongly to $x\in\ker\mathcal B^\pm(\tau)$. Reconstruction in (13) converges in the physical weighted charge graph:
$$
u_n\longrightarrow u=\mathcal J^\pm(\tau)x.
\tag{20}
$$
The limit is nonzero because the norms in (18) equal one. Thus no nonvanishing-coordinate assumption has been silently inserted: it follows from exact reconstruction and the vanishing source.

By (15), $u$ is a threshold eigenvector. Boundedness of $Q_\tau$ on $\mathcal H_{-b}$ and (18) also give $Q_\tau u=u$. An eigenvector in this orthogonal complement is zero, contradicting (20). This proves a uniform reduced bound near $\tau$. The reconstruction estimate also gives the corresponding bounded output in $\mathcal D_{-b}$.

The argument works on both branches. It permits arbitrary approaches to the threshold and uses no resolvent derivative, determinant expansion, or assumed simple zero of a coordinate matrix.

## Norm-continuous projected limit

Uniform boundedness alone is not used as a claim of norm continuity. The additional finite equation expressing physical orthogonality supplies the needed stability.

Fix one sign and write $\mathcal B_\tau$, $\mathcal J_\tau$, and $G_\tau$ for its boundary values. Define
$$
\ell_\tau x=U^*\mathcal J_\tau x.
\tag{21}
$$
This map is injective on $\ker\mathcal B_\tau$, by (15)--(16). Since $\mathcal B_\tau$ is Fredholm, the augmented map is bounded below:
$$
\boxed{
\|x\|_{\mathbf X_{-b}}
\le C\bigl(\|\mathcal B_\tau x\|_{\mathbf X_{-b}}
+\|\ell_\tau x\|\bigr).
}
\tag{22}
$$
For completeness, failure of (22) would give normalized $x_n$ with both right-side terms tending to zero. Compactness in (10) produces a nonzero limit in the kernel annihilated by $\ell_\tau$, a contradiction.

For a fixed physical source $f$, let $x_z(f)$ be the extraction of the reduced response. The uniform bound already proved controls this family. Every sequence $z\to\tau$ has a convergent coordinate subsequence by (10) and (13). Its limit solves
$$
\begin{aligned}
\mathcal B_\tau x_\tau(f)&=\mathfrak b_\tau Q_\tau f,\\
\ell_\tau x_\tau(f)&=-U^*G_\tau Q_\tau f.
\end{aligned}
\tag{23}
$$
The second equation is the limit of $U^*u_z=0$. Equation (22) gives uniqueness, so every sequence has the same limit. It also bounds the resulting linear map $x_\tau:\mathcal H_b\to\mathbf X_{-b}$.

To upgrade to operator norm convergence, put $\ell_z=U^*\mathcal J(z)$. Subtract the two exact equations for $x_z(f)$ and (23):
$$
\begin{aligned}
\mathcal B_\tau(x_z-x_\tau)
&=(\mathcal B_\tau-\mathcal B(z))x_z
+(\mathfrak b(z)-\mathfrak b_\tau)Q_\tau f,\\
\ell_\tau(x_z-x_\tau)
&=(\ell_\tau-\ell_z)x_z
+U^*(G_\tau-G(z))Q_\tau f.
\end{aligned}
\tag{24}
$$
All coefficient differences tend to zero in their operator norms, and $x_z$ is uniformly bounded. Apply (22) to obtain
$$
x_z\longrightarrow x_\tau
\quad\text{in }\mathcal B(\mathcal H_b,\mathbf X_{-b}).
\tag{25}
$$
Reconstruction now gives
$$
\boxed{
\mathcal R_{\rm reg}(z)\longrightarrow
G_\tau Q_\tau+\mathcal J_\tau x_\tau
\quad\text{in }\mathcal B(\mathcal H_b,\mathcal D_{-b}).
}
\tag{26}
$$
This proves separate norm continuity at the threshold. The established nonthreshold resolvent theorem gives the boundary and its continuity at the remaining energies of a sufficiently small interval. Equivalently, one may continue the same augmented Fredholm construction there. The uniform bound excludes an additional nearby parent pole on the reduced space.

Finally, the spectral identity for the true projection (16) gives (3) exactly for nonreal $z$. Combining it with (26) proves the claimed pole subtraction. The proof does not infer a bounded regular inverse from kernel identification alone: equations (17)--(26) supply that missing implication through the actual projected source and physical response.

## Scope

The result fills the positive-child-threshold gap in the [nonthreshold continuous resolvent](su3-nonthreshold-continuous-resolvent.md). It retains the unrestricted physical SU(3) space and the true finite point projection. Together the two constructions give a local pole-subtracted continuous boundary at every positive energy, with the weight range stated in the applicable theorem.

The constants remain qualitative and local. This note proves the range $s>1$. The separate [positive threshold endpoint](su3-positive-threshold-endpoint.md) supplies the critical $s=1$ bound and its correlated product localization consequence. Neither result supplies a uniform semiclassical bound or a decision on the existence of higher-rank excited states.

