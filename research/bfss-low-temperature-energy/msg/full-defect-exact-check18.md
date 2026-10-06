# Exact full-defect source check

Lacia read the complete [assignment](full-defect-source-task18.md), [potential instrument](quartic-instrument18.md), and [label-dependent Gram source](label-gram-source-response18.md), together with the governing [entry](../ENTRY.md) and [problem](../input/problem.md). This note independently derives the exact-family source comparison for the new three-observable actual ensemble. The full potential pin remains global. The optional positive separation consists only of the established Gram and Yukawa separation forms.

The component instrument and source results are inputs. The argument below supplies the mixed scalar, the exact family's own pin moment, countable first differentiation, and a direct finite-source divergence in either orientation. It does not import the old actual branch or charge law.

## Fixed input

Fix the deleted rank \(k\ge1\), put \(n=N-k\ge2\), and write

\[
\begin{gathered}
x=n/N,\qquad g=\kappa_0/\sqrt N,\qquad \omega=N^{5/4},\qquad
a=k\frac{N^2}{N^2-4},\\
b=-\frac{k}{N}\left(1+\frac2{N^2-4}\right),\qquad
f=-(1-\sqrt x),\\
k\le a\le a_*:=9k/5,\qquad
|b|\le\frac{7k}{5N},\qquad |f|\le\frac{k}{N},\\
K= aNw(Q)+bV+fF,
\qquad w(C)=\frac12[(\operatorname{tr}C)^2-\operatorname{tr}(C^2)],
\qquad \mathsf LC=(\operatorname{tr}C)I-C.
\end{gathered}
\tag{1}
\]

