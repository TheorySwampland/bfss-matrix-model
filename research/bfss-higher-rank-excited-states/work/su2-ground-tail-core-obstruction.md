# SU(2) ground tail core obstruction

Date: 2026-10-25. Batch: 104. The [entry](../ENTRY.md) and current next step 2 were read fully. The actual ground tail map is realized below by one compact physical source. Its adjoint is the exact obstruction to extending the growing scalar zero branch through the compact core. This supplies a concrete full-equation alternative; it does not prove that the ground tail map is nonzero or injective.

The accepted inputs are the [ground tail theorem](su2-ground-force-valley-response.md), [singlet zero Green map](su2-singlet-ground-decay.md), complete [physical zero resolvent](su2-zero-resolvent.md), and [Schur coupling estimate](su2-schur-resolvent-map.md). No unchanged coefficient or decay calculation is repeated. The new deductions await independent review.

## Tail map and exterior convention

Write \(H=H_2\), \(G=\mathbf1_{\{0\}}(H)\), and \(\mathscr G=\operatorname{Ran}G\). Temporarily suppress the finite center Clifford spectator. The singlet slow angular contraction \(\Xi\) is normalized in \(L^2(S^8;\mathcal F_{16})\). The accepted actual amplitude map is

\[
\mathsf A:\mathscr G\longrightarrow\mathbb C,\qquad
J^*\psi=(\mathsf A\psi)r^{-9}\Xi+f_1,\qquad
f_1\in Z_q\quad(q<5).
\tag{CO1}
\]

The formula holds outside a fixed compact collar; fixed smooth cutoffs are understood when imposing zero inner trace. The complete complementary ground field has
\(L^2_t\) weights \(t<6\) and complementary charge-graph weights \(t<11/2\). Also
\(\mathsf A\psi=0\) gives every finite spatial moment of \(\psi\).

Use the same proper exterior radius \(r_{\rm ext}\), equal to the principal slow radius on the entire compact section support, and a sufficiently large boundary \(r_{\rm ext}=R_*\). All exterior traces below are actual minimal physical traces. Denote the exact scalar embedding by \(J\), its projection by \(P=JJ^*\), its complement by \(Q=1-P\), the complementary inverse by \(R_Q\), and the Hamiltonian coupling by \(\mathcal C=QHJ\). The accepted exact Schur operator is

\[
F(0)=K_D+V(0),\qquad K_D=-\tfrac12\Delta_D,\qquad
V(0):X_q\longrightarrow Y_{q+5/2}.
\tag{CO2}
\]

Here \(X_q=H^1_{q,0}\), \(Y_q=(X_{-q})^*\), and
\(Z_q=\{r^qf,r^{q+1}\nabla f\in L^2,\ f|_{R_*}=0\}\), with the singlet restriction understood. The free zero map is valid for
\(-13/2<q<9/2\).

## Actual growing exterior solution

Set

\[
\phi_*(r)=r^2-R_*^{11}r^{-9},\qquad
K_D(\phi_*\Xi)=0,\qquad
-\frac{13}{2}<q< -6.
\tag{CO3}
\]

The growing seed belongs to \(X_{q-1/2}\), so \(V(0)(\phi_*\Xi)\in Y_{q+2}\). By the half-weight gain in (CO2), the norm of
\(G_D(0)V(0):X_q\to X_q\) is \(O(R_*^{-1/2})\) at each fixed such \(q\). Increase the fixed exterior radius once. The actual inverse

\[
\mathcal G_q(0)=\bigl(I+G_D(0)V(0)\bigr)^{-1}G_D(0):
Y_{q+2}\longrightarrow Z_q
\tag{CO4}
\]

therefore exists. This uses the same physical Schur family, including its nonlocal complementary inverse, at a new admissible negative weight.

Define

\[
\begin{aligned}
f_+&=\phi_*\Xi-\mathcal G_q(0)V(0)(\phi_*\Xi),\\
g_+&=-R_Q\mathcal C f_+,\\
\Psi_+&=Jf_++g_+.
\end{aligned}
\tag{CO5}
\]

The exact block reconstruction gives

\[
\boxed{
H\Psi_+=0\text{ on }\Omega_{R_*},\qquad
\Psi_+|_{\partial\Omega_{R_*}}=0,\qquad
f_+-\phi_*\Xi\in Z_q\quad(-13/2<q<-6).
}
\tag{CO6}
\]

The choices in the displayed weight interval agree by uniqueness in their common weighted space. The coefficient of the growing branch is exactly one. Radial Sobolev on successive annuli gives, for every \(\varepsilon>0\),

