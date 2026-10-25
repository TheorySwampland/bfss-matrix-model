# SU(3) transmission spectral window

Date: 2026-10-25. Batch: 104. The complete observed finite-height response can be compressed to a narrow spectral window of the actual Dirichlet Hamiltonian in a doubled capture ball. The discarded source contribution has norm at most \(2^{-14683}p^{-4}\), uniformly over all physical inputs. The corresponding positive observation changes by less than \(\kappa_*/512\). This estimate is applied to the whole coherent transmission response; it does not estimate the temporary-wall and boundary terms separately.

The research [entry](../ENTRY.md) was read fully, together with the latest first next step in [status](../STATUS.md). The accepted inputs are the original [linear energy capture](su3-linear-energy-capture.md), [coercive observation reduction](su3-coercive-observation-return.md), [joined valley transmission](su3-joined-valley-transmission.md), and the Gaussian wave filter and actual wave-locality bound in [local physical spectral observation](su3-local-physical-spectral-observation.md). The old exact-eigenvector capture argument is not repeated. The new step controls the filter defect on the entire finite-height resolvent and thereby removes a complete local spectral complement from the actual response. The companion [Dirichlet correction tail](su3-dirichlet-correction-tail.md) gives a distinct compression of the zero-trace correction. These deductions await independent review.

## Unchanged observation and actual local operator

Keep

\[
\begin{gathered}
H=H_3^{\rm phys}\ge0,\qquad p=1+M,\quad M\ge1,
\qquad E\in[M/2,M],\\
z=E+i\zeta,\qquad
\zeta=2^{-19500}\sqrt M\,p^{-5},\qquad
L=2^{4835}p,\qquad \kappa_*=2^{-14672}p^{-4},\\
R=2^{800}p,\quad
a=2^{-388}\sqrt{\log(2p)/p},\qquad
X_L=\mathbf1_{\{\rho<L\}},\quad
P_{\rm v}=\mathbf1_{\{\rho<R\}\cup\{q<a\}},\quad
A=X_LP_{\rm v}.
\end{gathered}
\tag{1}
\]

All operators act on the complete physical Hilbert space. The spatial indicators in (1) are never differentiated. The accepted positive observation is

\[
B_\zeta(E)=\zeta\operatorname{Im}(H-z)^{-1}
=\zeta^2(H-\bar z)^{-1}(H-z)^{-1},
\qquad
\|X_LB_\zeta X_L-AB_\zeta A\|<\kappa_*/4.
\tag{2}
\]

Introduce an auxiliary source-filter domain, distinct from the unchanged valley and its temporary transmission pieces:

\[
\Omega=B_{2L},\qquad H_\Omega=H_{B_{2L}}^D,
\qquad r_\Omega:\mathcal H\to\mathcal H_\Omega,
\qquad e_\Omega=r_\Omega^*.
\tag{3}
\]

The operator \(H_\Omega\) is the actual physical Dirichlet Hamiltonian, with the original matrix potential, gauge constraint, complete fermion carrier and every ordinary label. Its compact resolvent is an accepted consequence of the bounded physical coefficients on the ball. No child spectral projection is used. The ball (3) changes only the auxiliary source filter; it does not change the original observation or the physical transmission problem.

## Resonant filter defect on arbitrary source

Use the accepted real Gaussian wave-frequency filter

\[
f_{E,t}(\lambda)
=\frac{e^{-t(\sqrt\lambda-\sqrt E)^2}
+e^{-t(\sqrt\lambda+\sqrt E)^2}}
{1+e^{-4tE}},
\qquad f_{E,t}(E)=1.
\tag{4}
\]

For \(tE\ge8\), its accepted norm is at most \(9/8\). The following difference-quotient estimate is the new useful input:

\[
\boxed{
\sup_{\lambda\ge0,\ \lambda\ne E}
\frac{|1-f_{E,t}(\lambda)|}{|\lambda-E|}
\le2\sqrt{t/E}.
}
\tag{5}
\]

For \(\lambda\ge E/4\), put \(x=\sqrt{\lambda/E}\ge1/2\) and \(\tau=tE\). Differentiating (4), and using
\(\sup_y|y|e^{-\tau y^2}=(2e\tau)^{-1/2}\), gives

\[
|f_{E,t}'(\lambda)|
\le\frac{\tau}{Ex}
\left(|x-1|e^{-\tau(x-1)^2}
+|x+1|e^{-\tau(x+1)^2}\right)
\le\frac4{\sqrt{2e}}\sqrt{t/E}
<2\sqrt{t/E}.
\tag{6}
\]

