# Mixed graph of the binary joint inverse

## Result

The thirty-fifth-batch [retained-charge continuation](binary-retained-charge.md) extends this estimate to a weighted excitation hierarchy for nonpolynomial inverse responses. For residual-gauge-equivariant data supported with a fixed margin inside the singleton tube and in a natural-radius child ball, three localized physical corrections give $\|\mathcal Q\Psi_3-S_2u\|=O(N^{-7/12})$ when $\|r_0\|=O(N^{1/6})$. Every inverse retains the complete slow selected charge. The bound $\|S_2u\|=O(N^{-1/2})$ and the availability of suitable compact child data remain open, so this is not a completed physical lift or a spectral-atom result.

The moving inverse constructed in [Moving selected charge on a binary background](binary-joint-background.md) has enough additional regularity to apply the actual binary remainder to its output after a slow localization. This is proved for the actual source

$$
r=Q\mathcal QPu,
\qquad \eta=B^{-1}r,
\qquad B=Q(E+s)Q,
\tag{1}
$$

when the slow coefficient $u$ is compactly supported, $Pu$ is residual-gauge-equivariant, and $u$ is regular enough that $r\in L^2$. In particular, gauge-invariant compact smooth cutoffs of an actual child zero state, with a compact center coefficient, belong to this source class. No slow derivative of $r$ is required. The sign of $\eta$ is immaterial for the estimates; the physical correction uses $-\eta$.

Write $N=n+m$, $M=nm$, and assume the fixed operator tube and $d^3\ge C NM$ of the preceding inverse theorem. For the actual source in (1), the new estimates are

$$
\boxed{
\begin{aligned}
\||z|^2\eta\|&\le C M d^{-3/2}\|r\|,\\
\|\mathcal C_3\eta\|&\le C\sqrt{NM}\,d^{-3/2}\|r\|,\\
\|[\mathcal Q,\chi_f]\eta\|&\le C M d^{-9/2}\|r\|,
\end{aligned}}
\tag{2}
$$

where the second estimate is on the actual slow tube, and the last estimate uses a radial fast cutoff at $|z|\asymp d$. Here $\mathcal C_3$ is the complete orbit-spin and density multiplier. The quadratic normal multiplier consequently obeys $\|\mathcal B_2\eta\|\le CMd^{-3/2}\|r\|$ as well.

There is also an excitation-weighted slow graph estimate, proved from the full slow square with its intermediate child Gauss term. A normal-ordering argument converts it into an actual bound for the reconstructed derivative. Its singleton consequence is

$$
\begin{array}{c|c}
\text{term, at }d\asymp N^{5/6}&\text{bound divided by }\|r\|\\ \hline
\mathcal B_2\eta& O(N^{-1/4})\\
\mathcal C_3\eta& O(N^{-1/4})\\
R_\partial(\chi\eta)&O(N^{-1/2})\\
[\mathcal Q,\chi_f]\eta&O(N^{-11/4})
\end{array}
\tag{3}
$$

The slow cutoff $\chi$ in (3) lies in a natural-radius child ball with gradient $O(d^{-1})$. In particular, the complete physical remainder now satisfies

$$
\boxed{\ \|R(\chi\eta)\|\le C N^{-1/4}\|r\|\ }
\tag{3a}
$$

at the singleton natural separation. This is an estimate for the actual moving source and full slow-charge inverse, not a scalar-reference replacement. It does not prove the desired complete charge output $O(N^{-1/2})$: a connection-size source has $\|r\|=O(N^{1/6})$, so the multiplier bounds remain $O(N^{-1/12})$, and the direct reconstructed derivative bound is $O(N^{-1/3})$.

This is new thirty-fourth-batch work, pending independent review. [ENTRY.md](../ENTRY.md) was reread in full. The mixed-moment helper derived the radial graph argument, the Gauss-preserving local estimate, the fast cutoff, and the moving reconstructed-derivative bound. The annihilator graph, orbit estimate, and parity statement below were developed together with that argument. Only this research unit and temporary storage were used. No exact positive spectral atom or complete binary lift is established.

## Radial graph

Retain the complete slow charge $s$ of the preceding note. Set

$$
D=E+s,\qquad T=QsP,\qquad t=\|T\|\le C\sqrt{NM}/d,
\qquad w(z)=(d^{-1}+|z|^2)^{1/2}.
\tag{4}
$$

The oscillator and inverse estimates already proved there imply

