# Weak Gram separation check

The complete [weak-strength task](weak-gram-joint-transport-task18.md), [entry](../ENTRY.md), and [problem](../input/problem.md) were read, together with the frozen [joint comparison](../work/joint-pinned-rank-comparison.md), [canonical joint transport](../work/joint-yukawa-corner-transport.md), and complete new [Yukawa variance bound](joint-yukawa-rank-one-bound18.md). This note independently checks the reference-strength dependence, actual separated record, canonical replacement, and normalized exponents. Only this new message is changed.

The proposed choice works for the retained comparisons: weakening the auxiliary Gram strength removes the need for a stronger single-trace moment in the full reference-separation allowance. At fixed deletion, the separation allowance is \(O(N^{-1-\delta})\) after normalization. A direct centered first-moment argument also makes finite source steps between separated references summable. The requested choice \(\delta=1/4\) gives \(O(N^{-5/4})\) overall. The same explicit proof permits the stronger endpoint \(\delta=1/2\), where all leading auxiliary allowances are \(O(N^{-3/2})\).

## Fixed actual ensemble

Fix \(m>0\), \(\beta\in[\beta_-,\beta_+]\Subset(0,\infty)\), \(\kappa_0,\kappa_F>0\), and \(0<\delta\le1/2\). Put
\[
\begin{gathered}
\kappa_N=\kappa_0N^{-\delta},\qquad
N>n\ge2,\quad k=N-n,\quad d=N^2-1,\quad d_n=n^2-1,\\
x=n/N,\qquad \alpha=d_n/d,\qquad
a=\alpha x,\qquad c_G=\alpha/x^2\in[3/4,1].
\end{gathered}
\tag{1}
\]
The instrument itself remains the scalar Gram measurement at resolution \(1/N\) and spectral Yukawa measurement at raw width \(N\). Its actual branches \((p_\xi,\sigma_\xi)\), forgotten state \(\bar\rho\), label centers \(C_j,c_r\), and original Gibbs input \(\rho\) do not depend on \(\kappa_N\). The established constants in
\[
\begin{gathered}
\langle R^2\rangle_\rho\le C_RN,\qquad
\langle R^4\rangle_\rho\le C_4N^2,\qquad
0\le W\le C_W\sqrt N,\qquad
H_L\le46\log N+C_H,\\
\sum_\xi p_\xi\langle N^2\|Q-C_j\|^2\rangle_\xi\le225/2,
\qquad
\sum_\xi p_\xi\langle N^2(Y-c_r)^2\rangle_\xi\le5/2,
\qquad Y=F/N^2
\end{gathered}
\tag{2}
\]
are independent of the reference strengths. The finite center second moment, finite branch form moments and entropies, exact original-state budget \(\mathfrak D_0\le\beta W+H_L\), and logarithmic charge-entropy bound are likewise unchanged.

## Two actual separation costs

The new Yukawa proof has the explicit universal constant \(C_*=213888\). Its adjacent bound is extended by a decreasing-rank Haar flag with \(b_r=r(r^2-1)\). The martingale increments scale as \(b_n/b_{r-1}\); both orders of every distinct cross product have conditional expectation zero. The exact coefficient comparison is
\[
\frac{(b_n/b_{r-1})^2(r^2-1)/d}
{Na\,[b_n/b_{r-1}-b_n/b_r]}
=\frac{(r+1)^2}{3r(r-2)}\le\frac{16}{9}.
\tag{3}
\]
The positive denominator differences telescope to \(1-a\). Thus the complete all-rank conclusion, applied directly to every actual physical branch, is
\[
\begin{aligned}
\mathcal V_{N,n}&:=\mathbb E_U(F_{A,U}-aF)^2
\le\frac{16C_*}{9}Na(1-a)R^2I,\\
0\le\mathcal B_F
&:=\frac{\kappa_F}{N^2a(1-a)}\langle\mathcal V_{N,n}\rangle_{\bar\rho}
\le\frac{16C_*\kappa_F}{9N}\langle R^2\rangle_\rho
\le B_F^*:=\frac{16C_*\kappa_FC_R}{9}.
\end{aligned}
\tag{4}
\]
There is no fixed-deletion restriction in (4). The input bound is ambient at every configuration, so the application needs only radius preservation, not preservation of the Yukawa variance. The normalization and flag constants have been independently rederived.

