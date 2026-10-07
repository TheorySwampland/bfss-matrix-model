# Balanced potential pin

A fixed split weight and an offset formed from the actual measurement labels give a positive potential-pin separation with mean cost \(O_k(\sqrt N)\). The already proved original-Gibbs corner variance of order \(N^3\) is sufficient. The separated full physical reference has its own complete record and pin-moment bound, and the canonical corner reference can contain Gram, Yukawa, and potential pins with a summable normalized allowance.

The complementary potential observable still contains mixed interactions. This result does not factor the physical heat trace, improve the Haar variance, or bound the leading expression in the rank comparison.

Lacia read the complete [entry](../ENTRY.md), [problem](../input/problem.md), [task](../msg/balanced-potential-pin-task19.md), [complete defect comparison](complete-defect-rank-comparison.md), [potential instrument](quartic-potential-instrument.md), [corner variance theorem](quartic-corner-variance.md), and [actual mixed moment proof](../msg/quartic-corner-moment18.md). Those sources remain unchanged. This note proves the additional separation and checks its use in their physical form, source, and corner arguments.

## Setting and actual law

Fix \(m>0\), \(I=[\beta_-,\beta_+]\Subset(0,\infty)\), \(k\ge1\), positive \(\kappa_0,\kappa_F,\kappa_V\), \(0<\vartheta<1\), and \(b'>b\ge0\). Constants may depend on these fixed parameters. Set

\[
\begin{gathered}
n=N-k\ge2,\quad d=N^2-1,\quad d_n=n^2-1,\quad
x=n/N,\quad \alpha=d_n/d,\quad a_F=\alpha x,\quad \chi=\alpha/x^2,\\
H=H_{N,m}=T+V+F+M,\quad
Q_{IJ}=N^{-1}\operatorname{Tr}(X_IX_J),\quad Y=F/N^2,\quad
R^2=\sum_I\operatorname{Tr}X_I^2,\\
w(C)=\tfrac12[(\operatorname{tr}C)^2-\operatorname{tr}(C^2)],
\quad \mathsf LC=(\operatorname{tr}C)I-C,\quad
g=\kappa_0N^{-1/2},\quad w_N=N^{5/4}.
\end{gathered}
\tag{1}
\]

The polynomial \(w(C)\) and the raw measurement width \(w_N\) are distinct. Frobenius coordinates on \(\operatorname{Sym}_9\) have dimension 45; \(\|\mathsf L\|=8\) and \(|w(C)|\le4\|C\|^2\).

Use exactly the actual triple instrument of the potential theorem:

\[
\begin{gathered}
K_y=(2\pi/N^2)^{-45/4}e^{-N^2\|Q-y\|^2/4},\quad
g_z=(2\pi N^2)^{-1/4}e^{-(F-z)^2/(4N^2)},\quad
a_v=(2\pi w_N^2)^{-1/4}e^{-(V-v)^2/(4w_N^2)},\\
L_{y,z,v}=K_yg_za_v,\qquad
\mathcal B_j=N^{-1}(j+[-1/2,1/2)^{45}),\\
\mathcal I_r=N(r+[-1/2,1/2)),\qquad
\mathcal J_s=w_N(s+[-1/2,1/2)),\\
p_\xi\sigma_\xi=
\int_{\mathcal B_j\times\mathcal I_r\times\mathcal J_s}
L_{y,z,v}\rho L_{y,z,v}\,dy\,dz\,dv,\quad
\xi=(j,r,s),\quad
C_j=j/N,\quad c_r=r/N,\quad v_s=sw_N .
\end{gathered}
\tag{2}
\]

All bins are included and only positive-probability branches are normalized. Each branch is even and belongs to the complete physical singlet space. Adding a reference pin below does not perform another measurement or change \(p_\xi,\sigma_\xi\). Write \(\overline f=\sum_\xi p_\xi\langle f_\xi\rangle_{\sigma_\xi}\).

The complete forgotten channel preserves every nonnegative scalar multiplication expectation. This assertion also makes sense for a fixed-corner scalar multiplier by integrating its nonnegative form on physical vectors. The established inputs therefore give

\[
\begin{gathered}
\langle R^4\rangle_\rho\le C_4N^2,\qquad
\langle R^8\rangle_\rho\le C_8N^4,\qquad
\langle V^2\rangle_\rho\le C_{V,2}N^4,\\
\overline{N^2\|Q-C_j\|^2}\le225/2,\qquad
\overline{N^2(Y-c_r)^2}\le5/2,\qquad
\overline{(V-v_s)^2}\le\tfrac52w_N^2,\\
0\le W=\operatorname{Tr}H(\bar\rho-\rho)=O(\sqrt N),\qquad
H_L=H(p)=O(\log N),\qquad
-H_L\le\delta S:=\sum p_\xi S(\sigma_\xi)-S(\rho)\le\beta W .
\end{gathered}
\tag{3}
\]

These are original-state and actual-law statements. They are not moments transferred from a different pinned Gibbs family.

## Corner mean and pointer error

Fix an undilated rank-\(n\) corner projector \(P_0\), and put
\(V_A=(N/4)\sum_{I,J}\|[P_0X_IP_0,P_0X_JP_0]\|_{\mathrm{HS}}^2\).
Haar averaging its orientation gives

\[
\begin{gathered}
\mu_V(X):=\mathbb E_PV_A(P)=a_VV+b_Vw(Q),\\
a_V=\alpha x\left[x-\frac{2(1-x)}{N^2-4}\right],
\qquad b_V=\frac{\alpha x(1-x)N^4}{N^2-4},\\
0\le a_V\le1,\qquad 0\le b_V\le\frac95kN,\qquad
\mathcal V_V(X):=\mathbb E_P(V_A(P)-\mu_V)^2,\qquad
\langle\mathcal V_V\rangle_\rho\le C_{\mathrm{var}}N^3.
\end{gathered}
\tag{4}
\]

The mean follows by inserting \(W_N=N^4w(Q)/(N^2-4)-2V/(N^2-4)\) into the exact corner coupling flow. The elementary coefficient bounds hold for \(N\ge k+2\ge3\). The last bound is the proved variance theorem, at its existing order.

Conditional on the commuting measured observables, the Gram pointer is \(y=Q+G/N\), with standard \(G\in\mathbb R^{45}\). The other two pointers have independent Gaussian noises. Rounding \(y\) to its bin center gives \(D_j=C_j-Q=(G+r)/N\), where \(r\) may depend on the pointer and \(\|r\|\le\sqrt{45}/2\). Therefore the actual joint law obeys the conditional bounds

\[
\begin{gathered}
\mathbb E(\|D_j\|^2\mid Q)\le\frac{225}{2N^2},\\
\mathbb E(\|D_j\|^4\mid Q)
\le\frac{8[45\cdot47+45^2/16]}{N^4}
=\frac{35865}{2N^4},\\
w(Q+D_j)-w(Q)=\langle\mathsf LQ,D_j\rangle+w(D_j).
\end{gathered}
\tag{5}
\]

Here \(\mathbb E\|G\|^2=45\), \(\mathbb E\|G\|^4=45\cdot47\), and \((a+b)^4\le8(a^4+b^4)\). No independence of \(D_j\) and \(Q\) is asserted. Conditioning first and using \(\|Q\|^2\le R^4/N^2\) proves

\[
\begin{gathered}
|w(Q+D_j)-w(Q)|^2
\le128\|Q\|^2\|D_j\|^2+32\|D_j\|^4,\\
\boxed{\quad
\overline{|w(Q)-w(C_j)|^2}\le
\mathcal D_N:=\frac{14400C_4}{N^2}+\frac{573840}{N^4}.
\quad}\\
\mathbb E_p\|C_j\|^4
\le8C_8+\frac{143460}{N^4}=O(1),\qquad
\mathbb E_pw(C_j)^2\le16\mathbb E_p\|C_j\|^4=O(1).
\end{gathered}
\tag{6}
\]

The fourth-center bound uses \(\|Q\|^4\le R^8/N^4\). Completeness of the other two pointers means that (5)–(6) are statements about the full triple law (2), even though their integrands do not depend on every label.

Similarly \(v_s=V+w_N(G'+r')\), with \(|r'|\le1/2\), gives a useful second raw-center moment:

\[
\begin{gathered}
\mathbb E_pv_s^2\le2\langle V^2\rangle_\rho+5w_N^2=O(N^4),\\
m_\xi:=a_Vv_s+b_Vw(C_j),\qquad
\mathbb E_pm_\xi^2
\le2a_V^2\mathbb E_pv_s^2+2b_V^2\mathbb E_pw(C_j)^2
=O_k(N^4).
\end{gathered}
\tag{7}
\]

These stronger center moments follow from the new mixed moment theorem. They are not retroactively assumed in the older first-moment-only instrument proof.

## Positive balanced split

Define a label-dependent but source-independent offset and excess by

\[
d_\xi^{\mathrm{split}}=m_\xi-\vartheta v_s,\qquad
E_\xi=\frac{\kappa_V}{\vartheta(1-\vartheta)w_N^2}
(V_A-\vartheta V-d_\xi^{\mathrm{split}})^2 .
\tag{8}
\]

Every square in this note is formed as an ambient multiplication form before restriction to physical vectors. For any real translated center \(v_s(\lambda)\), direct completion of the two scalar squares gives the exact identity

\[
\boxed{\begin{aligned}
\frac{\kappa_V}{w_N^2}(V-v_s(\lambda))^2+E_\xi
={}&\frac{\kappa_V}{\vartheta w_N^2}
[V_A-\vartheta v_s(\lambda)-d_\xi^{\mathrm{split}}]^2\\
&+\frac{\kappa_V}{(1-\vartheta)w_N^2}
[V-V_A-(1-\vartheta)v_s(\lambda)+d_\xi^{\mathrm{split}}]^2 .
\end{aligned}}
\tag{9}
\]

For example, write \(z=V-v_s(\lambda)\) and
\(a=V_A-\vartheta v_s(\lambda)-d_\xi^{\mathrm{split}}\).
Then \(a+(z-a)=z\) and \(a-\vartheta z=V_A-\vartheta V-d_\xi^{\mathrm{split}}\); the identity is \(a^2/\vartheta+(z-a)^2/(1-\vartheta)=z^2+(a-\vartheta z)^2/[\vartheta(1-\vartheta)]\). It remains exact after physical form restriction.

For a physical spinor, its fermion norm density is gauge invariant. Consequently the restriction of \(E_\xi\) is its Haar average, namely multiplication by

\[
\boxed{\quad
E_{\xi,\mathrm{phys}}(X)=
\frac{\kappa_V}{\vartheta(1-\vartheta)w_N^2}
\left\{\mathcal V_V(X)+
\left[(a_V-\vartheta)(V-v_s)+b_V(w(Q)-w(C_j))\right]^2\right\}.
\quad}
\tag{10}
\]

This is the average of the square, not the square of the averaged \(V_A\). The cross term with \(V_A-\mu_V\) vanishes on each physical branch because all remaining factors, including its fixed label centers, are invariant. Preservation of the scalar multiplication moment \(\mathcal V_V\), followed by (3) and (6), proves

\[
\boxed{\quad
\overline E:=\sum_\xi p_\xi\langle E_\xi\rangle_{\sigma_\xi}
\le\frac{\kappa_V}{\vartheta(1-\vartheta)}
\left[
\frac{C_{\mathrm{var}}N^3}{w_N^2}
+5(a_V-\vartheta)^2+\frac{2b_V^2\mathcal D_N}{w_N^2}
\right]
=O_k(\sqrt N).
\quad}
\tag{11}
\]

The rank-independent split weight is essential to this estimate. The coefficient \(\vartheta(1-\vartheta)\) is a fixed positive number. No improved variance of order \(N^2\) is used.

## Physical form domain

Let \(D_{GF}\) denote the positive Gram–Yukawa separation excess from the complete defect theorem. On the physical Hilbert space, the new positive reference forms have the common domain

\[
\boxed{\quad
\mathcal D_N^{\mathrm{bal}}
=\mathcal Q_{\mathrm{phys}}(H)
\cap\mathcal Q(R^4)\cap\mathcal Q(V^2)\cap\mathcal Q(V_A^2).
\quad}
\tag{12}
\]

The final term means integrability of the ambient multiplier \(V_A^2\) on a physical vector. It is not the square of the compressed operator. Indeed, the global potential square and (8) have finite form values exactly when both \(V^2\) and \(V_A^2\) do. Their linear change of variables is invertible, and all translated centers are finite at a fixed label. The equivalent split pair (9) has the same domain. Positive Gram strength gives the \(R^4\) domain, while the Yukawa and Gram–Yukawa excess impose no additional domain beyond the stated intersection.

Each multiplication operator restricted to the physical input space is closed as a map into the ambient Hilbert space, even if its output is not physical. Its squared norm is therefore a closed nonnegative form. Together with the closed nonnegative physical \(H\) form, the positive sum is closed on (12). Smooth compactly supported physical vectors are dense there: invariant radial cutoffs first remove infinity in every indicated form norm; on a fixed ball all polynomial multipliers are bounded, so local smoothing followed by gauge averaging gives the physical approximation. The ball remains invariant under that averaging.

The domain is independent of labels, source translations, and fixed positive pin strengths. The original moments suffice for all actual trials: \(V_A\le NR^4/2\), hence \(V_A^2\le N^2R^8/4\), and the forgotten channel preserves \(R^8,V^2\). Tonelli gives finite \(V_A^2,V^2\) on every occupied branch. More sharply, its mean pin cost is (11), rather than this coarse eighth-radius bound. Full \(V^2\) alone is never used to control \(V_A^2\); compressed commuting matrices need not commute.

## Source and complete record

Use the full defect source and the unshifted label centers of the complete comparison:

\[
\begin{gathered}
c_G=\frac{kN^2}{N^2-4},\qquad
c_V=-\frac{k}{N}\left(1+\frac2{N^2-4}\right),\qquad
c_F=-(1-\sqrt x),\\
K=c_GNw(Q)+c_VV+c_FF,\qquad
G_\xi=c_GN[\langle\mathsf LC_j,Q\rangle-w(C_j)]+c_VV+c_FF,\\
C_j(\lambda)=\left(I-\frac{\lambda c_G}{2gN}\mathsf L\right)C_j,\quad
c_r(\lambda)=c_r-\frac{\lambda c_F}{2\kappa_F},\quad
v_s(\lambda)=v_s-\frac{\lambda c_Vw_N^2}{2\kappa_V},\\
U_\xi(\lambda)=gN^2\|Q-C_j(\lambda)\|^2
+\kappa_FN^2(Y-c_r(\lambda))^2
+\frac{\kappa_V}{w_N^2}(V-v_s(\lambda))^2 .
\end{gathered}
\tag{13}
\]

The offset in (8) continues to use \(C_j,v_s\), not their translated values. In particular \(E_\xi\) has no source derivative. For \(|\lambda|\le b'\), restrict to the same finite-rank tail as the complete theorem:
\(N\ge\lceil\max\{k+2,(144b'k/(5\kappa_0))^2\}\rceil\).
It ensures \(\varepsilon_\lambda:=4|\lambda|c_G/(gN)\le1/4\).

Write

\[
\begin{gathered}
D_{GF}=\frac{gN^2}{\alpha(1-\alpha)}\|Q_A-\alpha Q\|^2
+\frac{\kappa_F}{N^2a_F(1-a_F)}(F_A-a_FF)^2,\\
P_\xi(\lambda)=U_\xi(\lambda)+D_{GF}+E_\xi,\qquad
B=\overline{D_{GF}}+\overline E=O_k(\sqrt N),\\
\Lambda_j=\|\mathsf LC_j\|^2,\quad
A_\xi=\frac{c_G^2\Lambda_j}{g}+\frac{N^2c_F^2}{\kappa_F}
+\frac{w_N^2c_V^2}{\kappa_V},\\
q_\xi^0=c_GNw(C_j)+c_FN^2c_r+c_Vv_s,\quad
s_\xi(\lambda)=\lambda q_\xi^0-\lambda^2A_\xi/4,\\
H_{\xi,\mathrm{tan}}(\lambda)
=H+U_\xi(0)+D_{GF}+E_\xi+\lambda G_\xi
=H+P_\xi(\lambda)+s_\xi(\lambda)I .
\end{gathered}
\tag{14}
\]

The undilated \(Q_A,F_A\) and the physical restriction of their squares are exactly those of the complete theorem. Its already proved actual Gram–Yukawa excess is \(O_k(\sqrt N)\). Only the additional actual mean (11) is new. In particular the complete scalar \(s_\xi\), including its \(v_s\) and quadratic-source terms, is unchanged.

For \(\eta>0\), define
\(\widehat Z_{\xi,\eta}(\lambda)=\operatorname{Tr}_{\mathrm{phys}}e^{-\beta[H+\eta P_\xi(\lambda)]}\).
Min–max first drops the positive \(D_{GF}+E_\xi\). The remaining global-pin form has precisely the old deformed lattice bound:

\[
\begin{gathered}
0<\mathcal Z_\eta(\lambda):=\sum_\xi\widehat Z_{\xi,\eta}(\lambda)
\le e^{\ell_{\eta,N}}Z,\\
\ell_{\eta,N}=
45\log\left(1+\sqrt{\frac{4\pi}{\beta\eta\kappa_0}}N^{1/4}\right)
+\log\left(1+\sqrt{\frac{\pi}{\beta\eta\kappa_F}}\right)
+\log\left(1+\sqrt{\frac{\pi}{\beta\eta\kappa_V}}\right)
=O(\log N).
\end{gathered}
\tag{15}
\]

Label dependence of the excess causes no difficulty for this labelwise ordering. The lattice calculation is applied only to the invariant global pins. No physical Golden–Thompson formula is applied to an individual noninvariant corner square.

For explicit quantitative bounds, let \(J_N=2C_4+225/N^2\), \(\Lambda_N=64J_N\), and

\[
\begin{gathered}
\overline A:=\mathbb E_pA_\xi\le
\widehat A_N:=\frac{c_G^2\Lambda_N}{g}
+\frac{N^2c_F^2}{\kappa_F}
+\frac{w_N^2c_V^2}{\kappa_V}=O_k(\sqrt N),\\
\overline U(\lambda)\le U_{b,N}:=
\frac{225g}{2}+\frac52(\kappa_F+\kappa_V)
+bc_G\sqrt{225\Lambda_N/2}
+\frac{bN|c_F|}{2}+\frac{bw_N|c_V|}{2}
+\frac{b^2\widehat A_N}{4}=O_k(\sqrt N).
\end{gathered}
\tag{16}
\]

The old centered pointer and signed bias estimates prove this unchanged global-pin bound. Normalize \(\widehat Z_{\xi,1}\) to the genuine positive-pin law \(r_\xi=\widehat Z_{\xi,1}/\mathcal Z_1\), and put \(\Gamma_{\xi,\mathrm{tan}}=e^{-\beta(H+P_\xi)}/\widehat Z_{\xi,1}\). Actual branch trials, finite label entropy, and the original \(\delta S\) establish separately finite logarithmic terms. The exact complete record and its own pin-moment estimate are

\[
\begin{gathered}
\mathfrak D_{\mathrm{tan}}(\lambda)
:=D(p\Vert r(\lambda))+
\sum p_\xi D(\sigma_\xi\Vert\Gamma_{\xi,\mathrm{tan}}(\lambda))\\
=\log(\mathcal Z_1(\lambda)/Z)
+\beta[W+\overline U(\lambda)+B]-H_L-\delta S
\le C_{b,N}:=\ell_{1,N}+\beta(W+U_{b,N}+B)=O_k(\sqrt N),\\
\sum p_\xi\langle P_\xi(\lambda)\rangle_{\Gamma_{\xi,\mathrm{tan}}(\lambda)}
\le P_{b,N}:=\frac{2\ell_{1/2,N}}{\beta}
+2W+2U_{b,N}+2B=O_k(\sqrt N).
\end{gathered}
\tag{17}
\]

The second estimate compares strengths one and one half in this balanced family itself. Its proof uses the actual trial and the log-sum inequality with (15); it does not use a moment of an earlier reference. The same proof for strengths \(\eta\in[1/2,3/2]\) gives
\(\widetilde P_{b,N}=4\ell_{1/4,N}/\beta+4W+2U_{b,N}+2B=O_k(\sqrt N)\).

## Countable source identity

For clarity, set \(e_\xi=\langle H\rangle_{\sigma_\xi}\),
\(u_\xi^0=\langle U_\xi(0)\rangle_{\sigma_\xi}\), and
\(j_\xi=\langle D_{GF}+E_\xi\rangle_{\sigma_\xi}\).
The fixed-label and countable tangent arguments have the explicit bounds

\[
\begin{gathered}
q_\xi(\lambda)=q_\xi^0-\lambda A_\xi/2,\qquad
(G_\xi-q_\xi(\lambda))^2\le A_\xi U_\xi(\lambda),\\
M_{\xi,\mathrm{tan}}=\frac2\beta[\log Z(\beta/2)]_+
+2e_\xi+4u_\xi^0+2j_\xi+(b')^2A_\xi,\qquad
\mathbb E_pM_{\xi,\mathrm{tan}}<\infty,\\
\langle H+P_\xi(\lambda)\rangle_{\Gamma_{\xi,\mathrm{tan}}}
\le M_{\xi,\mathrm{tan}},\qquad
\langle|G_\xi|\rangle_{\Gamma_{\xi,\mathrm{tan}}}
\le|q_\xi^0|+\frac{b'A_\xi}{2}
+\sqrt{A_\xi M_{\xi,\mathrm{tan}}},\\
\Psi(\lambda)=\sum p_\xi[\log\widehat Z_{\xi,1}(\lambda)-\beta s_\xi(\lambda)],
\qquad
\Psi'(\lambda)=-\beta\sum p_\xi\langle G_\xi\rangle_{\Gamma_{\xi,\mathrm{tan}}},\\
D\left(\bigoplus p_\xi\Gamma_{\xi,\mathrm{tan}}(\lambda_0)
\middle\Vert\bigoplus p_\xi\Gamma_{\xi,\mathrm{tan}}(\lambda_1)\right)
\le2\beta|\Delta\lambda|\sqrt{\overline A P_{b,N}}
+\frac{\beta(\Delta\lambda)^2\overline A}{4}
=O_k(\sqrt N).
\end{gathered}
\tag{18}
\]

The pointwise square bound is the same weighted Cauchy–Schwarz inequality in the commuting global pin observables. The inequality holds on the common domain (12). The extra term in \(M_{\xi,\mathrm{tan}}\) is precisely the actual \(j_\xi\), whose mean is finite by (11). At a fixed label, common-domain form continuity, local coercivity, and the smaller-temperature heat bound justify the physical first derivative as in the complete theorem. The displayed insertion bound is summable because \(\mathbb E_p\sqrt{A_\xi M_\xi}\le\sqrt{\overline A\,\mathbb E_pM_\xi}\). It supplies the distinct countable justification. No averaged second derivative is invoked.

The exact-source operator is

\[
\begin{gathered}
H_{\xi,\mathrm{ex}}(\lambda)
=H+U_\xi(0)+D_{GF}+E_\xi+\lambda K
=H_{\xi,\mathrm{tan}}(\lambda)+\mathcal R_\xi(\lambda),\\
\mathcal R_\xi(\lambda)=\lambda c_GNw(Q-C_j),\qquad
|\mathcal R_\xi(\lambda)|\le\varepsilon_\lambda U_{G,\xi}(0),\\
D_{G,\xi}(\lambda)=\frac{\lambda^2c_G^2\Lambda_j}{4g},\qquad
r_\lambda^{\mathrm{rem}}=2\varepsilon_\lambda,\qquad
d_\xi^{\mathrm{rem}}(\lambda)=2\varepsilon_\lambda D_{G,\xi}(\lambda),\\
H+(1-r_\lambda^{\mathrm{rem}})P_\xi(\lambda)+s_\xi(\lambda)-d_\xi^{\mathrm{rem}}(\lambda)
\le H_{\xi,\mathrm{ex}}(\lambda)\\
\le H+(1+r_\lambda^{\mathrm{rem}})P_\xi(\lambda)+s_\xi(\lambda)+d_\xi^{\mathrm{rem}}(\lambda).
\end{gathered}
\tag{19}
\]

The two differently marked \(d_\xi\)'s in (8) and (19) have different roles. The remainder inequality follows from the same global Gram pin; adding \(E_\xi\ge0\) strengthens the needed lower comparison. It establishes a closed lower-bounded exact form on (12), not a nonnegative unshifted exact Hamiltonian.

Let \(f_{\xi,\mathrm{ex}}=\log\operatorname{Tr}_{\mathrm{phys}}e^{-\beta H_{\xi,\mathrm{ex}}}\), let \(\Gamma_{\xi,\mathrm{ex}}\) be its normalized physical Gibbs state, and put \(f_{\xi,\mathrm{tan}}=\log\widehat Z_{\xi,1}-\beta s_\xi\). Positive-strength variation in the new family and the labelwise actual trial give

\[
\begin{gathered}
\sum p_\xi|f_{\xi,\mathrm{ex}}(\lambda)-f_{\xi,\mathrm{tan}}(\lambda)|
\le\mathcal E_{b,N}(\lambda):=
2\beta\varepsilon_\lambda
\left(\widetilde P_{b,N}+\frac{\lambda^2c_G^2\overline\Lambda}{4g}\right)
=O_k(1),\\
d_b=\frac{2b^3c_G^3\Lambda_N}{g^2N},\qquad
P_{b,N}^{\mathrm{ex}}=
4\left[\frac{\ell_{1/4,N}}{\beta}+W+U_{b,N}+B+d_b+\frac{450bc_G}{N}\right]
=O_k(\sqrt N),\\
\sum p_\xi\langle P_\xi(\lambda)\rangle_{\Gamma_{\xi,\mathrm{ex}}(\lambda)}
\le P_{b,N}^{\mathrm{ex}},\qquad
C_{b,N}^{\mathrm{ex}}(\lambda)
=C_{b,N}+\frac{450\beta|\lambda|c_G}{N}+\mathcal E_{b,N}(\lambda)
=O_k(\sqrt N).
\end{gathered}
\tag{20}
\]

Here \(\overline\Lambda=\mathbb E_p\Lambda_j\le\Lambda_N\). For the exact pin moment, subtract \((1-r_\lambda^{\mathrm{rem}})P_\xi/2\) from the scalar-free exact form, apply its positive lower comparison, and use the actual trial. This is the labelwise variational proof from the complete source with \(j_\xi\) in place of its former excess. The mean of the actual Gram remainder is bounded by \(450|\lambda|c_G/N\), unchanged. Averaging occurs after the scalar shifts cancel labelwise.

Keep the balanced tangent positive-pin law \(r(\lambda)\) as the label law for the exact blocks. Then

\[
\begin{gathered}
\mathfrak D_{\mathrm{ex}}(\lambda)
:=D(p\Vert r(\lambda))+A_{\mathrm{ex}}(\lambda),\qquad
A_{\mathrm{ex}}(\lambda)=\sum p_\xi
D(\sigma_\xi\Vert\Gamma_{\xi,\mathrm{ex}}(\lambda))
\le C_{b,N}^{\mathrm{ex}}(\lambda)-D(p\Vert r(\lambda)),\\
\Theta(\lambda)=\sum p_\xi f_{\xi,\mathrm{ex}}(\lambda),\\
\boxed{\quad
\Theta(\lambda_1)-\Theta(\lambda_0)
=-\beta\Delta\lambda\,\langle K\rangle_\rho
+A_{\mathrm{ex}}(\lambda_1)-A_{\mathrm{ex}}(\lambda_0),
\quad}\\
-C_{b,N}^{\mathrm{ex}}(\lambda_0)
\le A_{\mathrm{ex}}(\lambda_1)-A_{\mathrm{ex}}(\lambda_0)
\le C_{b,N}^{\mathrm{ex}}(\lambda_1).
\end{gathered}
\tag{21}
\]

More explicitly the complete exact record equals the tangent record plus
\(\beta\overline{\langle\mathcal R_\xi(\lambda)\rangle}+
\sum p_\xi(f_{\xi,\mathrm{ex}}-f_{\xi,\mathrm{tan}})\).
This proves (21) without normalizing an unrestricted exact-source heat sum. The full first-order term is the original \(\langle K\rangle_\rho\), since the actual channel preserves its three multiplication means. Its possible order \(N\) and the pressure increment are retained.

For the exact countable derivative, put
\(D_{\mathrm{all},\xi}^*=(b')^2A_\xi/4\),
\(D_{G,\xi}^*=(b')^2c_G^2\Lambda_j/(4g)\),
\(\varepsilon_*=4b'c_G/(gN)\), and
\(d_\xi^*=2\varepsilon_*D_{G,\xi}^*\). A summable dominator is

\[
\begin{gathered}
M_{\xi,\mathrm{ex}}=\frac4\beta[\log Z]_+
+4e_\xi+(8+4\varepsilon_*)u_\xi^0+4j_\xi
+8D_{\mathrm{all},\xi}^*+4d_\xi^*,\qquad
\mathbb E_pM_{\xi,\mathrm{ex}}<\infty,\\
\langle P_\xi(\lambda)\rangle_{\Gamma_{\xi,\mathrm{ex}}}
\le M_{\xi,\mathrm{ex}},\\
\langle|K|\rangle_{\Gamma_{\xi,\mathrm{ex}}}
\le |q_\xi^0|+\frac{b'A_\xi}{2}
+\sqrt{A_\xi M_{\xi,\mathrm{ex}}}
+\frac{8c_G}{gN}(M_{\xi,\mathrm{ex}}+D_{G,\xi}^*),\\
\Theta\in C^1([-b,b]),\qquad
\Theta'(\lambda)=-\beta\sum p_\xi\langle K\rangle_{\Gamma_{\xi,\mathrm{ex}}(\lambda)} .
\end{gathered}
\tag{22}
\]

All source insertions have the same relative form estimates on (12): the Gram remainder has relative bound at most \(1/2\) on the enlarged band, while the potential and Yukawa insertions are infinitesimally bounded by their centered squares. The added positive, source-independent form changes neither estimate. The common-domain local coercivity and heat-tail proof of the fixed-label first derivative therefore applies. The displayed first-moment bound provides the separate countable derivative and segment integration. Finite source-endpoint cross energies and reference entropies follow from the same square comparisons and shifted positive lower forms.

Consequently the direct exact-source divergence satisfies, in either orientation,

\[
\begin{gathered}
R_{b,N}^{\mathrm{ex}}=
\frac{8c_G}{gN}\left(P_{b,N}^{\mathrm{ex}}
+\frac{b^2c_G^2\Lambda_N}{4g}\right)=O_k(1),\\
D\left(\bigoplus p_\xi\Gamma_{\xi,\mathrm{ex}}(\lambda_0)
\middle\Vert\bigoplus p_\xi\Gamma_{\xi,\mathrm{ex}}(\lambda_1)\right)\\
=\Theta(\lambda_1)-\Theta(\lambda_0)-\Delta\lambda\,\Theta'(\lambda_0)\\
\le\frac{\beta(\Delta\lambda)^2\overline A}{4}
+2\beta|\Delta\lambda|\sqrt{\overline A P_{b,N}^{\mathrm{ex}}}
+2\beta|\Delta\lambda|R_{b,N}^{\mathrm{ex}}
=O_k(\sqrt N).
\end{gathered}
\tag{23}
\]

The positive quadratic scalar term is unchanged. No relative-entropy triangle or transfer of a moment between reference families occurs.

## Complete canonical corner

Under the natural corner dilation \(U_x\), one has \(V_n=x^{-1}V_A\), \(Q_n=x^{-2}Q_A\), and \(F_n=x^{-1/2}F_A\). Define

\[
\begin{gathered}
\zeta_\xi(\lambda)
=\frac{m_\xi+\vartheta[v_s(\lambda)-v_s]}x,\qquad
U^A_{V,\xi}(\lambda)
=\frac{\kappa_Vx^2}{\vartheta w_N^2}
[V_n-\zeta_\xi(\lambda)]^2,\\
\boxed{\quad
U^A_\xi(\lambda)=
\frac g\chi n^2\|Q_n-\chi C_j(\lambda)\|^2
+\frac{\kappa_F}{\chi}n^2
\left(F_n/n^2-\chi\sqrt x\,c_r(\lambda)\right)^2
+U^A_{V,\xi}(\lambda).
\quad}
\end{gathered}
\tag{24}
\]

The last term is exactly the first square in (9) after dilation. Positivity of the complementary square proves its actual mean bound directly:

\[
\begin{gathered}
\overline U^A_V(\lambda)
\le\overline U_V(\lambda)+\overline E=O_k(\sqrt N),\\
\overline U^A(\lambda)
=\alpha\overline U_G(\lambda)+(1-\alpha)B_G
+a_F\overline U_F(\lambda)+(1-a_F)B_F
+\overline U^A_V(\lambda)
=O_k(\sqrt N),\\
B_G=\overline{\frac{gN^2}{\alpha(1-\alpha)}\|Q_A-\alpha Q\|^2},
\qquad
B_F=\overline{\frac{\kappa_F}{N^2a_F(1-a_F)}(F_A-a_FF)^2}.
\end{gathered}
\tag{25}
\]

The Gram and Yukawa Haar identities are those of the unchanged actual triple ensemble. The potential bound uses (9) on its actual dilated state; it is not a claim about a marginal of a reference. At zero source the new potential component is still only \(O_k(\sqrt N)\). Thus the previous sharper zero-source Gram–Yukawa-only allowance \(O_k(N^{-2})\) is replaced by \(O_k(N^{-3/2})\) for the complete triple pin.

All canonical center moments needed for heat logarithms are finite. The uniform boundedness of the Gram center map and the old Yukawa shift give their second moments. Equations (7) and (13) give

\[
\begin{gathered}
\sup_{|\lambda|\le b}\mathbb E_p\zeta_\xi(\lambda)^2
\le\frac2{x^2}\left[
\mathbb E_pm_\xi^2+
\frac{\vartheta^2b^2c_V^2w_N^4}{4\kappa_V^2}\right]
=O_k(N^4),\\
\mathbb E_p\|C_j(\lambda)\|^2<\infty,\qquad
\mathbb E_pc_r(\lambda)^2<\infty .
\end{gathered}
\tag{26}
\]

At each rank the canonical corner form has the dense closed domain
\(\mathcal Q(H_{n,m})\cap\mathcal Q(R_n^4)\cap\mathcal Q(V_n^2)\), restricted to its singlet or charge multiplicity space as appropriate. The actual corner trials are admissible by the eighth-radius moment and (25). Denote their actual charge law by \(s_{\xi\ell}\), carrier dimension by \(d_\ell\), and actual corner energy mean by \(\overline E_A\). Those laws and the finite cut entropies are unchanged from the complete comparison. With \(C_n=32(n^2-1)/m^2\), the actual charged trial and positive-pin ordering give

\[
\sum_{\xi,\ell}p_\xi s_{\xi\ell}|\log Z^A_{\ell,\xi}|
\le[\log Z_{n,m}^{\mathrm{ambient}}]_+
+\beta(\overline E_A+\overline U^A+C_n)<\infty,
\qquad
\sum_\xi p_\xi|\log Z^A_{s,\xi}|<\infty .
\tag{27}
\]

For the singlet statement, take an invariant bosonic Gaussian and a fermion singlet vacuum. At fixed rank its \(V_n^2\) moment is finite. Its pinned energy is bounded by a finite rank-dependent constant times
\(1+\|C_j(\lambda)\|^2+c_r(\lambda)^2+\zeta_\xi(\lambda)^2\).
Equation (26) makes this actual mean finite. No rank-uniform estimate of that Gaussian potential-square moment is required for this integrability assertion, and no such trial bound is counted as the small rank allowance. Upper heat logarithms follow by positive-pin ordering. Canonical heat traces are averaged under \(p_\xi\); they do not define another label law.

## Coupled heat and modular identity

Fix one \(\lambda_*\in[-b,b]\). Keep the selected full reference
\(\nu_\xi=U_x\Gamma_{\xi,\mathrm{ex}}(\lambda_*)U_x^*\), and let
\(\mu_\xi=U_x\sigma_\xi U_x^*\). The actual triple-law charge and entropy interface of the complete theorem continues to apply without changing a probability. The new record (21) gives finite true corner and boundary cross entropies by data processing. Put

\[
\begin{gathered}
\mathfrak d=\sum p_\xi D(\mu_\xi\Vert\nu_\xi)=A_{\mathrm{ex}}(\lambda_*),
\quad \mathfrak d_A=\sum p_\xi D(\mu_{A,\xi}\Vert\nu_{A,\xi}),
\quad \mathfrak d_B=\sum p_\xi D(\mu_{B,\xi}\Vert\nu_{B,\xi}),\\
\mathfrak q=\sum p_\xi D(s_{\xi\cdot}\Vert q_{\xi\cdot}),\quad
\mathfrak a=\mathfrak d_A-\mathfrak q,\quad
\mathfrak b=\mathfrak d_B-\mathfrak q,\quad
\mathfrak c=\mathfrak d-\mathfrak d_B,\\
0\le\mathfrak E_\theta:=(1-\theta)\mathfrak a+\theta\mathfrak c
\le C_{b,N}^{\mathrm{ex}}(\lambda_*)-D(p\Vert r(\lambda_*))
-\mathfrak q-\theta\mathfrak b,\qquad 0\le\theta\le1 .
\end{gathered}
\tag{28}
\]

Here \(q_{\xi\ell}\) is the selected full reference's actual charge law, and \(\theta\) is a modular interpolation weight, distinct from the potential split \(\vartheta\). The inequality spends one full record. The corner and boundary data-processing costs are not added.

Let \(\sigma_{\xi\ell},\tau_{\xi\ell}\) be the actual corner and boundary multiplicity states, \(L_\xi=\sum_\ell s_{\xi\ell}\log d_\ell\), and \(\Gamma^A_{\ell,\xi}\) the canonical corner Gibbs state. The joint comparison uses the actual conditional boundary state:

\[
\begin{gathered}
\mathcal T^A_\xi=\bigoplus_\ell s_{\xi\ell}
|\Omega_\ell\rangle\langle\Omega_\ell|
\otimes\Gamma^A_{\ell,\xi}\otimes\tau_{\xi\ell},\\
\overline R^A_{\mathrm{sec}}=
\sum_{\xi,\ell}p_\xi s_{\xi\ell}
D(\sigma_{\xi\ell}\Vert\Gamma^A_{\ell,\xi}),\qquad
\overline R^A_{\mathrm{joint}}=\sum_\xi p_\xi D(\mu_\xi\Vert\mathcal T^A_\xi),\\
\overline R^A_{\mathrm{joint}}
=\beta(\overline E_A+\overline U^A)
+\overline S_B-\overline S_N-\overline L
+\sum_{\xi,\ell}p_\xi s_{\xi\ell}\log Z^A_{\ell,\xi},\\
\overline R^A_\theta=(1-\theta)\overline R^A_{\mathrm{sec}}
+\theta\overline R^A_{\mathrm{joint}},\qquad
\mathfrak M^A_\theta=\overline R^A_\theta-\mathfrak E_\theta .
\end{gathered}
\tag{29}
\]

All terms are finite by (27), the actual entropy interface, and (28). The last definition is the same true corner and complete boundary modular expression as in the complete theorem: its sector part is the actual expectation of
\(\log\zeta_{\xi\ell}^{\mathrm{ref}}-\log\Gamma^A_{\ell,\xi}\), where \(\zeta_{\xi\ell}^{\mathrm{ref}}\) is the selected reference's corner multiplicity state; its joint part retains the full \(\log\nu_\xi\) and \(\log\nu_{B,\xi}\). These are differences of finite scalar expectations. The use of \(\zeta_\xi(\lambda)\) in (24) denotes a scalar pin center, not that reference density matrix.

Use an unpinned superscript-free \(R,\mathfrak M,\mathsf A\) with the same selected \(\nu_\xi\). Define the full charged heat coefficient and its canonical version by

\[
\begin{gathered}
\mathsf A_\xi=\sum_\ell s_{\xi\ell}
(\log Z_\ell-\log d_\ell-\log Z_n^s),\qquad
\mathsf A^A_\xi=\sum_\ell s_{\xi\ell}
(\log Z^A_{\ell,\xi}-\log d_\ell-\log Z^A_{s,\xi}),\\
\ell_s^A=\sum_\xi p_\xi\log(Z^A_{s,\xi}/Z_n^s)\le0,\\
\boxed{\quad
\overline{\mathsf A}-\mathfrak M_\theta
=\overline{\mathsf A}^A-\mathfrak M_\theta^A
+\beta\overline U^A+\ell_s^A,\qquad
\mathfrak E_\theta^A=\mathfrak E_\theta .
\quad}
\end{gathered}
\tag{30}
\]

For either sector or joint \(R\), replacing its corner Gibbs state changes it by
\(\beta\overline U^A+\sum p_\xi s_{\xi\ell}\log(Z^A_{\ell,\xi}/Z_\ell)\).
The same change holds for \(\mathfrak M\), since the selected full reference and (28) stay fixed. Subtracting the full charged coefficient cancels every charged heat ratio and leaves precisely (30). Its singlet heat term has the indicated sign by positive-pin ordering. No closeness between the selected true marginal and the canonical corner state is inferred.

## Retained rank comparison

The unchanged statewise rank and overlap algebra can now use the complete canonical pin (24). In the notation of the complete theorem, put
\(\Pi_r=\log Z^s_{r,m}/(r^2-1)\),
\(\gamma=n(n-1)/[N(N-1)]\),
choose an allowed overlap coefficient \(0\le\phi\le\gamma\), and put
\(\theta=\alpha\phi/\gamma\).
Let \(H_{\mathrm{ch}}\) be the actual charge entropy, \(h=S_{D_A}\), and
\(J_C=I(E_A:D_B\mid D_A)\). The established actual signed-Cartan upper allowance is \(\eta_{N,k}=O_k(\log N/N^2)\). Substituting (28)–(30) gives

\[
\boxed{\begin{aligned}
\Pi_N-\Pi_n\le{}&
\frac{\overline{\mathsf A}^A+2(1-\theta)\overline L
-\mathfrak M_\theta^A-\mathfrak E_\theta
-\theta\overline H_{\mathrm{ch}}+2\theta\overline h}{d_n}\\
&+\frac{\beta\langle K\rangle_\rho}{d}
-\frac{1-\phi}{\gamma d}\overline J_C
+\varepsilon^{\mathrm{bal}}_{N,k},\\
\varepsilon^{\mathrm{bal}}_{N,k}
:={}&\eta_{N,k}+\frac{\beta W+H_L}{d}
+\frac{\beta\overline U^A(\lambda_*)}{d_n}
=O_k(N^{-3/2}+\log N/N^2).
\end{aligned}}
\tag{31}
\]

Before taking this upper allowance, the exact auxiliary terms are the actual signed Cartan correction, \((\beta W-\delta S)/d\), and
\((\beta\overline U^A+\ell_s^A)/d_n\).
Thus the nonpositive singlet heat correction has not been mistaken for a positive cost. All actual labels, charge laws, carrier means, and conditional boundary states in the leading line are unchanged.

For fixed nonzero \(\Delta\lambda\), (21) also permits

\[
\begin{gathered}
\frac{\beta\langle K\rangle_\rho}{d}
=-\frac{\Theta(\lambda_1)-\Theta(\lambda_0)}{\Delta\lambda\,d}
+\frac{A_{\mathrm{ex}}(\lambda_1)-A_{\mathrm{ex}}(\lambda_0)}
{\Delta\lambda\,d},\\
\left|\frac{A_{\mathrm{ex}}(\lambda_1)-A_{\mathrm{ex}}(\lambda_0)}
{\Delta\lambda\,d}\right|
\le\frac{\max_i C_{b,N}^{\mathrm{ex}}(\lambda_i)}
{|\Delta\lambda|d}=O_{k,\Delta\lambda}(N^{-3/2}),\qquad
\frac1{d_n}\le\frac{(k+2)^2}{3N^2}.
\end{gathered}
\tag{32}
\]

The pressure increment remains. The complete records, direct source divergences, canonical correction, and source remainder have summable normalized allowances. This removes the earlier restriction that the canonical corner pin contain only Gram and Yukawa terms.

The complementary square in (9) is still a coupled full-configuration pin: \(V-V_A\) is not a boundary-only potential and need not be nonnegative. The full interaction, true boundary modular expression, charged heat and carrier term, and overlap term in (31) are retained. No factorization, improved Haar variance, combined leading upper bound, full-sequence limit, regulator removal, or low-temperature coefficient follows from this auxiliary construction.

## Check status

The author's full read and the [independent full-file review](balanced-potential-pin-review.md) both pass all thirty-two equations and every proof and scope paragraph. The independent review also passes its author's full read and a separate full read. The corrected common-domain sentence after (18) and the explicit normalized exact-block definition before (20) have passed readback. Display delimiters, equation tags, mathematical environments, links, control characters, and whitespace checks pass. No earlier source, status, journal, or commit was changed by this task.

## Promotion record

This canonical file preserves the complete [reviewed source](../msg/balanced-potential-pin19.md). Only relative link targets and this provenance record differ. The source remains unchanged.

Source SHA-256: `06cd421f82bc070ee587f7870da446f8b16480c0c55c8a95984cdea8b175c3b0`.

All thirty-two equations and every mathematical proof and scope paragraph passed the source author's full read, the independent full-file audit, and the root reviewer's full source read. The companion review passed its author's and a separate reader's full reads, including all thirty-two audit rows and twelve verification equations.
