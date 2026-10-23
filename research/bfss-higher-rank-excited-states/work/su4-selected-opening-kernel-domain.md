# SU(4) selected opening kernel domain

Date: 2026-10-23. Batch: 083. Status: the selected kernel of the actual complete-child two-slot principal at its fine opening is identified with its physical square-integrable eigenspace. The new step is an outer-weight estimate for the complete dressed source produced by conic Newton propagation. Its exact optical zero permits two fractional product-division steps. The proof retains the global inner cutoff source and the weaker unfiltered off-energy term. It does not identify this principal with the original global SU(4) source network. The unit [entry](../ENTRY.md) was reread in full. These deductions await independent review.

## Actual kernel and source

Keep the operators of [nonhomogeneous interface border](su4-nonhomogeneous-interface-border.md), with the entire original child Hamiltonian:

\[
L=H_3+T_y,\qquad l=e+T_{18},\qquad
T_{18}=-\tfrac12\Delta_{x,y},\qquad x,y\in\mathbb R^9.
\tag{1}
\]

Use the actual globally cut section \(U=U_e\chi\), its full-fast dressing \(\mathcal D(z)=U_{d,e}(z)\chi\), and its complete asymmetric source \(F(z)\). The [whole fine leaf extension](su4-whole-fine-leaf-extension.md) gives

\[
(L-z)\mathcal D(z)=U(l-z)+F(z),\qquad
U^*\mathcal D(z)=\chi^2,
\qquad F=F_e\chi+U_e[l,\chi].
\tag{2}
\]

The last source in (2) has a fixed inner radial support and an unrestricted spectator. It remains in every use of \(F\) below. The inverse defining the dressing is the genuine full-fast inverse, constructed before finite positive-leaf restriction. No gap is assigned to the complement of one child eigenspace.

Write \(r=\langle x,y\rangle\), \(r_x=\langle x\rangle\), \(r_y=\langle y\rangle\), and keep the common envelope

\[
w=r^{-1}\beta,\qquad
\operatorname{supp}\beta\subset\{c_-r_y\le r_x\le c_+r_y\}
\ \text{together with its fixed core},\qquad w\chi^2=w.
\tag{3}
\]

The complete massive Schur coefficient is the same reflected bounded coefficient \(C(e)\) as in the preceding note. In particular it includes the negative massive derivative return and its cross entries. Put

\[
B_A=wU^*R_L(e)Uw,\qquad B_0=wT_{18}^{-1}w,
\qquad F_A=1+B_AC(e),\qquad F_0=1+B_0C(e).
\tag{4}
\]

Here \(R_L^\pm(e)\) always denotes the selected complete-product boundary value. For a coefficient kernel \(a\), set

\[
c=C(e)a,\qquad h=Uwc,\qquad
u^\pm=-R_L^\pm(e)h,\qquad a=wU^*u^\pm.
\tag{5}
\]

The massive component is the actual \(B_m(e)^{-1}D_\theta U^*u\). Its unweighted first form norm is already known. The source coordinate space is
\(\mathscr F_b=\{a:r^ba\in L^2\}\).
The existing [conic kernel improvement](su4-conic-kernel-weight.md), with the exact zero-energy weighted free inverse, gives

\[
a\in\mathscr F_b\quad(0<b<1/4).
\tag{6}
\]

This proof uses (6), rather than attempting division with only the original critical source weight one.

The complete optical identity gives

\[
\operatorname{Im}\langle h,R_L^+(e)h\rangle=0,
\qquad R_L^+(e)h=R_L^-(e)h.
\tag{7}
\]

The equality follows from positivity of the whole resolvent jump. It is not a separate radiation assertion for either Schur column. In particular every original child atom and continuous spectral fiber remains in (7).

## Conic Newton placement

The needed new estimate uses the actual source cone (3). For \(0\le b\le1\), \(1\le\nu<9/2\), and \(A=b+\nu-1\ge0\),