\[
f_+(r,e)=r^2\Xi(e)+o(r^{3/2+\varepsilon}).
\tag{CO7}
\]

For \(\varepsilon<1/2\), use \(q=-6-\varepsilon\); larger values follow. This is a statement about the retained coefficient. The entire complementary field remains:

\[
g_+\in L^2_t\quad(t<-5),\qquad
g_+\in\mathcal E_t\quad(t<-11/2).
\tag{CO8}
\]

Indeed \(f_+\in X_p\) for every \(p<-13/2\), and the full reconstruction gains \(3/2\) in Hilbert weight and one in complementary charge-graph weight. No frozen oscillator inverse replaces \(R_Q\).

## Compact physical source

Choose one real smooth proper radial cutoff \(\chi\), zero near the auxiliary boundary and one outside a larger fixed radius, and extend

\[
\Phi=\chi\Psi_+\quad\text{by zero inside},\qquad
T=H\Phi=[H,\chi]\Psi_+.
\tag{CO9}
\]

The proper collar is compact in all physical variables. Local elliptic regularity of the exact exterior solution makes \(T\) a compactly supported smooth physical singlet source. The field \(\Phi\) is polynomially growing; no Hilbert-space Hamiltonian domain is asserted for \(\Phi\).

Let \(\theta_L=\theta(r_{\rm ext}/L)\), where \(\theta=1\) below one and zero above two. For \(L\) outside the fixed collar, the compact test \(\theta_L\Phi\) gives

\[
\langle\psi,T\rangle
=-\langle\psi,[H,\theta_L]\Phi\rangle,
\qquad \psi\in\mathscr G.
\tag{CO10}
\]

Inner products are antilinear in the first entry. Equation (CO10) is a legitimate compact test identity, not integration of two nonintegrable functions without a cutoff.

On the section support the exact radial kinetic term, after the physical half-density flattening, is
\(-\tfrac12\partial_r^2-4r^{-1}\partial_r\).
The normalized section has \(\langle I,\partial_rI\rangle=0\) and
\(\|\partial_rI\|\le C/r\). These follow directly from its normalized Gaussian and actual compact cutoff, with the fermion vacuum independent of the radial parameter. Consequently

\[
J^*[H,\theta_L]J=[K,\theta_L],\qquad
\|Q[H,\theta_L]Jf\|
\le CL^{-2}\|\mathbf1_{\{L<r<2L\}}f\|.
\tag{CO11}
\]

The first identity retains the exact density; the second keeps the entire off-diagonal radial section derivative.

The leading retained contribution to the right side of (CO10) is explicit:

\[
\begin{aligned}
[K,\theta_L](r^2\Xi)
&=\bigl(-6r\theta_L'-\tfrac12r^2\theta_L''\bigr)\Xi,\\
\left\langle
(\mathsf A\psi)r^{-9}\Xi,\,[K,\theta_L](r^2\Xi)
\right\rangle
&=\frac{11}{2}\overline{\mathsf A\psi}.
\end{aligned}
\tag{CO12}
\]

The second line uses radial measure \(r^8dr\):
\(\int\theta_L'=-1\) and \(\int r\theta_L''=1\).

Every remaining term tends to zero. For example, take the ground remainder in \(Z_{19/4}\) and the growing remainder in \(Z_{-25/4}\). Their retained contributions against the opposite leading branch are \(o(L^{-1/4})\), because the commutator costs two radial powers. Equation (CO11), ground complementary weight \(23/4\), and growing complementary weight \(-21/4\) make both mixed terms \(o(L^{-5/4})\). The complementary–complementary term follows from the physical charge commutator \(\|[Q_\alpha,\theta_L]\|\le C/L\): use the ground Hilbert/charge weights \(23/4,21/4\) and growing charge/Hilbert weights \(-23/4,-21/4\), respectively. Each product is \(o(L^{-1})\).

Thus the full fast field and physical geometry leave the exact identity

\[
\boxed{
\langle\psi,T\rangle
=-\frac{11}{2}\overline{\mathsf A\psi},
\qquad
GT=-\frac{11}{2}\mathsf A^*1.
}
\tag{CO13}
\]

Changing the fixed cutoff \(\chi\) changes \(T\) by \(H\) applied to a compactly supported domain vector. Its ground projection is unchanged. The source representative depends on the exterior normalization and collar, while its ground projection is fixed by the unit growing coefficient.

## Core extension alternative

The source

\[
S_T=(1-G)T
\tag{CO14}
\]

belongs to \(L^2_2\): \(T\) is compact and every ground vector has all weights below \(9/2\). The established sourced zero bootstrap therefore gives an ordinary Hilbert-space reduced solution

\[
b=H_{\rm red}^{-1}S_T\in D(H)\cap\mathscr G^\perp.
\tag{CO15}
\]

It is the strong \(L^2\) limit of the reduced regularized resolvents. Define the global distributional field

\[
\widehat\Phi=\Phi-b.
\tag{CO16}
\]

Equations (CO9), (CO13) and (CO15) prove the actual full-equation relation

\[
\boxed{
H\widehat\Phi=-\frac{11}{2}\mathsf A^*1.
}
\tag{CO17}
\]

The correction \(b\) is in \(L^2\), so the growing scalar coefficient remains one. Equation (CO17) retains every fast component of both \(\Phi\) and \(b\).

For the converse, prescribe the growth class as follows: a global physical distributional solution has the physical charge graph with some fixed polynomial weight, and its retained coefficient differs from \(r^2\Xi\) by an \(X_q\) field for some \(-13/2<q<-6\). After a proper inner cutoff, the weighted complementary inverse identifies its entire complementary field with the actual reconstruction, including the collar source. An exponentially growing complementary homogeneous field is excluded by the polynomial weighted graph condition.

If such a global solution \(\Upsilon\) of \(H\Upsilon=0\) exists, its difference from \(\Phi\) has no growing scalar coefficient and solves an equation with the compact source \(-T\). On the exterior, the exact Schur identity and the free zero map bootstrap the initial \(X_q\) weight upward by \(1/2\) at each step. After finitely many steps its retained coefficient is in \(X_0\), and the full reconstruction is in \(L^2\).

Put \(u=\Upsilon-\Phi\), so \(u,Hu=-T\in L^2\). For smooth scalar outer cutoffs \(\eta_L\), the charge IMS identity gives
\(q_H[\eta_Lu]=\operatorname{Re}\langle\eta_L^2u,Hu\rangle+\tfrac12\||\nabla\eta_L|u\|^2\), uniformly bounded in \(L\). Weak closure places \(u\) in the physical form domain; testing first on the compact form core and then closing gives \(q_H[v,u]=\langle v,-T\rangle\). This identifies \(u\in D(H)\) with \(Hu=-T\), and therefore \(GT=0\).

Conversely, if \(GT=0\), equation (CO17) supplies such a global solution directly. Therefore

\[
\boxed{
\begin{gathered}
\text{The prescribed unit growing scalar zero branch extends}\\
\text{to a global physical zero solution in this growth class}
\end{gathered}
\quad\Longleftrightarrow\quad
GT=0
\quad\Longleftrightarrow\quad
\mathsf A=0\text{ on }\mathscr G.
}
\tag{CO18}
\]

This is a compact-core solvability alternative. It does not assert that the global growing solution exists or fails to exist for the actual Hamiltonian.

## Kernel and image consequence

The compact source identifies the unique possible visible ground direction:

\[
a=\mathsf A^*1=-\frac2{11}GT,\qquad
\ker\mathsf A=\mathscr G\cap T^\perp,\qquad
\mathscr G=\ker\mathsf A\oplus\operatorname{span}\{a\}.
\tag{CO19}
\]

The last span is zero when \(a=0\). In particular the scalar tail map has rank at most one before tensoring with the finite center spectator. Any additional ground directions necessarily have vanishing scalar amplitude.

Those invisible ground vectors are in fact Schwartz in the full physical Cartesian coordinates. The accepted tail theorem supplies all spatial \(L^2\) weights. The ground equation
\(\Delta\psi=2(U+V_F)\psi\), polynomial growth of its matrix coefficients, and local weighted elliptic estimates then supply every weighted derivative by induction. Sobolev embedding gives the Schwartz seminorms. Conversely a Schwartz vector has zero coefficient in (CO1), so

\[
\boxed{
\ker\mathsf A=\mathscr G\cap\mathcal S.
}
\tag{CO20}
\]

This identifies the kernel more sharply but does not remove it. Injectivity would require excluding a full physical Schwartz ground vector. Nonvanishing would require proving \(GT\ne0\), or equivalently ruling out the global growing extension in (CO18). The scalar positivity argument for a scalar Schrödinger ground state is unavailable for this Clifford-valued Hamiltonian; no sign of the compact incidence (CO13) is asserted.

The companion [charge obstruction](su2-ground-tail-charge-obstruction.md) constructs neutral frozen modes killed by all sixteen charges and states a sufficient fixed-onset large-weight estimate for actual injectivity. Its frozen construction does not supply a physical singlet transport or disprove that sufficient estimate.

All formulas tensor with the identity on the finite center Clifford module. The rank-one statement concerns the child ground space, and becomes the corresponding spectator multiplicity after tensoring.