$$
\begin{aligned}
&\|\eta\|\le Cd^{-1/2}\|r\|,
\qquad \|E\eta\|+\|Qs\eta\|\le C\|r\|,\\
&D\eta=r+T^*\eta,
\qquad \|w\eta\|\le C\frac{\sqrt M}{d}\|r\|,\\
&\|wP\|\le C\sqrt{M/d},
\qquad \|[E,w]\|\le C.
\end{aligned}
\tag{5}
$$

The last commutator has an absolute bound because $|\nabla_z w|\le1$ and the fast principal symbol is uniformly bounded. In particular, taking a scalar radial weight does not incur a sum over $16M$ derivative commutators.

For $wr\in L^2$, the exact projected commutator identity is

$$
BQw\eta
=Qwr+QwPT^*\eta+Q[E,w]\eta-TPw\eta.
\tag{6}
$$

Applying the inverse graph bound to (6), and using $EP=0$, gives

$$
\|Ew\eta\|
\le C\left(\|wr\|+
       (1+t\sqrt{M/d})\|\eta\|\right).
\tag{7}
$$

The full slow graph follows without differentiating the source. Indeed $s$ commutes with $w$, and therefore

$$
sw\eta
=wr-Ew\eta+[E,w]\eta+wPT^*\eta.
\tag{8}
$$

Combining these identities proves

$$
\boxed{
\|Ew\eta\|+\|sw\eta\|
\le C\left(\|wr\|+
       (1+t\sqrt{M/d})\|\eta\|\right).
}
\tag{9}
$$

This is an estimate for the complete selected slow charge. Neither its kinetic term nor its curvature multiplier has been substituted for $s$.

The domain argument is concrete. Replace $w$ by bounded smooth radial truncations $w_R$ with $0\le w_R\le w$, $|\nabla w_R|\le1$, and $w_R\to w$. Since $\eta\in\operatorname{Dom}D$ by (5), bounded multipliers with this commutator bound preserve that domain. The bounded off-diagonal block $T+T^*$ then justifies (6) for $w_R$. The resulting uniform graph bounds and closedness of $E$ and $s$ put $w\eta$ in both graph domains. This avoids inferring an unbounded weighted graph estimate merely from $\eta\in\operatorname{Dom}B$.

Apply the all-occupation oscillator estimate to $w\eta$:

$$
\||z|w\eta\|
\le C\left(d^{-1}\|Ew\eta\|
             +\sqrt{M/d}\,\|w\eta\|\right).
\tag{10}
$$

Since $|z|^2\le |z|w$, equations (5), (9), and $t/\sqrt d\le C$ yield the useful source-dependent bound

$$
\boxed{
\||z|^2\eta\|
\le C\left(d^{-1}\|wr\|+Md^{-3/2}\|r\|\right).
}
\tag{11}
$$

## Actual source class

The selected fast vacuum has the form

$$
\chi(b,z)=c(b)
  \exp\!\left[-\tfrac12z^{\mathsf T}(R(b)+iI(b))z\right]
  \omega_F(b),
\qquad cdI\le R(b)\le CdI.
\tag{12}
$$

Here $\omega_F$ is the selected even fermion vacuum, and $I$ denotes the real symmetric phase matrix in (12) and (15a), rather than the identity matrix. A slow derivative of $\chi$ is a polynomial of degree at most two in $z$ times the same Gaussian, with a possibly different fast fermion coefficient.

For $Pu=\chi u$, the exact remainder is

$$
R=\mathcal B_2+R_\partial+\mathcal C_3,
\qquad
R_\partial
=-\theta_f(\Gamma^e v)\cdot K_e^{-1}
      \sum_{r\ne e}[z_r,p_{b_r}].
\tag{13}
$$

Consequently $Q\mathcal QPu=TPu+QRPu$ is, fiberwise, a polynomial of bosonic degree at most three times the Gaussian (12). Applying $Q$ subtracts a degree-zero Gaussian term and does not increase that degree. The coefficients can be arbitrary slow spinors; this statement does not require a separate child-singlet condition for the source.

For any vector in the polynomial-Gaussian space of degree at most $L$, the creation and annihilation relations in the Gaussian of (12) give

$$
\|wr\|\le C\sqrt{(M+L)/d}\,\|r\|.
\tag{14}
$$

The constant is uniform in rank for fixed $L$. The estimate applies to sums with cancellations, because the whole degree-$L$ space lies in bosonic occupations at most $L$ for that Gaussian; it is not a term-by-term estimate divided by the norm of a possibly canceling sum.

Thus (14) with $L=3$ applies to the actual source whenever it is square integrable. Equations (9) and (11) become

