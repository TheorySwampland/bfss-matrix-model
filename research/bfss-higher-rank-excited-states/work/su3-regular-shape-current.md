# SU(3) regular shape current

Date: 2026-10-25. Batch: 101. The literal fixed regular cutoff has an order-one ordered free current on a complete operator class of physical regular-annulus sources, even when the annulus is at the capture scale. The sources start in the original regular position region but have momenta outside that fixed regular-shape plateau. The exact free endpoint identity, followed by the actual fast embedding, prevents treating this cutoff current as a uniformly small annular Cook error. It gives no lower bound for the coherent full defect or the physical radiation complement.

The research [entry](../ENTRY.md) was read fully, together with the current first next step in [status](../STATUS.md). Inputs are the actual three-root identification and complete radiation map of [complete singleton radiation](su3-complete-singleton-radiation.md), and the operator-aperture implementation of [regular Cartan aperture](regular-cartan-aperture.md). No previous coefficient or propagation estimate is recomputed. These new deductions await independent review.

## Actual complete coefficient and cutoff

Keep the full coefficient space and free operators

\[
\mathscr H_{\mathrm C}
=L^2(\mathbb R^{18};\mathscr F_{32})^W,
\qquad
\dim\mathscr F_{32}=2^{16},
\qquad
K=-\tfrac12\Delta_A=S^2.
\tag{1}
\]

The superscript is the actual Weyl rule, including its Clifford action and fast-vacuum phase. For the three root maps \(\alpha_{ij}A=a_i-a_j\), put \(r=|A|\) and \(t_{ij}(A)=|\alpha_{ij}A|/r\).

Use precisely the regular-shape switch from the static identification:
\(\delta=1/16\), with \(\theta_\delta\) the product of three switches that vanish for \(t_{ij}\le2\delta\) and equal one for \(t_{ij}\ge3\delta\). Let \(\xi_a\) be its accepted initial radial switch, zero below \(5a/2\) and one above \(3a\). Set

\[
\vartheta_a(A)=\xi_a(r)\theta_\delta(A),
\qquad
a=R/16,\qquad R\ge2^{404}.
\tag{2}
\]

This retains the literal radial switch as well as all three shape switches.

## Whole annular source class

Choose once a scalar Weyl-invariant smooth cutoff \(0\le\chi_0\le1\), supported in
\(2<|A|<4\) and \(\min t_{ij}>1/3\), with a nonempty open plateau where it equals one. Choose a scalar Weyl-invariant smooth momentum cutoff \(0\le m_\delta\le1\), also with a nonempty plateau where it equals one, such that

\[
\operatorname{supp}m_\delta
\subset
\left\{p:\tfrac12\le\tfrac12|p|^2\le1,\quad
\frac{\delta}{4}<\min_{i<j}t_{ij}(p)<\frac{\delta}{2}\right\}.
\tag{3}
\]

The other two root velocities can be kept bounded away from zero. Such an open set exists: take the first two momenta close but distinct, balance the third to make their sum zero, and normalize the total kinetic energy. Summing disjoint small Weyl images gives the stated invariant cutoff. All three root velocities remain nonzero.

For \(E\ge1\), define the full operator

\[
\mathcal B_{R,E}
=m_\delta(D_A/\sqrt E)\,\chi_0(A/R)
\quad\text{on }\mathscr H_{\mathrm C}.
\tag{4}
\]

It is a contraction with exact free energy support in \([E/2,E]\). Its spatial factor has compact support and its momentum factor is smooth and compact, so it is Hilbert--Schmidt and has infinite rank. Both factors are scalar on the complete Clifford carrier and commute with the actual Weyl action. No angular, radial-profile or fermion subspace is selected.

Let \(\eta_R\) be a smooth invariant cutoff equal to one on the spatial support in (4), supported in
\(3R/2<r<9R/2\), \(\min t_{ij}>1/4\). Then
\(\vartheta_a\eta_R=\eta_R\).
The operator norms satisfy

\[
\boxed{
\|\vartheta_a\mathcal B_{R,E}\|
\ge1-\frac{C_\delta}{R\sqrt E},
\qquad
\|\eta_R\mathcal B_{R,E}\|
\ge1-\frac{C_\delta}{R\sqrt E}.
}
\tag{5}
\]

Here \(C_\delta\) depends only on the fixed profiles. To establish this operator lower bound, take a fixed smooth unit test supported in an open spatial plateau, scale it by \(R\), and modulate at a momentum in the open plateau of \(m_\delta(p/\sqrt E)\). The Fourier multiplier error is at most \(C_\delta/(R\sqrt E)\), by its first derivative and the scaled first momentum moment. Its six disjoint spatial Weyl images, with the exact unitary Clifford rule, give a physical test with the same bound up to a fixed factor. Multiplication by either cutoff in (5) leaves the unfiltered test unchanged. This verifies (5) for the operator class (4); no test is asserted to be a physical eigenvector or radiation state.

With the accepted intrinsic three-root fast embedding \(J\), the actual compact physical source map is

\[
G_{R,E}=J\eta_R\mathcal B_{R,E}.
\tag{6}
\]

Exact fiber normalization makes \(J\) an isometry on this regular support, so (5) also bounds \(\|G_{R,E}\|\) from below. The original regular charge graph places its range in the full physical charge domain with the usual \(O_\delta(\sqrt E)\) graph bound. Its slow support is the displayed annulus and its fast support is the original physical tube. In particular these are admitted regular sources, with every neutral Clifford coefficient retained.

