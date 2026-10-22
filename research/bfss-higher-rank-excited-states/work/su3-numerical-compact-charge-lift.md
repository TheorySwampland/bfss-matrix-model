# SU(3) numerical compact charge lift

Date: 2026-10-22. Batch: 077. This note evaluates the finite cokernel and support collars for the actual SU(3) binary complementary charge inverse. The SU(2) child remains complete, and the inverse is taken on the whole independent macro space before the final compact cutoff. Together with the separately evaluated sharp retained constant \(D_\Delta=2^{36}\), it gives a complete numerical local charge lift.

The research [entry](../ENTRY.md) was read fully. The accepted operator inputs are [numerical retained graph](su3-numerical-retained-graph.md), equations (16)–(19), on the actual binary domain of [numerical binary complement gap](su3-numerical-binary-complement-gap.md). The interior-domain and finite-collar mechanism is the one in [local coarse charge lift](su4-local-coarse-charge-lift.md); the whole-macro domain is treated as in [macro derivative charge lift](su2-macro-derivative-charge-lift.md). No self-adjointness or surjectivity of a minimal compressed charge is assumed.

## Fixed input and domain

Put \(\varepsilon=1/4096\), \(r=|C|\), \(t=|B|/r\), and \(s=|Y|\). The normalized physical fast embedding \(J\) has its fixed cut support \(s\le3/4\). Set \(P=JJ^*\), \(Q=1-P\). The complete coarse and fine product charges satisfy

\[
S_o^2=H_3+T_y,
\qquad S_f^2=H_2+T_x+T_y,
\qquad
\|u\|_{\mathcal V_o}^2=\|u\|^2+\|S_ou\|^2,
\qquad
\|f\|_{\mathcal V_f}^2=\|f\|^2+\|S_ff\|^2.
\tag{1}
\]

The physical gauge restriction and Clifford grading are included. The independent macro coordinate is \(y\in\mathbb R^9\), and \(J\) intertwines its full charge exactly. Fix

\[
R\ge R_0(M):=\max\{2^{17},64M\},
\qquad |q|\le\sqrt M,
\qquad c\ge1.
\tag{2}
\]

The minimal active domain is

\[
R<r<5R,
\qquad t<\varepsilon,
\qquad s<1,
\qquad y\in\mathbb R^9.
\tag{3}
\]

Its closure is taken from the physical core compactly supported in the active variables, with the complete macro graph. Inputs have support in

\[
2R\le r\le4R,
\qquad t\le\varepsilon/2,
\qquad |y|\le cR.
\tag{4}
\]

With \(B=QS_oJ\), \(U=J^*S_oQ\), and \(C=QS_oQ\), the numerical input is

\[
\|Bf\|\le2^{14}R^{-1}\|f\|_{\mathcal V_f},
\qquad
\|Uw\|\le18000R^{-3/2}\|S_ow\|,
\qquad Pw=0.
\tag{5}
\]

The child radius condition in (3) is geometric; it imposes no child spectral, angular or occupation cutoff.

## Minimal inverse and whole macro space

Let \(D=C-q\) be the closed minimal complementary charge. Its accepted coercivity bounds are

\[
\|Dw\|\ge\tfrac12\|S_ow\|,
\qquad
\|Dw\|\ge\lambda_R\|w\|,
\qquad
\|w\|_{\mathcal V_o}\le3\|Dw\|,
\qquad \lambda_R=\sqrt R/4.
\tag{6}
\]

They hold on (3), including its full macro factor. Let \(\Pi_q\) be the orthogonal projection onto \(\ker D^*\). The inverse on the closed range, extended by zero on that cokernel, obeys

\[
DG=1-\Pi_q,
\qquad \|G\|\le4R^{-1/2},
\qquad \|G\|_{L^2\to\mathcal V_o}\le3.
\tag{7}
\]

The absence of a macro boundary makes \(D,D^*,G,\Pi_q\) translation invariant in \(y\). At macro Fourier momentum \(p\), the actual active Hamiltonian gap is \(R/4\), while the independent kinetic term contributes \(|p|^2/2\). Therefore (6) also gives