$$
\boxed{
\|Ew\eta\|+\|sw\eta\|
\le C\sqrt{M/d}\,\|r\|,
\qquad
\||z|^2\eta\|\le CMd^{-3/2}\|r\|.
}
\tag{15}
$$

A compact smooth cutoff of the actual child zero state supplies such a source by local regularity. The previous natural-radius kinetic estimate supplies a finite first derivative norm; it is not necessary to postulate uniform bounds for every derivative of that cutoff zero state. No claim is made here that its normalization probability or its slow energy already has the required rank scaling.

## Excitation graph

The radial weight includes the extensive Gaussian size. A second graph estimate instead uses the canonical annihilation column $a=(a_j)_{j=1}^{16M}$ of the moving bosonic Gaussian. It can be chosen without diagonalizing possibly degenerate oscillator frequencies. In the notation of (12), take

$$
a=\frac1{\sqrt2}\left(R^{1/2}z
       +iR^{-1/2}(p_z+Iz)\right),
\qquad [a_j,a_k^*]=\delta_{jk},
\qquad aP=0.
\tag{15a}
$$

The matrices $R/d$ and $I/d$ are uniformly bounded, $R/d$ is uniformly positive, and this choice is covariant under the residual gauge group. The bosonic number $\mathcal N_B=\sum_j a_j^*a_j$ satisfies $d\mathcal N_B\le CE^2$.

The coefficient derivative estimates needed below are

$$
\begin{aligned}
\sum_h\|(\partial_h C)\xi\|^2
   &\le \frac{CN}{d^2}\|\xi\|^2,\\
\sum_{h,j}\|(\partial_h a_j)\psi\|^2
   &\le \frac{CN}{d^2}
      \left(\|a\psi\|_{\ell^2}^2+M\|\psi\|^2\right),\\
\|[s,a]\psi\|_{\ell^2}^2
   &\le \frac{CN}{d^2}
      \left(\|a\psi\|_{\ell^2}^2+M\|\psi\|^2\right),
\qquad C=\sqrt{d/2}\,R^{-1/2}.
\end{aligned}
\tag{15b}
$$

Here the first inequality concerns a vector in the fast coordinate space, possibly tensored with the other Hilbert factors. All three bounds follow from the restricted Casimir, rather than counting slow coordinates. More explicitly, differentiating the fast coefficient matrix inserts one $T_q/d$, with $\sum_qT_q^*T_q=NI$. The Gaussian covariance and phase are analytic matrix functions of the positive quadratic form near the scalar reference: matrix inversion, positive square root, and the positive square root of minus the squared symplectic frequency matrix suffice. Their spectra stay in fixed intervals separated from zero on the fixed small tube. Resolvent integral formulas for these matrix functions express each derivative as an integral of bounded left and right multipliers around the inserted derivative. The Casimir square-sum estimate is preserved by these integrals. This proves the first two inequalities, using $\|p_z\psi/\sqrt d\|^2+\|\sqrt d z\psi\|^2\le C(\|a\psi\|^2+M\|\psi\|^2)$. For the last inequality use $[s,a_j]=-i\sum_h a_h^s\partial_h a_j$, split its real and imaginary $p_z$ and $z$ parts, and use the slow Clifford relation within each commuting coordinate family. This is the same contraction that controls $\{E,s\}$ in the preceding note; there is no additional slow-dimension factor.

One can make the matrix-function step explicit. For a matrix family $X$, define

$$
\mathfrak d(X)=\max\!\left\{
 \left\|\sum_h(\partial_hX)^*(\partial_hX)\right\|^{1/2},
 \left\|\sum_h(\partial_hX)(\partial_hX)^*\right\|^{1/2}
 \right\}.
\tag{15b.1}
$$

It obeys $\mathfrak d(XY)\le\|X\|\mathfrak d(Y)+\mathfrak d(X)\|Y\|$, the corresponding inverse bound, and $\mathfrak d(X^*)=\mathfrak d(X)$. Both Casimir orientations give $\mathfrak d(L)\le C\sqrt N/d$ for the dimensionless fast coefficient matrix. With $G=L^{\mathsf T}L$ and $J$ the standard symplectic matrix in the order $(p_z/\sqrt d,\sqrt d z)$, its symmetrized vacuum covariance is

$$
\Sigma=\tfrac12G^{-1/2}
 \left|G^{1/2}JG^{1/2}\right|G^{-1/2}.
\tag{15b.2}
$$