For the scalar Gram separation, equation (14) of the frozen [corner Gram transport](../work/corner-gram-pin-transport.md) gives a convenient all-rank bound using only (2):
\[
\begin{aligned}
0\le\mathcal B_G
&\le32\kappa_N\frac{n-n^{-1}}{1+x}
\langle(\operatorname{tr}Q)^2\rangle_\rho\\
&\le G_{N,n}:=32\kappa_0C_4
\frac{n-n^{-1}}{1+x}N^{-\delta}
\le16\kappa_0C_4N^{1-\delta}.
\end{aligned}
\tag{5}
\]
Here \(\operatorname{tr}Q=R^2/N\), and \(n/(1+n/N)\le N/2\). The frozen estimate includes \((N,n)=(3,2)\). The full joint channel preserves this scalar multiplication cost exactly. No new single-trace fourth-moment estimate enters (5).

## Positive pin on a source band

Fix rank-independent band radii \(b_G,b_F\). For \(\|S\|\le b_G/N\), \(|u|\le b_F/N\), let
\[
\begin{gathered}
C_j(S)=C_j-\frac{S}{2\kappa_N},\qquad
c_r(u)=c_r-\frac{u}{2\kappa_F},\\
U_\xi(S,u)=\kappa_NN^2\|Q-C_j(S)\|^2
+\kappa_FN^2(Y-c_r(u))^2.
\end{gathered}
\tag{6}
\]
Expanding the squares and using the original actual mean rounding biases, which are independent of \(\kappa_N\), gives
\[
\begin{aligned}
\overline U(S,u)&\le U_b(N),\\
U_b(N)&=\frac{225}{2}\kappa_0N^{-\delta}+\frac52\kappa_F
+\frac{\sqrt{45}\,b_G+b_F}{2}
+\frac{b_G^2}{4\kappa_0}N^\delta
+\frac{b_F^2}{4\kappa_F},\\
\overline U(0,0)&\le\frac{225}{2}\kappa_0N^{-\delta}+\frac52\kappa_F.
\end{aligned}
\tag{7}
\]
The source-band mean can grow as \(N^\delta\), although the zero-source mean remains bounded.

For an auxiliary strength \(\eta>0\) applied to the whole positive pin at the same centers, the physical lattice estimate has logarithm
\[
\begin{aligned}
\ell_\eta(N)
&=45\log\left(1+\sqrt{\frac{\pi}{\beta\eta\kappa_0}}N^{\delta/2}\right)
+\log\left(1+\sqrt{\frac{\pi}{\beta\eta\kappa_F}}\right)\\
&\le\frac{45\delta}{2}\log N+L_\eta,\\
L_\eta&:=45\log\left(1+\sqrt{\frac{\pi}{\beta_-\eta\kappa_0}}\right)
+\log\left(1+\sqrt{\frac{\pi}{\beta_-\eta\kappa_F}}\right).
\end{aligned}
\tag{8}
\]
Indeed \(1+cN^{\delta/2}\le(1+c)N^{\delta/2}\). The heat-sum inequality uses \(e^{\ell_\eta}\), but the recorded and two-strength estimates below use its logarithm \(\ell_\eta\). No polynomial factor from \(e^{\ell_\eta}\) is inserted into those costs.

## Closed separated reference and record