Here \(K\) is the entire original multiplication defect in the assignment, with its prescribed signs. The self-adjoint map \(\mathsf L\) has norm eight, \(\langle\mathsf LC,C\rangle=2w(C)\), and \(|w(C)|\le4\|C\|^2\). Fix \(|\lambda|\le B\), choose \(B'>B\), and use the explicit tail

\[
N\ge N_0:=\left\lceil\max\left\{k+2,3,
\left(\frac{16B'a_*}{\kappa_0}\right)^2\right\}\right\rceil,
\qquad
\varepsilon_*:=\frac{4B'a}{gN}\le\frac14.
\tag{2}
\]

All masses are positive and fixed, and \(\beta\) ranges over a compact positive band. Let \((p_\xi,\sigma_\xi)\), \(\xi=(j,r,s)\), be the complete new instrument law, with \(C_j=j/N\), \(c_r=r/N\), \(v_s=s\omega\), and \(Y=F/N^2\). Its established inputs give

\[
\begin{gathered}
W:=\operatorname{Tr}H(\bar\rho-\rho)=O(\sqrt N),\qquad
H_L+\delta S\ge0,\qquad
\delta S=\sum_\xi p_\xi S(\sigma_\xi)-S(\rho),\\
\sum_\xi p_\xi\|C_j\|^2\le J_N:=2C_4+225/N^2,\qquad
\sum_\xi p_\xi c_r^2<\infty,\qquad
\sum_\xi p_\xi|v_s|<\infty,\\
\Lambda_j:=\|\mathsf LC_j\|^2,\qquad
\overline\Lambda:=\sum_\xi p_\xi\Lambda_j\le\Lambda_N:=64J_N.
\end{gathered}
\tag{3}
\]

The entropies and actual energy means here are finite. The three centered pointer-square means are at most \(225/2,5/2,5/2\) in their respective dimensionless units. Their mean biases are at most \(\sqrt{45}/(2N),1/(2N),\omega/2\). No second raw potential-label moment is assumed. All these statements concern the new actual law.

## Mixed affine completion

Define

\[
\begin{gathered}
q_\xi=\frac{a^2\Lambda_j}{g}
+\frac{N^2f^2}{\kappa_F}
+\frac{\omega^2b^2}{\kappa_V},\qquad
m_\xi=aNw(C_j)+N^2fc_r+bv_s,\\
\overline q=\sum_\xi p_\xi q_\xi
\le Q_N:=\frac{a^2\Lambda_N}{g}
+\frac{N^2f^2}{\kappa_F}
+\frac{\omega^2b^2}{\kappa_V}=O_k(\sqrt N),\\
C_j(\lambda)=C_j-\frac{\lambda a}{2gN}\mathsf LC_j,\qquad
c_r(\lambda)=c_r-\frac{\lambda f}{2\kappa_F},\qquad
v_s(\lambda)=v_s-\frac{\lambda b\omega^2}{2\kappa_V},\\
U_\xi(\lambda)=gN^2\|Q-C_j(\lambda)\|^2
+\kappa_FN^2(Y-c_r(\lambda))^2
+\frac{\kappa_V}{\omega^2}(V-v_s(\lambda))^2.
\end{gathered}
\tag{4}
\]

Choose \(\diamond\in\{\mathrm{pin},\mathrm{sep}\}\), let \(V^{\mathrm{pin}}=0\), and let \(V^{\mathrm{sep}}\) be the complete existing positive Gram–Yukawa separation excess, with every ambient square formed before physical restriction. Put

\[
\begin{gathered}
P_\xi^\diamond(\lambda)=U_\xi(\lambda)+V^\diamond,\qquad
B^\diamond=\sum_\xi p_\xi\langle V^\diamond\rangle_{\sigma_\xi},\\
B^{\mathrm{pin}}=0,\qquad
B^{\mathrm{sep}}\le16\kappa_0C_4\sqrt N+C_Y\kappa_FC_R,
\qquad C_Y=\frac{16}{9}\,213888,\\
G_\xi=aN[\langle\mathsf LC_j,Q\rangle-w(C_j)]+bV+fF,\\
K_{\xi,\mathrm{tan}}^\diamond(\lambda)
=H+U_\xi(0)+V^\diamond+\lambda G_\xi
=H+P_\xi^\diamond(\lambda)+s_\xi(\lambda)I,\\
s_\xi(\lambda)=\lambda m_\xi-\frac{\lambda^2q_\xi}{4}.
\end{gathered}
\tag{5}
\]

The single linear Gram term in the scalar is \(\lambda aNw(C_j)\). The Yukawa and potential scalars are \(\lambda N^2fc_r-\lambda^2N^2f^2/(4\kappa_F)\) and \(\lambda bv_s-\lambda^2b^2\omega^2/(4\kappa_V)\). The full potential pin has not been separated.

Every positive comparison form has domain
\(\mathcal D_N=\mathcal Q(H)\cap\mathcal Q(R^4)\cap\mathcal Q(V^2)\).
The Gram and Yukawa separation additions impose no further domain. Closedness, dense physical cores, compact resolvent, finite smaller-temperature heat traces, and faithfulness follow from the component positive-form constructions. In particular their Gibbs energy and pin moments are finite before any trial comparison is applied.

The Gram lattice deformation is \(T_\lambda=I-\lambda a\mathsf L/(2gN)\), with \(\|T_\lambda-I\|\le\varepsilon_*\). The other lattices undergo label-independent translations. Holding all translated centers fixed while varying \(\eta>0\), physical Golden–Thompson and positive form ordering give

\[
\begin{gathered}
\widehat Z_{\xi,\eta}^\diamond(\lambda)
=\operatorname{Tr}_{\mathrm{phys}}
e^{-\beta[H+\eta P_\xi^\diamond(\lambda)]},\qquad
0<\sum_\xi\widehat Z_{\xi,\eta}^\diamond(\lambda)
\le e^{\ell_{\eta,N}}Z,\\
\ell_{\eta,N}
=45\log\left(1+\sqrt{\frac{4\pi}{\beta\eta g}}\right)
+\log\left(1+\sqrt{\frac{\pi}{\beta\eta\kappa_F}}\right)
+\log\left(1+\sqrt{\frac{\pi}{\beta\eta\kappa_V}}\right)
=O(\log N).
\end{gathered}
\tag{6}
\]

The Gram factor follows by the termwise inequality \(\|q-T_\lambda j/N\|\ge\|NT_\lambda^{-1}q-j\|/(2N)\). There is no lattice Jacobian or exponentially weighted label scalar.

## Actual trial and comparison moment

Expansion of the three squares uses the label-dependent Gram Cauchy–Schwarz bound and the signed Yukawa and potential pointer biases. It gives

\[
\begin{gathered}
\overline U(\lambda)\le U_{B,N}:=
\frac{225}{2}g+\frac52(\kappa_F+\kappa_V)
+B\left[a\sqrt{225\Lambda_N/2}+\frac{N|f|}{2}
+\frac{|b|\omega}{2}\right]+\frac{B^2Q_N}{4},\\
A_{B,N}^\diamond:=U_{B,N}+B^\diamond=O_k(\sqrt N).
\end{gathered}
\tag{7}
\]

The potential cross term is \(O_k(N^{1/4})\), while its quadratic completion is \(O_k(\sqrt N)\). The Gram cross term is \(O_k(1)\). These different contributions are retained in (7).

Let \(\Gamma_{\xi,\eta}^\diamond(\lambda)\) be the normalized state with positive trace (6), abbreviate \(\Gamma_{\xi,1}^\diamond=\Gamma_{\xi,\mathrm{tan}}^\diamond\), and use the genuine positive tangent law
\(r_\xi^\diamond(\lambda)=\widehat Z_{\xi,1}^\diamond(\lambda)/\sum_\zeta\widehat Z_{\zeta,1}^\diamond(\lambda)\).
The complete record and the selected family's moment bounds are

\[
\begin{gathered}
\mathfrak D_{\mathrm{tan}}^\diamond(\lambda)
:=D(p\Vert r^\diamond(\lambda))
+\sum_\xi p_\xi D(\sigma_\xi\Vert\Gamma_{\xi,\mathrm{tan}}^\diamond(\lambda))\\
=\log\frac{\sum_\xi\widehat Z_{\xi,1}^\diamond(\lambda)}Z
+\beta[W+\overline U(\lambda)+B^\diamond]-H_L-\delta S
\le C_{B,N}^\diamond:=\ell_{1,N}+\beta[W+A_{B,N}^\diamond],\\
\sum_\xi p_\xi\langle P_\xi^\diamond(\lambda)\rangle_{\Gamma_{\xi,\eta}^\diamond(\lambda)}
\le\frac{2\ell_{\eta/2,N}}{\beta\eta}
+\frac{2W}{\eta}+2A_{B,N}^\diamond
\le\widetilde P_{B,N}^\diamond
:=\frac{4\ell_{1/4,N}}\beta+4W+2A_{B,N}^\diamond,
\qquad \frac12\le\eta\le\frac32.
\end{gathered}
\tag{8}
\]

For the second statement apply the Gibbs inequality between strengths \(\eta\) and \(\eta/2\), the actual branch trial, and the countable log-sum inequality. The term \(-2(H_L+\delta S)/(\beta\eta)\) is nonpositive. All logarithms are absolutely summable: actual branch trials bound them below, positive ordering bounds them above, and the actual pin and energy means are finite. These statements concern each selected family itself.

## Exact form and heat replacement

Define the exact family by

\[
\begin{gathered}
K_{\xi,\mathrm{ex}}^\diamond(\lambda)
=H+U_\xi(0)+V^\diamond+\lambda K
=K_{\xi,\mathrm{tan}}^\diamond(\lambda)+R_j(\lambda),\\
R_j(\lambda)=\lambda aNw(Q-C_j),\qquad
\varepsilon_\lambda=\frac{4|\lambda|a}{gN},\qquad
|R_j(\lambda)|\le\varepsilon_\lambda U_{G,\xi}(0),\\
D_{G,j}(\lambda)=\frac{\lambda^2a^2\Lambda_j}{4g},\qquad
U_{G,\xi}(0)\le2U_{G,\xi}(\lambda)+2D_{G,j}(\lambda),\\
\sum_\xi p_\xi\langle|R_j(\lambda)|\rangle_{\sigma_\xi}
\le\frac{450|\lambda|a}{N}.
\end{gathered}
\tag{9}
\]

Put \(r_\lambda=2\varepsilon_\lambda\), \(d_j(\lambda)=2\varepsilon_\lambda D_{G,j}(\lambda)\), and \(h_{\xi,\mathrm{ex}}^\diamond=K_{\xi,\mathrm{ex}}^\diamond-s_\xi I\). The physical form sandwich is

\[
\begin{gathered}
H+(1-r_\lambda)P_\xi^\diamond(\lambda)-d_j(\lambda)
\le h_{\xi,\mathrm{ex}}^\diamond(\lambda)
\le H+(1+r_\lambda)P_\xi^\diamond(\lambda)+d_j(\lambda),\\
1-r_\lambda\ge\frac12,\qquad
\overline d(\lambda):=\sum_\xi p_\xi d_j(\lambda)
=\frac{2|\lambda|^3a^3\overline\Lambda}{\kappa_0^2}=O_k(1).
\end{gathered}
\tag{10}
\]

This proves a genuine lower-bounded closed exact form on \(\mathcal D_N\), including negative \(\lambda\). It has compact resolvent and a faithful normalized Gibbs state \(\Gamma_{\xi,\mathrm{ex}}^\diamond(\lambda)\). Its Gibbs energy and pin moments are individually finite by the lower sandwich and the heat trace at smaller inverse temperature.

Write \(f_{\xi,\mathrm{ex}}^\diamond=\log\operatorname{Tr}e^{-\beta K_{\xi,\mathrm{ex}}^\diamond}\) and \(f_{\xi,\mathrm{tan}}^\diamond=\log\widehat Z_{\xi,1}^\diamond-\beta s_\xi\). Heat ordering and positive-strength convexity, followed by (8), prove

\[
\begin{gathered}
|f_{\xi,\mathrm{ex}}^\diamond-f_{\xi,\mathrm{tan}}^\diamond|
\le\beta r_\lambda
\langle P_\xi^\diamond(\lambda)\rangle_{\Gamma_{\xi,1-r_\lambda}^\diamond(\lambda)}
+\beta d_j(\lambda),\\
\sum_\xi p_\xi|f_{\xi,\mathrm{ex}}^\diamond-f_{\xi,\mathrm{tan}}^\diamond|
\le E_{B,N}^\diamond(\lambda)
:=\beta r_\lambda\widetilde P_{B,N}^\diamond+\beta\overline d(\lambda)
=O_k(1).
\end{gathered}
\tag{11}
\]

Indeed \(r_\lambda=O_k(N^{-1/2})\) and \(\widetilde P_{B,N}^\diamond=O_k(\sqrt N)\). The full scalar is present in both logarithms. The label-dependent scalar \(d_j\) is averaged outside the heat sum; no unrestricted exact-source heat sum is normalized.

## Exact-family pin moment

Set \(\theta_\lambda=(1-r_\lambda)/2\in[1/4,1/2]\). Subtraction of \(\theta_\lambda P_\xi^\diamond(\lambda)\) from \(h_{\xi,\mathrm{ex}}^\diamond\) leaves a form bounded below by \(H+\theta_\lambda P_\xi^\diamond(\lambda)-d_j\). Applying Gibbs variation to this subtraction gives

\[
\begin{aligned}
\beta\theta_\lambda
\langle P_\xi^\diamond(\lambda)\rangle_{\Gamma_{\xi,\mathrm{ex}}^\diamond(\lambda)}
&\le\log\operatorname{Tr}
e^{-\beta[h_{\xi,\mathrm{ex}}^\diamond-\theta_\lambda P_\xi^\diamond(\lambda)]}
-\log\operatorname{Tr}e^{-\beta h_{\xi,\mathrm{ex}}^\diamond}\\
&\le\log\widehat Z_{\xi,\theta_\lambda}^\diamond+\beta d_j
-S(\sigma_\xi)
+\beta\langle H+P_\xi^\diamond(\lambda)+R_j(\lambda)\rangle_{\sigma_\xi}.
\end{aligned}
\tag{12}
\]

The actual trial, countable log-sum inequality, and \(H_L+\delta S\ge0\) yield the exact family's own bound

\[
\begin{gathered}
\sum_\xi p_\xi\langle P_\xi^\diamond(\lambda)\rangle_{\Gamma_{\xi,\mathrm{ex}}^\diamond(\lambda)}
\le P_{B,N}^{\diamond,\mathrm{ex}},\\
P_{B,N}^{\diamond,\mathrm{ex}}
:=4\left[
\frac{\ell_{1/4,N}}\beta+W+A_{B,N}^\diamond
+\frac{2B^3a^3\Lambda_N}{\kappa_0^2}+\frac{450Ba}{N}
\right]=O_k(\sqrt N).
\end{gathered}
\tag{13}
\]

This is not a transferred tangent-state moment. The entire selected positive pin, including the full potential pin, appears on the left.

## Countable exact derivative

Here are explicit dominators on \(|\lambda|\le B'\). Set

\[
\begin{gathered}
E_\xi=\langle H\rangle_{\sigma_\xi},\quad
U_\xi^0=\langle U_\xi(0)\rangle_{\sigma_\xi},\quad
v_\xi^\diamond=\langle V^\diamond\rangle_{\sigma_\xi},\quad
u_{G,\xi}^0=\langle U_{G,\xi}(0)\rangle_{\sigma_\xi},\\
D_\xi^*=(B')^2q_\xi/4,\qquad
D_{G,j}^*=(B')^2a^2\Lambda_j/(4g),\qquad
d_j^*=2\varepsilon_*D_{G,j}^*,\\
M_{E,\xi}:=\frac2\beta[\log Z(\beta/2)]_+
+2E_\xi+4U_\xi^0+2v_\xi^\diamond
+4D_\xi^*+2d_j^*+2\varepsilon_*u_{G,\xi}^0,\qquad
M_\xi:=2M_{E,\xi}.
\end{gathered}
\tag{14}
\]

To derive this bound, use
\(\langle P_\xi^\diamond(\lambda)\rangle_{\sigma_\xi}\le2U_\xi^0+v_\xi^\diamond+2D_\xi^*\)
and \(|\langle R_j(\lambda)\rangle_{\sigma_\xi}|\le\varepsilon_*u_{G,\xi}^0\).
The lower sandwich gives
\(h_{\xi,\mathrm{ex}}^\diamond\ge H+P_\xi^\diamond/2-d_j^*\), so
\(\log Z_{h_{\xi,\mathrm{ex}}}(\beta/2)\le\log Z(\beta/2)+\beta d_j^*/2\).
Temperature convexity at \(\beta/2,\beta\), and the actual trial at \(\beta\), then give

\[
\begin{gathered}
\left\langle H+\frac12P_\xi^\diamond(\lambda)
\right\rangle_{\Gamma_{\xi,\mathrm{ex}}^\diamond(\lambda)}
\le M_{E,\xi},\qquad
\langle P_\xi^\diamond(\lambda)\rangle_{\Gamma_{\xi,\mathrm{ex}}^\diamond(\lambda)}
\le M_\xi,\\
\sum_\xi p_\xi M_\xi<\infty.
\end{gathered}
\tag{15}
\]

These are fixed-rank dominators, not the rank-scale moment bound (13). Every summand of (14) has a finite actual mean. In particular its centered potential term is \(U_\xi^0\), not \(v_s^2\). The first inequality also makes the reference entropies integrable by the smaller-temperature heat bound for \(H\).

For the centered mixed insertion put

\[
\begin{gathered}
B_\xi(\lambda)=aN\langle\mathsf LC_j,Q-C_j(\lambda)\rangle
+fN^2(Y-c_r(\lambda))+b(V-v_s(\lambda)),\\
B_\xi(\lambda)^2\le q_\xi U_\xi(\lambda),\qquad
G_\xi=m_\xi-\lambda q_\xi/2+B_\xi(\lambda),\\
T_j:=aNw(Q-C_j),\qquad K=G_\xi+T_j,\qquad
|T_j|\le\frac{8a}{gN}
\left[P_\xi^\diamond(\lambda)+D_{G,j}(\lambda)\right].
\end{gathered}
\tag{16}
\]

The square inequality is weighted Cauchy–Schwarz in the joint spectral calculus of the three commuting multiplication observables. It does not require the separated pin to commute with them. Equations (15)–(16) give the summable first-moment dominator

\[
\begin{gathered}
\langle|K|\rangle_{\Gamma_{\xi,\mathrm{ex}}^\diamond(\lambda)}
\le J_\xi:=4aN\|C_j\|^2+N^2|f||c_r|+|b||v_s|
+\frac{B'}2q_\xi+\sqrt{q_\xi M_\xi}
+\frac{8a}{gN}(M_\xi+D_{G,j}^*),\\
\sum_\xi p_\xi\sqrt{q_\xi M_\xi}
\le\sqrt{\overline q\sum_\xi p_\xi M_\xi}<\infty,
\qquad \sum_\xi p_\xi J_\xi<\infty.
\end{gathered}
\tag{17}
\]

Only \(\sum p_\xi|v_s|\), the second Gram-center moment, and the first Yukawa-center moment are used. The latter follows from its established second moment. Neither \(\sum p_\xi q_\xi M_\xi\), a fourth Gram-label moment, nor a second potential-label moment is needed.

For each fixed label, the exact source is an analytic common-domain form family on \(\mathcal D_N\). The affine tangent insertions are infinitesimally form bounded by their squared pins; the additional quartic form is controlled by (9), with \(\varepsilon_*\le1/4\). Thus local form norms remain equivalent after a label-dependent scalar shift. This is a form-domain statement, not an assertion of a common operator domain.

One can verify the per-label heat derivative directly using finite spectral clusters. After a positive scalar shift, local form comparisons bound eigenvalue heat difference quotients by fixed-label constants times \(\mu e^{-c\beta\mu}\), with \(c>1/2\) on a sufficiently small parameter neighborhood. The smaller-temperature heat trace makes these tails summable. Differentiation of the finite cluster traces and passage through the controlled tails yield the continuous Gibbs first derivative, including eigenvalue crossings. These fixed-label constants are not averaged; (17) is the separate countable dominator.

The function values also have a uniform summable dominator. The lower sandwich gives the upper bound below; the actual branch trial gives the lower bound:

\[
\begin{gathered}
-\beta\left[E_\xi+U_\xi^0+v_\xi^\diamond
+B'\langle|K|\rangle_{\sigma_\xi}\right]
\le f_{\xi,\mathrm{ex}}^\diamond(\lambda)
\le\log Z-\beta s_\xi(\lambda)+\beta d_j^*,\\
|s_\xi(\lambda)|\le B'|m_\xi|+(B')^2q_\xi/4,\qquad
\sum_\xi p_\xi\langle|K|\rangle_{\sigma_\xi}<\infty,\\
\Theta^\diamond(\lambda):=\sum_\xi p_\xi f_{\xi,\mathrm{ex}}^\diamond(\lambda)
\in C^1([-B,B]),\qquad
(\Theta^\diamond)'(\lambda)
=-\beta\sum_\xi p_\xi\langle K\rangle_{\Gamma_{\xi,\mathrm{ex}}^\diamond(\lambda)}.
\end{gathered}
\tag{18}
\]

The actual absolute \(K\)-mean is finite from the preserved \(R^4,V,|F|\) moments. Band endpoints are restrictions from \((-B',B')\). No countable second derivative is asserted.

## Direct exact source step

Define the fixed-law exact record \(\mathcal E_\lambda^\diamond=\bigoplus_\xi p_\xi\Gamma_{\xi,\mathrm{ex}}^\diamond(\lambda)\). In its own reference family, (13) and (16) imply

\[
\begin{gathered}
\sum_\xi p_\xi\langle K\rangle_{\Gamma_{\xi,\mathrm{ex}}^\diamond(\lambda)}
=\overline m-\lambda\overline q/2+e_{\mathrm{ex}}(\lambda)+t_{\mathrm{ex}}(\lambda),\\
e_{\mathrm{ex}}(\lambda)=\sum_\xi p_\xi
\langle B_\xi(\lambda)\rangle_{\Gamma_{\xi,\mathrm{ex}}^\diamond(\lambda)},\qquad
|e_{\mathrm{ex}}(\lambda)|
\le\sqrt{\overline q P_{B,N}^{\diamond,\mathrm{ex}}},\\
t_{\mathrm{ex}}(\lambda)=\sum_\xi p_\xi
\langle T_j\rangle_{\Gamma_{\xi,\mathrm{ex}}^\diamond(\lambda)},\qquad
|t_{\mathrm{ex}}(\lambda)|
\le R_{B,N}^\diamond:=\frac{8a}{gN}
\left[P_{B,N}^{\diamond,\mathrm{ex}}+\frac{B^2a^2\Lambda_N}{4g}\right]
=O_k(1).
\end{gathered}
\tag{19}
\]

The remainder bound has no division by \(\lambda\), so it holds also at zero. For \(\lambda_t=\lambda_0+t\Delta\lambda\) in the band, the exact affine-family Gibbs identity and (18) now give

\[
\begin{aligned}
D(\mathcal E_{\lambda_0}^\diamond\Vert\mathcal E_{\lambda_1}^\diamond)
&=\Theta^\diamond(\lambda_1)-\Theta^\diamond(\lambda_0)
-\Delta\lambda(\Theta^\diamond)'(\lambda_0)\\
&=\frac{\beta(\Delta\lambda)^2\overline q}{4}
+\beta\Delta\lambda\int_0^1
[e_{\mathrm{ex}}(\lambda_0)-e_{\mathrm{ex}}(\lambda_t)
+t_{\mathrm{ex}}(\lambda_0)-t_{\mathrm{ex}}(\lambda_t)]\,dt\\
&\le\frac{\beta(\Delta\lambda)^2\overline q}{4}
+2\beta|\Delta\lambda|\sqrt{\overline qP_{B,N}^{\diamond,\mathrm{ex}}}
+2\beta|\Delta\lambda|R_{B,N}^\diamond
=O_k(\sqrt N).
\end{aligned}
\tag{20}
\]

The same upper bound follows on the reversed segment. Absolute integrability is supplied by (17)–(18), before summing the individual finite Gibbs identities. This is a direct comparison inside the exact family; no tangent-to-exact triangle or moment transfer is used. In the assignment's notation \(\overline A_\Delta=(\Delta\lambda)^2\overline q\).

## Selected record and physical pressure

Keep the positive tangent law \(r^\diamond(\lambda)\) from (8), and replace only its normalized Gibbs blocks by the exact ones. The finite selected record identity is

\[
\begin{aligned}
\mathfrak D_{\mathrm{ex}}^\diamond(\lambda)
&:=D(p\Vert r^\diamond(\lambda))
+\sum_\xi p_\xi D(\sigma_\xi\Vert\Gamma_{\xi,\mathrm{ex}}^\diamond(\lambda))\\
&=\mathfrak D_{\mathrm{tan}}^\diamond(\lambda)
+\beta\sum_\xi p_\xi\langle R_j(\lambda)\rangle_{\sigma_\xi}
+\sum_\xi p_\xi[f_{\xi,\mathrm{ex}}^\diamond(\lambda)
-f_{\xi,\mathrm{tan}}^\diamond(\lambda)]\\
&\le C_{B,N}^{\diamond,\mathrm{ex}}(\lambda)
:=C_{B,N}^\diamond+\frac{450\beta|\lambda|a}{N}
+E_{B,N}^\diamond(\lambda)=O_k(\sqrt N).
\end{aligned}
\tag{21}
\]

Every relative entropy is nonnegative. The heat replacement (11), actual remainder (9), and finite tangent record establish all terms as finite before subtraction. This selected law remains the positive tangent law for either sign of the source; it is not obtained by normalizing exact-source heat traces.

Let \(A^\diamond(\lambda)=\sum_\xi p_\xi D(\sigma_\xi\Vert\Gamma_{\xi,\mathrm{ex}}^\diamond(\lambda))\). Affinity in the complete original \(K\), and preservation of \(w(Q),V,F\) in the new ensemble, prove

\[
\begin{gathered}
\Theta^\diamond(\lambda_1)-\Theta^\diamond(\lambda_0)
=-\beta\Delta\lambda\langle K\rangle_\rho
+A^\diamond(\lambda_1)-A^\diamond(\lambda_0),\\
0\le A^\diamond(\lambda)\le C_{B,N}^{\diamond,\mathrm{ex}}(\lambda),\\
-C_{B,N}^{\diamond,\mathrm{ex}}(\lambda_0)
\le A^\diamond(\lambda_1)-A^\diamond(\lambda_0)
\le C_{B,N}^{\diamond,\mathrm{ex}}(\lambda_1),\\
|A^\diamond(\lambda_1)-A^\diamond(\lambda_0)|
\le\max_{i=0,1}C_{B,N}^{\diamond,\mathrm{ex}}(\lambda_i)
=O_k(\sqrt N).
\end{gathered}
\tag{22}
\]

There is no pointer approximation to the first-order term in (22). It contains the original physical rank defect in full, with its potential and Yukawa signs. The endpoint budgets enter through their maximum, not their sum.

For fixed deletion, \(1/(n^2-1)\le(k+2)^2/(3N^2)\). Thus the complete selected record, direct exact-source divergence, and input-centered heat remainder have separate summable \(O_k(N^{-3/2})\) allowances on the tail. The weighted tangent-to-exact heat replacement has the smaller \(O_k(N^{-2})\) normalization. The finite prefix is outside the deformed-lattice statement.

The global potential pin remains part of the selected full-rank reference. No canonical corner potential pin, reference factorization, charge-law preservation, or cancellation of the first-order heat increment is inferred. The fresh actual rank interface and the complete leading charged, carrier, boundary modular, interaction, and overlap combination require their own statements.

## Independent check

Lacia fully read all twenty-seven equations and the complete proof of the [assembled full-defect source](full-defect-source18.md). Its affine scalar, selected positive label law, scaled-family moment, exact-family moment, countable first derivative, direct divergence, original-input pressure identity, and explicit rank constants pass. The added positive-shift energy argument in its equation (23) gives finite averaged reference energy and entropy before the cross-source Gibbs identities. Its function-value argument correctly uses mean preservation by the forgotten complete instrument, rather than by an individual conditioned branch.

An independent secondary reviewer read this entire twenty-two-equation check and the entire twenty-seven-equation assembled source, including all proof prose, and passed both. In particular the two copies of \(d_j^*\) in (14) arise separately from the smaller-temperature heat bound and the lower form sandwich. The source author also fully read and passed this check. Mathematical delimiters, environments, consecutive equation tags, local links, control characters, and whitespace passed the final scoped validation. No old source, canonical record, status, journal, or commit was changed by this check.