The absolute value here is the positive square root of minus the square of the displayed real skew matrix. Near the scalar axis its square is near the identity, so convergent matrix power series, or the equivalent resolvent integrals, give $\mathfrak d(\Sigma)\le C\sqrt N/d$. Its blocks give $R/d=(2\Sigma_{zz})^{-1}$ and $I/d=-\Sigma_{zz}^{-1}\Sigma_{zp}$. The product and inverse rules prove the claimed derivative bounds for $C$ and all coefficients of $a$, including their transposes. This argument remains uniform at internal frequency degeneracies.

The fast commutator has a stronger occupation property:

$$
\sum_j\|[E,a_j]\psi\|^2\le C\|E\psi\|^2.
\tag{15c}
$$

Indeed $[E,a_j]$ is a fast Clifford multiplier. It annihilates the selected fast vacuum, since $EP=a_jP=0$, so it is a linear combination of instantaneous fast fermion annihilators. Its coefficient matrix has norm $O(\sqrt d)$. The fast fermion excitation bound proves (15c).

For $\eta=B^{-1}r$, (15b), the inverse graph, and $d^3\ge CNM$ give $\|[s,a]\eta\|_{\ell^2}\le C\sqrt{NM/d^3}\|r\|$. The exact commutator identity now has no $aPT^*\eta$ term:

$$
BQa_j\eta
=Qa_jr+Q[E,a_j]\eta+Q[s,a_j]\eta-TPa_j\eta.
\tag{15d}
$$

Since $\|a\eta\|_{\ell^2}\le Cd^{-1/2}\|r\|$, applying the inverse graph componentwise to (15d) and summing proves

$$
\|Ea\eta\|_{\ell^2}
\le C\left(\|ar\|_{\ell^2}+\|r\|\right).
\tag{15e}
$$

The complete slow graph is obtained from $Da\eta=ar+[D,a]\eta$, again using $aP=0$. Thus

$$
\boxed{
\|Ea\eta\|_{\ell^2}+\|sa\eta\|_{\ell^2}
\le C\left(\|ar\|_{\ell^2}+\|r\|\right).
}
\tag{15f}
$$

For the actual degree-three source, $\|ar\|_{\ell^2}\le\sqrt3\|r\|$. This excitation graph has no factor $\sqrt M$ on the right.

The unbounded commutator in (15d) has a direct distributional domain justification. The initial oscillator graph already gives $a\eta\in L^2$. Every term on its right is in $L^2$ by (15b), (15c), and the assumed $ar\in L^2$. The maximal-domain realization of $D$, together with the bounded off-diagonal block $T+T^*$, therefore puts $Qa_j\eta$ in $\operatorname{Dom}B$. The identities used for $sa\eta$ then hold in $L^2$. No smoothness or extra slow derivative of $r$ has been inferred from its norm.

## Local slow derivative with Gauss retained

Let $\chi(b)$ be a smooth residual-gauge-invariant cutoff inside the physical slow tube, and let

$$
\eta_\chi=\chi\eta,\qquad
r_\chi=B\eta_\chi=\chi r+[B,\chi]\eta.
\tag{16}
$$

The scalar cutoff commutes with $P$. Its commutator is Clifford multiplication by its slow gradient on $Q$, so, with $g=\|\nabla\chi\|_\infty$,

$$
\|r_\chi\|\le\|r\|+Cg\|\eta\|,
\qquad
\|wr_\chi\|\le\|wr\|+Cg\|w\eta\|.
\tag{17}
$$

Thus the radial graph estimate applies to $\eta_\chi$ too, even though $r_\chi$ need not retain finite Gaussian degree.

Write

$$
h_v(b)=\sum_I(v^{\mathsf T}\Gamma^Iv)b_I,
\qquad
\beta=\sup_{\operatorname{supp}\chi}
       \|\operatorname{ad}(h_v)|_{\mathfrak n}\|,
\qquad
\Lambda=C N^{3/2}
       \sup_{\operatorname{supp}\chi}|b_{\rm int}|_{\rm HS}.
\tag{18}
$$

The internal radius excludes scalar block centers. The selected condition $v^{\mathsf T}\Gamma^ev=0$ removes the large fixed axial center from $h_v$. Consequently $\beta\le Cad$ on the actual tube, with the fixed tube width absorbed in $C$.

For a residual-gauge-equivariant vector $\psi$, the exact slow square and total residual Gauss law are

$$
s^2=K_s+V_s+F_s+G_s(h_v),
\qquad
G_s(h_v)\psi=-G_f(h_v)\psi.
\tag{19}
$$

The second identity replaces the intermediate child Gauss operator by its fast action; it does not set it to zero. The scalar weight $w$ is gauge invariant, so $\psi=w\eta_\chi$ still satisfies this same identity.

