# Expander free approximation

Finite, traceless spectator expanders can approximate the free-group rectangular commutator model while retaining a positive rectangular Hilbert–Schmidt gap and an arbitrarily prescribed corner radial bound. The approximation transports a fixed finite-rank witness through the specific imaginary-coordinate Kato frame and its adaptive quarter-power dilation. This is a finite-realization theorem. An endpoint counterexample additionally requires a separate unbounded witness in the infinite model; no such witness is assumed to prove the approximation below.

The complete [entry](../ENTRY.md) and [problem](../input/problem.md) were read. The commutator inequality is the finite-dimensional inequality in [Gibbs expander separation](gibbs-expander-separation.md#rectangular-commutator-estimate). The frame is exactly [Normal screen frame](normal-screen-frame.md), and the adaptive map is the one in [Normal screen moment](normal-screen.md#contraction-and-static-squeeze).

Every numbered equation passed the [independent full-source review](expander-free-review.md), which also checks the exact application to the [tree witness](tree-normal-frame-obstruction.md) and states the resulting finite endpoint obstruction.

## Infinite model

Let \(F_3\) be the free group on three generators, \(\mathcal H=\ell^2(F_3)\), and \(u_j\) its left regular generator unitaries. Define six bounded Hermitian operators

\[
b_{2j-1}=\frac{u_j+u_j^*}{2},\qquad
b_{2j}=\frac{u_j-u_j^*}{2i},\qquad
b_7=b_8=b_9=0,\qquad
\sum_{I=1}^9b_I^2=3\,1_{\mathcal H}.
\tag{1}
\]

On \(\mathfrak W=S_2(\mathcal H)\), put

\[
\delta_I X=b_IX-Xb_I,\qquad
\delta X=(\delta_I X)_{I=1}^9,\qquad
G=\delta^*\delta.
\tag{2}
\]

These are bounded Hilbert-space operators. The finite construction below proves \(G\ge c1\) for a fixed \(c>0\); consequently every inverse and fractional power used below is ordinary bounded Hilbert-space functional calculus. This proof does not need an independent formula for the spectrum of the free-group random walk.

Fix \(0<\zeta\le1\), a prescribed radial constant \(K_0>0\), and positive \(\omega,\kappa\). There is a sequence \(n_\ell\ge q_\ell\to\infty\), \(q_\ell/n_\ell\to\zeta\), and traceless Hermitian nine-tuples \(A^{(\ell)},B^{(\ell)}\), with

\[
\begin{gathered}
\sum_I\operatorname{Tr}[(A_I^{(\ell)})^2]\le K_0n_\ell,\qquad
\max_I\|B_I^{(\ell)}\|_{\rm op}\le2,\qquad
\sum_I\operatorname{Tr}[(B_I^{(\ell)})^2]\le3q_\ell,\\
\sum_I\|[B_I^{(\ell)},H]\|_2^2
\ge\frac65\left\|H-\frac{\operatorname{Tr}H}{q_\ell}1\right\|_2^2,\\
G_\ell:=\sum_I(A_I^{(\ell)}\,\cdot-\cdot\,B_I^{(\ell)})^2
\ge c1,\qquad
c=\min\left\{\frac3{10},\frac{K_0}{4}\right\}>0.
\end{gathered}
\tag{3}
\]

The adjoint gap in (3) is stated for Hermitian \(H\); complexification gives the same inequality on all matrices. For a rational \(\zeta\), the ranks may be chosen with the ratio exactly equal to \(\zeta\). For an arbitrary real \(\zeta\), convergence of the ratio is the appropriate integer-rank statement.

## Local Haar orbit

For three independent Haar unitaries \(U_1,U_2,U_3\in U(q)\), fix a deterministic unit vector \(v\). Write \(x_w=U_wv\) for reduced words \(w\), with left-prefix multiplication. The radius-\(\ell\) ball has

\[
d_\ell=1+6\sum_{a=0}^{\ell-1}5^a
=\frac{3\cdot5^\ell-1}{2}.
\tag{4}
\]

For every fixed \(\ell\), the Gram matrix of \((x_w)_{|w|\le\ell}\) converges to the identity in probability as \(q\to\infty\). The following elementary proof makes the joint choice with an expander event legitimate without an additional asymptotic-freeness theorem.

Explore the rooted reduced-word tree in a parent-before-child order. A recorded edge for generator \(j\) imposes \(U_jx_a=x_b\). Let \(D_j\) and \(R_j\) be the spans of recorded tail and head vectors. Conditional on the entire past transcript, the unexposed part of \(U_j\) is a Haar isometry \(D_j^\perp\to R_j^\perp\). This deferred-decision assertion follows inductively from Haar stabilizer invariance. A forward query reveals the image of one history-measurable vector under this residual isometry; its unit residual image is uniform on the target sphere, and the restriction on the orthogonal complement remains Haar after conditioning on that image. An inverse query is the same argument with domain and range exchanged. The other generators retain their conditional residual Haar distributions.

The input of a new forward query is formally distinct from every previously recorded tail for that generator. A repeated tail would be the same already exposed Cayley-tree edge. The same assertion holds for heads in an inverse query. Suppose all previously distinct orbit vectors have inner products at most \(e\le1/(2d_\ell)\) in modulus. The Gram matrix of any exposed input list then has least eigenvalue at least \(1/2\). Projection of a new query input onto that list's span therefore has norm at most \(\sqrt{2d_\ell}\,e\).

The new output has the form \(z+\rho u\), where \(\|z\|\le\sqrt{2d_\ell}e\), \(0\le\rho\le1\), and \(u\) is conditionally uniform on a complex sphere of dimension at least \(q-d_\ell\). For every past unit vector \(a\) and \(0<\eta<1\),

\[
\mathbb P\{|\langle a,u\rangle|>\eta\mid\text{past}\}
\le e^{-(q-d_\ell-1)\eta^2}.
\tag{5}
\]

Indeed its projection onto that sphere's linear span has norm at most one, and the squared first coordinate of a uniform complex unit vector in dimension \(d\) has tail \((1-s)^{d-1}\).

Set \(C=\sqrt{2d_\ell}\), \(J=(1+C)^{d_\ell}\), and \(\eta=\varepsilon/J\). The recurrence \(e_{\rm new}\le Ce+\eta\), beginning with \(e=0\), remains at most \(\varepsilon\) through all \(d_\ell\) vertices when \(0<\varepsilon\le1/(2d_\ell)\). A stopped-process union bound over queries and past vertices gives, for \(q\ge d_\ell+2\),

\[
\mathbb P\left\{
\max_{\substack{w\ne w'\\|w|,|w'|\le\ell}}
|\langle x_w,x_{w'}\rangle|>\varepsilon
\right\}
\le d_\ell^2
\exp\left[-(q-d_\ell-1)\frac{\varepsilon^2}{J^2}\right].
\tag{6}
\]

The corresponding operator Gram error is at most \((d_\ell-1)\varepsilon\). A random unit \(v\) independent of the generators also works by conditioning on \(v\); a vector chosen after inspecting the generators is not covered.

Haar entry orthogonality also gives

\[
\mathbb E\left|\frac1q\operatorname{Tr}U_j\right|^2=q^{-2},\qquad
\mathbb P\left\{\max_{j\le3}
\left|\frac1q\operatorname{Tr}U_j\right|>\varepsilon\right\}
\le\frac3{q^2\varepsilon^2}.
\tag{7}
\]

Thus local Gram approximation and vanishing scalar centers hold jointly with probability tending to one.

## Expander choice

Hastings's primary theorem for the self-adjoint channel formed from \(D\) paired Haar unitaries states that its nontrivial spectral radius converges in probability to \(2\sqrt{D-1}/D\). The pairing convention and result are explicit on pages 1–2, equations (1)–(3); equation (44) and the following paragraph on page 10 give the upper-probability estimate. With three independent generators, \(D=6\), so the limit is \(\sqrt5/3<4/5\). This is the only external probabilistic theorem used here. [Hastings, *Random Unitaries Give Quantum Expanders*](https://arxiv.org/pdf/0706.0556)

For each fixed \(\ell\), intersect this high-probability event with (6)–(7), and take \(q_\ell\) sufficiently large that \(d_\ell/q_\ell\to0\) and the operator Gram error tends to zero. Select one realization in that intersection. Define

\[
\begin{aligned}
\widetilde B_{2j-1}&=\operatorname{Re}U_j,\qquad
\widetilde B_{2j}=\operatorname{Im}U_j,\\
B_I&=\widetilde B_I-q^{-1}\operatorname{Tr}\widetilde B_I\,1_q
\quad(I\le6),\qquad B_7=B_8=B_9=0.
\end{aligned}
\tag{8}
\]

Scalar subtraction preserves commutators and decreases squared Hilbert–Schmidt radius. Each centered part has operator norm at most two. With \(\Phi(H)=\frac16\sum_j(U_jHU_j^*+U_j^*HU_j)\), the parallelogram identity gives

\[
\sum_{I=1}^6\|[B_I,H]\|_2^2
=6\langle H,(1-\Phi)H\rangle
\ge\frac65\left\|H-q^{-1}\operatorname{Tr}H\,1_q\right\|_2^2.
\tag{9}
\]

Let \(\mathcal H_\ell\subset\mathcal H\) be the span of the radius-\(\ell\) word basis, and let \(J_\ell:\mathcal H_\ell\to\mathbb C^{q_\ell}\) send that basis to its orbit vectors. Its polar normalization

\[
E_\ell=J_\ell(J_\ell^*J_\ell)^{-1/2},\qquad
C_{I,\ell}=E_\ell^*B_I^{(\ell)}E_\ell
\quad(I\le6),\qquad C_{7,\ell}=C_{8,\ell}=C_{9,\ell}=0
\tag{10}
\]

is an exact isometry onto the Krylov space. Since \(\|J_\ell^*J_\ell-1\|\to0\), the difference \(\|E_\ell-J_\ell\|\to0\). For every fixed word radius \(R\), the exact prefix identities for \(U_jJ_\ell\), including adjoints, imply

\[
\left\|B_I^{(\ell)}E_\ell|_{\mathcal H_R}
-E_\ell b_I|_{\mathcal H_R}\right\|\longrightarrow0
\quad(\ell>R+1).
\tag{11}
\]

Here \(b_I\mathcal H_R\subset\mathcal H_{R+1}\), so the second expression is defined. The scalar-centering error tends to zero by the chosen event (7).

## Traceless corner and gap

Take \(n_\ell=\lceil q_\ell/\zeta\rceil\), or choose multiples realizing an exact rational ratio. Write \(k=d_\ell\) and \(m=n_\ell-k\). Identify the first \(k\) corner coordinates with \(\mathcal H_\ell\), and put

\[
A_I=C_{I,\ell}\oplus
\left(-\frac{\operatorname{Tr}C_{I,\ell}}m\right)1_m
\quad(I\le6),\qquad A_8=A_9=0.
\tag{12}
\]

For \(m\ge2\), split \(m=m_++m_-\) with \(m_+=\lfloor m/2\rfloor\), \(m_-=\lceil m/2\rceil\). Set \(r^2=K_0/2\) and

\[
A_7=0_k\oplus
r\sqrt{\frac{m_-}{m_+}}\,1_{m_+}
\oplus
-r\sqrt{\frac{m_+}{m_-}}\,1_{m_-}.
\tag{13}
\]

All nine corner matrices are traceless. The complementary eigenvalues of \(A_7\) have squared modulus at least \(r^2/2\), and their total squared trace is exactly \(r^2m\). Since \(\|C_{I,\ell}\|\le2\),

\[
\sum_I\operatorname{Tr}A_I^2
\le24k+\frac{24k^2}{m}+r^2m
\le K_0n_\ell
\tag{14}
\]

for all sufficiently large \(\ell\). The last inequality uses \(k/n_\ell\to0\) and \(r^2<K_0\). Discarding finitely many terms establishes the prescribed radial bound throughout the sequence. Also \(\max_I\|A_I\|\) is uniformly bounded: the padding scalars tend to zero, and \(\|A_7\|\le\sqrt2r\).

For a low-row rectangular matrix \(X\in M_{k,q}\), the absolute-value commutator inequality and spectator gap give

\[
2\sum_I\|C_{I,\ell}X-XB_I\|_2^2
\ge g\left(\|X\|_2^2-\frac{\|X\|_1^2}{q}\right)
\ge g\left(1-\frac{k}{q}\right)\|X\|_2^2,
\qquad g=\frac65.
\tag{15}
\]

The first step applies the adjoint gap to \(|X|=(X^*X)^{1/2}\). The second is \(\|X\|_1^2\le k\|X\|_2^2\). The same singular-coordinate proof of the absolute-value inequality works for \(k<q\), or follows by padding zero rows to a square rectangular map.

All \(A_I\) preserve the low-row and padding decomposition. Thus the full rectangular quadratic form is their orthogonal direct sum. Equation (15), \(k/q\le1/2\), and the seventh-coordinate term on the padding prove

\[
G_\ell\ge
\min\left\{\frac g4,\frac{r^2}{2}\right\}1
=\min\left\{\frac3{10},\frac{K_0}{4}\right\}1.
\tag{16}
\]

This verifies every assertion in (3).

## Functional-calculus transfer

Let \(P_\ell\) denote the word-ball projection on \(\mathcal H\), and let \(F_\ell:\mathcal H_\ell\to\mathbb C^{n_\ell}\) be the first-row-coordinate inclusion. The maps

\[
\iota_\ell X=F_\ell(P_\ell X P_\ell)E_\ell^*
\tag{17}
\]

preserve every Schatten norm when \(X\) is supported in \(\mathcal H_\ell\), and are contractions for arbitrary compact \(X\). Use the same notation componentwise for tuples.

For every finitely supported matrix \(X\), (11) and its adjoint imply
\(\|\delta_{\ell,I}\iota_\ell X-\iota_\ell\delta_I X\|_2\to0\). The seventh-coordinate derivative vanishes on the low-row image; the padding is therefore irrelevant to this limit. The operators \(\delta_{\ell,I}\) are uniformly bounded on the Hilbert–Schmidt spaces. Induction proves the same statement for any fixed noncommutative polynomial in the derivative components, their column maps and adjoints. Uniform boundedness extends this asymptotic intertwining to every Hilbert–Schmidt input by finite-support approximation.

In particular, passage to the limit in (16) on a finite-support core proves \(G\ge c1\). All \(G_\ell,G\) also have a common finite upper bound. Uniform polynomial approximation on that spectral interval now gives

\[
\|f(G_\ell)\iota_\ell X-\iota_\ell f(G)X\|_2\longrightarrow0
\quad(X\in S_2(\mathcal H),\ f\text{ continuous}).
\tag{18}
\]

This includes \(f(s)=s^{-1/2}\). There is no exchange of an uncontrolled infinite power series with the rank limit: first fix a polynomial error, then its finite degree, then take \(\ell\) and \(q_\ell\) sufficiently large.

Write \(\mathcal R=\delta G^{-1/2}\), with its ninth component zero, and define \(\mathcal R_\ell\) similarly. In the case \(\delta_9=0\), the specific imaginary-coordinate Kato frame has the exact formula

\[
VY=\bigl((1-\mathcal R\mathcal R^*)Y,\,-i\mathcal R^*Y\bigr),
\qquad
V_\ell Y=\bigl((1-\mathcal R_\ell\mathcal R_\ell^*)Y,\,
-i\mathcal R_\ell^*Y\bigr).
\tag{19}
\]

The first entry comprises eight coordinates and the second is coordinate nine; thus \(\mathcal R\) in (19) is regarded as its first-eight-coordinate map. To verify the sign and the chosen gauge, decompose the ambient space into the orthogonal sum of \(\ker\mathcal R^*\), \(\operatorname{Ran}\mathcal R\), and the ninth-coordinate copy. On the latter two copies the path's normalized column is \((\cos\theta_t,i\sin\theta_t)\), where \(\theta_t=\arctan(tG^{-1/2})\). Its Kato propagator is the rotation with diagonal entries \(\cos\theta_t\) and off-diagonal entries \(i\sin\theta_t\). At infinity the adjoint propagator sends the first copy to \(-i\) times the ninth; the orthogonal complement stays fixed. This is exactly (19), with no arbitrary change of normal frame.

Equation (18) and the polynomial transfer imply strong Hilbert–Schmidt transfer for \(V_\ell\) and \(V_\ell^*\). For the adaptive map, define the left multiplication operators

\[
\begin{gathered}
\mathcal P_\ell=1_9\otimes
\left(\omega^2+\kappa\sum_IA_I^2\right),\qquad
F_\ell^{\rm ad}=V_\ell^*\mathcal P_\ell V_\ell,\qquad
T_\ell=V_\ell(F_\ell^{\rm ad})^{-1/4},\\
\mathcal P=(\omega^2+3\kappa)1,\qquad
T=(\omega^2+3\kappa)^{-1/4}V.
\end{gathered}
\tag{20}
\]

The limiting scalar follows from (1). At finite rank \(\sum A_I^2\) need not be scalar near the compression boundary. Instead, its uniformly bounded operators converge on each fixed supported input by (11) and the polynomial argument. Thus \(F_\ell^{\rm ad}\) asymptotically intertwines with \((\omega^2+3\kappa)1\) on the intrinsic eight-coordinate Hilbert–Schmidt space. The spectra lie in a common compact interval bounded below by \(\omega^2>0\). Uniform polynomial approximation to \(s^{-1/4}\) on that interval proves

\[
\|V_\ell\iota_\ell Y-\iota_\ell VY\|_2\longrightarrow0,\qquad
\|T_\ell\iota_\ell Y-\iota_\ell TY\|_2\longrightarrow0
\quad(Y\in S_2(\mathcal H)^{\oplus8}).
\tag{21}
\]

This proves the adaptive conclusion through the full compressed functional calculus, including its finite boundary effect.

## Endpoint implication and scope

Equip tuples with their vertical column operator norm. Suppose a separate argument gives finitely supported inputs \(Y^{(a)}\) with \(\|Y^{(a)}\|_\infty^{\rm col}\le1\) and \(\|VY^{(a)}\|_\infty^{\rm col}\to\infty\). For each fixed \(a\), the embedded input has exactly the same operator norm once \(\ell\) contains its support. Hilbert–Schmidt convergence in (21) implies operator-norm convergence after the compression (17), while \(P_\ell VY^{(a)}P_\ell\to VY^{(a)}\) in Hilbert–Schmidt norm. Consequently

\[
\lim_{\ell\to\infty}
\|V_\ell\iota_\ell Y^{(a)}\|_\infty^{\rm col}
=\|VY^{(a)}\|_\infty^{\rm col},\qquad
\lim_{\ell\to\infty}
\|T_\ell\iota_\ell Y^{(a)}\|_\infty^{\rm col}
=(\omega^2+3\kappa)^{-1/4}
\|VY^{(a)}\|_\infty^{\rm col}.
\tag{22}
\]

Selecting a sufficiently large finite rank after fixing each witness would therefore disprove a rank-uniform endpoint bound for these particular maps, with fixed positive ratio, spectator adjoint gap, rectangular gap, and any prescribed radial bound \(K_0\). This implication does not itself construct the infinite witness. It concerns the specified Kato frame and adaptive map, not every possible normal frame. It does not disprove the BFSS thermal claim, a flavor-averaged bound, a finite-\(p\) Schatten estimate, or a Gibbs-average recovery bound.

The independently proved [tree input](tree-normal-frame-obstruction.md#finite-rank-input) satisfies precisely these hypotheses: its row and column norms are at most \(\sqrt3\), while its ninth output component grows as a positive multiple of \(\sqrt R\). Thus the combined finite endpoint obstruction is unconditional under (3); the [combined independent review](expander-free-review.md#combined-endpoint-consequence) checks both column and horizontal row norms. The construction does not establish any Gibbs probability for these deterministic witnesses.
