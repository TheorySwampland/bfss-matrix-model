# Positive threshold bordered return

Date: 2026-10-16. Batch: 052. Status: the finite rank reference correction has an exact symmetric return with bounded weighted blocks. These blocks preserve the filtered three-power source gain. The free zero-energy inverse supplies compactness of the entire bounded return perturbation, including its collar, on the full threshold graph domain. The construction keeps one fixed physical reference. It does not prove that the reconstructed regular response is in $L^2$. These deductions await independent review.

The unit [entry](../ENTRY.md) was read in full. The physical setup and exact dressing identity are those of [mixed positive threshold reference](mixed-positive-threshold-reference.md). The [penalty reference](positive-threshold-penalty-reference.md) supplies the fixed regular inverse and the finite probes with every prescribed spatial moment. The [smooth opening return elimination](smooth-opening-return-elimination.md) supplies the order-zero opening estimate used below; the separate [smooth return lemma](smooth-opening-return.md) records the exact smooth-cutoff converse. This note treats the finite coordinate, compactness and domain points without a second high momentum elimination.

## Fixed reference

Let $\mathscr H_{\rm o}$ be the finite direct sum of the full nine-dimensional opening spaces, including the complete child eigenspace and its finite fermionic multiplicity. Put

$$
T=-\tfrac12\Delta_y,\qquad r=\langle y\rangle,
\qquad L^2_a=\{u:r^au\in L^2(\mathscr H_{\rm o})\}.
\tag{1}
$$

Fix the actual normalized opening embedding $I$ with $I^*I=G_0=\chi_0^2$, including its inner collar. Write the positive finite rank correction as $W=\Psi\Psi^*$, where $\Psi:\mathbb C^n\to\mathcal H$ has columns with every fixed physical spatial moment. Fix

$$
H_{\rm r}=H+\gamma II^*+\Psi\Psi^*,
\qquad G(z)=(H_{\rm r}-z)^{-1}.
\tag{2}
$$

There is no point spectrum of $H_{\rm r}$ at the selected $\tau$. Its boundary inverse has the established norm-continuous extension

$$
G^\pm(\lambda):\mathcal Y_t\longrightarrow\mathcal D_{-t},
\qquad t>1/2,
\tag{3}
$$

on a fixed neighborhood. Here $\mathcal D_a$ is the weighted physical charge form space and $\mathcal Y_a=(\mathcal D_{-a})^*$. All radii, penalties, probes and inverse constants in this note remain fixed.

Set $\zeta=z-\tau$ and $D(z)=T+\gamma-\zeta$, with $|\operatorname{Re}\zeta|<\gamma/2$. Use its holomorphic massive square root. The full-domain dressing satisfies

$$
(H_{\rm r}-z)J_d(z)=ID(z)+E(z),
\qquad I^*J_d(z)=G_0.
\tag{4}
$$

The source $E$ includes the actual collar commutator, $\gamma I(G_0-1)$, and $WJ_d$. Define

$$
P(z)=J_d(z)D(z)^{-1/2},
\qquad F(z)=E(z)D(z)^{-1/2}.
\tag{5}
$$

The established maps are

$$
P(z):L^2_a\longrightarrow\mathcal D_a,
\qquad F(z):L^2_a\longrightarrow\mathcal Y_{a+5/2}.
\tag{6}
$$

For each fixed smooth compact kinetic cutoff $\chi(T)$, the stronger one-leg estimate is

$$
F(z)\chi(T):L^2_a\longrightarrow\mathcal Y_{a+3}.
\tag{7}
$$

The massive multiplier commutes with $\chi(T)$ and preserves each fixed spatial weight, so (7) is precisely the accepted estimate for $E\chi(T)$ after the massive factor. The collar and finite probe sources satisfy all the finitely many weights needed here.

## Exact finite block

Let $\mathcal I=(\sqrt\gamma I,\Psi)$ and retain the complete return matrix

$$
\mathcal M(z)=1-\mathcal I^*G(z)\mathcal I.
\tag{8}
$$

Multiplying (4) by the reference inverse gives the exact identity

$$
G(z)I D(z)^{1/2}=P(z)-G(z)F(z).
\tag{9}
$$

On the common smooth core, symmetric multiplication by $\operatorname{diag}(D^{1/2},1_n)$ therefore yields

$$
\boxed{
\mathcal L(z)=
\begin{pmatrix}
T-\zeta+V(z)&-b(z)\\
-c(z)&m(z)
\end{pmatrix},
}
\tag{10}
$$

where the opening interaction $V$ is the symmetric return of the companion construction, and

$$
\begin{aligned}
b(z)&=\sqrt\gamma\bigl(P(\bar z)^*\Psi-F(\bar z)^*G(z)\Psi\bigr),\\
c(z)&=\sqrt\gamma\bigl(\Psi^*P(z)-\Psi^*G(z)F(z)\bigr),\\
m(z)&=1_n-\Psi^*G(z)\Psi.
\end{aligned}
\tag{11}
$$