\[
\|D(p)w\|\ge\tfrac14\sqrt{R+2|p|^2}\,\|w\|,
\qquad
\|G(p)\|\le\frac4{\sqrt{R+2|p|^2}}.
\tag{8}
\]

No macro Fourier restriction is retained in the construction. Temporary bounded macro-momentum restrictions may be used to justify the active interior graph identity, then removed by (6), exactly as in the whole-macro local construction. In particular, the cokernel cannot be discarded on account of (7) or (8).

## Actual cutoff gradient

The physical normal geometry supplies

\[
|\nabla_Xs|=1,
\qquad |\nabla_Xr|\le2,
\qquad |\nabla_Xt|\le2/r.
\tag{9}
\]

The fast norm is differentiated only away from zero; every fast cutoff below is constant near zero. The actual charge commutator with a real scalar \(\xi\) has norm at most \(|\nabla_{X,y}\xi|/\sqrt2\).

Use the scalar profile \(a(v)=(1+\cos\pi v)/2\) on \([0,1]\), extended by one and zero. Its derivative is bounded by \(\pi/2\); its \(C^1\cap W^{2,\infty}\) regularity suffices for the first-order graph product rule and compact-core approximation.

For three nested interior product cutoffs, enlarge the supports as follows:

* The fast support goes from \(3/4\) to \(31/32\), with transition width \(7/96\) at each step.
* Each radial boundary moves outward by \(R/6\) per step, ending inside \(3R/2<r<9R/2\).
* The child-cone support goes from \(t\le\varepsilon/2\) to \(t<7\varepsilon/8\), with transition width \(\varepsilon/8\) per step.

The next cutoff is one on the preceding support, including its derivative support. No macro factor is needed for these interior cutoffs. Their common charge-commutator norm is at most

\[
\kappa_{\rm in}
\le\frac{48\pi}{7\sqrt2}
+\frac{3\sqrt2\pi}{R}
+\frac{4\sqrt2\pi}{\varepsilon R}
<16,
\qquad R\ge2^{17}.
\tag{10}
\]

The last inequality is already obtained from \(\pi<22/7\) and \(7/5<\sqrt2<10/7\). Every fast factor equals one on the whole support of \(P\); radial and cone factors depend only on the slow base. Thus every interior cutoff commutes with \(P\) exactly.

## Numerical cokernel overlap

Let \(h=Bf\). Besides the active support in (4), it has \(s\le3/4\); differentiation of the compact section and the final complementary projection do not enlarge that fast support. For \(u\in\ker D^*\), the accepted interior graph identity gives

\[
D(\xi u)=Q[S_o,\xi]u.
\tag{11}
\]

This assertion does not impose a boundary trace on the maximal-domain vector \(u\). The multiplier has removed every active boundary. On the full macro factor, bounded Fourier restrictions commute with the identity and are removed in the full graph using (6).

Applying (6), (10), and (11) successively to the three cutoffs, and then using duality, gives

\[
\boxed{\quad
\|\Pi_qh\|\le e_R\|h\|,
\qquad e_R=(16/\lambda_R)^3.
\quad}
\tag{12}
\]

This is a finite three-collar estimate with evaluated constants. No assertion of arbitrarily rapid decay is needed.

## Fast trimming and final slow collar

Set \(g_0=-Gh\). The fixed fast cutoff \(\beta\) equals one through \(s=7/8\) and vanishes at \(s=15/16\). Two outer fast cutoffs have transitions \([13/16,7/8]\) and \([3/4,13/16]\). Their charge commutators, and that of \(\beta\), are bounded by \(4\sqrt2\pi<18\). They vanish on the complete support of \(P,h\) and preserve the minimal domain of \(g_0\). Since \(Dg_0=-h+\Pi_qh\), two applications of (6) give

\[
\|\mathbf1_{\operatorname{supp}d\beta}g_0\|
\le\frac{\|h\|}{\lambda_R}
\left[e_R\left(1+\frac{18}{\lambda_R}\right)
+\left(\frac{18}{\lambda_R}\right)^2\right].
\tag{13}
\]