The mean-value theorem applies on the segment joining such \(\lambda\) to \(E\). For \(0\le\lambda<E/4\), use \(|1-f_{E,t}(\lambda)|\le17/8\) and \(|\lambda-E|\ge3E/4\). Their quotient is at most \(17/(6E)<2\sqrt{t/E}\), since \(tE\ge8\). This proves (5), including the region where differentiating a single square-root Gaussian would be singular.

Functional calculus for the full physical \(H\) now proves, at either reflected height,

\[
\boxed{
\left\|(1-f_{E,t}(H))\zeta(H-E\mp i\zeta)^{-1}\right\|
\le2\zeta\sqrt{t/E}.
}
\tag{7}
\]

Equation (7) concerns every source in the full Hilbert space. It does not assume an eigenstate, an angular sector, a child threshold gap, or a moment of the source. The zero atom and all off-resonant spectral components are included in the scalar supremum. It is the normalized response, rather than an arbitrary state, that is close to its filtered version.

## Narrow actual Dirichlet window

Choose the energy-window-independent parameters

\[
s=2^{40}+8\log(2p),\qquad
t=\frac{L^2}{2s},\qquad
\omega=\sqrt{s/t}=\frac{\sqrt2\,s}{L}.
\tag{8}
\]

They depend on \(M\), while the center of the local window depends on the tested energy \(E\). The elementary bound \(s\le2^{40}p\) gives \(tE\ge8\), \(tE\ge s\), and \(\omega<\sqrt E/2\), with large margins. Define

\[
I_E=[(\sqrt E-\omega)^2,(\sqrt E+\omega)^2],
\qquad
\Pi_E=\mathbf1_{I_E}(H_\Omega),\qquad
\mathcal C_E=e_\Omega f_{E,t}(H_\Omega)\Pi_E r_\Omega A.
\tag{9}
\]

The projection \(\Pi_E\) is the complete physical local spectral window, with its full multiplicity. It is finite rank, but no basis or enumeration is required. Its associated source map satisfies \(\|\mathcal C_E\|\le9/8\).

Outside \(I_E\), the first Gaussian in (4) is at most \(e^{-s}\), and the second is at most \(e^{-tE}\le e^{-s}\). Thus

\[
\|(1-\Pi_E)f_{E,t}(H_\Omega)\|\le2e^{-s}.
\tag{10}
\]

The window is much narrower than the old local interval \([0,4M]\). Its energy halfwidth is at most

\[
\boxed{
I_E\subset[E-w_M,E+w_M],\qquad
w_M=\frac{4s\sqrt M}{L}
=2^{-4833}s\,\frac{\sqrt M}{p}.
}
\tag{11}
\]

Indeed \(2\sqrt E\,\omega+\omega^2<4s\sqrt M/L\). In particular \(w_M\to0\) as \(M\to\infty\), while the relative width is \(O((1+\log p)p^{-3/2})\). This is a statement about the actual local Hamiltonian. It is not a spectral interval selected from an independent child or free-center model.

## Complete response compression

The distance from the original observation ball to the boundary of (3) is \(L\). The accepted physical cosine-wave locality and Gaussian tail therefore give

\[
\|A(f_{E,t}(H)-e_\Omega f_{E,t}(H_\Omega)r_\Omega)\|
\le4e^{-L^2/(2t)}=4e^{-s}.
\tag{12}
\]

Here \(A=AX_L\), so its low-commutator indicator only contracts the already localized output. No commutator with that indicator is used.

Take the adjoint of the proposed response difference and insert the global filter, the local filter and then the local window in that order. Equations (7), (10), (12), and \(\|\zeta(H-\bar z)^{-1}\|\le1\) give the actual bound

\[
\boxed{
\|\zeta(H-z)^{-1}(A-\mathcal C_E)\|
\le2\zeta\sqrt{t/E}+6e^{-s}
\le\epsilon_M:=2^{-14683}p^{-4}
=\frac{\kappa_*}{2048}.
}
\tag{13}
\]

For clarity, the adjoint decomposition being estimated is

\[
\begin{aligned}
&(A-\mathcal C_E^*)\zeta(H-\bar z)^{-1}\\
&=A(1-f_{E,t}(H))\zeta(H-\bar z)^{-1}\\
&\quad+A(f_{E,t}(H)-e_\Omega f_{E,t}(H_\Omega)r_\Omega)
\zeta(H-\bar z)^{-1}\\
&\quad+A e_\Omega f_{E,t}(H_\Omega)(1-\Pi_E)r_\Omega
\zeta(H-\bar z)^{-1}.
\end{aligned}
\tag{14}
\]