In particular $c(z)=b(\bar z)^*$ and $m(z)=m(\bar z)^*$. At a real boundary the reflection exchanges the two signs. The individual outgoing matrix need not be self-adjoint. All formulas first hold for nonreal $z$ on the actual physical form core; the weighted estimates below give their unique bounded extensions.

Choose

$$
1<s<5/4,\qquad 1/2<t<1,\qquad s+t<5/2.
\tag{12}
$$

The columns of $\Psi$ belong to $\mathcal Y_a$ for every fixed $a$. Hence (6) gives $P(\bar z)^*\Psi\in L^2_a$ for every fixed $a$. Also $G(z)\Psi\in\mathcal D_{-t}$, and duality in (6), taken with $a=t-5/2$, gives

$$
F(\bar z)^*: \mathcal D_{-t}\longrightarrow L^2_{5/2-t}.
\tag{13}
$$

Consequently

$$
b(z):\mathbb C^n\longrightarrow L^2_{5/2-t}\subset L^2_s,
\qquad
c(z):L^2_{-s}\longrightarrow\mathbb C^n,
\tag{14}
$$

and $m(z)$ is an ordinary finite matrix. These maps are norm continuous up to the selected reference boundary, using (3) and the corresponding dressing norms.

There is no reason to assume $m(\tau)$ is invertible. No such assumption is needed. Retain the finite coordinates as a bordered operator and compare (10) with $\operatorname{diag}(T-\zeta,1_n)$. The additional finite diagonal block is $m-1_n$, not an inverse of $m$. Thus a possible finite-block singularity remains among the actual return kernel coordinates.

## Filtered finite source

The left low kinetic factor retains the stronger radial gain:

$$
\chi(T)b(z)
=\sqrt\gamma\bigl((P(\bar z)\chi(T))^*\Psi
-(F(\bar z)\chi(T))^*G(z)\Psi\bigr).
\tag{15}
$$

The first term has every fixed spatial moment. By (7), the second satisfies

$$
\boxed{
\chi(T)b(z):\mathbb C^n\longrightarrow L^2_{3-t}.
}
\tag{16}
$$

Since $t<1$, its output weight is greater than two. Thus an arbitrary finite coordinate on the right side of the low opening equation has the same source weight needed for the improvement $q'<1-t$ after applying the zero-energy free inverse. The finite reference correction does not reduce this to the unfiltered $5/2-t$ weight. Formula (15) places $F\chi$ on the outgoing adjoint leg; it does not assume that an unknown reconstructed high momentum input remains band limited.

The collar term has the same required property. In the reflected opening formula it is

$$
\gamma D^{-1/2}(1-G_0)D^{1/2}.
\tag{17}
$$

Its unfiltered composition is bounded between any prescribed pair of spatial weights: $1-G_0$ has fixed compact support, while the massive factors have their usual weighted differential-order bounds and rapidly decaying off-support kernels. After the left $\chi(T)$, the outer massive multiplier is smoothing of every order. Therefore (17), with that left factor, has every fixed output moment. It must still be retained in the exact return identity; its bounded support is used only in this estimate.

## Free inverse compactness

Let $R_0=T^{-1}$ denote the full nine-dimensional zero-energy Newton inverse, with the finite opening multiplicity understood. Its weighted bound at exponent one follows directly from Hardy:

$$
\|r^{-1}u\|\le C\|\nabla u\|,
\qquad
R_0:L^2_1\longrightarrow L^2_{-1}.
\tag{18}
$$

Indeed a source in $L^2_1$ defines a bounded functional on the homogeneous gradient space, and the free form inverse gives (18). For every $s>1$,

$$
\boxed{\ R_0:L^2_s\longrightarrow L^2_{-s}\text{ is compact}.\ }
\tag{19}
$$

Here is the needed compactness argument. In unweighted variables write

$$
r^{-s}R_0r^{-s}
=w\,(r^{-1}R_0r^{-1})\,w,
\qquad w=r^{1-s}.
\tag{20}
$$

The middle factor is bounded by (18). Truncating either endpoint to $r\le R$ leaves an operator-norm error $O(R^{1-s})$. The doubly truncated operator is compact: its input is bounded in local $L^2$, its output is bounded in local $H^2$ by the equation and the local $L^2$ bound from (18), and local Rellich compactness applies. Taking $R\to\infty$ proves (19).

This avoids a false compactness claim for an unrestricted second-order interaction form. The companion estimate is the bounded operator statement

$$
V(z):L^2_{-s}\longrightarrow L^2_s.
\tag{21}
$$

Equations (19) and (21) imply that $R_0V(\tau)$ is compact even if the bounded core part of $V$ itself is not compact. In particular, no smallness of the physical reference constant is required, and the reference radius is not changed.

## Threshold domain

At $\zeta=0$ the full opening graph domain is