Use the same ambient positive squares as the committed transport theorem, with the centers in (6): Gram coefficients \(\kappa_NN^2/\alpha\) and \(\kappa_NN^2/(1-\alpha)\), and Yukawa coefficients \(\kappa_F/(N^2a)\) and \(\kappa_F/[N^2(1-a)]\). Their sum has the exact form
\[
U_\xi^{\rm sep}(S,u)
=U_\xi(S,u)+\mathcal V_G^{\rm sep}+\mathcal V_F^{\rm sep},
\qquad
\overline U^{\rm sep}(S,u)
=\overline U(S,u)+\mathcal B_G+\mathcal B_F.
\tag{9}
\]
Both additions are nonnegative and center independent. All squares are formed in the ambient space before restriction to the full singlet space. In particular \(F_R=F-F_A\) contains mixed terms and is not a boundary tensor operator.

At each finite rank \(\kappa_N>0\). The Gram square still gives exactly the radial quartic form domain, and the separated Gram square has the same domain. Every Yukawa square is bounded by a finite rank-dependent constant times \(R^2+1\), which is form bounded on the physical space because \(H\ge Nm^2R^2/2\). Thus all original and separated positive reference forms, including translated centers and positive auxiliary strengths, are closed on
\[
\mathcal Q_N=\mathcal Q(H)\cap\mathcal Q(R^4),\qquad
H+\eta U_\xi^{\rm sep}(S,u)\ge H+\eta U_\xi(S,u)\ge H.
\tag{10}
\]
No rank-uniform quartic coercivity is needed for this finite-rank domain statement. Compact form embedding and min–max give finite positive heat traces and their ordering. In particular their positive-pin totals obey \(0<\mathcal Z_{\rm sep}\le\mathcal Z_{\rm pin}\le e^{\ell_1(N)}Z\). These are physical form restrictions, not projected ambient heat operators.

Let \(Z_\xi^{*}(S,u)\), \(\Gamma_\xi^{*}(S,u)\), and \(r_\xi^{*}=Z_\xi^{*}/\mathcal Z_*\), for \(*=\mathrm{pin},\mathrm{sep}\), denote those actual Gibbs references and their genuine normalized heat laws. The actual \(p_\xi\) is fixed. Before subtracting logarithms, the branch trial and upper heat bound give
\[
-\beta\bigl(E_\xi+\langle U_\xi^{\rm sep}(S,u)\rangle_\xi\bigr)
\le\log Z_\xi^{\rm sep}(S,u)
\le\log Z,
\qquad E_\xi=\langle H\rangle_\xi\ge0.
\tag{11}
\]
The omitted branch entropy in the lower bound is nonnegative. Equations (2), (7), and (9) give a finite actual mean of its right energy. Hence both pin heat logarithms are absolutely summable under \(p\). Finite label and branch entropy then prove that every classical and quantum term in the following identity is finite:
\[
\begin{aligned}
\mathfrak D_{\rm sep}(S,u)
&:=D(p\Vert r^{\rm sep})
+\sum_\xi p_\xi D(\sigma_\xi\Vert\Gamma_\xi^{\rm sep}(S,u))\\
&=\mathfrak D_{\rm pin}(S,u)
+\beta(\mathcal B_G+\mathcal B_F)
+\log\frac{\mathcal Z_{\rm sep}(S,u)}{\mathcal Z_{\rm pin}(S,u)}\\
&\le\ell_1(N)+\beta W+\beta U_b(N)
+\beta\bigl(G_{N,n}+B_F^*\bigr)
=:C_{\rm sep}(N,n;b_G,b_F).
\end{aligned}
\tag{12}
\]
The first reference bound uses \(-H_L-\delta S\le0\), exactly as in the frozen joint proof. The complete heat-log ratio in (12) is retained and is nonpositive. For \(0<\delta\le1/2\), the explicit upper bound is \(O(N^{1-\delta})\), uniformly over all allowed corner ranks; its constants depend only on the fixed parameters. At zero source replace \(U_b\) by the last line of (7).

Keeping \(r^{\rm pin}\) as reference label law instead gives the same upper bound with the exact heat term \(\sum_\xi p_\xi\log(Z_\xi^{\rm sep}/Z_\xi^{\rm pin})\le0\). The data-processing and modular consequences spend the chosen recorded budget once: \(C_{\rm sep}\) already includes the original pin cost. It is not added to a second independent copy of \(\mathfrak D_{\rm pin}\).