The slow Yukawa bound on the indicated support is $F_s\ge-\Lambda$. The fast orbital part of $G_f(h_v)$ is bounded as a form by

$$
C\beta\,\|p_z\psi\|\,\|z\psi\|,
\tag{20}
$$

and its fermionic part by $C\beta M\|\psi\|^2$. The oscillator estimate and $2ab\le a^2+b^2$ therefore imply

$$
|\langle\psi,G_f(h_v)\psi\rangle|
\le C\frac\beta d\|E\psi\|^2
       +C\beta M\|\psi\|^2.
\tag{21}
$$

Keeping the complete slow square in (19) until this step gives

$$
\boxed{
\tfrac12\|p_b\psi\|^2+V_s[\psi]
\le\|s\psi\|^2+C\frac\beta d\|E\psi\|^2
          +(\Lambda+C\beta M)\|\psi\|^2.
}
\tag{22}
$$

This is a local regularity estimate, not a replacement for the joint denominator by separately small child kinetic and potential energies. Both the large Yukawa allowance $\Lambda$ and the fast Gauss allowance remain visible.

Using $\psi=w\eta_\chi$ in (22) and the graph estimate (9) proves

$$
\boxed{
\begin{aligned}
\||z|p_b\eta_\chi\|
\le C\Big[&(1+\sqrt{\beta/d})
 \big(\|wr_\chi\|+(1+t\sqrt{M/d})\|\eta_\chi\|\big)\\
&+\sqrt{\Lambda+\beta M}\,\|w\eta_\chi\|\Big].
\end{aligned}}
\tag{23}
$$

The form identity can first be applied with bounded fast cutoffs, using local regularity of $D$, then extended by the graph bounds already proved. In particular, (23) establishes the mixed derivative domain instead of assuming it in the physical output formula.

For an actual degree-three source, a slow cutoff with $g=O(d^{-1})$ gives the simpler bound

$$
\||z|p_b\eta_\chi\|
\le C\left[
 (1+\sqrt{\beta/d})\sqrt{M/d}
 +\sqrt{\Lambda+\beta M}\frac{\sqrt M}{d}
 \right]\|r\|.
\tag{24}
$$

In the singleton split, on an internal ball of radius $O(N^{5/6})$, one has $\Lambda=O(N^{7/3})$ and $\beta M=O(N^{11/6})$. Thus (24) is $O(N^{5/6})\|r\|$ at $d\asymp N^{5/6}$.

The exact reconstructed derivative has a useful absence of extra rank loss. Every $p_{b_r}$ in (13) is transverse, while $K_e$ depends only on $b_e$. Partial Fourier transformation in the transverse slow coordinates, at fixed $b_e$ and $z$, therefore makes its derivative coefficients commuting scalar variables. The fast Clifford relation and the trace bracket bound give

$$
\boxed{
\|R_\partial\psi\|
\le Cd^{-1}\||z|p_{b_\perp}\psi\|.
}
\tag{25}
$$

This use of Fourier transformation is specific to the exact binary formula. A generic variable-coefficient first-order symbol bound would not by itself justify (25) with no dimension factor. Combining (24) and (25) only gives $O(\|r\|)$ at singleton scale. The following excitation estimate removes this extensive radial loss.

## Excitation-weighted slow derivative

The column $a\eta_\chi$ is gauge covariant with one additional fast coordinate index. Applying (19) to its components and summing therefore changes the fast Gauss substitution by the generator on this external index. Its operator norm is at most $C\beta$. Accordingly, the full selected-square identity gives

$$
\|p_ba\eta_\chi\|_{\ell^2}^2
\le C\left(
 \|sa\eta_\chi\|_{\ell^2}^2
 +\frac\beta d\|Ea\eta_\chi\|_{\ell^2}^2
 +(\Lambda+\beta(M+1))\|a\eta_\chi\|_{\ell^2}^2
 \right).
\tag{25a}
$$

This explicitly keeps the extra representation rather than treating each component as a child singlet. The same estimate without the external index controls $p_b\eta_\chi$.

The source for the cutoff correction obeys

$$
\|ar_\chi\|_{\ell^2}
\le\|ar\|_{\ell^2}+Cg\|a\eta\|_{\ell^2},
\tag{25b}
$$

because the slow Clifford cutoff symbol commutes with the bosonic annihilators. Thus (15f) applies to $\eta_\chi$. At singleton natural scale, equations (15f) and (25a) imply

$$
\|p_b\eta_\chi\|+\|p_ba\eta_\chi\|_{\ell^2}
\le C N^{3/4}\|r\|.
\tag{25c}
$$