## Exact ordered current

For a finite time \(T\), differentiation of the free Heisenberg evolution gives the operator identity

\[
\begin{aligned}
\mathcal I_{R,E}(T)
&:=\int_0^T e^{itK}i[K,\vartheta_a]e^{-itK}
\mathcal B_{R,E}\,dt\\
&=\left(e^{iTK}\vartheta_a e^{-iTK}-\vartheta_a\right)
\mathcal B_{R,E}.
\end{aligned}
\tag{7}
\]

The current is literal:
\([K,\vartheta_a]=-\nabla\vartheta_a\cdot\nabla-\frac12\Delta\vartheta_a\).
The finite momentum band makes the expression well defined on the whole aperture.

Free ballistic propagation gives the strong limit

\[
e^{itK}\vartheta_a(A)e^{-itK}
\longrightarrow
\theta_\delta(D_A)
\qquad(t\to+\infty).
\tag{8}
\]

Here the radial switch tends to one on nonzero free velocities. The direction switch tends to its same function of momentum. This follows from the exact free Heisenberg relation \(A(t)=A+tD_A\), first on smooth momentum coefficients away from zero and then by boundedness and density. No physical exterior inverse is used.

By (3), \(\theta_\delta(D_A)\mathcal B_{R,E}=0\). Since \(\mathcal B_{R,E}\) is compact, the uniformly bounded strong convergence (8) becomes operator-norm convergence after this right factor. Consequently

\[
\boxed{
\mathcal I_{R,E}(T)
\longrightarrow-\vartheta_a\mathcal B_{R,E}
\quad\text{in operator norm},
\qquad
\lim_{T\to\infty}\|\mathcal I_{R,E}(T)\|
\ge1-\frac{C_\delta}{R\sqrt E}.
}
\tag{9}
\]

The limit is taken at each \(R,E\); the lower bound then remains uniform as \(R\sqrt E\) grows. In particular the ordered current does not become small merely by moving the entire source annulus outward.

## Literal physical current and complete ledger

The coefficient current in (7) is supported on the original radial or shape collars. Wherever it is nonzero, \(r>5a/2\) and every root ratio needed by \(J\) exceeds \(2\delta\). Thus it lies in the actual regular domain of that isometric embedding. Pointwise in time,
\(\|J[K,\vartheta_a]e^{-itK}\mathcal B_{R,E}\|
=\|[K,\vartheta_a]e^{-itK}\mathcal B_{R,E}\|\).
The triangle inequality and (9) imply

\[
\boxed{
\int_0^\infty
\|J[K,\vartheta_a]e^{-itK}\mathcal B_{R,E}\|\,dt
\ge1-\frac{C_\delta}{R\sqrt E}.
}
\tag{10}
\]

This lower bound also applies if the integral is infinite. No physical or free propagator has been commuted past \(J\); only its instantaneous exact isometry is used. The bound concerns the physical image of this leading coefficient current.

The full source ledger remains the accepted one. With the static annular reconstruction \(D\), its actual correction maps \(Z_{L_j}\) and its actual charge defects \(\mathcal B_{L_j}\),

\[
\begin{aligned}
\mathcal R:=QD-DS
&=\mathcal R_{\rm dec}+J[S,\vartheta_a],\\
\mathcal R_{\rm dec}
&=\sum_j\mathcal B_{L_j}\vartheta_j
-\sum_j Z_{L_j}\vartheta_jS,\\
[K,\vartheta_a]
&=S[S,\vartheta_a]+[S,\vartheta_a]S.
\end{aligned}
\tag{11}
\]

The last line displays both ordered charge placements. If a bounded output identification
\(\mathcal J=\mathsf P D\mathsf E\) is used, with the actual free input projection \(\mathsf E\) and physical spectral projection \(\mathsf P\), its exact Hamiltonian source is still

\[
\boxed{
H\mathcal J-\mathcal J K
=Q\mathsf P\mathcal R\mathsf E
+\mathsf P\mathcal R S\mathsf E.
}
\tag{12}
\]

The correction, minimal complementary-domain terms, physical output projection and discarded output \((1-\mathsf P)D\mathsf E\) are not removed. Equations (9)--(10) give no lower bound on the coherent sum (12): its companion terms and joined descriptions may cancel a cutoff current. They do show that the literal fixed-regular cutoff current cannot itself be assigned a uniformly vanishing Cook budget on the complete source class (4).

## Capture scale and radiation scope

Take \(R\) to be, for example, one sixteenth of the accepted capture radius \(2^{4835}(1+M)\), with \(E\in[M/2,M]\). The physical source (6) lies inside that observation scale, and the error in (9)--(10) tends to zero while the current norm tends to one. The obstruction is therefore present at the actual growing observation scale, not only on a fixed compact region.

The complete singleton wave operator \(W_{\mathrm C}\) nevertheless exists on all of (1). The momentum support in (3) lies in a smaller strict velocity cone, so it is included by choosing a smaller regular-shape margin in that accepted construction. The current exit is not a missing-channel assertion.

In particular no lower bound for
\((1-W_{\mathrm C}W_{\mathrm C}^*)G_{R,E}\)
has been proved. A radiation-complement estimate for the whole regular observation must control or match the explicit transition in (11)--(12), uniformly as velocity cones approach collision configurations. Position regularity and large radius alone do not supply that control.