## Original-family finite source

The linear-source Hamiltonian is \(H+U_\xi(0,0)+N^2\operatorname{tr}(SQ)+uF\). Its normalized Gibbs state is the positive reference in (6), but its pressure is
\[
\begin{aligned}
s_\xi(S,u)
&=N^2\left[\operatorname{tr}(SC_j)+uc_r
-\frac{N^\delta\|S\|^2}{4\kappa_0}-\frac{u^2}{4\kappa_F}\right],\\
f_\xi(S,u)&=\log Z_\xi^{\rm pin}(S,u)-\beta s_\xi(S,u),\qquad
\Psi(S,u)=\sum_\xi p_\xi f_\xi(S,u).
\end{aligned}
\tag{13}
\]
The scalar is not removed from \(\Psi\) or its derivative. In particular the Gram part of its derivative contains \(N^\delta S/(2\kappa_0)\), with its exact sign and coefficient inherited from (13).

The same-center two-strength comparison at \(\eta=1/2,1\) yields the explicit original-reference pin moment
\[
\begin{aligned}
\sum_\xi p_\xi\langle U_\xi(S,u)\rangle_{\Gamma_\xi^{\rm pin}(S,u)}
&\le P_b(N):=\frac{2\ell_{1/2}(N)}\beta+2W+2U_b(N)\\
&=O(\sqrt N).
\end{aligned}
\tag{14}
\]
The last bound follows directly from (7)–(8), \(N^\delta\le\sqrt N\), and \(W\le C_W\sqrt N\). Its constant is independent of rank and does not conceal a varying fixed-strength constant; equality \(\delta=1/2\) is allowed.