The relative center admits a better estimate. Before any singlet restriction, the full slow selected charge has the exact graded decomposition

$$
s^2=s_{\rm child}^2+\tfrac12p_c^2.
\tag{25d}
$$

Both terms on the right are positive selected squares. Hence the $s$ graphs of $\eta_\chi$ and $a\eta_\chi$ directly bound $\|p_c\eta_\chi\|+\|p_ca\eta_\chi\|_{\ell^2}$ by $C\|r\|$.

Define the singleton weighted derivative $p_*$ by weight one on the large child's trace-orthonormal coordinates and weight $N$ on normalized relative-center coordinates. The coefficient bound (15b) remains valid when the center derivatives in its second line are weighted by $N$: there are only nine such derivatives, their color insertion has norm $O(1)$ for a singleton, and their weighted contribution is $O(N/d^2)$. Commuting $a_j$ through $p_h$, with the derivative of $a_j$ retained, now yields

$$
\boxed{
\|(\mathcal N_B+1)^{1/2}p_*\eta_\chi\|
\le C N^{3/4}\|r\|.
}
\tag{25e}
$$

The left side means the square sum over slow directions with the stated weights. Its center contribution is only $O(N^{1/2})\|r\|$ by (25d). Thus (25e) is an actual local mixed-moment estimate for the moving inverse. It is stronger than controlling $|z|p_b\eta$ by the full Gaussian radius.

## Reconstructed derivative in the moving frame

The conversion of (25e) into a physical estimate requires keeping the moving coefficient derivatives. Let $h=(r,q)$ enumerate transverse slow coordinates. Define the constant real matrix $V_h$ from the full fast coordinate space to the missing fast color space by

$$
V_h z=T_qz_r,
\qquad
X_A=\left(K_e^{-1}\sum_hV_hz\,p_h\right)_A,
\qquad R_\partial=-\sum_A\theta_A X_A.
\tag{25f}
$$

Here $\theta_A=\theta_f^A(\Gamma^ev)$ is a canonical real Clifford family. The $X_A$ commute with each other: their coefficients depend on $b_e$ and $z$, whereas every $p_h$ is a transverse slow derivative. They are symmetric on the localized core. Therefore the Clifford relation gives the exact identity

$$
\boxed{
\|R_\partial\psi\|^2=\tfrac12\sum_A\|X_A\psi\|^2.
}
\tag{25g}
$$

This removes the fast Clifford matrices before normal ordering. In particular, no scalar Gram bound is incorrectly applied to an operator-valued gradient with unevaluated Clifford cross terms.

The constant matrices $V_h$ satisfy

$$
\|V(\xi)\|_{\rm op}\le C|\xi|,
\qquad
\sum_hV_hV_h^*\le CNI,
\qquad
\operatorname{Tr}(V_h^*V_k)=2\omega_h\delta_{hk},
\tag{25h}
$$

where $\omega_h=1$ for the singleton's large child and $\omega_h=N$ for the relative center. The last identity is the exact binary trace Gram, including the transverse spatial slot. The first follows from the trace-norm bracket bound, and the second is the restricted Casimir.

Use $z=d^{-1/2}C(a+a^*)$ with $C$ from (15b). Since $z$ is independent of every slow coordinate, before estimating the two terms write

$$
\sum_hV_hz\,p_h\psi
=d^{-1/2}\sum_hV_hp_h\big(Ca\psi+Ca^*\psi\big).
\tag{25i}
$$

For the annihilation term, the constant-coefficient operator $V(p)$ obeys a Fourier estimate on vector-valued functions:

$$
\left\|\sum_hV_hp_h(Ca\psi)\right\|
\le C\|p_b(Ca\psi)\|
\le C\|p_ba\psi\|_{\ell^2}
       +C\frac{\sqrt N}{d}\|a\psi\|_{\ell^2}.
\tag{25j}
$$

The function being transformed is $Ca\psi$. No Fourier transform has been commuted through the moving Gaussian or moving number operator.

For the creation term, retain its exact derivative:

$$
\begin{aligned}
\sum_hV_hp_h(Ca^*\psi)&=Y+Z,\\
Y_A&=\sum_l a_l^*\xi_{Al},
\qquad \xi_{Al}=\sum_h(V_hC)_{Al}p_h\psi,\\
Z&=-i\sum_hV_h\partial_h(Ca^*)\psi.
\end{aligned}
\tag{25k}
$$

For any vector-valued bosonic column $\xi$, the creation-row identity and Cauchy–Schwarz give

