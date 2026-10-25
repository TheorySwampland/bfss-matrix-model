# SU(4) low child interior response

Date: 2026-10-25. Batch: 101. Status: the actual low continuous SU(2) response has a mixed child/outer weighted product bound, with the complete physical and spectator form on both ends. The proof uses the established near-zero squared-resolvent estimate to control the operator-valued Fourier multiplier in an outer Sobolev space. It gives a selected regular response for the actual cutoff-current source inside a growing deep-child region. The exterior-source return remains explicit. No whole weight-zero inverse or global interior selection follows. The unit [entry](../ENTRY.md) and current status, including Next step 5, were read in full.

## Physical low child and weight

Let
\[
H=H_2,\qquad K=H+T_Y,\qquad
T_Y=-\tfrac12\Delta_Y,\quad Y\in\mathbb R^{18},
\]
\[
r=\langle X_2\rangle,\qquad m=\langle Y\rangle,\qquad
\varrho=\langle X_2,Y\rangle,\qquad
I=[E_{\min},E_{\max}]\Subset(0,M).
\]
The complete physical child charge is retained. Choose
\[
0<\delta<\tfrac12,\qquad
b=2-\delta,\qquad \beta=1-\delta.
\]
Let \(G=\mathbf1_{\{0\}}(H)\), and take a real smooth \(0\le\chi\le1\), supported below one and equal to one near zero. For a fixed sufficiently small \(\varepsilon>0\), below the established positive point-energy gap and inside the zero-square disk, put

\[
Q_\varepsilon=\chi(H/\varepsilon)(1-G),\qquad
R_\varepsilon(z)=(K-z)^{-1}Q_\varepsilon.
\tag{1}
\]

The cutoff in (1) is entirely continuous. It is an exact auxiliary decomposition of the unchanged field, not a replacement for an original cap or point projection. No ground-state existence or uniqueness is assumed.

Use the fixed mixed graph and its physical pivot dual
\[
\mathcal V_{c,s}
=\{v:r^cm^sv\in D((K+1)^{1/2})\},\qquad
\mathcal Y_{c,s}=(\mathcal V_{-c,-s})^*.
\]
The first index is a child weight, the second an outer weight. These norms include the actual child charge and all eighteen spectator derivatives. The result is

\[
\boxed{
R_\varepsilon^\pm(z):
\mathcal Y_{b,s}\longrightarrow\mathcal V_{-b,s},
\qquad |s|<\beta,
}
\tag{2}
\]

uniformly on the bounded parent-energy strip, with separate norm-continuous selected boundary values. The outer exponent is the same on both sides. This is not an unweighted full-product inverse: the positive child source weight \(b\) remains essential.

## Threshold regularity of the actual symbol

The [zero-energy core resolvent square](su2-zero-core-resolvent-square.md), equations (5)–(6), gives
\[
\|(H-w)^{-2}(1-G)\|_{\mathcal Y_b^{(2)}
\to\mathcal D_{-b}^{(2)}}\le C_\delta |w|^{-\delta}
\]
near zero, on either selected side. Superscript \((2)\) denotes the child form spaces. Multiplication by the fixed smooth spectral cutoff preserves these weighted form spaces: use its even smooth functional calculus of the actual charge, its finite propagation bound, and the complete ground moments. The resulting constants may depend on \(\varepsilon\).

Consequently the actual low-child family
\[
B_\varepsilon(w)=(H-w)^{-1}Q_\varepsilon
\]
has
\[
\|B_\varepsilon'(w)\|_{\mathcal Y_b^{(2)}
\to\mathcal D_{-b}^{(2)}}\le C_{\varepsilon,\delta}|w|^{-\delta}
\]
near zero. Integrating along a segment in one closed half-plane, including its possible passage through zero, gives