Choose the final product \(\alpha=\alpha_r\alpha_B\alpha_y\) as follows. The radial factor is one on \([2R,4R]\) and supported in \((3R/2,9R/2)\), with each transition of width \(R/2\). The child factor is one for \(t\le\varepsilon/2\) and zero for \(t\ge3\varepsilon/4\), with transition width \(\varepsilon/4\). The macro factor is one for \(|y|\le cR\) and zero for \(|y|\ge(c+1/2)R\), with transition width \(R/2\). Equations (9) and the ordinary macro gradient give

\[
\|[S_o,\alpha]\|
\le\frac\pi{\sqrt2R}\left(3+\frac4\varepsilon\right)
=\frac{16387\pi}{\sqrt2R}
<\frac{40000}{R}.
\tag{14}
\]

The child-cone cost is explicitly present in (14). The macro factor is inserted only now; no macro support preservation by \(G\) is presumed. All factors commute with \(P\), and \(\alpha\beta h=h\).

For \(g=\alpha\beta g_0\), the exact product rule, (12)–(14), and (7) imply

\[
\begin{aligned}
\|h+Dg\|&\le\mathcal E_R\|h\|,\\
\mathcal E_R
&:=\frac{40000}{R\lambda_R}
+\frac{9928}{\lambda_R^3}
+\frac{73728}{\lambda_R^4}
+\frac{1327104}{\lambda_R^5}
\le2^{20}R^{-3/2}\le\frac1{16},\\
\|g\|&\le\lambda_R^{-1}\|h\|,
\qquad
\|g\|_{\mathcal V_o}\le3(1+\mathcal E_R)\|h\|.
\end{aligned}
\tag{15}
\]

For the numerical simplification, multiply \(\mathcal E_R\) by \(R^{3/2}\), substitute \(\lambda_R=\sqrt R/4\), and use \(R\ge2^{17}\), \(\sqrt R\ge256\). The result is at most
\(160000+635392+73728+10368=879488<2^{20}\).

## Compact correction and charge residual

Define \(Z_{q,R}f=g\) with \(h=Bf\). It has the explicit support

\[
3R/2<r<9R/2,
\qquad |B|<\frac34\varepsilon r,
\qquad s<15/16,
\qquad |y|<(c+1/2)R.
\tag{16}
\]

Equations (5) and (15) prove, without a sharp retained-diagonal input,

\[
\boxed{
\|Z_{q,R}f\|\le2^{16}R^{-3/2}\|f\|_{\mathcal V_f},
\qquad
\|Z_{q,R}f\|_{\mathcal V_o}
\le2^{16}R^{-1}\|f\|_{\mathcal V_f},
\qquad J^*Z_{q,R}=0.
}
\tag{17}
\]

For the full residual, use the separately established [sharp retained cancellation](su3-numerical-retained-cancellation.md):

\[
\Delta=J^*S_oJ-S_f,
\qquad
\|\Delta f\|\le D_\Delta R^{-5/2}\|f\|_{\mathcal V_f},
\qquad D_\Delta=2^{36}.
\tag{18}
\]

The exact retained/complementary identity is

\[
(S_o-q)(J+Z_{q,R})f-J(S_f-q)f
=J(\Delta f+UZ_{q,R}f)+(Bf+DZ_{q,R}f).
\tag{19}
\]

The complementary row costs at most \(2^{34}R^{-5/2}\|f\|_{\mathcal V_f}\), and the retained correction costs at most \(18000\cdot2^{16}R^{-5/2}\|f\|_{\mathcal V_f}\). Their sum is less than \(2^{35}R^{-5/2}\|f\|_{\mathcal V_f}\). Hence

\[
\boxed{\quad
\|(S_o-q)(J+Z_{q,R})f-J(S_f-q)f\|
\le(D_\Delta+2^{35})R^{-5/2}\|f\|_{\mathcal V_f}
\le2^{37}R^{-5/2}\|f\|_{\mathcal V_f}.
\quad}
\tag{20}
\]

Thus every coefficient in (17)–(20), including the actual retained diagonal, has a stated numerical value at the onset (2).

The construction keeps the complete SU(2) child and the complete macro charge throughout. Its minimal charge still has the explicitly treated cokernel. The estimates concern this specified local compact correction; summing a normalized global cover, comparing different physical extractions, and evaluating additional current terms are separate tasks.