$$
\left\|\sum_l a_l^*\xi_l\right\|^2
\le\sum_l\|\xi_l\|^2+\sum_{k,l}\|a_k\xi_l\|^2.
\tag{25l}
$$

The coefficients in $\xi_{Al}$ are now scalar matrices. By $\|C\|\le C$ and (25h), their Gram is bounded as a positive matrix in $h,k$ by $C\omega_h\delta_{hk}$. This is valid on arbitrary Hilbert-valued slow gradients, pointwise in $b$. They commute with the $a_k$. Consequently

$$
\|Y\|\le C\|(\mathcal N_B+1)^{1/2}p_*\psi\|.
\tag{25m}
$$

The moving-frame derivative $Z$ is not discarded. Differentiating $z=d^{-1/2}C(a+a^*)$ gives the exact identity $\partial_h(Ca^*)=-\partial_h(Ca)$. Apply the row Casimir in (25h) followed by (15b):

$$
\begin{aligned}
\|Z\|
&\le C\sqrt N\left(\sum_h
       \|\partial_h(Ca)\psi\|^2\right)^{1/2}\\
&\le C\frac N d
       \left(\|a\psi\|_{\ell^2}+\sqrt M\|\psi\|\right).
\end{aligned}
\tag{25n}
$$

Finally commute $p_b$ through $a$ in (25j) using (15b), use $\|K_e^{-1}\|\le C/d$, and combine (25g)–(25n). The result is the actual moving-frame estimate

$$
\boxed{
\|R_\partial\psi\|
\le Cd^{-3/2}\|(\mathcal N_B+1)^{1/2}p_*\psi\|
 +CNd^{-5/2}
       \left(\|a\psi\|_{\ell^2}+\sqrt M\|\psi\|\right).
}
\tag{25o}
$$

For $\psi=\eta_\chi$, the second term is at most $CN\sqrt M d^{-3}\|r\|=O(N^{-1})\|r\|$. Equation (25e) makes the first term $O(N^{-1/2})\|r\|$. This proves the third row of (3) with all changing-coefficient terms included. The estimates extend from the localized smooth core by the mixed graph bounds above.

## Orbit multiplier

The orbit part of $\mathcal C_3$ has two fast real Clifford generators and one slow real Clifford generator. Before normal ordering, its matrix in the fast Clifford indices is a fixed finite sum of spin components of

$$
K_e^{-1}\mathscr D_\mu,
\qquad
\mathscr D_\mu=\sum_qT_q\otimes\theta_{s,\mu}^q.
\tag{26}
$$

