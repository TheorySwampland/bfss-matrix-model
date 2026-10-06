# Yukawa instrument thermal consequence

Status: complete; [independent review](pinned-yukawa-thermal-check18.md) PASS.

The complete [instrument task](pinned-yukawa-instrument-task18.md), [entry](../ENTRY.md), and [problem](../input/problem.md) govern this response. The spectral instrument of raw width \(N\) has actual Gibbs work \(O_{m,I}(\sqrt N)\). This suffices to control both its initial recorded-reference divergence and a finite Yukawa coefficient step of order \(1/N\) by \(O(\sqrt N)\). Both allowances are therefore summable after division by the adjacent corner dimension. This response supplies the full countable-label, translated-pin, and finite-source argument, keeping the original measurement law throughout.

The kinetic work is the proved input from the complete [kinetic derivation](pinned-yukawa-kinetic18.md), its [independent check](pinned-yukawa-kinetic-check18.md), and the independently derived [work mechanism](pinned-yukawa-work-mechanism-check18.md). Those complete messages were read. No completed source or canonical document is changed here.

## Physical instrument

Fix \(m>0\), \(\beta\in I\Subset(0,\infty)\), \(N\ge2\), and \(\kappa>0\). Set \(d=N^2-1\). All Hamiltonians and traces below act on the original complete gauge-singlet Hilbert space. Write
\[
H=T+V+M+F,
\qquad M=\frac{Nm^2}{2}R^2,
\qquad \rho=Z^{-1}e^{-\beta H},
\qquad E=\langle H\rangle_\rho.
\tag{1}
\]
The established physical positivity and coercivity give \(H\ge M\ge0\) and \(H\ge T+V+M/2-32d/m^2\). The established actual moment estimates give \(E,\langle T\rangle_\rho=O_{m,I}(N^2)\) and \(\langle R^2\rangle_\rho=O_{m,I}(N)\). In particular,
\[
F^2\le32NdR^2=\frac{64d}{m^2}M
\le\frac{64d}{m^2}H
\tag{2}
\]
as a physical quadratic-form inequality. The last inequality uses physical positivity; no ambient positivity is substituted for it.

Define
\[
\begin{aligned}
g_y&=(2\pi N^2)^{-1/4}
       \exp\!\left[-\frac{(F-y)^2}{4N^2}\right],
& B_j&=N[j-\tfrac12,j+\tfrac12),\\
\omega_j&=\int_{B_j}g_y\rho g_y\,dy,
& p_j&=\operatorname{Tr}\omega_j,
\qquad \rho_j=p_j^{-1}\omega_j,\\
\bar\rho&=\sum_jp_j\rho_j=\mathcal E(\rho),
& \mathcal E(\sigma)&=\mathbb E_t e^{itF}\sigma e^{-itF},
\qquad t\sim\mathcal N(0,1/(4N^2)).
\end{aligned}
\tag{3}
\]
Only positive-weight bins are used when defining \(\rho_j\); all sums retain every bin. The bounded operators \(g_y\) and \(e^{itF}\) are even and preserve the full-singlet subspace. Thus every branch is supported on that subspace. The channel fixes \(F\), \(F^2\), and every scalar multiplication observable in mean.

For completeness, the work input retains the matrix connection. With \(J_a=\partial_aF\), \(\Lambda_N=240Nd\), and \(\mathsf h=i\mathsf M\) the Hermitian one-particle Yukawa matrix, the checked argument gives
\[
\begin{aligned}
\sum_aJ_a^2&\le\Lambda_N I,
\qquad \|\mathsf h(X)\|_{\rm op}\le6R,\\
0\le w_N&:=\operatorname{Tr}H\bar\rho-E\\
&\le\frac{30d}{N^2}
 +\frac{\sqrt{30d\langle T\rangle_\rho
                         \langle\|\mathsf h(X)\|_{\rm op}^2\rangle_\rho}}{N^2}
 =O_{m,I}(\sqrt N).
\end{aligned}
\tag{4}
\]
The current estimate and the bounded-frequency argument are proved in the linked messages, rather than assumed from the many-body norm of \(F\). The nonnegative sign is Gibbs passivity. The connection cross term is included in the square-root term; no scalar IMS cancellation or Gibbs property along the dephasing path is used. The same proof establishes finite energy before invoking passivity. Since the multiplication part of \(H\) is fixed, the mean kinetic cost is exactly \(w_N\).