$$
\mathscr X_s
=\{u\in L^2_{-s}:Tu\in L^2_s\},
\qquad
\|u\|_{\mathscr X_s}=\|u\|_{-s}+\|Tu\|_s.
\tag{22}
$$

The differential equation in (22) is distributional on all of $\mathbb R^9$. There is no exterior boundary or unspecified interface domain. The space is complete, and

$$
T:\mathscr X_s\longrightarrow L^2_s
\quad\text{is an isomorphism with inverse }R_0.
\tag{23}
$$

Surjectivity follows from (18). For injectivity, a distributional harmonic function in $L^2_{-s}$ is tempered, and its Fourier transform is supported at the origin. It is therefore a harmonic polynomial. No nonzero polynomial lies in $L^2_{-s}$ for $s<9/2$, which includes (12).

Compact smooth functions form a core for (22) in the range (12). First approximate the source $Tu$ in $L^2_s$ by smooth compact sources and apply $R_0$. For each such source its solution is smooth and has Newton tail $O(r^{-7})$, with the differentiated tail $O(r^{-8})$. Cutting it off at radius $R$ gives a graph error whose commutator part is $O(R^{s-9/2})$. It tends to zero. This proves the core assertion without imposing a Dirichlet condition at the dressing collar.

Set

$$
\mathscr Z_s=L^2_{-s}\oplus\mathbb C^n,
\qquad \mathscr Y_s=L^2_s\oplus\mathbb C^n,
\qquad
\mathcal K(z)=
\begin{pmatrix}V(z)&-b(z)\\-c(z)&m(z)-1_n\end{pmatrix}.
\tag{24}
$$

Equations (14) and (21) give $\mathcal K(z)\in\mathcal B(\mathscr Z_s,\mathscr Y_s)$. The operator $\operatorname{diag}(R_0,1_n):\mathscr Y_s\to\mathscr Z_s$ is compact by (19), since the second coordinate is finite dimensional. Therefore

$$
\boxed{
1+\operatorname{diag}(R_0,1_n)\mathcal K(\tau)
\text{ is Fredholm of index zero on }\mathscr Z_s.
}
\tag{25}
$$

Equivalently, the exact threshold operator (10) is Fredholm of index zero from $\mathscr X_s\oplus\mathbb C^n$ to $\mathscr Y_s$. Every vector in the kernel of (25) automatically belongs to that full graph domain. This includes the actual collar and all finite coordinates.

On unweighted $L^2\oplus\mathbb C^n$, the perturbation $\mathcal K(z)$ is bounded by the embeddings in (24). Hence (10) also has the closed operator domain $H^2_y\oplus\mathbb C^n$. This unweighted domain assertion and the weighted threshold domain (22) are compatible statements about different realizations.

For nearby nonzero $\zeta$, the fixed-space Fredholm equation uses $\operatorname{diag}(R_0^\pm(\zeta),1_n)$ and the selected free boundary inverse. The standard free weighted bound and continuity in the companion construction apply. One must not silently use (22) as the same outgoing graph domain at every $\zeta$: the term $-\zeta u$ need not belong to $L^2_s$, and positive-energy free homogeneous waves require the outgoing or incoming selection. The threshold domain claim here is precisely at $\zeta=0$.

## Weighted physical reconstruction

Let $(u,n)$ belong to the nullspace of the bordered threshold operator, with one reference boundary sign fixed. Define

$$
\psi=\sqrt\gamma\,P(\tau)u
-G^\pm(\tau)\bigl(\sqrt\gamma\,F(\tau)u-\Psi n\bigr).
\tag{26}
$$

The source in parentheses belongs to $\mathcal Y_t$ by (6) and (12). Thus $\psi\in\mathcal D_{-s}$, since $P u\in\mathcal D_{-s}$ and the reference response is in $\mathcal D_{-t}\subset\mathcal D_{-s}$. Equations (4), (9) and the two rows of (10) give

$$
(H_{\rm r}-\tau)\psi
=\sqrt\gamma\,I D(\tau)^{1/2}u+\Psi n,
\qquad
\mathcal I^*\psi=(D(\tau)^{1/2}u,n).
\tag{27}
$$

The first identity is a physical charge-form identity. The second follows initially on the core and then by the weighted extensions above. Since $H=H_{\rm r}-\mathcal I\mathcal I^*$, it follows that

$$
(H-\tau)\psi=0
\tag{28}
$$

as a full-space physical form equation, with no omitted collar source. The reconstruction is injective: if $\psi=0$, the second identity in (27) forces $D^{1/2}u=0$ and $n=0$, hence $u=0$.

Equation (28) gives a weighted physical solution, not yet an $L^2$ eigenvector. The opening improvement supplied by the smooth return and (16) is compatible with this reconstruction. Converting the regular boundary response in (26) to $L^2$ still requires the separate radiation-free argument. The [optical source calculation](positive-threshold-optical-source.md) treats its source and sign identity; the finite bordered Fredholm result alone does not supply that final regularity step or a pole-subtracted physical threshold resolvent.