The binary color-Dirac estimate proved in [Collective binary dressing](binary-collective-band.md#color-dirac-estimate) is $\|\mathscr D_\mu\|\le C\sqrt N$. Hence the operator-valued quadratic coefficient matrix $\mathscr L$ of the orbit term satisfies

$$
\|\mathscr L\|\le C\sqrt N/d.
\tag{27}
$$

An instantaneous orthogonal rotation to the selected fast fermion polarization preserves this bound. It incurs no derivative, since the orbit term is a multiplier. Normal ordering then splits the term into a scalar fast-vacuum contraction and operators changing the instantaneous fast fermion occupation by $0$ or $\pm2$.

Let $k=16M$ be the number of complex fast fermion modes. On occupation $\ell$, the number-preserving term has norm at most $\ell\|\mathscr L\|$. A pair creation term has norm at most

$$
C\|\mathscr L\|\sqrt{(k-\ell)(\ell+2)},
\tag{28}
$$

by applying the creation row estimate in the output occupation $\ell+2$ and the creation column estimate in occupation $\ell$. The annihilation term has the analogous bound. The coefficients act on slow spin, commute with fast occupation, and the same row argument applies to vectors entangled with slow spin. Summing the three occupation changes consequently gives

$$
\|\mathcal C_3^{\rm n.o.}\psi\|
\le C\frac{\sqrt{NM}}d
 \big(\|\mathcal N_F^{1/2}\psi\|+\|\psi\|\big).
\tag{29}
$$

The scalar contraction obeys the same bound without the occupation term. To see the rank factor, each of its slow Clifford coefficients is a fixed spin combination of $\operatorname{Tr}(WT_q)$, with $\|W\|_{\rm HS}\le C\sqrt M/d$. The exact cross-representation trace Gram has weights $m,n,N$ on the two children and relative center. Therefore

$$
\sum_q|\operatorname{Tr}(WT_q)|^2
\le CN\|W\|_{\rm HS}^2\le CNM/d^2.
\tag{30}
$$

The slow Clifford relation converts (30) into the required multiplier norm. The same trace Gram, applied to $K_e^{-1}$, bounds the density coefficient $\nabla\log|\det K_e|$ by $C\sqrt{NM}/d$.

Finally, $\mathcal N_F\le C E^2/d$ as a form on the selected fast oscillator. Thus the actual combined multiplier obeys the all-occupation estimate

$$
\boxed{
\|\mathcal C_3\psi\|
\le C\sqrt{NM}\,d^{-3/2}\|E\psi\|
       +C\sqrt{NM}\,d^{-1}\|\psi\|.
}
\tag{31}
$$

Equations (5) and (31) prove its bound in (2), with no use of a separate child-singlet sector. The quadratic normal multiplier has the pointwise Clifford bound $\|\mathcal B_2(z)\|\le C|z|^2$, so its stated bound follows directly from (15).

## Fast localization

Choose a smooth gauge-invariant radial cutoff $\chi_f$ equal to one for $|z|\le L_f$, supported in $|z|\le2L_f$, and with $|\nabla\chi_f|\le C/L_f$. The binary symmetric-pair identity removes the separate $z p_z$ remainder. The reconstructed term differentiates only slow variables, so the exact physical commutator is

$$
[\mathcal Q,\chi_f]=[E,\chi_f].
\tag{32}
$$

Its norm is at most $C/L_f$ on its transition region. Equation (15) then gives

$$
\|[\mathcal Q,\chi_f]\eta\|
\le C L_f^{-3}\||z|^2\eta\|
\le C\frac{M}{L_f^3d^{3/2}}\|r\|.
\tag{33}
$$

Taking $L_f$ to be a fixed positive multiple of $d$ proves (2). The same cutoff on $Pu$ has exponentially small Gaussian error because $dL_f^2\asymp d^3\gg M$. Slow localization is already controlled by the exponential estimate in the preceding note. The two cutoffs can therefore be applied to the now-defined physical output without leaving an unestimated independent fast commutator.

## Retained parity and remaining size

There is one exact selection rule relevant to the retained connection term. Let $\Gamma_f$ be fast fermion parity. On the selected even vacuum,

$$
\Gamma_fP=P,\qquad
\Gamma_fE\Gamma_f=-E,\qquad
[\Gamma_f,s]=[\Gamma_f,T]=0.
\tag{34}
$$

The even fast-parity part of the actual remainder is $\mathcal B_2+\mathcal C_3$; $R_\partial$ is odd. With the pointwise fast reduced inverse $F=QE^{-1}Q$, one consequently has

$$
\boxed{\ T^*FT=0.\ }
\tag{35}
$$

The analogous expression with an even remainder on each side of $F$ also vanishes after projection to $P$. This eliminates the leading frozen-fast connection contraction. It does not justify replacing the joint inverse by $F$. If $S=QsQ$, the exact resolvent identity on the inverse graph is

$$
B^{-1}=F-FSB^{-1},
\qquad
T^*B^{-1}T=-T^*FSB^{-1}T.
\tag{36}
$$

The full slow charge remains in (36), including its action on intermediate non-singlets. The known bound for $SB^{-1}$ alone does not gain another power of $d$ in the second expression. Nor does (35) eliminate the odd reconstructed source or its cross terms with the even source.

The physical corrected output, with the sign convention $\eta=-B^{-1}Q\mathcal QPu$, is still

$$
\mathcal Q(Pu+\rho\eta)
=P\mathcal QPu+\rho(T^*+R)\eta
  +[\mathcal Q,\rho]\eta.
\tag{37}
$$

The new result makes every localized term in (37) well defined for the stated actual source class, bounds both slow and fast cutoff errors, and proves the small remainder factor (3a). The reconstruction estimate uses the complete slow square only for local regularity, and the singleton trace Gram removes the Gaussian's extensive radius factor before it enters the physical derivative estimate.

This is still insufficient for the complete target output. For a connection-size source, the direct bounds for $T^*\eta$, $\mathcal B_2\eta$, and $\mathcal C_3\eta$ are each $O(N^{-1/12})$ in charge norm; $R_\partial\eta$ is $O(N^{-1/3})$. The retained term $P\mathcal QPu$ has not been combined with these contributions. The parity rule (35) points to a cancellation inside that combined expression but does not supply the missing bound for the moving joint inverse.

The next substantive estimate is therefore the full retained charge after further normal correction, with all even–odd cross terms and the full slow charge retained. The present result proves a concrete physical remainder estimate and settles the graph and localization obstruction. The required combined bulk cancellation and the original positive point-spectrum problem remain open.