## Branch and record finiteness

The spectral measure of \(F\) in \(\rho\) makes the measurement equivalent, for commuting moments, to \(y=f+NG\), with \(G\) a standard real Gaussian and \(j\) the nearest integer to \(y/N\). Hence
\[
\begin{aligned}
v_0&:=\sum_jp_j
       \left\langle\frac{(F-Nj)^2}{N^2}\right\rangle_j
       \le b_0:=\frac52,\\
\sum_jp_jj^2&\le\frac{2\langle F^2\rangle_\rho}{N^2}+\frac52,\\
H_J:=-\sum_jp_j\log p_j
&\le\log(1+\sqrt\pi N)
   +\frac{2\langle F^2\rangle_\rho}{N^4}
   +\frac{5}{2N^2}
 =O_{m,I}(1+\log N).
\end{aligned}
\tag{5}
\]
The first two estimates use \((a+b)^2\le2a^2+2b^2\) and the rounding error \(\le1/2\). The entropy estimate is comparison with the normalized lattice Gaussian \(e^{-j^2/N^2}\). In particular, the entire label law has finite second moment and entropy.

Because \(H\ge0\), Tonelli and (4) show \(\sum_jp_j\langle H\rangle_j=E+w_N<\infty\), and each occupied branch has finite energy. The coercive bound after (1) then gives finite kinetic, quartic, and mass moments, including their weighted averages. The Gibbs entropy bound at any smaller positive inverse temperature proves that \(S(\bar\rho)\) and \(\sum_jp_jS(\rho_j)\) are finite. A fixed-cut oscillator bound also gives finite reduced entropies and their required averages; it gives no entropy transport identity across that cut.

Set \(\Delta S=S(\bar\rho)-S(\rho)\), \(\chi=S(\bar\rho)-\sum_jp_jS(\rho_j)\), and \(\delta S=\sum_jp_jS(\rho_j)-S(\rho)\). Concavity for the random-unitary channel and the finite Holevo bound give
\[
\begin{aligned}
0\le\Delta S&\le\beta w_N,
&D(\bar\rho\Vert\rho)&=\beta w_N-\Delta S,\\
0\le\chi&\le H_J,
&\delta S&=\Delta S-\chi,
\qquad H_J+\delta S\ge0.
\end{aligned}
\tag{6}
\]
All quantities in (6) are finite before the displayed subtraction is made.

## Translated positive pin

For any \(a>0\) and any raw translation \(u\in\mathbb R\), define
\[
\begin{aligned}
W_{j,u}&=\frac{(F-Nj-u)^2}{N^2},
&K_{j,a,u}&=H+aW_{j,u},\\
Z_{j,a,u}&=\operatorname{Tr}e^{-\beta K_{j,a,u}},
&\Gamma_{j,a,u}&=Z_{j,a,u}^{-1}e^{-\beta K_{j,a,u}},\\
\ell_a&=\log\left(1+\sqrt{\frac\pi{\beta a}}\right),
&B_u&=\left(\sqrt{b_0}+\frac{|u|}{N}\right)^2.
\end{aligned}
\tag{7}
\]
The original \(p_j\) is fixed for every \(a,u\). Minkowski's inequality in the scalar spectral-label law gives \(\sum_jp_j\langle W_{j,u}\rangle_j\le B_u\).

These positive pins have precisely the original form domain. Indeed (2) gives, at fixed \(N,j,u\),
\[
0\le W_{j,u}
\le\frac{128d}{m^2N^2}H
   +2\left(j+\frac uN\right)^2I.
\tag{8}
\]
Thus adding a positive pin gives an equivalent form norm on \(\mathcal Q(H)\), and \(F\) is infinitesimally \(H\)-form bounded. There is no need for a new quartic form domain or an \(F^4\) moment.