\[
\boxed{
\bigl\|r_y^{A}r_x^{-\nu}T_{18}^{-1}wc\bigr\|_{H^1_{x,y}}
\le C_{b,\nu}\|c\|_{\mathscr F_b}.
}
\tag{8}
\]

The same estimate holds uniformly with \((T_{18}\mp i\eta)^{-1}\), \(0<\eta\le\eta_0\), and converges strongly to (8) for each fixed input. All fibers in this estimate are the original complete finite leaf and Clifford space.

Here is the spatial proof. The eighteen-dimensional Newton kernel has size \(C|q-q'|^{-16}\), and its first derivative has size \(C|q-q'|^{-17}\), where \(q=(x,y)\). Decompose the input into total annuli of radius \(R\ge1\); on its conic support both \(r_{x'}\) and \(r_{y'}\) are comparable with \(R\). Apply the kernel to the normalized input \(r^{-b}c_b\), where \(c_b=r^bc\), so its input multiplier has size \(R^{-b-1}\).

On an output annulus of radius \(S\asymp R\), first restrict to \(r_x\ge cR\), with \(c\) smaller than the input cone constant. The output weight has size at most \(CR^{A-\nu}=CR^{b-1}\). The localized Newton convolution has \(L^2\) norm \(O(R^2)\), so its complete weighted norm is bounded. On \(r_x<cR\), the input and output \(x\) variables are separated by \(c'R\). The weighted Hilbert-Schmidt bound is

\[
R^{-16}\,R^9\,R^{-b-1}\,R^{A+9/2}
\left(\int_{|x|<cR}\langle x\rangle^{-2\nu}\,dx\right)^{1/2}
\le C,
\tag{9}
\]

because \(\nu<9/2\) and \(A=b+\nu-1\). This is the estimate that controls propagation into the deep region \(|x|\ll|y|\); an inner weight is not simply relabeled as an outer weight.

For separated total annuli the same calculation gives the summable bounds

\[
\|\text{output at }S\leftarrow\text{input at }R\|
\le C
\begin{cases}
(R/S)^{8-b},&S>4R,\\
(S/R)^{8+b},&R>4S.
\end{cases}
\tag{10}
\]

The dyadic Schur bound proves the Hilbert assertion. A derivative of the Newton kernel improves the separated estimate by one inverse length and has local \(L^1\) norm \(O(R)\). Derivatives of the inhomogeneous weights are bounded by those weights. This proves the full first-graph assertion in (8), without differentiating the input coefficient.

For the vertical nonreal assertion, the free heat integral can be rotated to the ray of angle \(\pi/4\) for \(T-i\eta\), and to the opposite ray for \(T+i\eta\). Its absolute kernel is bounded by
\(C\int_0^\infty t^{-9}e^{-c|q-q'|^2/t-c\eta t}\,dt\);
the first derivative has its corresponding extra \(t^{-1/2}\) factor. These imply the same Newton bounds used above. On compact input regions the kernels converge locally; (10) controls their output tail. Density and the uniform bound then prove strong convergence. This use of vertical approach is sufficient for the selected identity below.

## Actual spectator weight of the source

Choose one real smooth energy factor \(\chi_0(l)\), equal to one on a neighborhood of \(e\). Its support is fixed inside the established source window. The source estimates used in the global cut comparison are

\[
F(z)\chi_0(l)r_x^{5/2}:
\mathcal V_f\longrightarrow\mathcal V_c^*,
\qquad
F(z)r_x:
\mathcal V_f\longrightarrow\mathcal V_c^*.
\tag{11}
\]

The first is the \(p=0,q=5/2\) placement of the filtered source in the whole-leaf extension. The second is the fixed-weight form of its unfiltered one-weight estimate, as proved in the conic-kernel note. These are bounds for the complete global \(F\) in (2).

For the present argument both operators in (11) also preserve each outer weight \(r_y^s\), \(0\le s\le3\), between the corresponding complete form graphs. This assertion concerns their literal spectator multiplier, not a weight of an arbitrary child spectral vector. To verify it, Fourier transform in \(y\). The section, finite-leaf normalization, physical cutoffs and inner commutator in (2) are independent of the spectator. The only nontrivial dependence of the dressing is the original full-fast inverse

\[
\bigl(H_{Q_{\mathrm f}}+|p_y|^2/2-z\bigr)^{-1}.
\tag{12}
\]

For the filtered operator, \(p_y\) stays in a fixed compact set. Differentiation in \(p_y\) differentiates this inverse through its spectral parameter and differentiates the existing smooth fine energy factor. The source bound is uniform and holomorphic on a fixed complex neighborhood of the real window, by the same full-fast gap. Cauchy's formula therefore preserves its \(5/2\) power for the required fixed parameter derivatives. Every differentiated energy factor has the same admitted source estimate. Thus the multiplier and its first three \(p_y\) derivatives obey the first bound in (11).

For the unfiltered operator, the bare source and normalization terms are independent of \(p_y\). In its exact complementary Schur expression the remaining terms consist of the two fixed physical off-diagonal factors separated by (12), together with the original cutoff commutators of that inverse. Differentiation inserts additional inverses and factors of \(p_y\). The positive full-fast denominator controls these insertions: \(|p_y|R_{\mathrm f}^{1/2}\) is uniformly bounded, and an extra \(R_{\mathrm f}\) does not consume the established inner weight. The same argument applies on a fixed nonreal neighborhood of the target energy. The complete product graphs retain the high spectator momentum throughout. This proves the second bound in (11) for its first three multiplier derivatives; it does not assign the filtered \(5/2\) gain to that operator.

The integer outer-weight estimates now follow from Plancherel and the multiplier product rule. The scalar product-charge commutator supplies the equivalent weighted form-graph norms. Interpolation gives every real \(s\in[0,3]\). The same reasoning gives strong parameter continuity on these weighted maps. The fixed-core term \(U_e[l,\chi]\) is independent of \(p_y\), has arbitrary fixed inner weights, and hence satisfies the same assertions without compactifying its spectator.

Let

\[
f=-T_{18}^{-1}wc,\qquad \Psi=F(e)f,
\qquad c\in\mathscr F_b,\quad 0<b\le1.
\tag{13}
\]

For the filtered source, use (8) with \(\nu=5/2\), in the exact factorization

\[
F(e)\chi_0(l)f
=\bigl[F(e)\chi_0(l)r_x^{5/2}\bigr]r_x^{-5/2}f.
\tag{14}
\]

The outer multiplier statement just proved gives weight \(b+3/2\). No fine energy factor is commuted through \(F\) or through an original source amplitude.

For the off-energy part put

\[
R_{\mathrm{off}}=(1-\chi_0(l))T_{18}^{-1}.
\tag{15}
\]

Its multiplier is smooth at zero and has order minus two in center momentum. Its kernel and first derivative decrease faster than every power away from the diagonal; their diagonal singularities are the locally integrable Newton ones. On the input cone,
\(r_y^{b+2}r_x^{-1}wr^{-b}\) is bounded. The ratio of this inhomogeneous output weight to the same weight at the input grows at most polynomially in their separation. The kernel bound and the weighted Young estimate therefore give

\[
\|r_y^{b+2}r_x^{-1}R_{\mathrm{off}}wc\|_{H^1}
\le C_b\|c\|_{\mathscr F_b}.
\tag{16}
\]

Use the second operator in (11), in its displayed order, on (16). For the values \(b\le1\) used below this stays within outer weight three. Thus the actual off-energy source has weight \(b+2\), stronger than the filtered source. It is retained, rather than substituted by a filtered source estimate.

Combining (14)–(16) proves the complete source placement

\[
\boxed{
\Psi=F(e)f\in\mathcal Y^{\mathrm{out}}_{b+3/2},
\qquad
\|\Psi\|_{\mathcal Y^{\mathrm{out}}_{b+3/2}}
\le C_b\|c\|_{\mathscr F_b},\quad 0<b\le1.
}
\tag{17}
\]

The symbol \(\mathcal Y^{\mathrm{out}}_s\) is the complete coarse form-dual source with \(r_y^s\) weight. The physical child is unrestricted. Equations (8), (11) and (16) also prove the strong vertical convergence of \(F(z)(l-z)^{-1}wc\) in this source space, with its reflected counterpart. In particular the fixed inner source and propagation outside the original cone are included in (17).

## Transfer of whole-source optical zero

For nonreal \(z\), the exact global identity (2) gives

\[
R_L(z)Uw=\mathcal D(z)(l-z)^{-1}w
-R_L(z)F(z)(l-z)^{-1}w.
\tag{18}
\]

Take its vertical limits on the fixed coefficient \(c\). The source convergence following (17) and a complete-product boundary weight strictly between one and \(b+3/2\) make the last term legitimate. The complete critical product bounds and the gapped dressing give the other limits. Both fine limits at \(z=e\) are the same Newton field. Therefore

\[
\boxed{
u^\pm=\mathcal D(e)f-r^\pm,
\qquad r^\pm=R_L^\pm(e)\Psi.
}
\tag{19}
\]

The dressing has the same real value on the two sides. Equations (7) and (19) consequently imply

\[
r^+=r^-,\qquad
\operatorname{Im}\langle\Psi,R_L^+(e)\Psi\rangle=0.
\tag{20}
\]

This is optical zero for the entire strengthened source \(F(e)f\). It follows from the original complete source and the exact dressed identity; no optical zero is assigned to the filtered, off-energy or fixed-core source separately.

The [complete-product radiation-free division theorem](complete-product-radiation-free-division.md) now applies to (17)–(20), including all \(H_3\) atoms and continuum. Its fractional form statement gives

\[
r^\pm\in
\begin{cases}
\mathcal V^{\mathrm{out}}_{b-1/2},&0<b<1/2,\\
\mathcal V_c,&b\ge1/2.
\end{cases}
\tag{21}
\]

There is no uniform unweighted resolvent assertion here. Equation (21) is source-specific division after the exact optical identity.

## Exact coefficient bootstrap

Extract (19) only after the global identity has been used. Because \(wU^*\mathcal D=w\), the coefficient satisfies

\[
a=wf-wU^*r^\pm,
\qquad
\boxed{F_0a=-wU^*r^\pm.}
\tag{22}
\]

All signs agree with (5) and \(f=-T_{18}^{-1}wC(e)a\). The extraction on the right is on the actual comparable support of \(w\), where one outer weight is one total fine source weight. Hence

\[
wU^*:\mathcal V^{\mathrm{out}}_s\longrightarrow
\mathscr F_{s+1}
\qquad(-1\le s\le0).
\tag{23}
\]

Only the indicated outer graph is used; no physical positive child moment is inferred.

The free coefficient inverse at the exact opening preserves every weight needed in (22):

\[
F_0^{-1}:\mathscr F_b\longrightarrow\mathscr F_b,
\qquad 0\le b\le1.
\tag{24}
\]

For clarity, this does not require an angular exterior profile. Its physical zero operator is exactly

\[
\mathbb P_f-e
=O_\theta^*(T_{18}\oplus T_{18})O_\theta+\gamma P_2.
\tag{25}
\]

The radial weight commutes with the actual \(O_\theta\). In the conjugated form its real kinetic error is at most \(b^2\|r^{-1}v\|^2/2\), whereas the eighteen-dimensional Hardy constant is \(32\). Weighted testing is therefore coercive for \(|b|<8\). The massive inverse preserves each fixed polynomial weight on its form graphs, and the bounded coefficient \(C(e)\) preserves those source weights: its derivative factors are handled in their actual \(H^{-1}\to H^1\) massive slots. Translating this weighted physical zero estimate through the exact free Schur equation gives (24). Weighted solutions for positive \(b\) also belong to the unweighted coefficient space, where uniqueness was already proved, so this is the same inverse as in (4).

Start with \(b_0=1/8\) in (6). The complete chain is

\[
\begin{aligned}
a\in\mathscr F_{1/8}
&\ \Longrightarrow\ \Psi\in\mathcal Y^{\mathrm{out}}_{13/8}
\ \Longrightarrow\ r\in\mathcal V^{\mathrm{out}}_{-3/8}
\ \Longrightarrow\ a\in\mathscr F_{5/8},\\
a\in\mathscr F_{5/8}
&\ \Longrightarrow\ \Psi\in\mathcal Y^{\mathrm{out}}_{17/8}
\ \Longrightarrow\ r\in\mathcal V_c
\ \Longrightarrow\ a\in\mathscr F_1.
\end{aligned}
\tag{26}
\]

The implications use, in order, (17), whole-source division (21), and the exact equation (22) with (23)–(24). They do not iterate a generic compact comparison or require an asymmetric child LAP beyond its available weight range.

Now \(c=C(e)a\in\mathscr F_1\), so \(wc\) has two total fine spatial weights. The eighteen-dimensional zero-energy Rellich inequality gives

\[
f=-T_{18}^{-1}wc\in L^2,\qquad T_{18}f=-wc\in L^2,
\qquad f\in H^2.
\tag{27}
\]

The global dressed section maps this first fine graph to the physical coarse form graph. Equations (19), (21) and (27) consequently prove

\[
\boxed{u\in\mathcal V_c\subset L^2.}
\tag{28}
\]

This closes the coarse part that was missing from the preceding selected-kernel construction. The lower massive component was already in its unweighted form domain. Their exact homogeneous form equation now places the full pair in the operator domain of the closed principal \(\mathbb P_\theta\), at eigenvalue \(e\).

## Physical identification and boundary

Reconstruction is injective on the coefficient kernel by the original source equation. Conversely, let an operator-domain eigenvector of this same two-slot principal have energy \(e\). Its actual extraction \(a=wU^*u\) lies in \(\mathscr F_1\), and the massive equation gives the same Schur coefficient and source \(h=UwC(e)a\). The coarse equation is \((L-e)u=-h\).

The complete product \(L=H_3+T_y\) has no Hilbert-space atom at any energy, since every child spectral fiber is tensored with the free nine-dimensional kinetic energy. Therefore the spectral theorem gives
\((L-e\mp i\eta)^{-1}(L-e)u\to u\) strongly in \(L^2\).
Its admitted weighted boundary value is the same selected one used in (5). The actual coefficient equation follows, so reconstruction is onto the physical eigenspace. Thus

\[
\boxed{
\ker F_A^+(e)=\ker F_A^-(e)
\ \longleftrightarrow\
\ker(\mathbb P_\theta-e)
\quad\text{by the original two-slot reconstruction}.
}
\tag{29}
\]

In particular this eigenspace is finite dimensional. The fixed compact physical border from the preceding note remains valid; identifying the kernel does not automatically replace that border by a uniform orthogonal reduced resolvent across a moving energy window.

The supporting [opening source shell division](su4-opening-source-shell-division.md) separately identifies the original source's low-child and point contributions and isolates its continuous threshold norm. The bootstrap above addresses that remaining continuous difficulty through a different, exactly related source \(F(e)f\), whose optical zero is inherited from the whole original source. It does not silently impose the supporting note's additional mixed spectral moment on \(Uwc\).

The theorem concerns the actual complete-child two-slot principal at this fine opening. Its unused fine ground state and continuum remain their unchanged product summands. The full original SU(4) synthesis still has its global kinetic incidence, transformed source discrepancy, complete source Gram, every additional point branch and both physical residual legs. No boundary inverse for that whole network, no complete global placement of \(\Phi=-\Omega f\), and no new BFSS eigenvalue follow from (29).