To differentiate the countable sum, first use slightly larger fixed bands \(b'_G,b'_F\). With \(U_\xi^0=\langle U_\xi(0,0)\rangle_\xi\), temperature convexity and the original branch trial give the common per-label dominator
\[
\begin{aligned}
\langle H+U_\xi(S,u)\rangle_{\Gamma_\xi^{\rm pin}(S,u)}
&\le M_\xi(N),\\
M_\xi(N)
&=\frac2\beta[\log Z(\beta/2)]_+
+2E_\xi+4U_\xi^0
+\frac{(b'_G)^2}{\kappa_0}N^\delta
+\frac{(b'_F)^2}{\kappa_F},\qquad
\sum_\xi p_\xi M_\xi(N)<\infty.
\end{aligned}
\tag{15}
\]
The insertion bound from weighted Cauchy–Schwarz is \(G_{A,v}^2\le2N^2(\|A\|^2/\kappa_N+v^2/\kappa_F)U_\xi+2N^4[\operatorname{tr}(AC_j(S))+vc_r(u)]^2\). The finite actual center second moment therefore makes it summably dominated for each rank. The same trial, heat bound, and scalar (13) dominate the functions and first derivatives. The common-domain Duhamel argument then gives a twice continuously differentiable \(\Psi\), including the target band endpoints by restriction. Uniformity of this existence argument across different Hilbert-space ranks is not assumed; its quantitative Hessian bound comes separately from (14).

For \(\mathcal P_z=\bigoplus_\xi p_\xi\Gamma_\xi^{\rm pin}(z)\), the exact finite identity and explicit estimate, in either direction, are
\[
\begin{aligned}
D(\mathcal P_{z_0}\Vert\mathcal P_{z_1})
&=\Psi(z_1)-\Psi(z_0)-D\Psi(z_0)[z_1-z_0]\\
&\le\frac{\beta^2N^2P_b(N)}2
\left[\frac{N^\delta}{\kappa_0}\|S_1-S_0\|^2
+\frac{(u_1-u_0)^2}{\kappa_F}\right].
\end{aligned}
\tag{16}
\]
This Hessian bound gives \(O(N^{1/2+\delta})\) for an \(O(1/N)\) Gram step and \(O(\sqrt N)\) for a Yukawa step. The direct finite-segment estimate below is stronger and remains summable at \(\delta=1/2\). The first-order pressure term in (16) remains in every subsequent accounting identity.

## Canonical corner and optional matching

After natural dilation, the inherited canonical corner pin is exactly
\[
U_\xi^A(S,u)
=\frac{\kappa_N}{c_G}n^2\|Q_n-c_GC_j(S)\|^2
+\frac{\kappa_F}{c_G}n^2
\left(\frac{F_n}{n^2}-c_G\sqrt x\,c_r(u)\right)^2.
\tag{17}
\]
Physical twirling kills the centered cross terms, giving the exact actual expectation
\[
\overline U_A(S,u)
=\alpha\overline U_G(S,u)+(1-\alpha)\mathcal B_G
+a\overline U_F(S,u)+(1-a)\mathcal B_F.
\tag{18}
\]
For fixed deletion \(k\), equations (4), (5), and (7) imply \(\overline U_A(0,0)=O_k(1)\) and \(\overline U_A(S,u)=O_k(1+N^\delta)\) on the source band. The inherited Gram component alone has mean \(O_k(N^{-\delta})\) at zero source. These are statements about the actual unchanged branch law.

Let \(\mathcal C_{\theta,\xi}\) be the complete charged heat/carrier/remainder combination of the frozen canonical theorem, and use \(A\) for the version with (17). Its exact identity remains
\[
\frac{\overline{\mathcal C}_\theta}{d_n}
=\frac{\overline{\mathcal C}_\theta^A}{d_n}
+\frac{\beta\overline U_A(S,u)}{d_n}
+\frac1{d_n}\sum_\xi p_\xi
\log\frac{Z^A_{s,\xi}(S,u)}{Z_n^s}.
\tag{19}
\]
The heat correction is nonpositive. New multiplicity logarithms are summable by actual sector trials and the ambient heat upper bound. For the singlet logarithm, the same invariant Gaussian and fermion-vacuum trial has energy at most a finite constant times \(n^2[1+\|C_j(S)\|^2+c_r(u)^2]\). Here \(\kappa_N/c_G\le4\kappa_0/3\) and the source shifts have size \(O(N^{\delta-1})\), so the actual center second moments remain bounded. This proves the needed countable integrability without a hidden inverse-strength penalty. The support-inclusion and conditional-boundary arguments are unchanged. Thus (19) has signed upper allowance \(O_k(N^{-2})\) at zero source and \(O_k(N^{-2+\delta})\) on the source band.

No strength matching is required for this retained inherited-corner statement. If a rank-indexed family \(\kappa_0n^{-\delta}\) is additionally desired, with the same centers, its ratio to the inherited Gram strength is
\[
t_{N,n}=c_Gx^{-\delta},\qquad
\frac{\kappa_N/c_G}{\kappa_0n^{-\delta}}=\frac{x^\delta}{c_G}.
\tag{20}
\]
One must not identify these ratios with one. An explicit sufficient condition for \(t_{N,n}\ge1\) is \(\delta\ge2/(n^2-1)\). Indeed the logarithmic secant slope of \(f(r)=\log(1-r^{-2})\) lies below \(\sup_{r\ge n}df/d\log r=2/(n^2-1)\), so \(\log c_G/\log x\le2/(n^2-1)\). For fixed deletion this condition holds eventually, and \(0\le t_{N,n}-1\le x^{-\delta}-1=O_k(1/N)\).

On that tail, let \(\mathcal C^{\rm match}\) replace only the inherited Gram term by \(t_{N,n}U_{A,G}\), keeping its centers and the Yukawa pin. The complete heat and relative-entropy change is
\[
\overline{\mathcal C}^{\rm inh}_\theta
=\overline{\mathcal C}^{\rm match}_\theta
+\beta(t_{N,n}-1)\overline U_{A,G}
+\sum_\xi p_\xi\log\frac{Z^{\rm match}_{s,\xi}}{Z^{\rm inh}_{s,\xi}}.
\tag{21}
\]
The last term is nonpositive there. The added actual pin mean is \(O_k(N^{-1-\delta})\) at zero source and \(O_k(N^{\delta-1})\) on the source band, before rank normalization. All associated logarithms have the same trial proof of finiteness. At finitely many smaller fixed-deletion ranks, retain the exact heat term; no global sign is inferred merely from closeness of the strengths.

## Normalized allowance and boundary

For every fixed \(k\), \(d_n\asymp_k N^2\). The estimates above give the following separate numerical allowances:
\[
\begin{array}{c|c}
\text{quantity}&\text{bound after division by }d_n\\ \hline
\text{actual original-state budget}&O_k(N^{-3/2}+\log N/N^2)\\
\text{full separated actual-reference record}&O_k(N^{-1-\delta})\\
\text{original-family Gram source step }O(1/N)&O_k(N^{-7/4+\delta/2}+N^{-2+\delta})\\
\text{original-family Yukawa source step }O(1/N)&O_k(N^{-7/4})\\
\text{separated-family combined source step }O(1/N)&O_k(N^{-3/2})\\
\text{canonical replacement at zero source}&O_k(N^{-2})\\
\text{canonical replacement on the source band}&O_k(N^{-2+\delta})
\end{array}
\tag{22}
\]
The source rows use the direct estimate proved below. Every displayed upper-bound sequence is summable for \(0<\delta\le1/2\). Choosing \(\delta=1/4\) gives the requested total allowance \(O_k(N^{-5/4})\), governed by the full separation record. The stronger endpoint \(\delta=1/2\) makes that record, the combined separated source step, and the canonical source-band allowance all \(O_k(N^{-3/2})\); the other rows are no larger. The rows describe available comparisons, not independent budgets that must all be added. In particular the separated record contains its original pin record, and the canonical heat/remainder identity retains its own heat logarithm.

For the separated family, completing its source squares produces the same scalar (13), because the two separation additions are center independent. Its two-strength proof gives
\[
\begin{aligned}
\sum_\xi p_\xi\langle U_\xi^{\rm sep}(S,u)\rangle_{\Gamma_\xi^{\rm sep}(S,u)}
&\le P_b^{\rm sep}(N,n)\\
&:=\frac{2\ell_{1/2}(N)}\beta+2W
+2U_b(N)+2(G_{N,n}+B_F^*)
=O_k(N^{1-\delta}).
\end{aligned}
\tag{23}
\]
The original positive pin is bounded by the separated pin, so (23) also bounds its expectation in these true separated states. The same curvature argument gives the valid but coarse estimate
\[
D(\mathcal P^{\rm sep}_{z_0}\Vert\mathcal P^{\rm sep}_{z_1})
\le\frac{\beta^2N^2P_b^{\rm sep}(N,n)}2
\left[\frac{N^\delta}{\kappa_0}\|S_1-S_0\|^2
+\frac{(u_1-u_0)^2}{\kappa_F}\right].
\tag{24}
\]
For an \(O(1/N)\) Gram step, (24) alone is \(O_k(N)\). The following direct argument avoids that loss and supplies the source rows of (22).

## Direct centered finite segment

The complete [root source calculation](weak-gram-source-root18.md) was read and independently rederived. Choose either the original or the separated true reference family. Let \(P\) bound the expectation of the original translated positive pin along the segment; use \(P_b\) or \(P_b^{\rm sep}\), respectively. The latter input is justified within the separated family by (23), rather than transferred from the original one.

Put \(z_t=z_0+t\Delta z\), \(\Delta z=(\Delta S,\Delta u)\), and define
\[
\begin{aligned}
A_\Delta&=\frac{N^\delta}{\kappa_0}\|\Delta S\|^2
+\frac{(\Delta u)^2}{\kappa_F},\qquad
G_\Delta=N^2\operatorname{tr}(\Delta S Q)+\Delta u F,\\
e(t)&=\sum_\xi p_\xi\left\langle
G_\Delta-N^2[\operatorname{tr}(\Delta S C_j(S_t))
+\Delta u\,c_r(u_t)]\right\rangle_{\Gamma_{\xi,z_t}},\\
|e(t)|&\le N\sqrt{P A_\Delta}.
\end{aligned}
\tag{25}
\]
The last inequality is weighted Cauchy–Schwarz in the commuting spectral variables, followed by Cauchy–Schwarz over the fixed actual label law. It uses only the chosen family's true pin moment.

The countable first derivative is legitimate for both families on slightly larger source bands. For the separated family the explicit replacement for (15) is
\[
M_\xi^{\rm sep}(N)=M_\xi(N)
+2\langle\mathcal V_G^{\rm sep}+\mathcal V_F^{\rm sep}\rangle_{\sigma_\xi},
\qquad
\sum_\xi p_\xi M_\xi^{\rm sep}(N)<\infty.
\tag{26}
\]
Indeed its branch trial contains these center-independent additions with coefficient one, so temperature convexity contributes the factor two in (26). Its upper heat logarithm is still bounded by the original heat trace. This dominator, the finite center moments, and the scalar (13) justify both the source functions and their first derivatives before integrating the segment.

The source-inclusive Gibbs identity is \(D=\Psi(z_1)-\Psi(z_0)-D\Psi(z_0)[\Delta z]\) for the selected family. Equivalently it is \(\beta\int_0^1(\langle G_\Delta\rangle_0-\langle G_\Delta\rangle_t)dt\), with the fixed label average understood. The translated scalar center decreases by exactly \(tN^2A_\Delta/2\). Therefore
\[
\boxed{
\begin{aligned}
D(\mathcal P_{z_0}\Vert\mathcal P_{z_1})
&=\beta\int_0^1[e(0)-e(t)]\,dt
+\frac{\beta N^2}{4}A_\Delta\\
&\le2\beta N\sqrt{P A_\Delta}
+\frac{\beta N^2}{4}A_\Delta.
\end{aligned}}
\tag{27}
\]
The same bound holds in reverse. The positive drift term has the displayed sign; it is the exact quadratic scalar contribution, not an omitted completion constant. The original first-order pressure term remains in the Bregman identity. No relative-entropy triangle inequality is used.

For combined source steps of size \(O(1/N)\), one has \(N^2A_\Delta=O(N^\delta)\). With \(P=P_b=O(\sqrt N)\), equation (27) gives \(O(N^{1/4+\delta/2}+N^\delta)\). With \(P=P_b^{\rm sep}=O(N^{1-\delta})\), it gives \(O(\sqrt N+N^\delta)=O(\sqrt N)\), including \(\delta=1/2\). A pure original-family Yukawa step has the sharper \(O(N^{1/4}+1)\) bound. Thus the endpoint improvement follows from explicit finite-segment estimates even though the Hessian estimates alone would not be summable there.

No already used domain, countable-log, modular, canonical-pin, or source interface introduces an untracked inverse Gram strength. This statement concerns the explicit completed interfaces only; it does not supply a new bound for the unknown leading rank expression. The separated full reference still contains the mixed Yukawa remainder, original interactions, and full singlet constraint. The true boundary modular term, charged heat/carrier combination, interaction, overlap, and first-order pressure change remain. Summable auxiliary allowances do not establish the full pressure, energy, mass-removal, or low-temperature conclusion.

## Independent check

Two independent checkers read the complete current message, all 27 equations and their supporting prose, and passed it without a substantive defect. Their checks cover the finite-strength source constants, all-rank Yukawa input, actual record identity, common domains, canonical normalization, coarse separated-family Hessian bound, direct centered source calculation, and endpoint extension. Lacia also completed a full equation readback. The wording after (19) was clarified to refer to support inclusion rather than finite charge support. No frozen proof, status, journal, or commit was changed.