The lattice Gaussian estimate is uniform under the common translation. Functional calculus, physical Golden–Thompson, and positivity imply
\[
\sum_j e^{-\beta a W_{j,u}}\le e^{\ell_a}I,
\qquad
0<Z_{j,a,u}\le Z,
\qquad
0<\sum_jZ_{j,a,u}\le e^{\ell_a}Z.
\tag{9}
\]
The scalar lattice bound \(\sum_j e^{-q(x-j)^2}\le1+\sqrt{\pi/q}\) follows by bounding the maximum lattice term by one and the remaining terms by the Gaussian integral, on the two monotone sides of its maximum. The heat traces are finite and nonzero. Their Gibbs energy and pin moments are finite by the same lower-temperature heat bound used below.

Write \(f_{j,a,u}=\log Z_{j,a,u}\) and \(E_j=\langle H\rangle_j\). The branch Gibbs trial bound and (9) give
\[
-\beta\bigl(E_j+a\langle W_{j,u}\rangle_j\bigr)
\le f_{j,a,u}\le\log Z,
\qquad
\sum_jp_j|f_{j,a,u}|<\infty.
\tag{10}
\]
Here the lower bound drops the nonnegative finite branch entropy. Keeping it, and using the finite classical log-sum inequality for the upper bound, gives the stronger weighted interval
\[
\log Z+\delta S-\beta(w_N+aB_u)
\le\sum_jp_jf_{j,a,u}
\le\log Z+\ell_a-H_J.
\tag{11}
\]
The weighted lower estimate remains true if \(B_u\) is replaced by the actual weighted pin moment. Finiteness in (5), (6), and (10) justifies the entire countable calculation.

Let \(r_{j,a,u}=Z_{j,a,u}/\sum_kZ_{k,a,u}\), \(\Omega=\bigoplus_jp_j\rho_j\), and \(\Xi_{a,u}=\bigoplus_jr_{j,a,u}\Gamma_{j,a,u}\). The exact recorded identity is
\[
\begin{aligned}
D_{\rm rec}(a,u)
&:=D(\Omega\Vert\Xi_{a,u})\\
&=D(p\Vert r_{a,u})
  +\sum_jp_jD(\rho_j\Vert\Gamma_{j,a,u})\\
&=\beta w_N+\beta a\sum_jp_j\langle W_{j,u}\rangle_j
  +\log\frac{\sum_jZ_{j,a,u}}Z
  -(H_J+\delta S)\\
&\le\ell_a+\beta w_N+\beta aB_u.
\end{aligned}
\tag{12}
\]
In particular this estimates the actual record directly against a translated reference record. It does not require a relative-entropy triangle inequality. The reference label law in (12) is the positive translated-pin heat law, and its classical divergence is retained.

## Genuine reference pin moment

Fix the same translation \(u\) while comparing strengths \(\kappa/2\) and \(\kappa\). Gibbs variation with the finite-energy state \(\Gamma_{j,\kappa,u}\) gives
\[
\frac{\beta\kappa}{2}
 \langle W_{j,u}\rangle_{\Gamma_{j,\kappa,u}}
\le f_{j,\kappa/2,u}-f_{j,\kappa,u}.
\tag{13}
\]
The positive-pin Gibbs moment is finite before (13) is used: for \(K=K_{j,\kappa,u}\ge0\), inverse-temperature convexity gives
\(\langle K\rangle_\Gamma\le(2/\beta)[\log\operatorname{Tr}e^{-\beta K/2}-\log\operatorname{Tr}e^{-\beta K}]<\infty\).
Summing (13), applying (11) at the two strengths, and using (6) yields
\[
\boxed{
\sum_jp_j\langle\kappa W_{j,u}\rangle_{\Gamma_{j,\kappa,u}}
\le P_u:=\frac{2\ell_{\kappa/2}}\beta+2w_N+2\kappa B_u.
}
\tag{14}
\]
This is a moment estimate in the actual pinned Gibbs references, with the actual input probabilities. At either strength the centers are \(Nj+u\); the auxiliary strength does not change the translation.