The projection and the physical source are in their literal order. In particular, no local spectral projection is commuted through \(A\) or through the full resolvent. The placement of \(A\) is essential: (13) controls the actual map \(A-\mathcal C_E\). Arbitrary local sources near \(\partial\Omega\), or an unrestricted source projection \(e_\Omega(1-\Pi_E)\), are outside this bound.

The numerical estimate in (13) is explicit. Since \(E\ge M/2\),

\[
2\zeta\sqrt{t/E}
\le\frac{2\zeta L}{\sqrt{sM}}
\le2^{-14684}p^{-4}.
\tag{15}
\]

Also \(6e^{-s}=6e^{-2^{40}}(2p)^{-8}<2^{-14684}p^{-4}\). Adding these proves the displayed constant. The very small height is used through (7); it is never paid as an inverse-height loss.

The positive observation has a correspondingly small complete error:

\[
\boxed{
\|AB_\zeta(E)A-\mathcal C_E^*B_\zeta(E)\mathcal C_E\|
\le\frac{17}{8}\epsilon_M
<\frac{\kappa_*}{512}.
}
\tag{16}
\]

This follows by taking the Gram difference of the two complete response maps in (13). Their norms are at most \(1\) and \(9/8\), respectively. All cross terms are retained; there is no positivity assumption about a separately discarded transmission column.

## Coherent transmission consequence

Use the actual unchanged valley objects \(b,N(z),R_D(z),P(z),\Lambda_p(z)\) from the transmission note. Since \(\mathcal C_E\) need not be supported on the plateau \(b=1\), its literal source is

\[
\begin{aligned}
\mathcal F_z^{\rm win}
&=r_{\rm v}\bigl(b\mathcal C_E+N(z)\mathcal C_E\bigr),
&\|\mathcal F_z^{\rm win}\|&\le\tfrac98(1+\epsilon_{\rm src})<2,\\
\mathcal U_z^{\rm win}
&=R_D(z)\mathcal F_z^{\rm win}
+P(z)\Lambda_p(z)^{-1}P(\bar z)^*\mathcal F_z^{\rm win}.
\end{aligned}
\tag{17}
\]

The accepted exact reconstruction gives \(e_{\rm v}\mathcal U_z^{\rm win}=b(H-z)^{-1}\mathcal C_E\). If \(\mathcal U_z\) denotes the original coherent response with source \(r_{\rm v}(A+N(z)A)\), (13) immediately proves

\[
\boxed{
\zeta\|\mathcal U_z-\mathcal U_z^{\rm win}\|
\le\epsilon_M\le\kappa_*/2048.
}
\tag{18}
\]

This estimates the entire contribution removed by the local spectral filter, including its return through the complete core, all binary ends and the common trace. The cancellation between \(R_D\) and the boundary correction in (17) is preserved even near an artificial Dirichlet wall pole. Bounding those two terms independently is unnecessary for (18).

The separate correction-tail result applies to (17) because its source norm is below two. At \(K=2^{7344}p^3\), the actual zero-trace correction above energy \(K\) contributes at most one eighth of the original amplitude target \(2^{-7337}p^{-2}\). Its common Poisson trace and the explicit boundary feedback remain. Combining the two compressions does not authorize inversion of a truncated boundary operator.

## Remaining narrow-window response

Equations (2) and (16) give a quantitative reduction of the complete positive observation:

\[
\|X_LB_\zeta(E)X_L\|
\le\|\mathcal C_E^*B_\zeta(E)\mathcal C_E\|
+\frac{\kappa_*}{4}+\frac{\kappa_*}{512}.
\tag{19}
\]

In particular, the still-unproved bound
\(\|\mathcal C_E^*B_\zeta(E)\mathcal C_E\|\le\kappa_*/2\)
would give the required strict original observation inequality. In the amplitude formulation of the transmission note, (18) pays the additional error \(\epsilon_M\), far below its target \(\sqrt{\kappa_*}/2\).

There is also a precise necessary consequence for a possible physical point eigenvalue \(E\): its actual local Dirichlet window \(I_E\) cannot be empty. Otherwise \(\mathcal C_E=0\), and (19) would contradict the accepted capture lower bound at that eigenvalue. Therefore any such point eigenvalue must satisfy
\(\operatorname{dist}(E,\sigma(H_{B_{2L}}^D))\le w_M\), with the explicit shrinking width (11). This does not turn a nearby Dirichlet level into a physical point state.

The remaining response within \(I_E\) has not been estimated. Its dimension can still be large, and the full physical transmission and child spectrum remain in (17). The new conclusion is the uniformly small complete contribution outside this actual narrow local band, together with its coherent source placement. It is a component estimate for the requested observation, not an eigenvalue exclusion or a radiation-completeness claim.