\[
\boxed{
\|B_\varepsilon(w)-B_\varepsilon(w')\|
_{\mathcal Y_b^{(2)}\to\mathcal D_{-b}^{(2)}}
\le C_{\varepsilon,\delta}|w-w'|^\beta.
}
\tag{3}
\]

Indeed the integral of \(|w|^{-\delta}\) over a segment of length \(h\) is at most \(C_\delta h^{1-\delta}\). The common zero limit from that same theorem identifies the two sides at zero. On compact subsets away from zero the derivative is bounded. Outside a fixed neighborhood of the spectral support of \(Q_\varepsilon\), the ordinary spectral gap supplies the bound. Thus (3) holds on every needed bounded shifted-energy interval. It does not compare opposite positive boundary values.

For the full product, Fourier transform only in \(Y\) and write
\[
\tau=|p|^2/2,\qquad w=z-\tau.
\]
A fiber supremum would only prove the unweighted outer estimate. The additional Fourier regularity in (3) is used next.

## Complete form multiplier

Fix one self-adjoint physical charge \(D\), normalized so \(D^2=H\). The scalar charge product rule makes the observation
\[
\mathcal A_bv=
\bigl(r^{-b}v,\ r^{-b}Dv,\ r^{-b}p_{Y_j}v\ (1\le j\le18)\bigr)
\]
an equivalent norm for \(\mathcal V_{-b,0}\). A source in \(\mathcal Y_{b,0}\) has a bounded graph-dual representation \(\mathcal A_b^*f\). The operator matrix
\(\mathcal A_bR_\varepsilon(z)\mathcal A_b^*\)
therefore has Fourier entries of the form

\[
p^\alpha r^{-b}D^\mu
(H-z+\tau)^{-1}Q_\varepsilon
D^\nu r^{-b},
\qquad
\mu,\nu\in\{0,1\},\qquad
|\alpha|+\mu+\nu\le2.
\tag{4}
\]

Each endpoint contributes at most one charge or spectator derivative. The bounded charge commutators with \(r^{-b}\) account for the equivalent graph norm; no ambient bosonic kinetic estimate is substituted for the physical charge.

On a bounded \(p\) set, (3) and the full child form endpoints give a uniformly \(C^\beta\) operator-valued matrix in (4). The map \(p\mapsto z-|p|^2/2\) is Lipschitz there. At large \(p\), the low child spectral support has the genuine gap \(\tau-E_{\max}\). Since \(D\) commutes with the child spectral cutoff, the matrix entries are then bounded ordinary spectral multipliers between the two bounded position weights. Even the two-spectator-derivative entry has size \(O(1)\); one \(p\) derivative is \(O(|p|^{-1})\). A fixed smooth momentum partition therefore gives

\[
\boxed{
\sup_z\|\mathcal M_z\|_{C^\beta(\mathbb R^{18};
\mathcal B(\mathcal H_2^{20}))}<\infty,
\qquad
\mathcal M_z(p)=
\widehat{\mathcal A_bR_\varepsilon(z)\mathcal A_b^*}(p).
}
\tag{5}
\]

All spectator momenta remain. The fixed partition is used only in this proof and is not moved through a physical cutoff.

For clarity, a bounded \(C^\beta\) operator-valued multiplier is bounded on the Hilbert-valued \(H^a_p\) space for \(0<a<\beta\). Its Gagliardo seminorm is controlled by splitting
\[
M(p)f(p)-M(q)f(q)
=M(p)(f(p)-f(q))+(M(p)-M(q))f(q).
\]
The second term is bounded by
\[
C\|f\|_2^2
\int_{\mathbb R^{18}}
\frac{\min\{1,|h|^{2\beta}\}}{|h|^{18+2a}}\,dh<\infty.
\]
Duality applies to the adjoint matrix and proves the same bound for \(H^{-a}_p\). This argument uses only Hilbert norms and the actual matrix Hölder bound.

Fourier duality identifies \(H^s_p\) with the outer position norm \(\|m^sf\|_2\). A mixed source has the representation
\[
F=\mathcal A_b^*(m^{-s}f),\qquad
\|f\|_2\le C\|F\|_{\mathcal Y_{b,s}},
\]
with the usual equivalent graph norm. The spectator derivatives in this expression retain their order after \(m^{-s}\); their bounded logarithmic weight commutators are lower graph terms. Equations (4)–(5) and the multiplier estimate prove (2).

On each selected side, \(\mathcal M_z\) converges uniformly in \(p\), and it has the uniform \(C^\beta\) bound (5). Interpolation gives convergence in \(C^{\beta'}\) for every \(\beta'<\beta\). Choose \(|s|<\beta'<\beta\) in the multiplier argument. Thus

\[
\boxed{
R_\varepsilon^\pm(z)\to R_\varepsilon^\pm(E)
\quad\text{in }
\mathcal B(\mathcal Y_{b,s},\mathcal V_{-b,s}).
}
\tag{6}
\]

One may take any local parameter Hölder exponent strictly below \(\beta-|s|\), with constants depending on the fixed cutoff. The outer weight has been handled by a genuine Fourier Sobolev theorem, not commuted through the child fiber resolvent.

## Quantitative unweighted outer endpoint

There is a useful small factor at \(s=0\). The [low-child product resolvent](su2-low-child-product-resolvent.md), equations (8)–(10), supplies the child-form/Hilbert-spectator estimate of size \(\varepsilon^{1-\delta}\), with half-Hölder modulus \(\varepsilon^{1/2-\delta}\). It can be lifted here to both full product form endpoints on the bounded parent-energy strip.

For \(\tau\le2(E_{\max}+1)\), the fiber norm with mass \(1+\tau\) is uniformly equivalent to the child form norm, so the existing estimate already has both required endpoints. For larger \(\tau\), the complete low-energy spectral-factor bound is
\[
\|Q_\varepsilon\|_{\mathcal Y_b^{(2)}\to\mathcal H_2}
\le C\varepsilon^{1-\delta/2}.
\]
The fiber dual with mass \(1+\tau\) costs at most \((1+\tau)^{1/2}\), and the low spectral output form has the same factor. The gapped inverse contributes \(C/(1+\tau)\). Therefore the high-momentum full-form norm is at most \(C\varepsilon^{1-\delta/2}\), which is no larger than \(C\varepsilon^{1-\delta}\) for \(\varepsilon<1\). Its parameter difference has one extra gapped denominator. Consequently

\[
\boxed{
\begin{aligned}
\|R_\varepsilon^\pm(z)\|_{\mathcal Y_{b,0}\to\mathcal V_{-b,0}}
&\le C_I\varepsilon^{1-\delta},\\
\|R_\varepsilon^\pm(z)-R_\varepsilon^\pm(w)\|
_{\mathcal Y_{b,0}\to\mathcal V_{-b,0}}
&\le C_I\varepsilon^{1/2-\delta}|z-w|^{1/2}.
\end{aligned}
}
\tag{7}
\]

The second estimate is local in the bounded strip. This supplies the spectator form endpoints absent from the earlier product statement. No corresponding small factor is asserted in (2) for \(s\ne0\): its Hölder multiplier constant can depend adversely on \(\varepsilon\).

## Growing interior observation

Let \(\psi_i,\psi_o\) be smooth physical observation multipliers with bounded scaled derivatives and
\[
\operatorname{supp}\psi_i\subset\{r\le C m^{\theta_i}\},
\qquad
\operatorname{supp}\psi_o\subset\{r\le C m^{\theta_o}\},
\qquad \theta_i,\theta_o\ge0.
\]
For \(\theta=0\) this means a fixed child core. These are proof localizations; no original cutoff is replaced. Choose
\[
0\le a<\beta,\qquad b\theta_i\le a,\qquad
a+b\theta_o\le t,\qquad \tfrac12<t<1.
\]
The charge product rule and boundedness of
\[
r^bm^{-a}\psi_i,\qquad
r^bm^{a-t}\psi_o
\]
and their first derivatives give the actual form maps

\[
\psi_i:\mathcal Y_0\to\mathcal Y_{b,-a},
\qquad
\psi_o:\mathcal V_{-b,-a}\to\mathcal V^{\rm out}_{-t}.
\tag{8}
\]

Combining (2), (6) and (8) proves

\[
\boxed{
\psi_oR_\varepsilon^\pm(z)\psi_i:
\mathcal Y_0\longrightarrow\mathcal V^{\rm out}_{-t}
\quad\text{bounded and norm continuous on each selected side}.
}
\tag{9}
\]

The observation is applied after the actual response. Its outer weight is not inserted into the fiber inverse by commutation.

For equal interior exponents, any
\[
\theta<\frac{t}{2b}
\]
works by taking \(a=t/2<1/2<\beta\). For a fixed child output, one may instead take \(a=t<\beta\) and \(\theta_i<t/b\). The latter uses the stronger threshold Hölder regularity and is available when \(\delta<1-t\).

In particular, fixed physical child cutoffs on both ends give
\[
\chi_oR_\varepsilon^\pm(z)\chi_i:
\mathcal Y_0\to\mathcal V_0
\]
with the small norm and full-form selected modulus in (7), up to the fixed cutoff constants. These estimates are for the actual low continuous response, not for a normalized finite probe.

## Exact coherent source split

For the original larger extraction \(a=J_o^*\zeta u\), retain the complete equation from [global fine-frame deficit](su4-global-fine-frame-deficit.md) and [point/continuous separation](su4-padding-point-continuous-separation.md):
\[
(K-z)a=S_\zeta=S_++B_\zeta,
\]
\[
S_+=J_o^*\zeta F-\Delta a-\mathcal M^*g,\qquad
B_\zeta=J_o^*[H_4,\zeta]u,
\]
\[
F=Ar_a+I_{\rm phys}r_s,\qquad
r_a=M_d^{-1}(\xi-j^\sharp f),\qquad
r_s=\mathcal S_Af-jM_d^{-1}\xi.
\]
The admitted coupled norm gives
\[
\|S_+\|_{\mathcal Y_\sigma^{\rm tot}}
+\|B_\zeta\|_{\mathcal Y_0}\le CN,
\qquad \tfrac12<\sigma<1.
\]
Every original slow, fixed-fast, gate and core current remains inside \(B_\zeta\); its already positive pieces may be kept there. Nothing requires declaring the remaining slow current positive.

For one source observation \(\psi_i\) as above, first split the entire original source before applying the child spectral cutoff:
\[
S_\zeta=\psi_iS_\zeta+(1-\psi_i)S_\zeta.
\]
On the actual nonreal cores, form uniqueness gives the first line below. Separating the known positive part only after that identity gives its second line:

\[
\boxed{
\begin{aligned}
\psi_oQ_\varepsilon a
={}&\psi_oR_\varepsilon(z)\psi_iS_\zeta
+\psi_oR_\varepsilon(z)(1-\psi_i)S_\zeta\\
={}&\psi_oR_\varepsilon(z)S_+
+\psi_oR_\varepsilon(z)\psi_iB_\zeta\\
&+\psi_oR_\varepsilon(z)(1-\psi_i)B_\zeta.
\end{aligned}
}
\tag{10}
\]

The first term on the first line has (9) directly, with the full source and all its currents retained. In the expanded second line, the \(S_+\) term has regular total-weight range by the accepted [unpenalized fine product](su4-unpenalized-fine-product.md), with its original finite positive projection: use any exponent in \((1/2,\min\{\sigma,t\})\). The smooth low cutoff and the finite ground projection preserve these strict weighted graphs. On the growing output region, total and outer radii are comparable, so this is regular outer range as well. The \(\psi_iB_\zeta\) term has exactly (9), even though its source is only known in \(\mathcal Y_0\).

Thus, for
\[
\mathcal E_{\varepsilon,o,i}(z)
:=\psi_oR_\varepsilon(z)(1-\psi_i)B_\zeta,
\]
the concrete conclusion is

\[
\boxed{
\|\psi_oQ_\varepsilon a-\mathcal E_{\varepsilon,o,i}(z)\|
_{\mathcal V^{\rm out}_{-t}}\le C N.
}
\tag{11}
\]

The last term in (10) is the unchanged exterior-source return. It includes the actual relative frontier and intermediate child scales outside the selected growing interior. Its displayed inverse is first only the inherited nonreal expression; (9) does not give it a new boundary domain. In particular, on a relative-frontier source \(r\asymp m\), the heavy source weight in (8) would require \(a\ge b>1\), incompatible with \(a<\beta<1\). The proved multiplier bound therefore does not establish the lighter-child-weight frontier estimate.

The original remaining branches are retained by the exact identity
\[
a=Ga+Q_\varepsilon a+(1-\chi(H/\varepsilon))a.
\tag{12}
\]
The ground term stays principal; all positive point and higher continuous contributions are in the last term. The original \(q\), spatial cuts and source metrics remain in their prescribed order. A child spectral cut is not commuted through \(\psi_i\), \(\psi_o\), \(\zeta\), or a physical incidence.

Equations (9)–(11) pass strongly along the actual family when its positive source converges in its admitted positive norm and its localized current converges in \(\mathcal Y_0\). Norm continuity of the response maps also gives the corresponding weak output limit for bounded weakly convergent sources. No strong convergence follows merely from the critical weak bound, and no selected convergence is assigned to the exterior-source return without its own estimate.