## Linear source and countable differentiation

Consider the genuine linear source family
\[
\begin{aligned}
K_j(h)&=H+\kappa W_{j,0}+hF
       =H+\kappa W_{j,u(h)}+s_j(h),\\
u(h)&=-\frac{hN^2}{2\kappa},
&s_j(h)&=hNj-\frac{h^2N^2}{4\kappa},\\
\widehat\Gamma_j(h)&=\Gamma_{j,\kappa,u(h)},
&\widehat f_j(h)&=\log Z_{j,\kappa,u(h)}-\beta s_j(h).
\end{aligned}
\tag{15}
\]
The scalar \(s_j(h)\) cancels in the normalized state but must be retained in the linear-source pressure. Define
\[
\begin{aligned}
\Psi(h)&=\sum_jp_j\widehat f_j(h)\\
&=\sum_jp_j\log Z_{j,\kappa,u(h)}
  -\beta hN\sum_jp_jj+\frac{\beta h^2N^2}{4\kappa},\\
B_b&=\left(\sqrt{b_0}+\frac b{2\kappa}\right)^2,
\qquad
P_b=\frac{2\ell_{\kappa/2}}\beta+2w_N+2\kappa B_b.
\end{aligned}
\tag{16}
\]
The label first moment exists by (5). We only use \(\Psi\) as a fixed-\(p\) average; no unrestricted sum of the linear-source heat traces is normalized. Such a sum is different from the positive-pin heat sum in (9).

For \(|h|\le b/N\), the centered Kubo–Mori covariance obeys
\[
\begin{aligned}
\sum_jp_j\operatorname{Cov}_{\rm KM,\widehat\Gamma_j(h)}(F,F)
&\le\sum_jp_j\operatorname{Var}_{\widehat\Gamma_j(h)}F\\
&\le N^2\sum_jp_j
           \langle W_{j,u(h)}\rangle_{\widehat\Gamma_j(h)}
\le\frac{N^2P_b}{\kappa}.
\end{aligned}
\tag{17}
\]
The covariance is centered separately in each reference; no mixture covariance replaces it.

Here is an explicit summable dominator for the source derivatives, rather than just a pointwise bound on their summed values. Fix \(b'>b\), and put \(v_j=\langle W_{j,0}\rangle_j\). Inverse-temperature convexity for the positive translated pin, the original branch trial state, and (9) at \(\beta/2\) give uniformly on \(|h|\le b'/N\)
\[
\begin{aligned}
\left\langle H+\kappa W_{j,u(h)}\right\rangle_{\widehat\Gamma_j(h)}
&\le M_j,\\
M_j&:=\frac2\beta[\log Z(\beta/2)]_+
      +2E_j+4\kappa v_j+\frac{(b')^2}{\kappa},
\qquad \sum_jp_jM_j<\infty.
\end{aligned}
\tag{18}
\]
In deriving (18), use \(W_{j,u(h)}\le2W_{j,0}+2u(h)^2/N^2\). Therefore
\[
\begin{aligned}
\langle F^2\rangle_{\widehat\Gamma_j(h)}
&\le2\bigl(Nj+u(h)\bigr)^2
       +\frac{2N^2}{\kappa}M_j\\
&\le4N^2j^2+\frac{(b')^2N^2}{\kappa^2}
       +\frac{2N^2}{\kappa}M_j=:L_j,
\qquad \sum_jp_jL_j<\infty.
\end{aligned}
\tag{19}
\]
The common form domain follows from (8); the linear perturbation is infinitesimally form bounded. At fixed rank, the smaller-temperature heat trace and these finite moments justify the usual common-form Duhamel differentiation for each \(\widehat f_j\). Its first derivative is dominated by \(\beta\sqrt{L_j}\), and its nonnegative second derivative by \(\beta^2L_j\). Equation (10), the bounded source interval, and the label first moment also dominate the functions themselves. Thus termwise differentiation is valid through second order on the full band, including its endpoints by use of \(b'>b\), and
\[
\Psi'(h)=-\beta\sum_jp_j\langle F\rangle_{\widehat\Gamma_j(h)},
\qquad
0\le\Psi''(h)
=\beta^2\sum_jp_j\operatorname{Cov}_{\rm KM,\widehat\Gamma_j(h)}(F,F)
\le\frac{\beta^2N^2P_b}{\kappa}.
\tag{20}
\]
In particular the proved work scaling yields an \(O(N^{5/2})\) covariance bound. An \(O(N^2)\) bound would require additional information, for example an \(O(1)\) work bound in this argument.

## Finite step and normalized allowance

Let \(h_0,h_1\in[-b/N,b/N]\), \(\delta h=h_1-h_0\), and use fixed-label records \(\Pi_h=\bigoplus_jp_j\widehat\Gamma_j(h)\). The relative-entropy identity for the actual linear Hamiltonian in (15) is
\[
\begin{aligned}
D(\Pi_{h_0}\Vert\Pi_{h_1})
&=\sum_jp_jD(\widehat\Gamma_j(h_0)\Vert\widehat\Gamma_j(h_1))\\
&=\Psi(h_1)-\Psi(h_0)-\delta h\,\Psi'(h_0)\\
&=(\delta h)^2\int_0^1(1-t)\Psi''(h_0+t\delta h)\,dt\\
&\le\frac{\beta^2N^2P_b}{2\kappa}(\delta h)^2.
\end{aligned}
\tag{21}
\]
The same bound holds with \(h_0,h_1\) interchanged. The scalar in (15) is essential for the second line. The thermal label law of \(\Xi_{\kappa,u}\) in (12) and the fixed actual label law of \(\Pi_h\) in (21) are distinct.

For the adjacent-rank coefficient decrement, take
\[
c_N=\frac{3(N-2)}{N^2-1}\le\frac3N,
\qquad h_0=0,
\qquad h_1=-c_N,
\qquad d_{N-1}=N(N-2),
\qquad N\ge3.
\tag{22}
\]
Then \(b=3\) suffices, and (12), directly at either corresponding translated center, and (21) give the two separate allowances
\[
\begin{aligned}
D_{\rm rec}(\kappa,u(h_i))
&\le\ell_\kappa+\beta w_N+\beta\kappa B_3,
\qquad i=0,1,\\
D(\Pi_0\Vert\Pi_{-c_N}),\;
D(\Pi_{-c_N}\Vert\Pi_0)
&\le\frac{9\beta^2P_3}{2\kappa}.
\end{aligned}
\tag{23}
\]
Consequently, for fixed \(m,I,\kappa\),
\[
\boxed{
\frac{D_{\rm rec}(\kappa,u(h_i))}{d_{N-1}},\quad
\frac{D(\Pi_0\Vert\Pi_{-c_N})}{d_{N-1}},\quad
\frac{D(\Pi_{-c_N}\Vert\Pi_0)}{d_{N-1}}
=O_{m,I,\kappa}(N^{-3/2}),
}
\tag{24}
\]
and each nonnegative allowance is summable over \(N\ge3\). More generally this proof needs only \(\sum_{N\ge3}(1+w_N)/N^2<\infty\). The recorded input cost is counted in addition to the finite reference-source cost. They are separate estimates; no relative-entropy triangle inequality is asserted between them.

## Scope

The new instrument provides actual full-singlet states, finite branch and label entropies, positive translated pins, and a summable finite Yukawa source remainder at the physical coefficient. It does not by itself control the separate first-order heat change or complete the rank comparison. The nonproduct operator \(e^{itF}\) need not preserve individual corner-charge projectors or factor across a color cut, so the old Gram instrument's corner charge and entropy transport identities are not inherited automatically. Their replacement remains a separate problem.

An \(O(1)\) work estimate and an \(O(N^2)\) genuine-reference Yukawa covariance estimate remain open. The linked kinetic check proves a finite-width bridge to the initial Gibbs double-commutator form, but the needed sharper curvature estimate is not assumed here. No unpinned susceptibility bound, complete thermodynamic limit, or black-D0 coefficient follows from (24) alone.
